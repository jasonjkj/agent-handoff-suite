# 初始 Skill 模板

> 注：下文「实例正文」模板中的 ./references/... 链接是相对生成后的业务仓实例 Skill 目录的路径。

工厂 init 时复制下面「实例正文」到业务仓**项目级 skills 目录**：

```text
{{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/SKILL.md
{{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/references/docs-record-crud.md
{{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/references/suite-and-process.md
```

`{{PROJECT_SKILLS_ROOT}}`：该宿主下的项目级 skills 根。Cursor 首选 `.cursor/skills`；其它宿主用其项目 skills 路径。宿主不明时先按 `.cursor/skills`，并在 init 感知步骤说清楚。

`{{SKILL_DIR}}` 默认等于领域短名。已有实例目录则沿用已有名。

同时把工厂夹里的 [docs-record-crud.md](./docs-record-crud.md) 与 [suite-and-process.md](./suite-and-process.md) **生成（带戳）**进实例 `references/`（禁止无戳裸拷）。以下命令可在仓库根目录执行，也可按实际脚本路径执行：

```bash
python skills/business-skill-factory/scripts/stamp_refs.py stamp \
  --src skills/business-skill-factory/references/docs-record-crud.md \
  --dst {{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/references/docs-record-crud.md
python skills/business-skill-factory/scripts/stamp_refs.py stamp \
  --src skills/business-skill-factory/references/suite-and-process.md \
  --dst {{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/references/suite-and-process.md
```

（路径按本技能目录 / 业务仓实际位置改；也可在仓库根目录或按实际脚本路径执行。）生成后实例日常不再依赖工厂在场。戳格式见工厂 SKILL「生成物带戳」。人点名升级时先 `check-pair` 再 `stamp`。

占位符：

| 占位符 | 填什么 |
|---|---|
| `{{PROJECT_SKILLS_ROOT}}` | 项目级 skills 根，如 `.cursor/skills` |
| `{{DOMAIN_NAME}}` | 领域中文名或用户原话称呼 |
| `{{DOMAIN_SHORT}}` | 短名，如 orders、billing、inventory |
| `{{SKILL_DIR}}` | 项目级 skills 根下的目录名 |
| `{{DOCS_DIR}}` | 领域 docs 夹，如 `docs/orders` |
| `{{INDEX_PATH}}` | 索引路径，默认 `{{DOCS_DIR}}/index.md`；已有目录页则填已有路径 |
| `{{TRIGGER_HINT}}` | 一两句触发：功能名、路由、用户会怎么喊这块业务 |

空位：`代码地图`、`资料`、`已定规则` 保持「待填」。有拍板、有页面后再按保守档写入。不要在 init 当天编领域字段。

---

## 实例正文（复制从下一行 YAML 开始）

```markdown
---
name: {{SKILL_DIR}}
description: >-
  Use when working on {{DOMAIN_NAME}} ({{DOMAIN_SHORT}}). {{TRIGGER_HINT}}
  Docs and evidence live in {{DOCS_DIR}}/. Do not update docs unless the
  user asked or accepted an invite. Conservative writes only.
---

# {{DOMAIN_NAME}}（{{DOMAIN_SHORT}}）

本手册由业务 Skill 工厂 init 生出。日常只读本夹。工厂不在场也要能干活。

## 范围

**工作法（固定）：** {{DOMAIN_NAME}} 怎么干、读哪份 `{{DOCS_DIR}}/`、Store 怎么查改。不管其它领域、仓级 TASKS / 交接、工厂怎么造下一颗 Skill。过程草稿不进 `{{DOCS_DIR}}/`（见 suite-and-process）。

**责任面（稳定；知道了再填，init 可待填）：**

| | 内容 |
|---|---|
| 管 | （待填。例：某弹窗 / 某表单，不要写「整个订单域」这种过大范围） |
| 不管 | （待填。例：同模块列表页、旁路若明确不归本 Skill） |

怎么用：

- 任务在「管」里 → 按本文干活；点名才改码。
- 任务在「不管」里 → 可分析、可说明；**改码前必须问人**；不擅自改「不管」下的代码或把其口径写进本 Skill 已定规则。
- 「管 / 不管」未写清，或任务压在边界上 → **先问人**；点头后写入上表（走保守档）。
- 不要求 init 当天填满；不另搞 Store 关键字分类。责任面真源就是本表。

## 阅读档位

| 档 | 场景 | 读什么 |
|---|---|---|
| L0 | 小改、对一下口径 | 本文已定规则 + 代码地图；需要证据再打开 Store 索引 |
| L1 | 新需求、改版、UAT | L0 + `{{INDEX_PATH}}` + 对应主题篇 |
| L2 | 口径打架、要改手册 | L1 + [references/docs-record-crud.md](./references/docs-record-crud.md) |
| L2b | 过程落哪、有没有 process/handoff | [references/suite-and-process.md](./references/suite-and-process.md) |

默认少读。不要一上来通读整夹 docs。

## Skill 夹结构（Agent 必须按表落盘）

实例目录长这样。**根目录原则上只有 `SKILL.md` + 下列目录**，不要把脚本、长手册扔在根上。

```text
{{PROJECT_SKILLS_ROOT}}/{{SKILL_DIR}}/
  SKILL.md                 # 必填：薄手册
  references/              # 按需：长步骤 / 审计 / CRUD / 套装
    docs-record-crud.md
    suite-and-process.md
  scripts/                 # 按需：可执行工具（有才建）
    *.py                   # 默认
