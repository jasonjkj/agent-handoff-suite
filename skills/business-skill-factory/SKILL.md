---
name: business-skill-factory
description: >-
  Use when the user asks to 建业务 Skill、init 领域、造领域 Skill、业务 Skill
  生命周期、初始 Skill, or to change this factory Skill itself.
  Scope: init a domain Skill from templates; evolve this factory when named.
  Not for daily work on an existing domain instance Skill, remodeling old
  thick skills, or routine docs-record CRUD (those belong to the instance).
---

# 业务 Skill 工厂

纪律 / 流程型。真源：本技能目录 `skills/business-skill-factory/`。正文规则宿主无关。业务仓要命中时，按该宿主习惯装到项目级或用户级 skills 目录（Cursor 常见：项目 `.cursor/skills/` 或用户 `~/.cursor/skills/` Junction）。本 Skill 不代替各领域手册。

## 范围

管：领域 Skill 的 **init**；本工厂自己改「怎么造、init 写进实例哪些规则」。归档可后加，本版不执行。

不管：日常改**已有领域实例**的字段与代码；领域 Store 的日常增删改查；擅自改 `docs/`；打开 AI 自主更新；写 `config.yaml`；上整套 LLM Wiki；升级已造出去的旧实例（须人另点名）。

操作规则以本文 + `references/` 为准（自包含真源），不必每轮打开外部规格。

## 阅读档位

| 档 | 场景 | 读什么 |
|---|---|---|
| L0 | 已有领域 Skill 的日常任务 | 本文「让路」一句后停；改去读那颗实例 Skill |
| L1 | 用户主动 init 领域 Skill | 本文全部 + [references/initial-skill.md](./references/initial-skill.md) + [references/docs-record-crud.md](./references/docs-record-crud.md) + [references/suite-and-process.md](./references/suite-and-process.md) |
| L2 | 用户点名改工厂自己 | 本文 + 三份 references；回写本夹，不代改已有实例 |

默认先判 L0。误触发到本 Skill 时同样让路。

## 资料索引

| 文件 | 用途 |
|---|---|
| [references/initial-skill.md](./references/initial-skill.md) | 初始 Skill 模板；init 时按占位符写出实例 |
| [references/docs-record-crud.md](./references/docs-record-crud.md) | 领域 docs 记录 CRUD、主题篇小节、索引列；init 时**生成带戳**进实例 |
| [references/suite-and-process.md](./references/suite-and-process.md) | 业务开发套装、过程落点、有则用/无则跳过；init 时**生成带戳**进实例 |
| [scripts/stamp_refs.py](./scripts/stamp_refs.py) | 生成/校验实例 references 戳；`stamp` / `check` / `check-pair` |

## 权威优先级

1. 用户当条消息
2. 本 Skill
3. 已安装时的 Skill 形态说明（若装有形态说明类技能则参考；本夹可独立工作）
4. 操作规则以本文 + `references/` 为准（自包含真源）

## 三件角色

| 件 | 是什么 | 管什么 |
|---|---|---|
| 一类领域 Skill | 已长出来、按领域干活的手册（已有领域实例属这一类） | 这块业务现在怎么做 |
| 工厂 Skill | 本夹 | init、改工厂自己。不写领域字段 |
| 初始 Skill | 新领域第一稿。模板在本夹 `references/`，实例落到业务仓项目级 skills 下的 `<领域短名>/`（Cursor 首选 `.cursor/skills/`；其它宿主用其项目 skills 路径） | 骨架规则；养厚后成为上一类里的一颗 |

init 之后工厂退场。日常更新 Store、改已定规则、邀请更新 docs，由实例执行。

## 让路

已有实例领域 Skill 时：新会话先命中实例。本工厂不在日常路径上。用户只谈需求、UAT、改码：停，按实例 Skill 干活。

## init 步骤

用户必须主动发起，过程可感知。工厂不偷偷建 Skill。

