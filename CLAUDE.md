# interview-kb：面试知识库

Kevin（陈启帆）准备国内大厂后端 / Agent 开发实习的知识库。
- 面经（`raw/` + `index/`）回答"考什么、考多少次"
- 笔记（`notes/`）回答"怎么答"
- 错题本（`mistakes/`）回答"我哪里不会"
- 复习顺序由频率（`index/topics.md`）和掌握程度（状态列 + 错题）共同决定

## 每次开始先做

1. 读 `PROGRESS.md`，按里面的"下一步"接着做。
2. 需要知识点频率时读 `index/topics.md`；要看某个知识点的全部原始问法再读 `index/topics-detail.md` 对应小节，不要整份读。
3. 结束前更新 `PROGRESS.md`（做了什么、状态变化、下一步）。

## 硬性规则

- **`raw/` 只读，任何时候都不许修改**，包括格式化、修错字、追加内容。`.claude/settings.json` 已禁止编辑 `raw/**`。新面经要入库时，先问 Kevin 怎么处理（例如新增 `raw/面经_YYYY-MM.md`），不要改旧文件。
- **频率只按原文实际出现的次数统计，不估算。** 口径写在 `index/topics.md` 开头：原题场次、网页篇数、面灵题次分列，合计用于排序。不要把 `QB-BYTE` 的"跨公司考察次数"或 `index/外部面经统计_2026-12.md` 里的估算轮数混进合计。
- **原题和改写题分开说。** `EXP-xxx` 是原题；`WEB-BYTE`、`ML-BYTE`、`QB-BYTE` 是网页改写题，不能说成现场原话或真实追问顺序。
- **简历项目是 Aquarius 和 Polaris**（Aquarius 原名 StreamHub，2026-12-27 改名，简历和自我介绍都用新名；目录、Java 包名和旧复盘不改；口径摘要在 `projects/README.md`），细节以代码为准。简历和代码对不上时列出来问 Kevin，不要自己补。Polaris 到 main c6ec86c（2026-12-31）T0.1–T9.1 都已实现，包括 RAG、三层记忆、MCP、Skills、LangGraph、沙箱、评测、聊天网页、每日 token 额度、Skill 自动提炼、记忆置顶和按需查，另有多 Worker 池、检索增强（默认关）和自适应研究，可以说做过，口径见 `projects/Polaris/00_项目考点速记.md` 第 0 节（Worker 池压测和 N-5 修复还在分支上，数字要带"分支上"）；数字只用仓库 `eval/reports/` 里的，并说明题量和评分方式。写之前先看仓库 `task.md` 的最新状态。没做过的东西不要硬套到项目上。旧项目 HarborDesk、Video-Clip-Agent 已从仓库删除，不再引用。
- 不编造：笔记里涉及版本、默认值、源码行为的结论要写出处（官方文档或源码位置）；查不到就写"待核实"。

## 语言

- 中文为主。
- `index/` 里的面试题保留中英对照（脚本生成）。
- `notes/`、`projects/`、`mock/`、`mistakes/` 只写中文，不做中英对照（2026-12-17 Kevin 定）。

## 目录

```
CLAUDE.md               本文件
PROGRESS.md             进度和待办，每次先读
raw/面经.md             原始面经库 v12（只读）
raw/面经_2026-12.md     面灵腾讯/百度后端题单 + 字节增量，2026-12-16（只读）
raw/面经_2026-12-21.md  EXP-015 字节 Agent 开发一面原题，2026-12-21（只读）
raw/面经_2026-12-25.md  面灵 2026-12 各大厂后端/Agent 网页面经 72 篇（MJ2612），2026-12-25（只读；rebuild 不读）
index/topics.md         知识点索引：频率、涉及公司、分类、状态（由脚本生成，状态列手动维护）
index/topics-detail.md  每个知识点合并了哪些原始问法 + 中英代表问法（脚本生成）
index/project-questions.md  项目类问题：追问模式、按类型、原题追问链、知识点→项目（脚本生成）
index/外部面经统计_2026-12.md  另一份 47 轮面经的估算统计，只作参考，不计入频率
index/近期面经统计_2026-12-25.md  MJ2612 批次的单独统计（68 篇），不计入 topics.md 合计
notes/<分类>/           八股笔记，按主题分目录
projects/<项目>/        项目复盘：00_项目考点速记.md、overview.md、qa.md、review.md
面试存在的问题点.md     每轮模拟后汇总：项目理解偏差、八股偏差、表达问题、Kevin 要求记的问题
mistakes/               错题本
mock/                   模拟面试记录 + 定制三轮题库
tools/                  重新生成 index 的脚本和归类表
.claude/commands/       常用工作流
```

## 分类与状态

