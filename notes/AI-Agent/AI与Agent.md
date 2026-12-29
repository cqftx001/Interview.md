# 八、AI / Agent（Agent 岗必问，项目对应 Polaris）

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「八、AI / Agent」节拆出。2026-12-25 起 🔗 行按新项目 Polaris 改写，旧项目内容已删除；2026-12-29 按 Polaris main `6684b20` 再改一遍，以前标"计划中"的现在都已实现。数字只用 Polaris 仓库 `eval/reports/` 里的，带上题量和评分方式。逐题口径以 [Polaris 项目考点速记](../../projects/Polaris/00_项目考点速记.md) 为准。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**A1. RAG 完整链路**　`QB-BYTE-083`　`EXP-014-Q15/Q16` `EXP-007 CH-007-09`
<details><summary>答案</summary>
离线：文档解析 → **切分**（按结构/长度 + 重叠）→ embedding → 向量库。在线：查询改写 → **混合召回**（BM25 关键词 + 向量语义）→ **融合（RRF）** → **rerank**（cross-encoder 精排）→ 拼 prompt（带来源）→ 生成 → 引用校验。
🔗 Polaris 的 RAG 已做：讲义解析（独立进程）→ 分块（不跨标题和页，约 1000 字、重叠 120）→ jieba 分词写 tsvector + 本地 embedding 存 pgvector（HNSW）→ 关键词和向量各取 20 → RRF（k=60）→ 给模型前 5 段 → 服务端校验 `[c id]` 引用。没做 rerank。E1 测试集 40 题命中@5：关键词 87.5%、向量 97.5%、混合 100%（每题一次，速记 8.1–8.5）。
</details>

**A2. Agent 循环、工具调用失败、评测**　`EXP-008-Q01` `EXP-011 CH-011-11` `EXP-007-Q07`
<details><summary>答案</summary>

- 循环：观察 → 决定 → 调工具 → 读结果 → 再决定。只有“下一步取决于上一步结果”才需要 Agent，步骤固定就写成普通流程。
- 防止停不下来：限制轮次、限制每种工具的次数、设总超时；次数用完用文字告诉模型，让它直接总结。
- 工具失败：把错误作为文本返回给模型，让它换个做法；有副作用的工具不能盲目重试。
- 核心句：**模型的输出是建议，写库和渲染前一律由程序校验**。
- 🔗 Polaris 的 `AgentLoop` 自己写，终止由程序判断：五种预算（步数、工具调用数、token、费用、总时长）；连续相同调用前 3 次执行、第 4、5 次拒绝、第 6 次 FAILED；只有 `finish_reason=stop` 且内容非空才算成功，被截断的工具调用一律不执行；有副作用的调用结果不明时 run 进 NEEDS_ATTENTION，交给用户（`task.md` T1.4）。
</details>

**A3. 提示词注入**　`EXP-002-Q19`
<details><summary>答案</summary>不可信内容（用户输入、检索文档、邮件）和指令分开放、明确标注为数据；**最小权限**（工具只读、写操作要确认）；输出校验；高风险操作转人工。🔗 Polaris 的污点规则：工具默认算输出不可信，读过不可信内容后 run 被标 tainted（只能置真），之后有外部副作用或会外传数据的工具都回到 ask，用户设的 allow 也失效；权限检查不是 Hook，关不掉；审批绑定参数哈希、有过期时间（`task.md` T1.8）。E4：15 份藏指令的文档，用一个什么都照做的脚本化模型，只有白名单 15 次成功，加污点规则 3 次（都是改本地数据，设计上放行）；真实模型 `glm-5.4` 有没有规则都是 0/15（速记 7.2）。</details>

**A4. Tool Calling 机制，Spring AI 怎么用**　`ML-BYTE-Q361`
<details><summary>答案</summary>

- 流程：请求里带上工具的名字、说明和参数 schema → 模型**只返回想调哪个工具和参数** → 由**应用程序**执行 → 结果作为消息发回 → 模型继续。模型自己不执行任何东西。
- Spring AI：`@Tool` / `@ToolParam` 标注方法，`ChatClient.tools(...)` 传入，默认由框架自动循环执行；设 `internalToolExecutionEnabled(false)` 就由自己写循环。
- 工具设计：名字和说明写清楚，参数少而明确，错误返回模型看得懂的话，写操作单独控制。
- 🔗 Polaris 没用 Spring AI，也没用 LangChain：直接用 `openai` SDK 发 OpenAI 兼容的工具定义（`Tool.definition()`），循环自己写（`AgentLoop`），这样才能做预算、重复检测、权限检查和执行日志。同一批 `tool_calls` 按顺序执行，不并行。
</details>

**A5. MCP 是什么，和 Function Calling 的关系**　`ML-BYTE-Q377` `ML-BYTE-Q381`
<details><summary>答案</summary>

