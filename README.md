# Agent Workflow Skills

> 面向多 Agent 协作的纯文件工作流技能包：决策派单 → 执行接单 → 过程留痕 → 无人值守循环 → 领域技能工厂。  
> A file-based, zero-dependency multi-agent workflow skill suite for Cursor, Claude Code, Codex, and compatible AI coding agents.

---

## 适合谁 / 不适合谁

**适合**：计划在一个窗口定、执行在另一个窗口 / 子代理 / 模型里跑；交接容易走样（验收标准模糊、执行方越权扩范围）；过程稿把仓库 `docs/` 堆乱。

**不适合**：单人单会话的一次性小改（直接说需求更快）；想要后台定时调度服务；只要一份 `AGENTS.md` 写法（属另一类技能，不在本包内）。

---

## 它解决什么

1. **交接走样**：规划方把想法口头抛给执行方，验收标准模糊、口径反复。
2. **越权乱改**：执行方遇到歧义自己拍板，或者顺手改了不在范围内的文件。
3. **过程污染**：草稿、分析流水、临时交接单堆进 `docs/`，仓库文档迅速腐化。
4. **领域知识失真**：业务仓的领域规则与文档没有统一生命周期，越写越乱。

五颗独立 Skill，纯 Markdown + 轻量 Python 校验脚本，**宿主无关、纯文件落地、零外部依赖**。

---

## 五颗技能

| 技能 | 什么时候用（触发词） | 产出 | 状态 |
|---|---|---|---|
| [`skills/handoff-task`](./skills/handoff-task/SKILL.md) | 「交任务」「写交接单」「换会话执行」「派子代理」 | `.handoff/<日期>-<slug>/handoff.md` + 交接话术 | Stable |
| [`skills/receive-task`](./skills/receive-task/SKILL.md) | 粘贴交接话术、说「接任务」「按交接单执行」 | `progress.md`、`escalation/T<N>.md`、三态回执 | Stable |
| [`skills/process-artifacts`](./skills/process-artifacts/SKILL.md) | 「记进 TASKS」「写 ADR」「这个文档放哪」 | `TASKS.md`、`docs/adr/NNNN-*.md` | Stable |
| [`skills/unattended`](./skills/unattended/SKILL.md) | 「无人值守」「自动循环」「人走开后一批批跑」 | 批次回执、`notebook.md`、续接物三样 | **Experimental** |
| [`skills/business-skill-factory`](./skills/business-skill-factory/SKILL.md) | 「建业务 Skill」「init 领域」「造领域 Skill」 | 实例 `SKILL.md` + `references/` + `docs/<领域>/` | Stable |

> **状态说明**：Stable = 已多轮实际使用；Experimental = 协议与校验脚本已完备，尚未完成多单真机长程压测（`unattended` 建议先在非关键分支试用）。

---

## 一次最小走通（交接闭环）

1. 在项目里对 agent 说：「方案定了，帮我写个交接单，我新开窗口执行。」
2. 它先问执行方式：**子代理 / 新开对话 / 本会话**（不默认在本窗口接着干）；选「新开对话」。
3. 它建 `.handoff/<日期>-<slug>/handoff.md`（八段：目标与不做 / 已定决策 / 约束 / 任务表 / 总验收门 / 权限边界 / 升级条件 / 回执格式），跑 `handoff-check.py` 校验，通过后输出一段「整段粘贴给下一个对话」的话术。
4. 新窗口粘话术 → 执行方先回**开场自检**（模型名、交接单绝对路径、任务数 + ID、不确定点），等你说 go → 按每个任务的验收命令做 → 回**三态回执**：完成 / 带疑点完成 / 阻塞 + 未提交清单 + 升级条目。
5. 把回执带回原对话 → 决策方审查、给建议 commit message，按 `process-artifacts` 关单收口（清理 `.handoff/`、`TASKS.md` 对应行）。