- 分类固定 13 个：Java基础 / 并发 / JVM / Spring / MySQL / Redis / 网络 / OS / 分布式 / AI Agent / 项目 / 算法 / 其他（消息队列、系统设计归"分布式"，Go / C++ 归"其他"）。
- 状态：⬜ 未开始　🟡 学习中　✅ 已掌握　🔁 需复习。
- 改状态时改 `index/topics.md`「按分类的完整清单」里那一行的最后一格；重新生成 index 时会保留这里的状态，并同步到总榜。

## 重新生成 index

`index/topics.md`、`topics-detail.md`、`project-questions.md` 都由 `tools/rebuild.sh` 从 `raw/面经.md` 和 `raw/面经_*.md` 生成，不要手改除状态列以外的内容。

- 归类表在 `tools/map/`：`exp.txt`、`web.txt`、`ml.txt`、`qb.txt` 是"题目 ID → 知识点 key"，`topics.tsv` 是"知识点 key → 中文名 → 英文代表问法"。
- 调整归类或合并知识点：改 `tools/map/`，再跑 `tools/rebuild.sh`。
- `AL-other`、`DS-design-other`、`NW-misc`、`OS-misc`、`OT-misc` 会自动按题拆成单独的知识点（这些题彼此不是同一个知识点）。

## 笔记规范（notes/）

- 一个知识点一个文件：`notes/<分类>/<知识点简写>.md`。`notes/` 下现有的大文件是从 `4_八股_按面经高频.md` 原样拆出的，新写笔记时可以从里面拆分扩写。
- 每篇笔记开头写：对应 `index/topics.md` 的知识点名、频率（合计 / 原题场次）、最后更新日期、适用版本（如 JDK 21、MySQL 8.0、Redis 7）。
- 正文顺序：面试题 → 30 秒版回答 → 展开要点 → 常见追问 → 接回我的项目（没有就写"无，不硬套"）→ 出处。

### 高频知识点速记（覆盖范围）

- 门槛：`index/topics.md` 里合计 ≥ 3 次的知识点都要有笔记（2026-12-20 Kevin 同意扩大范围，门槛交给 Claude 定为 3）。门槛写在 `tools/build_notes_index.py` 的 `THRESHOLD`。
- 每个专题目录有一份 `00_知识点清单.md`，由 `tools/rebuild.sh` 生成，列出过线的知识点、频次、状态、笔记位置，没写的标"❌ 缺"。新面经入库后跑一次 rebuild，新过线的知识点会出现在这里，按它补。
- 每个专题目录有一份 `00_面经<分类>题速记.md`：每个知识点一节，节首写标记行 `<a id="<anchor>"></a><!-- topic: <anchor> -->`（anchor 同 `index/topics-detail.md` 的 id），然后是合并后的问法表（带题目 ID）、30 秒版、追问、接回项目、出处。已有详细笔记的只写短版并链过去。
- 标记可以写在 `notes/` 下任意文件里，清单只认标记，不认文件名。
- 决定不写的知识点（例如投 Java 岗时的 C++ / Go 八股）写 `<a id="<anchor>"></a><!-- topic-skip: <anchor> -->`，后面一两句写理由；清单里显示为"⏭ 不写"并链到理由。
- 个人经历题（HR、自我介绍）只写框架和简历里能核对的事实，个人原因标"需 Kevin 自己补"，不替他编。

## 模拟面试后必做

- 每轮模拟结束，更新根目录的 `面试存在的问题点.md`（2026-12-25 Kevin 定）：同一个问题再犯就把次数加 1，不新开一行；重测通过改成 🟢；末尾的模拟记录加一行。
- Kevin 说"记下来"的复习问题，写进该文件第四节。
- 逐题复盘仍写 `mock/`，错题仍写 `mistakes/`，该文件只放一句话的错误和正确说法。
- 每轮还要写一份错点对照 `mock/<同名>-错点对照.md`（2026-12-27 Kevin 定，不用他再提）：逐条列出说错的点，每条写"我说的 → 错在哪 → 项目里的场景 → 实际怎么做（对照最新代码，带类名和数字）→ 面试这样说"，最后列说漏的点。样例见第 4 轮。

## 常用命令（.claude/commands/）

| 命令 | 用途 |
|---|---|
| `/project-overview <项目>` | 读代码写 `projects/<项目>/overview.md`，列出需要我补充的问题 |
| `/project-mock <项目>` | 面试官模式连续追问项目；说"记录"时整理进 `qa.md` |
| `/project-drill <项目>` | 用 `project-questions.md` 的高频项目题逐个问我，答不好记错题 |
| `/project-review <项目>` | 审查代码里面试官可能攻击的设计问题，先不改代码 |
| `/weekly-report` | 周报：完成情况、反复出错点、下周 10 个重点、笔记过时/矛盾检查，并更新 PROGRESS.md |

项目名用 `StreamHub` 或 `Polaris`，代码位置见 `projects/README.md`。

## 提交

用 PR 提交到 GitHub（github.com/cqftx001/interview.md，私有仓库），不要直接推 main。
