# 项目复盘

`projects/` 回答"我的项目怎么讲"。每个项目一个目录：

| 文件 | 内容 | 由谁生成 |
|---|---|---|
| `<项目>/overview.md` | 背景、技术栈、模块、核心流程、数据库设计、关键接口，只写代码能确认的内容 | `/project-overview <项目>` |
| `<项目>/qa.md` | 模拟面试里我的回答，保留原话，只做语言整理 | `/project-mock <项目>` 里说"记录" |
| `<项目>/review.md` | 面试官可能攻击的设计问题，按严重程度排序 | `/project-review <项目>` |

另外两份跨项目或单独整理的复习材料：

- [AI协作面试问答.md](AI协作面试问答.md)：AI 写了多少代码、怎么分工、怎么保证质量，每题分高分和及格两种答法
- [StreamHub/数字测试与技术选型.md](StreamHub/数字测试与技术选型.md)：四个压测实验的条件、结果和弱点，13 个技术选型

## 项目与代码位置

| 项目 | 代码仓库 | 本地目录 |
|---|---|---|
| HarborDesk | github.com/cqftx001/harbordesk | （按需告诉 Claude） |
| StreamHub | github.com/cqftx001/StreamHub | （按需告诉 Claude） |
| Video-Clip-Agent | github.com/cqftx001/video-clip-agent | /Users/kc/Documents/video-clip-agent |

## 简历口径（2026-12-15 技术导向版，原件 [Resume.pdf](Resume.pdf)）

旧的功能导向描述已作废，深挖以这一版为准；数字和实现细节最终以代码为准，对不上时记进对应项目的 overview "需要我补充"清单。

**HarborDesk — 货柜到港确认系统（个人项目，2025.07–2026.08）**
Java 21 / Spring Boot / MyBatis / PostgreSQL / Redis / RabbitMQ / Spring AI / MCP
1. 逐柜确认并发：投递与确认状态分离，行锁 + 唯一约束，1,000 轮并发对照实验残留待办 46% → 0%
2. 通知版本校验：ETA 变更作废过期通知，隔离旧邮件回复，保留同批其他柜的有效确认
3. RabbitMQ：Outbox + 发布确认 + 定时补偿；TTL + 死信做超时跟进；SMTP 失败退避重试，结果未知转人工
4. Redis Cache-Aside：提交后删缓存，延迟双删 + 失败重试
5. 深分页：联合索引 + 游标替代 OFFSET，百万条模拟数据 SQL P95 472 ms → 1 ms 内
6. AI：Playwright MCP 查码头回填船期（白名单 + 轮次上限）；逐柜提取意图 + 原文证据 + 校验，误确认率 15.2% → 3.0%

**Video-Clip-Agent — 视频理解与智能精剪 Agent（个人项目，2026.06–2026.11）**
Java 21 / Spring Boot / Spring AI / JPA / PostgreSQL / pgvector / FFmpeg
1. 检索：话题分段，向量 + 关键词双路 RRF，召回不足改写查询，上下文核验 + 语义去重
2. 溯源：工具查证与结构化生成分开，抽帧 + 引用编号校验，关联时间戳
3. 定长精剪：模型逐句评分，0/1 背包，静音检测 + VAD 移剪点
4. 过载保护：剪辑 / 分析线程池拆分 + 限队列，模拟压测下分析耗时 9.6 s → 1.2 s
5. 任务持久化：PG 存进度与次数，重启续跑最多 3 次，15 次强杀全恢复；合集拆检索 / 渲染两阶段复用素材

技能栏里的 AQS、MVCC、事务传播、分布式锁、MCP、RAG、混合检索都可能被追问。