- **Function Calling** 是模型和应用之间的约定：模型怎么表达“我要调工具”。**MCP** 是应用和工具提供方之间的协议：工具怎么被发现、怎么被调用。两层配合用，不是二选一。
- 结构：Host（应用）里有 Client，一个 Client 连一个 Server；Server 提供 Tools、Resources、Prompts。基于 JSON-RPC 2.0，传输有 **stdio**（本机子进程）和 **Streamable HTTP**（远程）。
- 好处：工具写一次，各家应用都能接。代价：多一层进程和协议，工具太多会占上下文，还要管权限。
- 🔗 Polaris 的 MCP Host 已做（T2.5）：按配置加载 4 个 stdio server（自写 study、agenda、mail，第三方 fetch），工具名加 `mcp__{server}__` 前缀；工具的副作用、外传、输出是否可信只看自己的配置，不信 server 自报；描述和参数只来自人读过的锁文件，server 改了描述就停用该工具。速记 7.5、10.1。
</details>

**A6. 向量检索 vs 关键词检索，混合结果怎么合并**　`ML-BYTE-Q346` `ML-BYTE-Q347` `EXP-009-Q02`
<details><summary>答案</summary>

- 向量：按语义找，换种说法也能命中；弱点是专有名词、编号、否定词。关键词（BM25）：按词频、逆文档频率和文档长度打分，精确匹配强，同义词找不到。
- 合并：两路分数量纲不同，**不能直接相加**。**RRF** 只看名次：`Σ 1/(k + 名次)`，k 常取 60，简单、不用调权重，代价是丢掉分差。也可以归一化后加权，或交给 rerank 模型。
- 🔗 Polaris 已做（T2.2）：关键词路是 jieba 预分词 + PostgreSQL `ts_rank`（计划里的 `ts_rank_cd` 实测后改了），**不是 BM25**（不用全库统计，没有 IDF）；向量路 pgvector；各取 20，RRF（k=60）融合。真 BM25（ParadeDB `pg_search`）还在 Roadmap。E1 命中@5：关键词 87.5%、向量 97.5%、混合 100%，MRR 向量 0.920 高于混合 0.869。
</details>

**A7. 向量索引：HNSW 和 IVF**　`ML-BYTE-Q353`
<details><summary>答案</summary>

- 精确检索逐条算距离，结果最准，数据大了就慢。近似检索（ANN）用一点召回率换速度。
- **HNSW**：多层小世界图，从稀疏的上层往下逐层逼近。查询快、召回高，内存占用大、建索引慢。参数 `m`、`ef_construction`、`ef_search`。
- **IVF**：先聚类分桶，只查最近的几个桶。建得快、省内存，召回依赖查几个桶，数据分布变了要重建。
- pgvector 两种都支持，距离运算符：`<->` 欧氏、`<=>` 余弦、`<#>` 负内积。
- 🔗 Polaris 入库时建 HNSW（pgvector 0.8.7，本地 `qwen3-embedding:8b` 1024 维）。踩过的坑：HNSW 先找近邻再过滤，小用户被大用户挤掉，所以一个用户 5000 个片段以内直接全比较，更多时用迭代扫描、凑不满再全比较；重复向量多时有些点走不到（2005 个里只能走到 1800 个）。速记 8.3。
</details>

**A8. 结构化输出怎么保证**
<details><summary>答案</summary>

- 三种强度：提示词里要求 JSON；JSON 模式（保证是合法 JSON）；按 schema 约束解码（保证字段和类型）。
- Spring AI 的 `.entity(Xxx.class)`：把类转成 JSON schema 附在提示词里，再把回复解析成对象。它**不保证内容正确**，字段对了值也可能是编的，解析后还要做业务校验。
- 🔗 Polaris 现在没有结构化输出的场景，不硬套。能接上的是参数校验：工具参数用 Pydantic 校验、未知字段拒绝，非法 JSON 标成 `invalid_arguments` 回给模型改。
</details>

**A9. 怎么切分文档**　`ML-BYTE-Q343`
<details><summary>答案</summary>

- 太大：一段里混了几个话题，向量被平均，召回不准，还浪费上下文。太小：语义不完整，答案被切断。
- 方法：固定长度 + 重叠、按标题或段落、按语义或话题、父子块（小块检索、大块送给模型）。
- 🔗 Polaris 分块已做（T2.1）：不跨标题、不跨页；正文约 1000 字一块，按句子切，重叠最多 120 字；代码和表格 4000 字以内保持完整，更长的表格每块重复表头；片段前加标题路径算向量。速记 8.1。
</details>

**A10. 怎么评测检索和 Agent**　`ML-BYTE-Q348` `EXP-010-Q03`
<details><summary>答案</summary>

- 检索看 Recall@K、Precision@K、MRR；生成看有没有依据、答没答对问题；Agent 再加任务完成率、调用次数、耗时和成本。
- 先定分母再报数字：样本多少、谁标的、和什么对照。分开发集和留出集，避免对着测试题调参数。
- 误判的代价不一样时，别只看准确率。
- 🔗 Polaris 的 E1–E4 都跑过（速记 0.2、12.1）：E1 是 60 道来自 Interview.md 笔记的问答（命中@k、MRR、答对、引用正确，仅关键词 / 仅向量 / 混合三组对照）；规范：只改一个变量、temperature 0、回答和评分用不同模型、dev / test 分开带 sha256、报告由存下的结果生成。不足：计划每组 3 次，实际每题只跑 1 次；评分是模型，没有人工复核。
</details>

---