1. **感知**：告诉用户将造哪一颗领域 Skill、实例落到哪条**项目级 skills 路径**、会开或收口 `docs/<领域>/` 与 Store 索引。等用户点头。
2. **少问**：只问一两句。能从原话或现有夹名推断的，自己起名，不连问。只有对不上、会造错领域时，再补问一句。
3. **起名**（不问第二遍）：
   - 领域短名：原话已有的缩写/短名直接用；否则用现有夹名或功能短横线英文。
   - 领域 docs：已有 `docs/<领域>/` 则沿用；否则新建该路径。
   - Skill 目录：业务仓已有项目级 skills 习惯则沿用（Cursor：`.cursor/skills/<领域短名>/`）。**已有领域实例**时沿用其目录名，不并立第二颗。宿主不明时先按 Cursor 路径，并在感知步骤说清楚。
   - 索引：该领域已有目录页则沿用；否则 `docs/<领域>/index.md`。
4. **写出实例**：按 `initial-skill.md` 填占位符，写出实例 `SKILL.md`。把 `docs-record-crud.md` 与 `suite-and-process.md` **生成（带戳）**进实例 `references/`——用本夹 `scripts/stamp_refs.py stamp`（见「生成物带戳」）；**禁止**无戳裸拷。实例写明：工厂只是 init 来源，日常不依赖工厂在场。
5. **收口资料**（写入仍走保守档；未授权则只声明落点，不擅自建篇）：
   - 开或收口 `docs/<领域>/`。已有 docs 的领域：收口，不丢弃旧资料。**过程草稿不进该夹**（见 suite-and-process）。
   - 已有 `images/` 继续用，不强制搬家到 `assets/`。
   - 用户已点头写入索引时，才建或补 `index.md`。
   - 代码地图、已定规则留空位。有拍板再填。原话和截图进 docs，不进实例 `SKILL.md`。
6. **写进实例的硬句**：保守档、邀请、点头之后、责任面、**Skill 夹结构表**、**脚本默认 Python**、生长与拆分、docs 记录 CRUD、**套装与过程红线**。从模板抄全，**不得省略目录表、语言默认与 suite-and-process**。
7. **交出去**：告诉用户以后日常改这块业务，先读这颗实例 Skill。工厂默认不再插手。可告知：两份 references 为生成物，漂移用 `stamp_refs.py check-pair` 查。

## 已定规则

