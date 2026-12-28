# 项目复盘

`projects/` 回答"我的项目怎么讲"。每个项目一个目录：

| 文件 | 内容 | 由谁生成 |
|---|---|---|
| `<项目>/00_项目考点速记.md` | 高频项目追问：问题 + 30 秒版 + 得分点 + 追问 + 出处，格式和 `notes/` 的速记一致，可转 OfferForge 题卡 | 手写，2026-12-25 |
| `<项目>/overview.md` | 背景、技术栈、模块、核心流程、数据库设计、关键接口，只写代码能确认的内容 | `/project-overview <项目>` |
| `<项目>/qa.md` | 模拟面试里我的回答，保留原话，只做语言整理 | `/project-mock <项目>` 里说"记录" |
| `<项目>/review.md` | 面试官可能攻击的设计问题，按严重程度排序 | `/project-review <项目>` |

另外的复习材料：

- [AI协作面试问答.md](AI协作面试问答.md)：AI 写了多少代码、怎么分工、怎么保证质量，每题分高分和及格两种答法
- [StreamHub/数字测试与技术选型.md](StreamHub/数字测试与技术选型.md)：四个压测实验的条件、结果和弱点，13 个技术选型

## 项目与代码位置

| 项目 | 代码仓库 | 状态 |
|---|---|---|
| Aquarius（原名 StreamHub） | github.com/cqftx001/Aquarius（旧地址会跳转） | 已完成，main a44a2b6（和 278965b 相比只改了 README） |
| Polaris | github.com/cqftx001/Polaris | V1–V6 已合并，main 4be2a15（2026-12-27 核对）；进度见仓库 task.md |

2026-12-25 起简历项目换成这两个，旧项目 HarborDesk、Video-Clip-Agent 的复盘材料已从本仓库删除。

## 先看哪份

- [StreamHub/00_项目考点速记.md](StreamHub/00_项目考点速记.md)：42 题，问题 + 30 秒版 + 得分点 + 追问 + 出处
- [Polaris/00_项目考点速记.md](Polaris/00_项目考点速记.md)：35 题，**按 V1 写的，已过时**，标"计划中"的现在都做完了，待重写
- [StreamHub/数字测试与技术选型.md](StreamHub/数字测试与技术选型.md)、[StreamHub/上传转码与补偿机制.md](StreamHub/上传转码与补偿机制.md)：StreamHub 的长表和细节
- [StreamHub/八股重点清单.md](StreamHub/八股重点清单.md)：按简历 5 条列出会被顺着问的八股点，每点写 StreamHub 里对应的代码，并链到 `notes/` 的笔记（Redis、Kafka 是重点）

## 简历口径

**Aquarius — 高并发短视频 Feed 后端（个人项目，2026.12）**

> 项目原名 StreamHub，简历和自我介绍统一写 Aquarius。Java 包名还是 `com.streamhub`，被问到就说"后来改的名"。

Java 21 / Spring Boot / MyBatis-Plus / MySQL / Redis Cluster / Redisson / Caffeine / Kafka / FFmpeg / k6
1. 推拉结合关注流：大 V 切拉模式，只升不降、先写拉取名单再切换，读侧多路归并 + 复合游标；5,000 粉丝大 V 发一条的 Redis 写入大幅下降（口径见下）
2. 推荐流并行召回与降级：三池 6:3:1 独立线程池，单池 50 ms 超时让位热门池，失败回退本地快照，布隆按天曝光去重；关注池加 500 ms 延迟 p50 只增加约 28 ms，无降级 521 ms
3. 点赞分片与最终一致：16 片 Redis Set + Lua，Kafka 异步落库，状态真翻转才改计数，补偿表 + 对账；kill -9 消费者 + 停 Kafka 30 s 后两边一致
4. 视频详情两级缓存：Caffeine + Redis，防穿透/击穿/雪崩，先写库再删缓存 + 延迟双删 + Pub/Sub；不存在 id 回源 0 次，两级同时失效 100 并发回源 1 次
5. 上传与转码隔离：预签名分片直传、MD5 秒传，FFmpeg 独立服务、独立消费组、信号量 + 子进程超时，状态机 + 定时重投 + 死信

以上取自 2026-12-23 的简历草稿（另一个任务里写的）。口径提醒：
- 关注流写入：简历写的是 5,002 → 2（原始计数），面试主讲 5001 对 1，多出的 1 次是推荐流新作池，被问就主动说明（见 `StreamHub/数字测试与技术选型.md` 实验 1）。
- 点赞：主讲"两边一致"，不主讲 16 秒。

**Polaris — 个人学习 Agent / 自研 Agent Runtime（个人项目，2026.12 至今）**
Python 3.12 / FastAPI + SSE / PostgreSQL + pgvector / SQLAlchemy 2 + psycopg 3 / Redis / OpenTelemetry / LangGraph / MCP Python SDK / Docker 沙箱

2026-12-27 对照 main `4be2a15` 核对，下面都已实现：
1. **执行循环与崩溃恢复**：自研 ReAct 循环；模型输出和工具意图同事务写入执行日志，恢复时不重复调用模型
2. **MCP**：MCP Host 按配置加载多个 stdio server，工具清单用锁文件固定；自己写了 study、agenda、mail 三个 server，另外接了第三方 fetch
3. **三层记忆**：会话（带压缩）、情景摘要和每日笔记、带版本的用户事实；支持遗忘，忘掉的内容不会再被学回来
4. **检索与工作流**：关键词加向量、RRF 融合；LangGraph 编排讲义学习和课题研究
5. **安全**：污点规则让白名单在读过不可信内容后失效

能用的数字（都来自 `eval/reports/`，说的时候要带条件）：
- 记忆：40 题，没有记忆答对 7 题，加情景 28 题，再加事实 38 题。用户是编造的，每题只跑一次，由模型评分，还没有人工复核。
- 检索：40 题，前 5 条命中，关键词 87.5%，向量 97.5%，两者融合 100%。
- 注入：15 种攻击，用"总是照做"的模拟模型，只有白名单时 15 次成功，加污点规则后 3 次。真实模型 `glm-5.4` 有没有规则都是 0 次，所以不能说"规则让真实模型更安全"。

简历条目还没定稿，草稿见仓库 Plan.md §12，里面的 X / Y / Z 换成上面的数字。

## 简历风险点（换项目后新出现的）

- 技能栏还写着 Spring AI、Spring Data JPA、PostgreSQL、RabbitMQ，旧项目删掉后，这几项在简历项目里没有支撑：StreamHub 用 MyBatis-Plus + MySQL + Kafka，Polaris 是 Python。被问"项目里怎么用的"要先说明，或者改技能栏。
- Polaris 的 MCP、RAG、记忆、LangGraph 已完成，技能栏里的 MCP、RAG、混合检索有项目支撑了。但代码主要由 AI 完成、开发集中在几天内，会被问"哪些是你定的"，要准备好。
- 本仓库里的 `projects/Resume.pdf` 还是旧版（HarborDesk + Video-Clip-Agent），没有 Aquarius 和 Polaris。
