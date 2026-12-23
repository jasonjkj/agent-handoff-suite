# Agent Workflow Skills

> 一套面向多 Agent 协作的纯文件工作流技能包（Skills）：覆盖「决策派单 → 执行接单 → 过程留痕 → 无人值守循环 → 领域技能工厂」完整闭环。  
> A file-based, zero-dependency multi-agent workflow skill suite for Cursor, Claude Code, Codex, and compatible AI coding agents.

---

## 为什么做这套技能（Overview）

多 Agent 协作最容易失控的四个环节：
1. **交接走样**：规划方把想法口头抛给执行方，验收标准模糊、口径反复。
2. **越权乱改**：执行方遇到歧义自己拍板，或者顺手改了不在范围内的文件。
3. **过程污染**：草稿、分析流水、临时交接单堆进 `docs/`，仓库文档迅速腐化。
4. **领域知识失真**：业务仓的领域规则与文档没有统一生命周期，越写越乱。

本技能包用 5 个纯 Markdown + 轻量 Python 校验脚本的独立 Skill，把上述环节做成**宿主无关、纯文件落地、零外部依赖**的协作协议。

---

## 包含的 5 个技能（Included Skills）

| 技能 | 角色定位 | 状态 | 核心能力 |
|---|---|---|---|
| [`skills/handoff-task`](./skills/handoff-task/SKILL.md) | 决策方 · 派单接口 | Stable | 先问执行方式（子代理 / 新会话 / 本会话），大单/高风险输出八段式交接单，附 `scripts/handoff-check.py` 校验脚本 |
| [`skills/receive-task`](./skills/receive-task/SKILL.md) | 执行方 · 接单协议 | Stable | 按交接单逐条执行、跑验收命令、三态回交（完成 / 带疑点完成 / 阻塞），绝不越权拍板 |
| [`skills/process-artifacts`](./skills/process-artifacts/SKILL.md) | 仓级过程产物管理 | Stable | 规范 `TASKS.md`、`docs/adr/`、`.handoff/` 与 `AGENTS.md` 的三问定家与关单收口 |
| [`skills/unattended`](./skills/unattended/SKILL.md) | 循环调度层 · 无人值守 | **Experimental（待真机验证）** | 人走开后按批次自动循环执行与自我裁决；单飞为默认自包含模式，外部调度器（relay）为可选集成；与 `receive-task` 互斥 |
| [`skills/business-skill-factory`](./skills/business-skill-factory/SKILL.md) | 业务技能工厂 | Stable | 为具体业务仓初始化领域 Skill 与 `docs/<领域>/` 文档纪律，附 `scripts/stamp_refs.py` 生成物防漂移校验 |

> **关于 `unattended` 的实验状态说明**：`skills/unattended` 目前处于 **Experimental / Beta（待真机完整验证）** 阶段，协议、决议映射与校验脚本已完备，但尚未完成多单真机长程压测。建议先在非关键分支试用。

---

## 协作闭环（Workflow Loop）

```text
  [决策/规划] ──▶ handoff-task（八段交接单 + handoff-check.py）
                        │
          ┌─────────────┴─────────────┐
          ▼                           ▼
   receive-task                 unattended (Experimental)
  （人工在场 · 遇歧义停）      （人走开 · 批次循环 + 五类停）
          │                           │
          └─────────────┬─────────────┘
                        ▼
               process-artifacts
       （TASKS.md / docs/adr/ / .handoff 关单收口）
                        │
                        ▼
             business-skill-factory
       （把沉淀下来的业务规则生成并维护为领域 Skill）
```

---

## 安装方式（Installation）

纯文件技能，支持 **Cursor / Claude Code / Codex** 等遵循 `SKILL.md` 规范的 Agent 宿主。

### 方式 1：软链接到用户级目录（推荐，跨项目复用，幂等）

`ln -sfn` 会覆盖已存在的同名链接，可安全重复执行。