1. **保守档**（当前默认）：开人主动要求；开邀请后点头；关 AI 自己更新。不做 `config.yaml`。以后换档须人点名，记进该领域拍板。
2. **主动邀请是纪律，不是可选项**：命中触发（拍板未落盘、改码后 Skill 未同步、UAT 结论未记、索引缺行、原话/截图当依据未入库、该记未记）时，实例 Skill 必须在本轮结束前开口；点头再写。话术、触发、**点头之后顺序与归属**以 `initial-skill.md` 为准。人说先别写则本轮不写。点头后不可跳过归属 / 「谁写什么」、不可先改 Skill 再补 docs。
3. **责任两层**：① 定需求/记问题篇时必有「事后谁写什么」；② 实例 Skill「范围」写稳定「管 / 不管」（可待填，知道了再写；边界不清问人）。不为责任另搞 Store 关键字分类。不要求 init 填满责任面。
4. **禁止肆意生长（2026-12-18）**：实例可养厚，但必须按层长——`SKILL.md` 宜 ≤约 200 行；长文进 `references/`；可执行进 `scripts/`；引用一层深；无关第二套触发 → 平级旁路 Skill。**禁止**根目录散脚本、单文件堆成小说、嵌套子 Skill。自然生长（先 docs 后 Skill）≠ 正文随便变厚。反例教材：某业务仓领域 Skill ~947 行、脚本散落根目录——只学习不改那颗。
5. **Skill 夹结构写死（2026-12-18）**：根目录只有 `SKILL.md` + `references/`（+ 有需要时的 `scripts/`）。要跑的函数/工具 → **`scripts/`**，不是根目录，不是 `SKILL.md` 正文。空 `scripts/` 不预建。表见 `initial-skill.md`「Skill 夹结构」。
6. **脚本语言默认 Python（2026-12-18）**：新脚本一律 `.py`，优先标准库。Node `.mjs` **仅当**必须复用业务仓已有 JS 依赖，并在资料表写明理由。**禁止**无理由自由选语言。默认不改目标仓 `package.json`。
7. **docs 放证据**：原文、中文阅读稿、原话、截图、UAT 页签在该领域 `docs/<领域>/`。Skill 只留指针和必须遵守的句子。
8. **过程不进 docs（2026-12-18）**：讨论过程、方案草稿人默认不读，不进 `docs/<领域>/`。过程家 `.handoff/`：短过程用 `discuss-<slug>/`；正式交单用 `<日期>-<slug>/`。细则见 `suite-and-process.md`。
9. **业务开发套装（2026-12-18）**：建议与 `process-artifacts`、`handoff-task`、`receive-task` 同装（交/接分两行、可只装其一）；一起装、分开用；有则用、无则跳过；不做 `using-xxx` 硬链。缺件不阻断 init。分工以 `suite-and-process` **事件→谁**表为准。
10. **当前态只写一处**：docs 留原文和拍板；实例 `references/` 若有编译口径则留结论；`SKILL.md` 留规则。三处都写「现在怎么做」会打架。
11. **领域独立**：一个领域一套 Skill、一个 `docs/<领域>/`、一套 Store。禁止把不同领域材料写进全局文档。
12. **自然生长（收口顺序）**：可以先 docs、先开发，Skill 后收口。init 不取代这条顺序。收口后的手册仍受第 4～6 条纪律约束。
13. **旧实例不自动升级**：工厂正文改了，已造实例不跟着变。升级另开一次、由人点名。旧厚 Skill 不在本工厂日常路径上重塑，除非用户另点名。人点名升级 references 时：先 `stamp_refs.py check-pair` 看漂移，再 `stamp` 重生成；**不**静默刷全仓实例。
14. **生成物带戳（2026-12-18）**：实例里的 `docs-record-crud.md` / `suite-and-process.md` 是**生成物**，不是第二份真源。文首必须有戳：`> 生成物 · 源 skills/business-skill-factory/references/<name>.md @ <sha12> <YYYY-MM-DD> · 漂移以源为准`。真源仍是工厂 `references/`。用 `scripts/stamp_refs.py` 生成与校验。
15. **写入带入口**：增 / 改 / 删记 `人要求` / `邀请后点头` / `自主`。当前默认档自主入口关闭。不为过程草稿主动邀记领域 docs；只为已定结论邀记。
16. **废止留痕**：业务记录以废止为主，不静默覆盖原话，不用物理删除抹拍板。
17. **用户可改 docs**：点名修正、补索引就可以写。没点名不擅自改。修正留痕迹。

## 工厂自己进化

仅当用户点名改工厂，或 init 跑出新教训且用户点头，才改本夹。

- 改哪几句、依据哪条、谁拍的板，写进本 Skill 或人读规格（用户要求时才改规格）。
- 不把领域字段写进工厂。
- 改完告诉用户：已造实例不会自动更新。

宿主 Memory、会话 transcript、本会话草稿只当草稿，不当真源。

## 与其它 Skill

**业务开发套装**（建议同装，可缺席；五成员：本工厂 + `process-artifacts` + `handoff-task` + `receive-task` + `unattended`（实验性循环调度层））。交/接一对两角色，表上分两行。细节与 if/else → [suite-and-process.md](./references/suite-and-process.md)。

其它配合，同样有则用、无则跳过：

| 主题 | 交给谁 |
|---|---|
| Skill 形态、档位 | 形态说明类通用技能（若已装则参考；无则跳过） |
| 仓级 TASKS / ADR / 落点总表 | `process-artifacts`（套装成员；领域 Store 不收这些） |
| 交一单 | `handoff-task`（套装成员） |
| 接一单执行 | `receive-task`（套装成员） |
| 用例执行后前端打标 | 前端 UAT 打标技能（若已装；不属本工厂管辖） |
| ingest / query / lint 的操作可借 | 个人知识库类技能（若已装；不属本工厂管辖，也不在本厂内另建知识库） |