> 想先看产出长什么样：交接单模板 [`skills/handoff-task/templates/handoff.md`](./skills/handoff-task/templates/handoff.md)，话术模板 [`skills/handoff-task/templates/intake-prompt.md`](./skills/handoff-task/templates/intake-prompt.md)。

---

## 安装

纯文件技能，支持 **Cursor / Claude Code / Codex** 等遵循 `SKILL.md` 规范的 Agent 宿主。

```bash
git clone <本仓库地址> ~/agent-workflow-skills
SKILLS_REPO="$HOME/agent-workflow-skills"   # 改成你的克隆目录
```

### 方式 1：软链接到用户级目录（推荐，跨项目复用，幂等）

`ln -sfn` 会覆盖已存在的同名链接，可安全重复执行。

```bash
SKILLS="handoff-task receive-task process-artifacts unattended business-skill-factory"

# Cursor
mkdir -p ~/.cursor/skills
for s in $SKILLS; do ln -sfn "$SKILLS_REPO/skills/$s" "$HOME/.cursor/skills/$s"; done

# Claude Code
mkdir -p ~/.claude/skills
for s in $SKILLS; do ln -sfn "$SKILLS_REPO/skills/$s" "$HOME/.claude/skills/$s"; done

# Codex（路径属理论兼容，以宿主实际版本为准）
mkdir -p ~/.codex/skills
for s in $SKILLS; do ln -sfn "$SKILLS_REPO/skills/$s" "$HOME/.codex/skills/$s"; done
```

> **Windows**：用目录联接（Junction）代替软链接；`mklink /J` 在 `cmd.exe` 下运行：
>
> ```bat
> set SKILLS_REPO=%USERPROFILE%\agent-workflow-skills
> if not exist "%USERPROFILE%\.cursor\skills" mkdir "%USERPROFILE%\.cursor\skills"
> mklink /J "%USERPROFILE%\.cursor\skills\handoff-task" "%SKILLS_REPO%\skills\handoff-task"
> rem 其余四个技能同理替换末尾目录名
> ```

### 方式 2：拷贝到单个项目

把 `skills/<skill-name>/` 拷到目标项目的 `.cursor/skills/`（或 `.claude/skills/`）即可按项目生效。如暂不需要实验性的 `unattended`，跳过该目录。拷贝安装时，下文命令里的 `$SKILLS_REPO` 换成你的拷贝目录。

---

## 3 分钟验证安装

1. **确认技能可见**：在宿主里说「写交接单」，应命中 `handoff-task`；没反应先检查软链指向。
2. **脚本冒烟**（仅需 Python 3.8+，无第三方依赖）：

   ```bash
   # 校验 unattended 的 28 条决议落点是否齐全（任意目录可跑）
   python3 "$SKILLS_REPO/skills/unattended/scripts/check_decision_map.py"
   # 期望输出：缺: 无

   python3 "$SKILLS_REPO/skills/handoff-task/scripts/handoff-check.py" --help
   python3 "$SKILLS_REPO/skills/business-skill-factory/scripts/stamp_refs.py" --help
   ```
3. **试建一张交接单**（在目标项目根目录执行，避免把 `.handoff/` 建到技能目录）：

   ```bash
   cd /path/to/your/project
   python3 "$SKILLS_REPO/skills/handoff-task/scripts/handoff-check.py" --init demo --root .
   ```

   看到 `CREATED .../.handoff/<日期>-demo/handoff.md` 即安装成功；试完可删掉该目录。

---

## 术语表

