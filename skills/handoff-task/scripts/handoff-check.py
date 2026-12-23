#!/usr/bin/env python3
"""交接单：新建、结构校验、接任务话术生成。

用法：
    python3 handoff-check.py --init <slug>                     # 新建一单
    python3 handoff-check.py <交接单.md> [--lint] [--model 模型名 --prompt]

存放：<项目根>/.handoff/<YYYY-MM-DD>-<slug>/handoff.md（一单一个目录，
目录自带 .gitignore 全忽略，不污染版本库）。

退出码：0 = PASS；1 = FAIL（逐条打印原因）；2 = 用法错误。

能力边界：结构校验只看段落、必填项、验收命令是否存在；--lint 额外探「读」切片
行号与验收命令解释器。两者都不判断命令语义对不对、任务拆得合不合理、决策是否被
偷换——这些由交任务方负责。
"""

from __future__ import annotations

import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

# 交接单存放根目录（项目根下的点目录，一单一子目录，照 Superpowers 的 workspace 布局）
HANDOFF_ROOT = ".handoff"

# 八段契约的机器定义（段标题真源）。改契约时改这里，并同步 templates/handoff.md 与 SKILL.md 八段表，保持三处一致。
SECTION_TITLES: dict[int, str] = {
    1: "目标与不做的事",
    2: "已定死的决策",
    3: "约束",
    4: "任务表",
    5: "总验收门",
    6: "权限边界",
    7: "升级条件与格式",
    8: "回执格式",
    9: "背景与决策记录（可选）",
}

# 可选段：不写不算缺陷；写了仍按下方规则校验内容。
OPTIONAL_SECTIONS = (9,)


# 段号 -> 必须出现的字段名（按前缀/包含匹配，容忍「每任务一行」这类写法）
REQUIRED_FIELDS: dict[int, tuple[str, ...]] = {
    1: ("目标", "不做", "附件"),
    5: ("命令", "判据"),
    6: ("commit", "push", "装依赖"),
    7: ("升级文件", "格式"),
    8: ("每任务", "最终"),
}

ALLOW_EMPTY_VALUE = ("附件", "不做")  # 允许用嵌套列表而不是行内值（O4：不做与附件同口径）

# 契约版本（O1/O3 增字段后 1→2）。改契约时同步 templates/handoff.md 与 SKILL.md。
CONTRACT_VERSION = 2

TASK_FIELDS = ("文件", "步骤", "验收命令", "期望输出")
# 可选任务字段（O1 读切片 / O5 依赖）：缺失给 warning 不 fail，向后兼容旧单。
OPTIONAL_TASK_FIELDS = ("读", "依赖")

# 「读」切片格式：path:start-end 或 path:start（O1）。容忍中英文冒号与逗号分隔多段。
SLICE_RE = re.compile(r"([^\s：:，,、（）()]+)[:：](\d+)(?:\s*[-–~到]\s*(\d+))?")
DEP_RE = re.compile(r"T\d+")

BANNED_PHRASES = ("TBD", "待定", "TODO", "FIXME", "见上文", "按需处理", "适当补充")

VAGUE_EXPECTATIONS = ("通过", "正常", "OK", "ok", "没问题")

ANGLE_PLACEHOLDER = re.compile(r"<[^<>\n]{1,40}>")
# 反引号内常是代码示例（如 `<label>`），不是待填占位；匹配前先剥掉。
INLINE_CODE_SPAN = re.compile(r"`[^`]*`")
SECTION_HEAD = re.compile(r"^##\s*(\d)\.\s*(.*)$")
TASK_HEAD = re.compile(r"^###\s*(T\d+)\b")
FIELD_LINE = re.compile(r"^\s*[-*]\s*([^：:]{1,16})[：:]\s*(.*)$")


def strip_inline_code_spans(text: str) -> str:
    """去掉行内 `...`，避免 ANGLE 误报代码里的尖括号。"""
    return INLINE_CODE_SPAN.sub("", text)


