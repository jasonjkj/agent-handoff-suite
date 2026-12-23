# 28 条决议 → 落点

> **Experimental / Beta（待真机完整验证）**：本表随 `unattended` 技能一同处于实验阶段，口径如有调整以本目录内文件为准。

本表为 28 条核心决议的落点索引，正文口径以 `../SKILL.md` 与 `./execution-details.md` 为准。

| 编号 | 决议一句话 | 落点文件与段落 |
|---|---|---|
| 1 | 小问题审核方代修，判据是验收输出不变 | `SKILL.md` Must；`references/execution-details.md` §9.3.1 |
| 2 | 第一步发起+澄清，复用 brainstorming，验收必须是能跑的命令 | `SKILL.md` ## 四步 第 1 步 |
| 3 | 第 1 步必出文件计划，作为并行判定唯一输入 | `SKILL.md` ## 四步 第 1 步；`references/execution-details.md` §9.6 |
| 4 | 第二步批次授权+盯进程；默认继续，只允许五类停 | `SKILL.md` ## 四步 第 2 步、## 五类停 |
| 5 | 每批结束必写续接物三样；小本本顶部「回来先读」 | `SKILL.md` ## 落点；`references/execution-details.md` §9.4 |
| 6 | 下一批由外部 tick 敲，会话内自己记得继续不算 | `SKILL.md` Must；`references/execution-details.md` D1 |
| 7 | worktree 默认不建，按写集是否重叠判定 | `SKILL.md` Must；`references/execution-details.md` §9.6 |
| 8 | 分支必开；一批一合 --no-ff；分支按事件删 | `SKILL.md` Must；`references/execution-details.md` §9.6.1 |
| 9 | 任务表用工作目录当锁；待人工/阻塞不删现场件 | `SKILL.md` ## 七态、## 硬阻塞；`references/execution-details.md` §9.7 |
| 10 | 进度七态 | `SKILL.md` ## 七态 |
| 11 | 自裁只裁技术实现；不清楚/无权限=硬阻塞 | `SKILL.md` ## 硬阻塞 |
| 12 | 硬阻塞冻结现场，回来从下一步续 | `SKILL.md` ## 硬阻塞；`references/execution-details.md` §9.8「续跑第一步（S6）」 |
| 13 | 有标准答案的不算疑点，先查再记依据 | `SKILL.md` ## 疑点 |
| 14 | 疑点上限 3 条，每条带候选与推荐 | `SKILL.md` ## 疑点 |
| 15 | 默认单飞自包含；接外部调度器为可选插槽，接入字段按 §9.5 三个 | `SKILL.md` ## 范围；`references/execution-details.md` §9.5 |
| 16 | 日常审核驱动器自身（合一）；强档子代理仅升级裁定；人只抽查+收口签收 | `SKILL.md` Must；`references/execution-details.md` §9.3 |
| 17 | 批次大小不设上限，人可说「切小」 | `references/execution-details.md` §9.3 |
| 18 | 终态分可重试/确定失败；停=杀干净；事件流水；进度只由审核与裁定改写 | `SKILL.md` ## 七态、## 五类停、## 落点 |
| 19 | 默认任务源=handoff；TASKS.md 只当候选池 | `SKILL.md` ## 四步 第 1 步 |
| 20 | 熔断 N=2 | `SKILL.md` ## 五类停 |
| 21 | 路径 C：自裁不清→强档子代理；子代理失败即停 | `SKILL.md` ## 四步 第 3 步 |
| 22 | 技能短名 unattended | 目录 `skills/unattended/`；`SKILL.md` frontmatter `name` |
| 23 | 允许 commit 仅限 wt/批次；禁止 push；禁止 main 直接 commit | `SKILL.md` Must |
| 24 | ADR 门槛：改架构/改口径/跨仓约定才写 ADR | `SKILL.md` ## 落点 |
| 25 | 小本本一个文件 notebook.md | `SKILL.md` ## 落点 |
| 26 | worktree 合并双绿；冲突停批；合并后红只允许 revert | `references/execution-details.md` §9.3、§9.6 |
| 27 | 软绑定；互斥靠 description 触发词 | `SKILL.md` frontmatter description、## 范围 |
| 28 | 可选外部调度器插槽（默认单飞自包含）；接入字段按 §9.5 三个 | `SKILL.md` ## 范围；`references/execution-details.md` §9.5 |