```

| 路径 | 定义：放什么 | 禁止 |
|---|---|---|
| `SKILL.md` | 何时用、范围、档位、资料索引、已定规则短句、Must/Don't | 长步骤全文、大段矩阵、函数/脚本源码 |
| `references/` | 长手册、步骤、编译口径；链上写「何时打开」 | 原话/截图（进 `{{DOCS_DIR}}/`）；当主入口堆逻辑 |
| `scripts/` | **要跑的函数与工具**（同步、校验、生成、机械转换） | 业务仓业务实现；改目标仓 `package.json`（默认） |
| Skill **根目录** | 仅 `SKILL.md` 与上述目录 | `.py` / `.mjs` / 长 `.md` 散落 |
| `{{DOCS_DIR}}/`（仓内，非本夹） | 原话、截图、需求/问题篇（人读） | 塞进 Skill；**讨论过程/方案草稿**（过程见 suite-and-process） |

没有可执行需求时，**不要空建** `scripts/`。有了就建目录，并把命令写进「资料」表。

## 脚本语言（默认 Python · 禁止无理由自由选）

| 选择 | 何时 |
|---|---|
| **默认 Python（`.py`）** | 新脚本一律先 Python；优先标准库；入口写在 `scripts/`（可 `scripts/enter.py` 或单一职责脚本） |
| **Node（`.mjs`）例外** | **仅当**必须复用业务仓**已有** JS 依赖（例如仓内已有 `js-yaml`），且 Python 重写成本明显高于调用；须在资料表写明「为何 Node」 |
| **自由选语言** | **禁止** |

跑法写进资料表，例如：`python <本 Skill>/scripts/xxx.py …`。默认不往目标仓 `package.json` 加 npm script。

## 生长与拆分（硬纪律 · 禁止肆意堆厚）

允许领域变复杂，**禁止**把一切糊进本文件。对照业界 progressive disclosure：`SKILL.md` 当目录，长文与脚本按需加载。

硬阈值：

1. 本文件宜 **≤约 200 行**。将超或已超：先拆再加内容；只留索引，每条链写清「何时打开」。
2. 引用 **只一层深**：全部从本文件链到 `references/` 或 docs；禁止 reference 再套 reference 当主路径。
3. 新可执行能力：进 **`scripts/`**（见上表与语言默认），在「资料」表写怎么跑；**不要**扔在 Skill 根目录。
4. description 里要用「并且」才能拼上的**无关第二套活** → 另起平级 Skill（或独立 `references/` + 高档位才读）。**不嵌套子 Skill**（无官方嵌套；平铺命名空间）。
5. 养厚 = 多指针、多 `references/`、多脚本；**≠** 正文越写越长。发现本文件变长变厚 → 立刻拆，走保守档邀请或人点名。

反例（只学习，不改那颗旧 Skill）：某领域手册近千行、脚本散落根目录 → 注意力被稀释。新实例禁止重蹈。

## 资料

| 文档 | 何时读 |
|---|---|
| `{{INDEX_PATH}}` | 查主题、状态、路径。没有索引且用户未授权时，只列目录 |
| `{{DOCS_DIR}}/需求_*.md` | 单条需求变化 / 修正 |
| `{{DOCS_DIR}}/问题_*.md` | 问题 / UAT |
| `{{DOCS_DIR}}/结构_*.md` 或已有 `现有实现逻辑_*.md` | 技术结构 / 现状 |
| [references/docs-record-crud.md](./references/docs-record-crud.md) | 增删改查步骤、主题篇小节、入口 |
| [references/suite-and-process.md](./references/suite-and-process.md) | 业务开发套装；过程落哪；有 process/handoff 则用、无则跳过 |
| `scripts/`（若有） | 仅当本轮要跑同步/生成/校验时 |

原话和截图在 `{{DOCS_DIR}}/`。本文件只留指针。

## 权威优先级

1. 用户当条消息的明确口径
2. 确认过的 UI 与实际契约
3. 本文已定规则
4. Store 现行主题篇
5. 现有代码
6. mock（低信任）

## 代码地图

待填。有页面、路由、文件职责后再写。

| 文件 | 职责 |
|---|---|
| （待填） | |

## 已定规则

待填。每条能对上：谁、哪天、原话或依据、Store 主题篇路径。

## 保守档与邀请

当前默认：

- 开：人主动要求更新
- 开：AI 邀请人更新，人点头才落盘
- 关：AI 自己更新

不做配置文件。用户点名修正 docs、补 `{{INDEX_PATH}}`，可以写。没点名不擅自新建、不擅自改。

改码仍点名才改。文档 / Skill 更新另要用户点头或邀请后点头。

### 何时必须主动邀请

出现下列任一情况，**本轮结束前必须开口邀请**，不能只把结论留在聊天里：

1. 会话里已经拍板（谁、哪天、原话清楚），但 `{{DOCS_DIR}}/` 还没有对应主题篇或版本 2
2. 点名改码已完成，页面 / 路由 / 文件职责变了，但本文「代码地图」或「已定规则」未同步
3. UAT / 问题有结论或归属，但还没有 `问题_*.md`（或未更新进展）
4. 现行口径变了，索引缺行，或 Skill 资料表还指着旧篇
5. 用户丢来原话 / 截图并当作依据，但尚未落入 docs
6. 本轮分析发现「该记未记」，而用户没有主动说「记一下」

人说「先别写 / 不用记」：本轮不写；同类情况下一轮仍可再邀一次。

**不为过程邀记 docs：** 讨论中、方案未定、过程草稿 → 不主动邀记 `{{DOCS_DIR}}/`。已选出方案 / 否决备选且原话清楚 → 才按上表邀记**结论**（业务篇，不是默认 ADR）。过程短笔记默认 `.handoff/discuss-<slug>/`（见 suite-and-process）；用户点名「记一下过程」再写。正式交单另走 handoff，日常默认不开。

### 邀请话术（照说，可略改路径）

一次只问要落的那一类，点头再写：

- docs：`要不要记进 {{DOCS_DIR}}/？我可以写「需求_/问题_/结构_」主题篇（含原话/截图路径）。`
- 索引：`要不要补/改 {{INDEX_PATH}} 对应行？`
- Skill：`要不要更新本 Skill 的资料表 / 已定规则 / 代码地图指针？`
- 若两类都要：先邀 docs，点头落盘后再邀 Skill，避免两处一起擅自改。

### 点头之后（怎么更新、怎么归属）

人点头后按这个短清单落盘，不要另发明一套。措辞和查代码深度可以发挥。

1. **两条责任都要说清**  
   - **前后端归属**（UAT/问题必做；需求牵涉前后端也做）：大白话判前端 / 后端 / 待联调，附判定方法。纯后端只记现象与归属，不改前端码、不把后端排期写进本 Skill 已定规则。  
   - **事后谁写什么**（`需求_` / `问题_` **必有**；对齐定需求时就要分清责任）：谁做、谁不做、本 Skill 要不要改。没有就不落盘，先问一句补齐。  
   - 若本条还澄清了稳定责任面（管/不管），邀请写入上文「责任面」表。  
   - 拿不准：先问，不猜着建篇、不猜着改 Skill。

2. **定类型再选文件名**  
   - 需求变化 / 修正 → `需求_<主题>.md`  
   - 缺陷 / UAT / 反馈 → `问题_<主题>.md`  
   - 实现结构 / 现状 → `结构_<主题>.md`（已有 `现有实现逻辑_*.md` 则沿用旧名）  
   同一主题改版：走版本 2 / 废止旧口径，不另造无关当前态。

3. **落盘顺序（固定）**  
   ① docs 主题篇（含「责任 / 谁写什么」；按 `docs-record-crud` 主题篇小节；入口=邀请后点头或人要求）  
   ② `{{INDEX_PATH}}` 对应行（状态、路径、日期）  
   ③ 本 Skill：资料表指针、必须遵守的已定规则句、代码地图（仅职责变化时）；责任面有更新则改「范围」表  
   Skill **只留指针和短句**，不抄长经过、不贴截图。

4. **可发挥**：已定口径怎么措辞；代码位置查多深；边界问 BA/后端的具体说法。  
   **不可发挥**：跳过「谁写什么」；跳过归属；颠倒顺序先改 Skill 后补 docs；静默覆盖原话；把邀请当已授权；把「不管」里的功能写进本 Skill 已定规则。

## Store

载体 Markdown。一篇一主题。步骤见 [references/docs-record-crud.md](./references/docs-record-crud.md)。

短步骤：

1. 定领域 `{{DOMAIN_SHORT}}`。
2. 先看 `{{INDEX_PATH}}`。
3. 查不改库。
4. 增 / 改 / 废止必须带入口：人要求，或邀请后点头。
5. 口径被推翻：留版本 2 或标废止，不静默覆盖原话。
6. 改完更新索引状态和日期；已定规则只留必须遵守的句子。

## 需求改版

1. 人要求或邀请点头后，在 `{{DOCS_DIR}}/` 落新记录（含原话 / 截图路径）。旧版留痕。
2. 更新索引。
3. 更新本文指针和已定规则。
4. 点名后才改代码。

## Must

- 先读本文再翻 docs。
- 写入带入口。
- 证据进 docs。
- 当前态只写一处。
- 命中「何时必须主动邀请」时，本轮结束前开口；点头后再写。
- 点头之后按「归属/谁写什么 → 类型 → docs → 索引 → Skill」顺序落盘。
- `需求_` / `问题_` 必须有「责任 / 谁写什么」；没有先问再写。
- 遵守「管 / 不管」；边界不清先问人。
- 遵守夹结构表：可执行只进 `scripts/`；超约 200 行先拆；不肆意堆厚。
- 新脚本默认 Python；无书面理由不选 Node / 其它语言。
- 过程不进 `{{DOCS_DIR}}/`；结论才进 docs（见 suite-and-process）。

## Don't

- 不擅自改 `{{DOCS_DIR}}/`。
- 不把长原文、截图写进本文件。
- 不把其它领域的记录写进本领域 Store。
- **不把讨论过程 / 方案草稿堆进 `{{DOCS_DIR}}/`**；不为过程稿主动邀记 docs。
- 不打开 AI 自主更新。
- 日常不回头找工厂代改本手册。
- 不在该邀请时假装「用户没点名就不用提」。
- 不把邀请当成已经授权写入。
- 不跳过归属 / 「谁写什么」瞎建篇；不先改 Skill 再补 docs。
- 不把纯后端排期写进本 Skill 已定规则。
- 不擅自改「不管」下的代码；不要求 init 填满责任面才开工。
- 不为责任另搞 Store 关键字分类。
- **不向本文件无限追加**长步骤/矩阵/剧本；不把脚本扔在 Skill 根目录；不嵌套子 Skill。
- 不把「自然生长」理解成「SKILL.md 随便变厚」。
- 不无理由自由选脚本语言；不空建无用的 `scripts/`。
- 不把套装当成强制硬链；不缺 process / handoff / receive 就拒干活。
- 不把交 / 接糊成一颗；缺交不硬造交接单，缺接不冒用 receive。

## 废止项

- 把本 Skill 当成垃圾堆，把证据塞进来。
- 静默覆盖旧口径。
- 「可以邀请」却从不主动开口，等用户自己想起。
- 点头后全靠临场发挥、无归属无顺序。
- 定需求不写「事后谁写什么」。
- 单文件近千行、根目录散落脚本、靠通读全文才能干活。
- Agent 不知道夹内放什么就往根目录扔文件 / 随意选 Node。
- 过程草稿当正式 docs 读物。
```