def angle_placeholder_hits(line: str) -> list[str]:
    """返回行内未填尖括号占位（已忽略反引号代码片段）。"""
    return [m.group(0) for m in ANGLE_PLACEHOLDER.finditer(strip_inline_code_spans(line))]


def split_sections(lines: list[str]) -> dict[int, list[str]]:
    starts: list[tuple[int, int]] = []
    for idx, line in enumerate(lines):
        match = SECTION_HEAD.match(line.strip())
        if match:
            starts.append((idx, int(match.group(1))))
    sections: dict[int, list[str]] = {}
    for pos, (idx, num) in enumerate(starts):
        end = starts[pos + 1][0] if pos + 1 < len(starts) else len(lines)
        sections[num] = lines[idx + 1 : end]
    return sections


def fields_of(lines: list[str]) -> dict[str, str]:
    found: dict[str, str] = {}
    for line in lines:
        match = FIELD_LINE.match(line)
        if match:
            found.setdefault(match.group(1).strip(), match.group(2).strip())
    return found


def field_value(fields: dict[str, str], name: str) -> str | None:
    """按包含关系找字段；None = 没有这个字段，"" = 有字段但没填值。"""
    for key, value in fields.items():
        if name in key or key.lower() == name.lower():
            return value
    return None


def check_task(task_id: str, lines: list[str], errors: list[str], warnings: list[str]) -> None:
    fields = fields_of(lines)
    for name in TASK_FIELDS:
        value = field_value(fields, name)
        if value is None:
            errors.append(f"[4] {task_id} 缺「{name}」")
            continue
        if not value:
            errors.append(f"[4] {task_id} 的「{name}」是空的")
            continue
        if name == "验收命令" and "`" not in value:
            errors.append(f"[4] {task_id} 的验收命令没有用反引号包起来，接方无法直接粘去跑")
    expected = field_value(fields, "期望输出") or ""
    if expected.strip() in VAGUE_EXPECTATIONS:
        warnings.append(f"[4] {task_id} 的期望输出写成「{expected}」，判据不明确")
    # O1：读切片（可选，缺失提醒不阻断）。接方按行段读，不用通读整文件。
    read_val = field_value(fields, "读")
    if read_val is None:
        warnings.append(f"[4] {task_id} 缺「读」切片（建议给 file:line-line，接方不用通读整文件）")
    elif read_val and not SLICE_RE.search(read_val):
        warnings.append(f"[4] {task_id} 的「读」没有 file:line 形式的切片：{read_val[:40]}")


def split_tasks(lines: list[str]) -> list[tuple[str, list[str]]]:
    blocks: list[tuple[str, list[str]]] = []
    current_id: str | None = None
    current: list[str] = []
    for line in lines:
        head = TASK_HEAD.match(line.strip())
        if head:
            if current_id:
                blocks.append((current_id, current))
            current_id, current = head.group(1), []
        elif current_id:
            current.append(line)
    if current_id:
        blocks.append((current_id, current))
    return blocks