```bash
# 克隆本仓库后（示例路径 ~/agent-workflow-skills）
REPO="$HOME/agent-workflow-skills"
SKILLS="handoff-task receive-task process-artifacts unattended business-skill-factory"

# Cursor
mkdir -p ~/.cursor/skills
for s in $SKILLS; do ln -sfn "$REPO/skills/$s" "$HOME/.cursor/skills/$s"; done

# Claude Code
mkdir -p ~/.claude/skills
for s in $SKILLS; do ln -sfn "$REPO/skills/$s" "$HOME/.claude/skills/$s"; done

# Codex（路径属理论兼容，以宿主实际版本为准）
mkdir -p ~/.codex/skills
for s in $SKILLS; do ln -sfn "$REPO/skills/$s" "$HOME/.codex/skills/$s"; done
```

> **Windows**：用目录联接（Junction）代替软链接，重复执行前先确保目标不存在；`mklink /J` 在 `cmd.exe` 下运行：
>
> ```bat
> set REPO=%USERPROFILE%\agent-workflow-skills
> if not exist "%USERPROFILE%\.cursor\skills" mkdir "%USERPROFILE%\.cursor\skills"
> mklink /J "%USERPROFILE%\.cursor\skills\handoff-task" "%REPO%\skills\handoff-task"
> rem 其余四个技能同理替换末尾目录名
> ```

### 方式 2：拷贝到单个项目目录

将 `skills/<skill-name>/` 拷贝到目标项目的 `.cursor/skills/`（或 `.claude/skills/`）中即可按项目生效。如暂不需要实验性的 `unattended`，跳过该目录即可。

### 3 分钟快速上手 & 验证安装

1. **确认技能可见**：在宿主里触发任一技能（如说「写交接单」应命中 `handoff-task`）；看不到就先检查上面的软链接是否指向正确。
2. **跑一次脚本冒烟**（仅需 Python 3.8+，无第三方依赖）：

   ```bash
   # 任意目录可跑：校验 unattended 的 28 条决议落点是否齐全
   python3 "$HOME/agent-workflow-skills/skills/unattended/scripts/check_decision_map.py"
   # 期望输出：缺: 无

   # 脚本帮助
   python3 "$HOME/agent-workflow-skills/skills/handoff-task/scripts/handoff-check.py" --help
   python3 "$HOME/agent-workflow-skills/skills/business-skill-factory/scripts/stamp_refs.py" --help
   ```
3. **试建一张交接单**（在你自己的项目根目录下执行，避免把 `.handoff/` 建到技能目录）：

   ```bash
   cd /path/to/your/project
   python3 "$HOME/agent-workflow-skills/skills/handoff-task/scripts/handoff-check.py" --init demo --root .
   ```

   看到 `CREATED .../.handoff/<日期>-demo/handoff.md` 即安装成功；试完可删掉该目录。

---

## 内置校验脚本（Included Scripts）

所有脚本均**仅依赖 Python 3.8+ 标准库**（零第三方依赖），可从任意工作目录按脚本绝对路径运行：

- `python3 <path>/check_decision_map.py`：校验 `unattended/references/decision-map.md` 的 28 条决议索引完整性；默认路径基于脚本自身位置解析，任意目录均可运行（`0` = 齐全）。
- `python3 <path>/handoff-check.py --init <slug> --root .`：在**目标项目根目录**运行，建 `.handoff/<日期>-<slug>/`；`handoff-check.py --help` 查看结构校验与话术生成用法。
- `python3 <path>/stamp_refs.py --help`：为实例领域 Skill 的 `references/` 打来源戳并检测漂移（`stamp` / `check` / `check-pair`，`check` 支持 `--rel`）。

---

## 可选外部集成与致谢（非依赖）

本技能包**不依赖**任何外部框架或服务，单独安装即可完整使用。以下为可选配合，未安装不影响任何功能：

- **规划 / 执行类工作流（如 Superpowers 及其 `brainstorming` / `writing-plans`）**：可作为 `handoff-task` 的上游素材来源，或与 `process-artifacts` 的 `.superpowers/` 落点配合；不装则用普通澄清提问与自带模板替代。
- **可选外部调度器（如 relay 类调度服务）**：仅作为 `unattended` 的可选插槽，替换「谁开下一批 / 谁当审核方」；不装时 `unattended` 默认按单飞自包含模式完整运行。
- 感谢上述开源社区与工具在设计思路上的启发；本仓库不把任何私有工具列为依赖。

---

## License

[MIT](./LICENSE) © 2026 jasonjkj
