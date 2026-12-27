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
| StreamHub | github.com/cqftx001/StreamHub（公开，只有代码和 README；完整开发记录在私有的 StreamHub-dev） | 已完成，main 278965b |
| Polaris | github.com/cqftx001/Polaris | V1（T0.1–T1.9）已合并，main 2f75ed9；V2–V5 计划中，见仓库 Plan.md 和 task.md |

2026-12-25 起简历项目换成这两个，旧项目 HarborDesk、Video-Clip-Agent 的复盘材料已从本仓库删除。

## 先看哪份

- [StreamHub/00_项目考点速记.md](StreamHub/00_项目考点速记.md)：42 题，问题 + 30 秒版 + 得分点 + 追问 + 出处
- [Polaris/00_项目考点速记.md](Polaris/00_项目考点速记.md)：35 题，已实现（V1）和计划中分开标
- [StreamHub/数字测试与技术选型.md](StreamHub/数字测试与技术选型.md)、[StreamHub/上传转码与补偿机制.md](StreamHub/上传转码与补偿机制.md)：StreamHub 的长表和细节
- [StreamHub/八股重点清单.md](StreamHub/八股重点清单.md)：按简历 5 条列出会被顺着问的八股点，每点写 StreamHub 里对应的代码，并链到 `notes/` 的笔记（Redis、Kafka 是重点）

## 简历口径

**StreamHub — 高并发短视频 Feed 后端（个人项目，2026.12）**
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
Python 3.12 / FastAPI + SSE / PostgreSQL + pgvector / SQLAlchemy 2 + psycopg 3 / Redis / OpenTelemetry / LangGraph（计划中）

简历还没定稿。仓库 Plan.md §12 有四条草稿，其中只有第 1 条（ReAct 循环、模型网关、工具注册与权限审批、模型输出和工具意图同事务写入执行日志、崩溃恢复不重复调用模型）是已实现的；LangGraph 工作流、三层记忆、污点规则的评测数字、RAG 的 Recall@5 都还没做，草稿里的 X / Y / Z 要等实测。写进简历前先做完，或者写成"进行中"。

## 简历风险点（换项目后新出现的）

- 技能栏还写着 Spring AI、Spring Data JPA、PostgreSQL、RabbitMQ，旧项目删掉后，这几项在简历项目里没有支撑：StreamHub 用 MyBatis-Plus + MySQL + Kafka，Polaris 是 Python。被问"项目里怎么用的"要先说明，或者改技能栏。
- Polaris 的 MCP、RAG、记忆、LangGraph 都是计划中，技能栏里的 MCP、RAG、混合检索目前只能讲原理和设计。
