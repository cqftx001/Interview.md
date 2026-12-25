# 八、AI / Agent（Agent 岗必问，项目对应 Polaris）

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「八、AI / Agent」节拆出。2026-12-25 起 🔗 行按新项目 Polaris 改写，旧项目内容已删除；Polaris 标"计划中"的部分还没写代码，不能说做过、不能给数字。项目细节以 [00_外部八股筛选与最小闭环.md](00_外部八股筛选与最小闭环.md) 第 2 节为准。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**A1. RAG 完整链路**　`QB-BYTE-083`　`EXP-014-Q15/Q16` `EXP-007 CH-007-09`
<details><summary>答案</summary>
离线：文档解析 → **切分**（按结构/长度 + 重叠）→ embedding → 向量库。在线：查询改写 → **混合召回**（BM25 关键词 + 向量语义）→ **融合（RRF）** → **rerank**（cross-encoder 精排）→ 拼 prompt（带来源）→ 生成 → 引用校验。
🔗 Polaris 的 RAG 是**计划中**（V2，T2.1 / T2.2 / T2.7），没写代码：讲义解析 → 分块 → jieba 分词写 tsvector + embedding 存 pgvector（HNSW）→ 关键词和向量两路 → RRF → 可选 rerank → 带引用讲解。被问只能说"计划这样做"，没有数字。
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
<details><summary>答案</summary>不可信内容（用户输入、检索文档、邮件）和指令分开放、明确标注为数据；**最小权限**（工具只读、写操作要确认）；输出校验；高风险操作转人工。🔗 Polaris 的污点规则：工具默认算输出不可信，读过不可信内容后 run 被标 tainted（只能置真），之后有外部副作用或会外传数据的工具都回到 ask，用户设的 allow 也失效；权限检查不是 Hook，关不掉；审批绑定参数哈希、有过期时间（`task.md` T1.8）。注入攻击成功率的对照（E4）是计划中，还没跑。</details>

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
- 🔗 Polaris 的 MCP 客户端是**计划中**（T2.5，stdio、工具加命名空间、MCP 工具默认按外部工具和不可信输出处理）。现在能讲的是工具声明：副作用、外传、可重试、超时、输出上限，漏声明按最危险处理。
</details>

**A6. 向量检索 vs 关键词检索，混合结果怎么合并**　`ML-BYTE-Q346` `ML-BYTE-Q347` `EXP-009-Q02`
<details><summary>答案</summary>

- 向量：按语义找，换种说法也能命中；弱点是专有名词、编号、否定词。关键词（BM25）：按词频、逆文档频率和文档长度打分，精确匹配强，同义词找不到。
- 合并：两路分数量纲不同，**不能直接相加**。**RRF** 只看名次：`Σ 1/(k + 名次)`，k 常取 60，简单、不用调权重，代价是丢掉分差。也可以归一化后加权，或交给 rerank 模型。
- 🔗 Polaris **计划中**（T2.2）：关键词路是 jieba 预分词 + PostgreSQL `ts_rank_cd`，**不是 BM25**（不用全库统计，没有 IDF）；向量路 pgvector；RRF 融合。选做是换 ParadeDB `pg_search` 做真 BM25 对比。没实测，不报数字。
</details>

**A7. 向量索引：HNSW 和 IVF**　`ML-BYTE-Q353`
<details><summary>答案</summary>

- 精确检索逐条算距离，结果最准，数据大了就慢。近似检索（ANN）用一点召回率换速度。
- **HNSW**：多层小世界图，从稀疏的上层往下逐层逼近。查询快、召回高，内存占用大、建索引慢。参数 `m`、`ef_construction`、`ef_search`。
- **IVF**：先聚类分桶，只查最近的几个桶。建得快、省内存，召回依赖查几个桶，数据分布变了要重建。
- pgvector 两种都支持，距离运算符：`<->` 欧氏、`<=>` 余弦、`<#>` 负内积。
- 🔗 Polaris 计划在入库时建 HNSW（T2.1，`vector(1024)`，pgvector 0.8.7），还没写代码；加了以后要和精确扫描对比召回率。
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
- 🔗 Polaris 分块是**计划中**（T2.1，Markdown / PDF / PPTX），切法和块大小计划里没定，不要说定了。
</details>

**A10. 怎么评测检索和 Agent**　`ML-BYTE-Q348` `EXP-010-Q03`
<details><summary>答案</summary>

- 检索看 Recall@K、Precision@K、MRR；生成看有没有依据、答没答对问题；Agent 再加任务完成率、调用次数、耗时和成本。
- 先定分母再报数字：样本多少、谁标的、和什么对照。分开发集和留出集，避免对着测试题调参数。
- 误判的代价不一样时，别只看准确率。
- 🔗 Polaris 的 E1–E4 都是**计划中**，没有数字：E1 是 60 道来自 Interview.md 笔记的问答（Recall@5、MRR、引用正确率，仅向量 / 仅关键词 / 混合三组对照）。评测规范已定：只改一个变量、temperature 0、dev / test 分开带 sha256、每组 3 次、报告自动生成（Plan.md §8、§14.7）。
</details>

---