| 词 | 意思 |
|---|---|
| 决策方 / 执行方 / 人 | 定目标口径、审回执的一方；按已定稿执行的一方；转接授权、**唯一**点 commit 的人 |
| 八段交接单 | `handoff-task` 的产出契约：目标与不做 / 已定决策 / 约束 / 任务表 / 总验收门 / 权限边界 / 升级条件 / 回执格式（可选第 9 段背景） |
| 读切片 | 任务里写「读 `file:line-line`（看什么）」，接方只读这几段，不通读整文件 |
| 验收命令 | 每个任务必须有一条能直接跑的命令 + 期望输出；写不出验收命令的任务不算任务 |
| 升级 | 执行方卡住时停手，写 `escalation/T<N>.md`（现象｜期望｜卡点｜两种做法与代价），问人 A/B |
| 三态回执 | 完成 / 带疑点完成 / 阻塞 + 未提交清单 + 升级条目 |
| 交单完成 ≠ 关单收口 | 前者 = 把单交给执行方并停；后者 = 回执回来后清理 `.handoff/`、`TASKS.md` 行并出 commit 建议 |
| 落点 | 每类内容唯一的存放位置（`AGENTS.md` / `docs/` / `docs/adr/` / `TASKS.md` / `.handoff/`） |
| 五类停 | `unattended` 只允许这五种停：审核未通过、越出授权、熔断（同一任务连续 2 次验收红）、批次预算用完、待人工 |
| 七态 | `unattended` 任务状态：待处理 / 进行中 / 待检查 / 已完成 / 阻塞·可重试 / 阻塞·确定失败 / 待人工 |
| 小本本 · 续接物 | `unattended` 的 `notebook.md` + 每批三样：小本本更新、本批清单、未完成清单与下一批入口 |

---

## 能力边界 / 它不是什么

- **纪律文本，不是硬门禁**：挡不住一个不听指令的执行方；真正的硬约束来自交接单第 6 段的权限、第 4 段的验收命令，以及仓库自身的禁写规则 / hook。
- **脚本只看结构**：`handoff-check.py` 校验段落、必填、依赖环，`--lint` 探切片行号与解释器；不判语义、不判决策是否被偷换。
- **不是**调度服务、不是记忆系统、不调用模型、不含后台 runner。
- 单人单会话的小改不需要它。

---

## 目录结构与读序

```text
skills/<skill-name>/
  SKILL.md        # 入口：范围、阅读档位、规则、Must / Don't / 验收
  references/     # 按需读的长表与细则
  templates/      # 可填的骨架
  scripts/        # 校验 / 生成脚本（仅 Python 标准库）
```

读序：本 README → 命中技能的 `SKILL.md` → 按它的「阅读档位」读 `references/` / `templates/`。

---

## 内置校验脚本

所有脚本仅依赖 **Python 3.8+ 标准库**，可从任意工作目录按绝对路径运行：

- `check_decision_map.py`：校验 `unattended/references/decision-map.md` 的 28 条决议索引完整性（`0` = 齐全，输出 `缺: 无`）。
- `handoff-check.py`：`--init <slug> --root .` 建单；`<交接单.md>` 校验结构；`--prompt`（可选 `--model 模型名` 锁定接方模型）生成交接话术；`--lint` 探切片与解释器；`--help` 看全部。
- `stamp_refs.py`：为实例领域 Skill 的 `references/` 打来源戳并检测漂移（`stamp` / `check` / `check-pair`）。

---

## 可选外部集成与致谢（非依赖）

本技能包**不依赖**任何外部框架或服务，单独安装即可完整使用。以下为可选配合，未安装不影响任何功能：

- **规划 / 执行类工作流（如 Superpowers 及其 `brainstorming` / `writing-plans`）**：可作为 `handoff-task` 的上游素材来源，或与 `process-artifacts` 的 `.superpowers/` 落点配合；不装则用普通澄清提问与自带模板替代。
- **可选外部调度器（如 relay 类调度服务）**：仅作为 `unattended` 的可选插槽，替换「谁开下一批 / 谁当审核方」；不装时 `unattended` 默认按单飞自包含模式完整运行。
- 感谢上述开源社区与工具在设计思路上的启发；本仓库不把任何私有工具列为依赖。

---

## License

[MIT](./LICENSE) © 2026 jasonjkj