## Must

- 日常任务先让路给实例 Skill。
- init 先让用户知道，再提问，再等点头。
- 能推断的名字自己取。
- init 把保守档、邀请、点头之后、责任面、**夹结构表**、**脚本默认 Python**、生长与拆分、CRUD、**suite-and-process** 写进实例。
- **生成（带戳）** Store 规则与套装红线进实例，保证工厂不在场时实例仍能干活；禁止无戳裸拷。
- 文档 / Skill 写入必须人要求，或邀请后点头。
- 工厂自己改规则若该记进立项，同样走邀请或人点名。
- 发现实例将超约 200 行或脚本乱放：邀请拆分，不继续往正文/根目录堆。

## Don't

- 不偷偷建 Skill，不连问超过一两句（对不上再补一句）。
- 不写**已有领域实例**的字段、接口、弹窗口径；**不借机重塑旧厚 Skill**（除非用户另点名）。
- 不擅自新建或改 `docs/`。
- 不打开 AI 自主更新，不写 `config.yaml`。
- 不在业务仓再铺 `raw/` + `wiki/` + `log`。
- 不把原话、截图堆进 `SKILL.md`。
- 不把工厂全文或领域字段抄进每一颗实例之外的地方；实例只继承骨架。
- init 之后不代改实例的日常手册。
- 不因工厂改规则就批量升级旧实例。
- 不把单一宿主路径写成唯一落点（Cursor `.cursor/skills/` 只是首选示例）。
- 不写实施计划、不 commit / push（除非当条消息点名）。
- 不把安装手段（Junction / symlink / 插件）写进领域字段或日常 Must。
- init 时不省略邀请、点头之后、**夹结构**、**脚本语言默认**、生长与拆分段。
- 不把「可以邀请」理解成「可以不提」。
- 不默认 Agent 点头后全靠临场发挥（归属、谁写什么、落盘顺序须写进实例）。
- 不为责任另搞关键字分类；不要求 init 填满「管/不管」。
- 不默许「不知道放哪就扔根目录」或无理由选脚本语言（生长纪律见「已定规则」第 4～6 条）。
- **不把讨论过程 / 方案草稿堆进 `docs/<领域>/`**；不为过程稿主动邀记领域 docs。
- 不把套装做成强制硬链；不缺 process / handoff / receive 就拒绝 init。
- 不把交 / 接糊成一颗；缺交不硬造交接单，缺接不冒用 receive。

## 验收

init 一次之后应能核对：

- [ ] 用户事先知道要造哪颗 Skill、落到哪
- [ ] 实例 `SKILL.md` 含保守档、邀请、点头之后、责任面、**夹结构表**、**脚本默认 Python**、生长纪律、Store 指针、**过程/套装指针**
- [ ] 实例带着 CRUD 规则与 `suite-and-process.md`（自有 `references/`）
- [ ] **两份 references 文首带生成物戳**；`stamp_refs.py check` 对得上工厂源
- [ ] 实例写明工厂只是出生来源
- [ ] 未把领域长证据写进 Skill
- [ ] 未点头则未改用户未授权的 docs 篇
- [ ] 工厂没有开始管该领域日常字段
- [ ] 目录/语言纪律在场：可执行只认 `scripts/`；默认 Python
- [ ] 过程红线在场：过程不进领域 docs

改工厂自己：本夹规则与 references 一致；已造实例未被自动改；未改旧厚业务 Skill。

## 仍会踩的坑

- 无戳裸拷 `docs-record-crud` / `suite-and-process` → 须 `stamp_refs.py` 生成带戳。
- 单文件堆千行 / 根目录散脚本 / 嵌套子 Skill / 无理由选脚本语言 → 见「已定规则」第 4～6 条。
- 完整废止 / 被取代列表以本 SKILL 与 `references/` 为准（自包含真源）。