def validate(path: Path, allow_angle: bool) -> tuple[list[str], list[str], list[str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    sections = split_sections(lines)
    errors: list[str] = []
    warnings: list[str] = []
    task_ids: list[str] = []

    for num, title in SECTION_TITLES.items():
        if num not in sections:
            if num not in OPTIONAL_SECTIONS:
                errors.append(f"缺第 {num} 段「{title}」")
            continue
        if not [line for line in sections[num] if line.strip()]:
            errors.append(f"第 {num} 段「{title}」是空的")
            continue
        fields = fields_of(sections[num])

        for name in REQUIRED_FIELDS.get(num, ()):
            value = field_value(fields, name)
            if value is None:
                errors.append(f"[{num}] 缺「{name}」")
            elif not value and name not in ALLOW_EMPTY_VALUE:
                errors.append(f"[{num}] 「{name}」是空的")

        if num == 2:
            rows = [
                line
                for line in sections[num]
                if line.strip().startswith("|")
                and not re.match(r"^\|[\s:|-]+\|?$", line.strip())
                and line.split("|")[1].strip() != "决策"
            ]
            if not rows:
                errors.append("[2] 决策表没有数据行（每一项决策都应当是「决策｜理由｜不可再议」）")

        if num == 3 and not any(line.strip().startswith(("-", "*")) for line in sections[num]):
            errors.append("[3] 约束一条都没有（应逐行写版本、命名、依赖、平台）")

        if num == 5:
            command = field_value(fields, "命令") or ""
            if "`" not in command:
                errors.append("[5] 总验收门的命令没有用反引号包起来")

        if num == 7 and "停" not in "\n".join(sections[7]):
            errors.append("[7] 没写「什么情况下必须停」")

    if 4 in sections:
        blocks = split_tasks(sections[4])
        if not blocks:
            errors.append("[4] 一个任务都没有（应形如 `### T1 任务名`）")
        for task_id, block in blocks:
            task_ids.append(task_id)
            check_task(task_id, block, errors, warnings)
        # O5：依赖字段（可选）——引用的任务必须存在，且不许成环。
        deps: dict[str, list[str]] = {}
        for task_id, block in blocks:
            dep_val = field_value(fields_of(block), "依赖") or ""
            deps[task_id] = DEP_RE.findall(dep_val)
        known = set(task_ids)
        for task_id, ds in deps.items():
            for d in ds:
                if d not in known:
                    errors.append(f"[4] {task_id} 的依赖「{d}」不是本单任务")
                if d == task_id:
                    errors.append(f"[4] {task_id} 依赖自己")
        # 环检测（DFS）
        state: dict[str, int] = {}
        def dfs(t: str) -> bool:
            state[t] = 1
            for d in deps.get(t, []):
                if d not in known:
                    continue
                if state.get(d) == 1 or (state.get(d, 0) == 0 and dfs(d)):
                    return True
            state[t] = 2
            return False
        for t in task_ids:
            if state.get(t, 0) == 0 and dfs(t):
                errors.append("[4] 任务依赖成环（接方无法确定执行顺序）")
                break

    # 第 9 段可选：写了就必须像一段记录，不是空壳
    if 9 in sections:
        body = "\n".join(sections[9])
        for keyword in ("为什么", "最终"):
            if keyword not in body:
                errors.append(f"[9] 决策记录缺「{keyword}」；要么写全四条，要么整段删掉")

    # 禁用词：全文
    for idx, line in enumerate(lines, start=1):
        for phrase in BANNED_PHRASES:
            if phrase in line:
                errors.append(f"第 {idx} 行出现禁用词「{phrase}」：{line.strip()[:60]}")

    # 未填占位符：只查标题与前六段（第 7、8 段本来就用 <N> 这类协议写法）
    if not allow_angle:
        scan = lines[:1] + [line for num in range(1, 7) for line in sections.get(num, [])]
        for line in scan:
            for hit in angle_placeholder_hits(line):
                errors.append(f"占位符未填「{hit}」：{line.strip()[:60]}")

    return errors, warnings, task_ids


def find_repo_root(start: Path) -> Path:
    """向上找 .git；找不到就以 start 当根（业务仓未初始化 git 时也能用）。"""
    for candidate in [start, *start.parents]:
        if (candidate / ".git").exists():
            return candidate
    return start


def init_handoff(slug: str, start: Path) -> Path:
    """建 <root>/.handoff/<日期>-<slug>/，放空模板、escalation/，并让目录自我忽略。"""
    base = find_repo_root(start) / HANDOFF_ROOT
    base.mkdir(parents=True, exist_ok=True)
    ignored = base / ".gitignore"
    if not ignored.exists():  # 只创建，不覆盖：允许仓库自己改成版本化
        ignored.write_text("*\n", encoding="utf-8")

    safe = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", slug.strip()).strip("-") or "handoff"
    target = base / f"{datetime.date.today().isoformat()}-{safe}"
    suffix = 2
    while target.exists():
        target = base / f"{datetime.date.today().isoformat()}-{safe}-{suffix}"
        suffix += 1
    target.mkdir(parents=True)
    (target / "escalation").mkdir()

    template = Path(__file__).resolve().parent.parent / "templates" / "handoff.md"
    try:
        template_text = template.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"FAIL  找不到交接单模板：{template}\n  请确认 scripts/ 与 templates/ 同在一份 handoff-task 目录下。", file=sys.stderr)
        raise SystemExit(2)
    (target / "handoff.md").write_text(template_text, encoding="utf-8")
    return target


def render_usage(handoff: Path, model: str) -> str:
    """给用户看的操作指引：切换模型、新开对话、怎么粘贴。这段不要复制进新对话。"""
    base = handoff.resolve().parent
    target = model or "<你要用的 B 模型>"
    return f"""==== 接下来你要做的 4 步（这段别复制进新对话）====

1. 把模型切到 {target}；不想切当前窗口就直接新开一个对话再选它。
2. 新开一个对话（不要在本对话里继续执行，否则上下文会被污染，等于没切换）。
3. 把下面两条虚线之间的整段，原样粘进新对话，发送。
4. 它会先按 receive-task 回开场四条（模型名、交接单绝对路径、任务数+ID、不确定点）再停下。
   核对：模型名、路径、任务数/ID、有没有说「不确定」。
   都对就回一个 go 开始执行；回「模型不符」就先切模型重来。

执行期间：它卡住会写升级文件并停下，路径 {base / 'escalation'}；进度记在 {base / 'progress.md'}。
收尾时它必须给三态（完成 / 带疑点完成 / 阻塞）+ 未提交清单 + 升级条目。
拿到结果后，把收尾那段贴回本对话，我接着做审查或补计划。"""


def render_prompt(handoff: Path, model: str, task_ids: list[str]) -> str:
    template_path = Path(__file__).resolve().parent.parent / "templates" / "intake-prompt.md"
    template = template_path.read_text(encoding="utf-8")
    base = handoff.resolve().parent
    replacements = {
        "{{MODEL}}": model or "<我指定的模型名>",
        "{{HANDOFF_PATH}}": str(handoff.resolve()),
        "{{TASK_COUNT}}": str(len(task_ids)),
        "{{TASK_IDS}}": "、".join(task_ids) if task_ids else "<无>",
        "{{PROGRESS_PATH}}": str(base / "progress.md"),
        "{{ESCALATION_DIR}}": str(base / "escalation"),
    }
    for key, value in replacements.items():
        template = template.replace(key, value)
    return template.strip()


def _resolve_path(token: str, bases: list[Path]) -> Path | None:
    p = Path(token)
    if p.is_absolute():
        return p if p.exists() else None
    for b in bases:
        cand = b / token
        if cand.exists():
            return cand
    return None


def lint(handoff: Path) -> tuple[list[str], list[str]]:
    """O2 可选加深校验：只探「读」切片行号与验收命令解释器，不判断命令语义。

    结构 PASS 不等于能跑——这里替接方提前踩两类坑：切片指向的文件/行号不存在、
    验收命令的解释器找不到。测试文件允许新建（工人创建），故不查验收命令里的测试路径。
    """
    errs: list[str] = []
    warns: list[str] = []
    lines = handoff.read_text(encoding="utf-8").splitlines()
    sections = split_sections(lines)
    root = find_repo_root(handoff.resolve().parent)
    bases = [Path.cwd(), root, handoff.resolve().parent]
    for task_id, block in split_tasks(sections.get(4, [])):
        fields = fields_of(block)
        read_val = field_value(fields, "读") or ""
        for m in SLICE_RE.finditer(read_val):
            token, start, end = m.group(1), int(m.group(2)), m.group(3)
            resolved = _resolve_path(token, bases)
            if resolved is None:
                errs.append(f"[lint] {task_id} 切片文件不存在：{token}")
                continue
            if resolved.is_file():
                n = len(resolved.read_text(encoding="utf-8", errors="replace").splitlines())
                hi = int(end) if end else start
                if start > n or hi > n:
                    errs.append(f"[lint] {task_id} 切片行号超界：{token}:{start}-{hi}（实际 {n} 行）")
        cmd = (field_value(fields, "验收命令") or "").strip().strip("`").strip()
        if cmd:
            first = cmd.split()[0]
            if "/" in first:
                if _resolve_path(first, bases) is None:
                    warns.append(f"[lint] {task_id} 验收命令解释器找不到：{first}")
            elif shutil.which(first) is None:
                warns.append(f"[lint] {task_id} 验收命令解释器不在 PATH：{first}")
    return errs, warns


def main() -> int:
    parser = argparse.ArgumentParser(description="新建 / 校验交接单，并生成接任务话术")
    parser.add_argument("handoff", nargs="?", help="交接单 markdown 路径")
    parser.add_argument("--init", metavar="SLUG", help="新建一单：<root>/.handoff/<日期>-<slug>/handoff.md")
    parser.add_argument("--root", default=".", help="项目根（默认当前目录，向上找 .git）")
    parser.add_argument("--model", default="", help="接方模型名，写进话术")
    parser.add_argument("--prompt", action="store_true", help="校验通过后打印接任务话术（必须带 --model）")
    parser.add_argument("--lint", action="store_true", help="可选加深：探「读」切片行号与验收命令解释器（不判断命令语义）")
    parser.add_argument(
        "--allow-angle-brackets",
        action="store_true",
        help="允许 <…> 形式的内容（命令里确有字面量时用）",
    )
    args = parser.parse_args()

    if args.init:
        created = init_handoff(args.init, Path(args.root).expanduser())
        print(f"CREATED  {created / 'handoff.md'}")
        print(f"  目录布局：{created}/ handoff.md  progress.md  escalation/")
        print("  说明：handoff.md 与 escalation/ 已建；progress.md 由接方后续写入（记账用），此处不预建。")
        print("  下一步：按八段填完，再跑一次本脚本（带 --model 与 --prompt）生成交接话术。")
        return 0

    if not args.handoff:
        parser.error("要么给交接单路径，要么用 --init SLUG 新建一单")

    handoff = Path(args.handoff).expanduser()
    if not handoff.is_file():
        print(f"FAIL  找不到交接单：{handoff}", file=sys.stderr)
        return 2

    errors, warnings, task_ids = validate(handoff, args.allow_angle_brackets)

    if errors:
        print(f"FAIL  {handoff}")
        for item in errors:
            print(f"  - {item}")
        if warnings:
            print("提示：")
            for item in warnings:
                print(f"  - {item}")
        return 1

    print(f"PASS  {handoff}")
    print(f"  八段齐全（契约版本 {CONTRACT_VERSION}），任务 {len(task_ids)} 个：{'、'.join(task_ids)}")
    for item in warnings:
        print(f"  提示：{item}")

    if args.lint:
        lint_errs, lint_warns = lint(handoff)
        for item in lint_warns:
            print(f"  提示：{item}")
        if lint_errs:
            print("LINT FAIL")
            for item in lint_errs:
                print(f"  - {item}")
            return 1
        print("  lint：切片行号与解释器探测通过")

    if args.prompt:
        if not args.model.strip():
            print("FAIL  --prompt 需要 --model：话术不允许占位模型名（先定接方模型再生成）", file=sys.stderr)
            return 2
        print(render_usage(handoff, args.model))
        print("\n---- 以下整段复制给下一个对话 ----\n")
        print(render_prompt(handoff, args.model, task_ids))
        print("\n---- 复制结束 ----")
    return 0


if __name__ == "__main__":
    sys.exit(main())
