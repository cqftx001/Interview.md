# 项目类问题汇总（project-questions）

> 由 `raw/面经.md` 和 `raw/面经_*.md` 生成，生成日期 2026-12-21。只收"围绕候选人自己项目"的问题：项目拷打、技术选型、难点、改进，以及项目里的技术追问。
> `EXP` 是原题原文；`WEB-BYTE`、`ML-BYTE`、`QB-BYTE`、`ML-TX`、`ML-BD` 是网页改写题，只能当题型参考，不能说成现场原话。
> "接回我的项目"一列按 2026-12-25 的简历项目写（SH = StreamHub，PL = Polaris），具体实现以代码和 `projects/<项目>/00_项目考点速记.md` 为准；标"计划中"的是 Polaris 还没写代码的部分，只能讲设计，不能说做过。

## 一、追问模式频率（面灵字节后端题单，按篇数）

面灵把 125 篇字节后端面经里的项目追问归成了 17 类模式（`ML-BYTE-P01`～`P17`）。篇数是原文给出的数字，加上 2026-12-16 增量里同一模式的新增篇数（`ML-BYTE-U26`～`U37`）。

| 模式 | 篇数 | 典型问法（原文例子） | Interview Q (EN) |
|---|---:|---|---|
| `P01` 挑一段实习/项目讲清楚：背景、目标、整体做了什么 | 55 | 介绍一个实习期间最有代表性的项目；三个项目中参与最深的是哪个，为什么选它；挑一个你觉得写得好的项目聊一聊 | Pick one project/internship and explain background, goals and what you built. |
| `P02` 你本人负责哪块？独立开发还是协作？偏前端还是后端？ | 30 | 实习项目负责哪部分，独立开发还是也参与需求对齐；你在项目中的角色，与导师、带教如何分工；前后端是否都是自己写的 | Which part did you own? Solo or team? Frontend or backend? |
| `P03` 简历上某个名词/机制具体指什么、怎么实现（细到协议/字段） | 24 | "模型过滤前置"是什么意思；内容指纹如何实现，只改标点会触发重新索引吗；自定义协议分哪几部分 | What exactly does this term on your résumé mean, and how is it implemented? |
| `P04` 为什么这样设计/为什么选 A 不选 B，换方案有什么取舍 | 22 | 为何用 Agent 而不是代码里直接判断封号；能否只用一种数据库，为何选 MySQL 而不只用 Redis；原来为什么用锁，为什么后来改成 CAS | Why this design? Why A instead of B? What are the trade-offs? |
| `P05` 按一次用户请求讲完整链路/整体架构/数据流向 | 22 | 项目整体架构，按用户请求链路说明；用户浏览帖子的完整链路；KV 项目读写两路主路径 | Walk through one user request end to end. |
| `P06` 数据存在哪、表怎么设计、数据规模多大 | 15 | MySQL 里大概存了多少条数据；会话表一条记录代表什么、有哪些字段；项目使用的数据集规模多大 | Where is data stored, how are tables designed, how large is it? |
| `P07` 项目里的缓存/线程池/锁/MQ 具体做什么、为何加、加前后对比 | 15 | 为什么加线程池，加前后变化、提速原理和瓶颈；缓存了什么、介质是什么、Key 里模型版本号的作用；缓存命中率多少 | What does the cache/thread pool/lock/MQ do in your project, and what changed? |
| `P08` 效果指标（准确率/采纳率/收益）怎么定义、口径和对比基线是什么 | 12 | 评审准确率等指标怎么计算；纠正前的数据是旧方案还是自己初版的表现；43.8% 的准确率在同行处于什么水平 | How are your metrics defined, and what is the baseline? |
| `P09` 失败/异常/数据冲突/边界场景怎么兜底 | 11 | 失败任务的原因一般有哪些；对误封有没有措施；构建失败能否断点续跑，发布后能否回滚 | How do you handle failures, conflicts and edge cases? |
| `P10` 问题/瓶颈是怎么发现、排查、推进解决的 | 11 | 之前的性能问题是如何发现并推进解决的；用 perf 观察到了什么；讲一个处理过的 P0 线上事故 | How did you find, diagnose and fix the bottleneck? |
| `P11` 有没有上线？真实用户和业务收益？还是练手 demo？ | 9 | 系统是否真正上线，拒答率多少；上线后减少了多少人工维护，有无数据；优惠券项目是真实业务还是学习项目 | Is it in production with real users, or a demo? |
| `P12` 性能数字（QPS/P99/延迟）怎么测出来的，测试条件是什么 | 10 | 优化前后 QPS 多少，是否关注 P99；本地还是服务器测、多少并发、请求大小是否一致；延迟 800ms→200ms 的口径 | How did you measure QPS/P99/latency, under what conditions? |
| `P13` 方案怎么一步步演进？换场景还适用吗？重做会怎么改？ | 7 | 重新设计还会这样拆微服务吗；如果重做项目会如何改进（出自 HR 面，也计入此类）；基于该项目如何加入线上监控 | How did the design evolve? Would it still work elsewhere? What would you redo? |
| `P14` 和同类产品/原有工具/直接用通用 AI 相比优势在哪 | 6 | 与直接使用 Codex 相比你的方案有什么优势；诊断工具与原有工具相比如何 | What is the advantage over similar products or a general AI? |
| `P15` 项目里的并发、一致性、幂等具体怎么保证 | 6 | 并发和幂等如何实现，为什么需要；用乐观锁还是悲观锁，数据库什么隔离级别；领券还是抢券，库存扣减怎么做 | How do you guarantee concurrency safety, consistency and idempotency? |
| `P16` 项目从哪来？为什么做？是不是自己构思的？ | 4 | 介绍两个项目，项目来源，是否自己构思；项目如何规划，为什么做这些项目 | Where did the idea come from, and why build it? |
| `P17` 所在部门的业务与内部技术环境 | 4 | 介绍你所在部门的业务；内部用的语言和框架，容器是 Tomcat 还是其他；机房机器几核 | What does your team do, and what is the internal tech stack? |

### 腾讯：面灵腾讯后端题单的项目追问模式（69 篇）

| 模式 | 篇数 | 典型问法（原文例子） | Interview Q (EN) |
|---|---:|---|---|
| `TX-P01` 开场全景：介绍项目/实习（做了什么、架构、你的角色） | 25 | 挑最能体现技术深度的一个详细讲；对着简历讲一遍；介绍你的缓存/容器运行时项目 | Give an overview of your project/internship: what you built, the architecture, your role. |
| `TX-P02` 最难点/技术挑战/亮点 Case | 11 | 讲一个有技术挑战的完整 Case；实习中最痛苦的点怎么处理；复杂性具体体现在哪 | What was the hardest part or biggest technical challenge? Walk me through one case. |
| `TX-P03` 具体功能怎么实现（流程、鉴权、规则、状态机） | 9 | 验证码从哪来、token 存哪；无感刷新与权限校验；同一用户重复提交底层如何拦截；状态机的状态与合法迁移 | How exactly is this feature implemented (flow, auth, rules, state machine)? |
| `TX-P04` 为什么这样设计/为什么选这个技术 | 8 | 为什么选 MongoDB，三种存储如何分工；为何用 Canal；除了比 MySQL 快，为何用 Redis 存对话记忆 | Why did you design it this way, and why this technology? |
| `TX-P05` 整体架构与调用链路 | 7 | 整体系统架构；负责模块的架构及原因；四层架构与核心契约 | Walk me through the overall architecture and call chain. |
| `TX-P06` QPS/TPS/压测：数字怎么来的 | 7 | QPS 怎么测、在什么环境；该量级靠设计还是堆机器；有无网关监控与限流 | Where do your QPS/TPS and load-test numbers come from? |
| `TX-P07` 效果指标口径（提升 X% 怎么得出） | 6 | 提升 50% 的结论如何得出；幻觉率降低 30% 怎么测；统计过规则命中比例吗 | How is this metric defined? How did you get the X% improvement? |
| `TX-P08` 关键字段、数据结构与存储 | 6 | 关键字段为什么这样设计；枚举字段如何设计；冷热数据怎么划分；数据存本地还是云端 | What are the key fields, data structures and storage? |
| `TX-P09` 业务理解：数据从哪来、结果怎么用、解决什么问题 | 6 | 特征的含义与数据源；仅用于训练还是实时请求也用；逻辑在客户端还是后台 | Where does the data come from, how are results used, and what problem does it solve? |
| `TX-P10` 扩展与重做：改多机、上线高并发会出什么问题 | 5 | 单机改多机怎么做；上线高并发会暴露哪些 P0/P1 问题；为何用主备而非弹性扩容 | If you moved to multiple machines or real high traffic, what would break? |
| `TX-P11` 论文/科研/实验室项目 | 5 | 论文创新点与可延伸方向；卷积与 Transformer 区别；模型在项目中的性能 | Tell me about your paper, research or lab project. |
| `TX-P12` 个人边界：哪部分是你做的、是否独立完成、团队定位 | 5 | 这些工作是否独立完成，主要负责哪项；基础设施是本团队做的还是面向其他业务方；另外两个项目是否独立完成 | Which part did you build yourself? Did you do it alone? What is your role in the team? |
| `TX-P13` Agent 项目实现细节（记忆、工具注册、实验） | 4 | 会话记忆如何设计、有什么问题；新建工具如何注册且保持灵活；消融实验的结论 | How does your agent implement memory, tool registration and experiments? |
| `TX-P14` 瓶颈定位与性能优化 | 4 | 真实瓶颈在哪、哪些不是；几项优化哪项收益最大；SQL 写入为何成为瓶颈 | How did you locate the bottleneck and optimize performance? |
| `TX-P15` 异常、失败兜底与线上排查 | 4 | 模型调用成功但未写库怎么办；解析 Excel 中途报错如何续传；程序崩溃/上线后如何调试 | How do you handle exceptions and failures, and how do you troubleshoot in production? |
| `TX-P16` 与同类产品/开源方案对比 | 4 | 你的实现与 Docker 比如何；你的 Agent 与 Claude Code、Codex 的区别 | How does it compare with similar products or open-source solutions? |
| `TX-P17` 缓存方案设计（分级缓存、TTL 分档） | 4 | 分级缓存如何实现；缓存是本地的吗；不同 TTL 档位对应哪类数据 | How did you design the cache (tiers, TTL levels)? |
| `TX-P18` 项目技术栈与开发语言 | 3 | 项目是不是 C++/Python 写的；用了什么向量数据库；是手写还是 vibe coding | What is the tech stack and language of the project? |
| `TX-P19` 项目中大模型的接入、选型与数据 | 3 | 接入的哪家模型；大模型数据存哪；能否兼容多模型 | How did you integrate and choose the LLM, and what data did you use? |
| `TX-P20` 需求来源：为什么要做、谁提的 | 3 | 为什么要自研；是否自主规划；需求是现成拿到还是自己提出 | Where did the requirement come from, and why build it? |
| `TX-P21` 团队业务与研发流程 | 3 | 团队的研发流程与节奏；团队在做什么 | What does your team do, and what is the development process? |
| `TX-P22` AI 在团队/实习中如何提效 | 3 | AI 代码评审的交互流程与提示词；检测出过什么问题；实习中 AI 参与度多少 | How does AI improve productivity in your team or internship? |
| `TX-P23` 项目里的线程池与并发控制 | 2 | 线程池用来做什么；多线程导出如何保证有序；某线程迟迟不返回怎么办；锁竞争频繁如何解决 | How do you use thread pools and control concurrency in the project? |
| `TX-P24` 项目里用到的 Redis/MySQL 知识 | 2 | 秒杀里哪些场景用了索引优化；从实习业务中学到了哪些 Redis 知识 | What Redis/MySQL knowledge did you use in the project? |

### 百度：面灵百度后端题单的项目追问模式（53 篇）

| 模式 | 篇数 | 典型问法（原文例子） | Interview Q (EN) |
|---|---:|---|---|
| `BD-P01` 挑一段项目/实习讲清楚：背景、目标、做了什么 | 9 | 介绍项目一、项目二；讲讲在腾讯的实习；介绍内存池项目、自研 AI 项目 | Pick one project or internship and explain the background, goals and what you built. |
| `BD-P02` 为什么选这个技术/方案，有哪些替代，是不是重复造轮子 | 7 | 为什么一定要用 Flowable，有哪些替代；项目为什么用 Netty；protobuf 之外考虑过别的吗 | Why this technology or approach? What were the alternatives? Are you reinventing the wheel? |
| `BD-P03` 核心机制具体怎么实现（细到算法/字段/规则） | 6 | 审批节点如何找下一个审批人；会签“五人至少三人同意”怎么做；导出自适应步长分块、无主键怎么切 | How exactly is the core mechanism implemented, down to the algorithm, fields and rules? |
| `BD-P04` 最难 / 最有挑战的点，怎么解决的 | 6 | 实习中最有挑战的功能你具体做了什么；这段实习最大的难点；实习遇到的难点如何处理 | What was the hardest part, and how did you solve it? |
| `BD-P05` 业务背景与合理性：平台做什么、用户是谁、为什么需要这个模块 | 5 | 项目中的平台是做什么的、主要用户是谁；面向政企的平台为什么还需要优惠券模块；飞书 Agent 主要做什么 | What does the platform do, who are the users, and why is this module needed? |
| `BD-P06` 整体架构与完整链路 | 5 | 项目完整链路如何实现；从发消息到收消息的整体架构；服务端如何拆模块 | Walk me through the overall architecture and the full request flow. |
| `BD-P07` 规模与数字：用户量、QPS、数据量、资源占用 | 5 | 平台用户数如何统计；内存索引存多少账户、占多少内存；日请求量和 QPS | What is the scale: users, QPS, data volume, resource usage? |
| `BD-P08` 效果和性能怎么度量：优化前后对比、压测、长尾 | 5 | 内存溢出问题优化前后如何对比；提速三分之一减少了哪些步骤；整体 RT 多少、测过长尾吗 | How did you measure effect and performance: before/after, load tests, tail latency? |
| `BD-P09` AI 项目的模型选择与训练细节 | 4 | 每个环节如何选最优模型；意图节点如何打分；后训练优化什么能力、推理轨迹怎么构造 | How did you choose and train the model in your AI project? |
| `BD-P10` 项目来源与真实性：自学还是业务、科研还是企业合作、有没有上线开源 | 3 | 简历上另外两个项目是自学时做的吗；研究生项目是科研还是企业合作；是否部署到公网或发布到 GitHub | Is it self-study or real business, research or industry? Is it launched or open-sourced? |
| `BD-P11` 会话与状态管理 | 3 | 会话 Session 生命周期与状态维护；AI 平台会话管理用什么数据结构；对话数据在 MySQL 里怎么存 | How do you manage sessions and state? |
| `BD-P12` 项目里的缓存、DB、并发具体怎么用 | 3 | 项目如何做到高并发；Redis 与 MySQL 在 Agent 项目中的用途；知识树查询的一致性与性能优化 | How exactly do you use cache, the database and concurrency in the project? |
| `BD-P13` 重构与上线怎么验证，生产问题怎么发现和定位 | 3 | 如何用空跑、灰度和 diff 验证重构；字段迁移遗漏为何上线才暴露；挑一个生产 bug 讲定位过程 | How did you verify the refactor and release, and how do you find production issues? |
| `BD-P14` 你本人负责哪部分 | 2 | 智能客服系统你负责哪些部分；RAG 项目里你负责哪些；导师的项目你负责哪些 | Which part were you personally responsible for? |
| `BD-P15` 设计模式与代码组织 | 2 | 工厂模式、策略模式解决了什么问题；责任链和 AOP 各解决什么，为什么抽责任链 | Which design patterns did you use, and how is the code organized? |
| `BD-P16` 底层轮子项目逐层拷问（内存池/Tcmalloc） | 2 | 为什么做内存池；三层结构改两层或四层会怎样；去掉中心缓存会怎样 | (Low-level project) Explain each layer of your memory pool / tcmalloc in detail. |
| `BD-P17` 对标成熟产品与部署细节 | 2 | 你的 IM 和微信相比做了哪些、没做什么；Netty server 里做了什么；Netty 端口是否单独部署 | How does it compare with mature products, and how is it deployed? |
| `BD-P18` 新技术与研发范式落地 | 2 | 实习中是否把创新技术落地到项目；实习任务中有 Agent 参与吗，为什么开发诊断工具 | How did you adopt new technology or a new way of working? |
| `BD-P19` Agent 项目里的工程细节：比对容差、审批失效、反馈归因 | 1 | 双路比对时浮点/时间戳/JSON 容差怎么配；文件补丁为何不能只靠行号校验；用户改文件后审批怎么失效 | In your agent project, how do you handle tolerance in comparison, approval expiry and feedback attribution? |
| `BD-P20` 还能怎么改进 | 1 | 若继续负责该项目还有哪些可提升之处 | How would you improve it further? |

## 二、按问题类型

同一类里先列原题（EXP），再列网页改写题。一道题可以同时属于几类。

### 项目拷打：介绍、职责、真实性、动机、落地
*Project grilling: intro, ownership, authenticity, motivation, production use*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-001-Q01`（未注明） | 介绍一下项目，主要做了什么？遇到了哪些难点？ | — |
| `EXP-002-Q02`（未注明） | 两个项目是个人项目、课程组项目还是实习项目？独立完成了哪些部分、占比多少？实现或调研过程中最难的是哪一部分？ | — |
| `EXP-003-Q01`（字节） | 问项目一，基本上在问为什么要做这个项目，当时怎么想到要商业化这个产品的，集中在技术选型上。 | — |
| `EXP-003-Q02`（字节） | 关于第一个项目：怎么识别用户有没有在专注？当时有调研过竞品吗？你们相比于竞品的优势是什么？ | — |
| `EXP-003-Q05`（字节） | 自定义宠物用的是哪个模型，工程上成本会不会太高，为什么用户不直接用豆包？ | — |
| `EXP-004-Q02`（未注明） | 请先做个自我介绍，介绍一下基本情况；两个项目都简要讲一下，并重点讲一下你印象比较深或做得比较好的部分。 | 自我介绍 |
| `EXP-004-Q03`（未注明） | 这是一个面向 AI 的项目吗？它是企业内的项目，还是类似毕设、课设的项目？ | — |
| `EXP-004-Q04`（未注明） | 项目简介中提到致力于降低团队 oncall 人力成本。这个项目做完后你自己有使用吗？它是否依托于某个具体系统？主要是解决某个系统的具体问题，还是把整个 oncall 流程落地？ | — |
| `EXP-004-Q06`（未注明） | 输入文档后的向量化和存储是你开发的，还是使用了开源能力？ | 知识库建设 |
| `EXP-004-Q17`（未注明） | 智能生活服务平台类似迷你本地生活，是独立项目吗？由你个人完成还是团队完成？ | — |
| `EXP-007-Q06`（字节） | Agent 项目有哪些实际应用场景？目前是否已经投入使用，还是只实现了底层能力？ | — |
| `EXP-007-Q18`（字节） | 请介绍一下个人知识库智能问答系统的应用场景和完整流程。 | RAG 全链路 |
| `EXP-009-Q09`（字节） | 这两个项目都是你自己做的吗，还是网上的 | — |
| `EXP-009-Q17`（字节） | 客服系统具体做了什么 | — |
| `EXP-010-Q27`（未注明） | 简单介绍一下 WebShop Agent 强化学习优化项目。 | — |
| `EXP-012-Q02`（未注明） | 讲一个你觉得最有技术含量的项目，重点说你负责哪块 | — |
| `EXP-013-Q01`（字节） | 实习期间，为什么团队会让你负责团队开发工具的建设？尤其你当时还是一名实习生？ | — |
| `EXP-014-Q02`（字节） | 实习介绍 | — |
| `EXP-014-Q10`（字节） | 实习相关 | — |
| `EXP-014-Q13`（字节） | 项目相关 | — |
| `WEB-BYTE-011-Q02`（字节·改写） | 面对项目追问，怎样从业务目标逐步讲到实现取舍？ | — |
| `WEB-BYTE-033-Q01`（字节·改写） | 项目介绍如何先讲清用户可见的功能与价值？ | — |
| `WEB-BYTE-060-Q01`（字节·改写） | 解释项目时，怎样把部门业务与个人技术贡献对应起来？ | — |
| `WEB-BYTE-164-Q02`（字节·改写） | 项目深挖时，如何说明实习中的技术责任与难点？ | — |

### 实现细节：名词怎么实现、整体链路、数据与表设计、中间件作用
*Implementation details: how it works, request flow, data model, middleware*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-001-Q02`（未注明） | 项目目前接入了哪些平台？数据如何获取？ | — |
| `EXP-001-Q05`（未注明） | Agent 在项目中主要负责什么？ | — |
| `EXP-001-Q06`（未注明） | Agent 任务如何触发？是定时任务还是手动触发？ | — |
| `EXP-001-Q07`（未注明） | MySQL 主要存储哪些数据？涉及哪些表？ | — |
| `EXP-001-Q08`（未注明） | 为什么这样设计数据库表结构？为什么不拆表？ | — |
| `EXP-003-Q02`（字节） | 关于第一个项目：怎么识别用户有没有在专注？当时有调研过竞品吗？你们相比于竞品的优势是什么？ | — |
| `EXP-007-Q02`（字节） | Redis 存储待确认操作的具体流程是什么？解决了什么问题？ | 何时引入 Redis、缓存与数据库职责边界 |
| `EXP-007-Q17`（字节） | 会话内串行、会话间并行的任务调度具体是如何实现的？ | 并发度控制 |
| `EXP-008-Q02`（字节） | 消息会话合并逻辑，消息等待窗口是怎么定义的？ | — |
| `EXP-010-Q02`（未注明） | 项目里有没有 HTTP 请求？具体用来做什么？ | — |
| `EXP-011-Q01`（字节） | 系统的分层并发控制是怎么实现的？ | 并发度控制 |
| `WEB-BYTE-007-Q01`（字节·改写） | 文本清洗后，怎样维持字符位置与视频时间的对应关系？ | — |
| `WEB-BYTE-016-Q01`（字节·改写） | 本体与 Action 的建模怎样关联实际业务能力？ | — |
| `WEB-BYTE-019-Q01`（字节·改写） | 业务本体的元数据从注册到调用应怎样流转？ | — |
| `WEB-BYTE-022-Q01`（字节·改写） | 代码审查中，平台底线与仓库规范冲突应如何裁决？ | — |
| `WEB-BYTE-025-Q01`（字节·改写） | 开源分片组件的改动如何解释背景、实现和验证？ | — |
| `WEB-BYTE-057-Q02`（字节·改写） | 流式数据系统应如何界定前后端职责与同步频率？ | — |
| `WEB-BYTE-087-Q01`（字节·改写） | 项目深挖时，如何解释 Agent 与后端服务的协作边界？ | — |
| `WEB-BYTE-121-Q02`（字节·改写） | 规则流转与文件存储怎样分离业务状态和物理数据？ | — |
| `WEB-BYTE-143-Q01`（字节·改写） | 聊天内容异步入库的收益与表设计应怎样验证？ | — |
| `WEB-BYTE-152-Q01`（字节·改写） | 怎样把一次业务通信写成可核对的时序说明？ | — |

### 技术选型：为什么选 A 不选 B
*Technology choices: why A over B*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-001-Q03`（未注明） | 为什么采用 Java + Python 双服务架构？ | — |
| `EXP-001-Q04`（未注明） | 为什么使用 Python 开发 Agent，而不是 Java？ | — |
| `EXP-002-Q03`（未注明） | 两个项目的记忆机制有什么区别？为什么没有共用一套方案？（记忆分层、写入与压缩） | Agent 记忆 |
| `EXP-002-Q04`（未注明） | 为什么用 Redis 存工作记忆、用 ChromaDB 存长期记忆？用户画像存在哪里？ | Agent 记忆 |
| `EXP-003-Q01`（字节） | 问项目一，基本上在问为什么要做这个项目，当时怎么想到要商业化这个产品的，集中在技术选型上。 | — |
| `EXP-003-Q03`（字节） | 对话理解用的是哪个模型？成本是多少？ | 模型调用成本与限流 |
| `EXP-003-Q04`（字节） | 为什么选pg数据库而不是mysql？server服务端为什么选nestjs架构？ | — |
| `EXP-003-Q05`（字节） | 自定义宠物用的是哪个模型，工程上成本会不会太高，为什么用户不直接用豆包？ | — |
| `EXP-006-Q21`（字节） | WebSocket 是做什么的？为什么不用 HTTP 长轮询实现同类需求？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |
| `EXP-007-Q11`（字节） | 为什么选择 MySQL 存储链路追踪数据？ | Agent 链路追踪与可观测性 |
| `EXP-008-Q01`（字节） | Agent 循环架构是自己实现的，还是使用成熟 Agent 框架？ | Harness / Agent Runtime |
| `EXP-009-Q02`（字节） | 你说你用了几种不同的方式做数据的召回，分别用了哪几种方式，每种方式的特点是什么，为什么要选用这些方式 | 混合检索 |
| `EXP-011-Q03`（字节） | 为什么选择信号量进行并发控制？ | 并发度控制 |
| `EXP-011-Q04`（字节） | 为什么控制整条任务链路的并发，而不是只控制某一个执行环节？ | 并发度控制 |
| `EXP-011-Q06`（字节） | 为什么同时使用向量检索和关键词检索？ | 混合检索 |
| `EXP-011-Q19`（字节） | 为什么不提前对任务进行哈希分片或路由，而是让多个 Worker 抢任务？ | 多 Worker 抢任务 |
| `EXP-011-Q30`（字节） | 为什么使用 Redis Stream 保存和回放任务进度？ | Redis Stream vs Pub/Sub、进度回放 |
| `EXP-011-Q41`（字节） | 为什么选择多 Agent 架构？ | 多 Agent |
| `EXP-012-Q17`（未注明） | 挑你项目里最复杂的一个模块，说清楚技术选型和踩坑 | — |
| `EXP-013-Q03`（字节） | 你的项目为什么使用 WebSocket，而不直接使用 TCP？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |
| `ML-BYTE-Q175`（字节·改写） | 为什么用 MQ 异步写入聊天记录？入库瓶颈在哪？ | MQ 作用、选型、Kafka 架构与高性能 |
| `WEB-BYTE-016-Q02`（字节·改写） | 平台化建模与 CLI 配合 Skill，两种路线如何取舍？ | MCP / Skill / Function Call / A2A / Workflow 的区别与选型 |
| `WEB-BYTE-057-Q01`（字节·改写） | DDS 与 HTTP 的选型怎样比较时延与可靠性？ | — |
| `WEB-BYTE-076-Q01`（字节·改写） | 恶意充值识别为何使用 Agent，误封风险怎样控制？ | Agent 场景设计 |
| `WEB-BYTE-088-Q02`（字节·改写） | 同步改为异步时，应怎样解释收益和新增故障边界？ | — |
| `WEB-BYTE-117-Q02`（字节·改写） | Kafka 的分发职责与 Redis 的状态职责应怎样划分？ | — |
| `WEB-BYTE-151-Q02`（字节·改写） | ReAct 的采用理由应怎样结合项目问题说明？ | ReAct / Plan-Execute |
| `WEB-BYTE-163-Q01`（字节·改写） | 网关协议选型应怎样比较可靠性和处理开销？ | — |

### 难点：最难的问题与解决过程
*Hardest problems and how you solved them*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-001-Q01`（未注明） | 介绍一下项目，主要做了什么？遇到了哪些难点？ | — |
| `EXP-002-Q02`（未注明） | 两个项目是个人项目、课程组项目还是实习项目？独立完成了哪些部分、占比多少？实现或调研过程中最难的是哪一部分？ | — |
| `EXP-006-Q26`（字节） | 接入过程中遇到过哪些印象较深的问题？ | — |
| `EXP-010-Q01`（未注明） | SupplierLens 项目遇到的主要困难是什么？ | — |
| `EXP-010-Q32`（未注明） | 强化学习项目最大的难点是什么？ | — |
| `EXP-012-Q17`（未注明） | 挑你项目里最复杂的一个模块，说清楚技术选型和踩坑 | — |
| `EXP-013-Q02`（字节） | 项目实施过程中有没有遇到什么技术难点？是如何解决的？ | — |
| `EXP-014-Q03`（字节） | 详细描述实习中解决的最关键的问题和难点 | — |
| `EXP-014-Q14`（字节） | 描述项目中解决的你觉得困难或复杂的问题 | — |
| `ML-BYTE-Q180`（字节·改写） | 使用 Kafka 等中间件遇到的最大困难是什么？ | — |
| `WEB-BYTE-164-Q02`（字节·改写） | 项目深挖时，如何说明实习中的技术责任与难点？ | — |

### 指标与评测：口径、基线、测试条件
*Metrics: definitions, baselines, test conditions*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-002-Q22`（未注明） | Coding Agent 评测用的十段对话怎么从公开测试集中选出？抽样是否区分类别？包含单跳、多跳、对话时序、跨会话等类型时，重测会选哪类？ | Agent 评测 |
| `EXP-002-Q23`（未注明） | 评测提升 8.96 个百分点，比较的基线是什么？是官方基线吗？ | — |
| `EXP-007-Q07`（字节） | 简历中各项性能优化指标的初始值从哪里来？评测集、对照组和改进组是如何设置的？ | — |
| `EXP-010-Q03`（未注明） | 简历上的指标是怎么来的？ | — |
| `WEB-BYTE-013-Q02`（字节·改写） | 知识库建设的收益应如何通过评测证明？ | RAG 检索评测 |
| `WEB-BYTE-022-Q02`（字节·改写） | Agent 准确率提升应怎样定义统计口径并验证增量？ | — |
| `WEB-BYTE-049-Q01`（字节·改写） | 科研方案如何用对照实验说明有效性与新增价值？ | — |
| `WEB-BYTE-053-Q01`（字节·改写） | 性能指标的分子、分母和观测节点应怎样定义？ | — |
| `WEB-BYTE-062-Q02`（字节·改写） | 聊天记录异步入库应怎样证明存在性能收益？ | — |
| `WEB-BYTE-084-Q01`（字节·改写） | 性能指标没有改善时，怎样验证埋点与优化归因？ | — |
| `WEB-BYTE-086-Q02`（字节·改写） | 诊断报告是否提升用户效率，应怎样设计指标证明？ | — |
| `WEB-BYTE-089-Q01`（字节·改写） | 怎样结合业务指标说明项目最终产出？ | — |
| `WEB-BYTE-136-Q02`（字节·改写） | RAG 优化的分位延迟与效果指标应怎样测量？ | — |
| `WEB-BYTE-143-Q01`（字节·改写） | 聊天内容异步入库的收益与表设计应怎样验证？ | — |
| `WEB-BYTE-150-Q02`（字节·改写） | 混合检索的增量收益怎样用对照实验展示？ | 混合检索 |
| `WEB-BYTE-177-Q01`（字节·改写） | 音频流改用 WebSocket 后，分段与端到端延迟怎样定义？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |

### 异常兜底、一致性与测试
*Failure handling, consistency and testing*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-002-Q07`（未注明） | 如果会话在达到压缩阈值前就结束，消息怎么处理？多久没有新消息会触发压缩？ | Agent 记忆 |
| `EXP-002-Q08`（未注明） | 如果服务在等待压缩期间重启，会发生什么？有没有考虑恢复方案？ | Agent 中断恢复 |
| `EXP-004-Q22`（未注明） | 这个系统在实际开发中做过测试吗？ | — |
| `EXP-004-Q23`（未注明） | 如果实际生产中该平台即将上线活动，要保证平台稳定性，你会如何做质量保障？ | — |
| `WEB-BYTE-099-Q02`（字节·改写） | 项目部署上线时，怎样验证请求能完整往返？ | — |

### 改进与扩展：优化点、重做怎么改、场景扩展
*Improvements: what you would change, how the design extends*

| 来源 | 问题 | 同时涉及的知识点 |
|---|---|---|
| `EXP-007-Q16`（字节） | 除了工具并发调用，Agent 请求端到端耗时的降低还做了哪些优化？ | Agent 端到端延迟优化 |
| `EXP-008-Q06`（字节） | 如果重新做一遍这个项目，有哪些地方可以优化？ | — |
| `EXP-008-Q07`（字节） | 从后端架构角度看，项目还有哪些优化点？ | — |
| `EXP-010-Q05`（未注明） | 检索模块做过几种尝试？效果分别怎样？ | 召回优化 |
| `WEB-BYTE-175-Q01`（字节·改写） | 业务场景扩展题怎样从原项目约束推导设计？ | — |

## 三、原题里的项目追问链（按面经，保留原顺序）

这些题都在问候选人自己的项目，但很多落在具体技术点上（幂等、行锁、Redis Stream、记忆、混合检索……）。看追问能走多深，按这个练。

### EXP-001｜Java 后端 + Agent 项目（未注明）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | 介绍一下项目，主要做了什么？遇到了哪些难点？ | 项目 / 实习介绍；项目难点与解决过程 |  |
| `Q02` | 项目目前接入了哪些平台？数据如何获取？ | 项目整体架构 / 按一次请求讲完整链路 |  |
| `Q03` | 为什么采用 Java + Python 双服务架构？ | 技术选型 |  |
| `Q04` | 为什么使用 Python 开发 Agent，而不是 Java？ | 技术选型 |  |
| `Q05` | Agent 在项目中主要负责什么？ | 简历名词具体怎么实现（细到字段/协议） |  |
| `Q06` | Agent 任务如何触发？是定时任务还是手动触发？ | 简历名词具体怎么实现（细到字段/协议） |  |
| `Q07` | MySQL 主要存储哪些数据？涉及哪些表？ | 数据存储、表设计、数据规模 |  |
| `Q08` | 为什么这样设计数据库表结构？为什么不拆表？ | 数据存储、表设计、数据规模 |  |

### EXP-002｜AI Agent 记忆与检索项目深挖（未注明）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | 两个项目是个人项目、课程组项目还是实习项目？独立完成了哪些部分、占比多少？实现或调研过程中最难的是哪一部分？ | 个人职责、独立/协作、项目真实性；项目难点与解决过程 |  |
| `Q03` | 两个项目的记忆机制有什么区别？为什么没有共用一套方案？（记忆分层、写入与压缩） | 技术选型；Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q04` | 为什么用 Redis 存工作记忆、用 ChromaDB 存长期记忆？用户画像存在哪里？ | 技术选型；Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q05` | 长期记忆里的内容如何按用户隔离？用会话 ID、用户 ID，还是两者一起？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q06` | 工作记忆是同步压缩还是异步压缩？由什么触发？通过异步任务监听 Redis 会话消息数吗？ | Agent 记忆；上下文工程 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q07` | 如果会话在达到压缩阈值前就结束，消息怎么处理？多久没有新消息会触发压缩？ | Agent 记忆；异常、失败与边界场景兜底 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q08` | 如果服务在等待压缩期间重启，会发生什么？有没有考虑恢复方案？ | Agent 中断恢复；异常、失败与边界场景兜底 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型 |
| `Q09` | 工作记忆、情景记忆和用户画像的边界是什么？给一条信息如何判断归属？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q10` | 情景记忆和用户画像分别从什么内容抽取？用户画像完整抽取流程如何实现，是否异步？两者抽取规则和系统 Prompt 有什么区别？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q11` | 情景记忆已经包含用户画像信息，为什么还要单独保留画像？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q12` | 工作记忆在请求到达和模型回答完成时分别写入什么？为什么不在回答结束后一次性写入？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q13` | 用户原先住北京，后来搬到上海，如何判断画像冲突并处理？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q14` | 情景记忆没有结构化字段，如何检测和处理冲突？召回十条能否在送入模型前判断冲突？缺少明确时间时如何判断哪条更新？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q15` | 记忆召回后给模型多少条？全部交给模型判断的 Token 开销与效率影响？重新设计如何解决记忆冲突？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q16` | 每轮都检索记忆，还是模型决定是否检索？各有什么优缺点？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q17` | 召回记忆后 Prompt 怎么组织？为什么把记忆追加在末尾？与前缀缓存命中率有什么关系？ | 上下文工程 |  |
| `Q18` | 召回内容太多、超过上下文窗口怎么处理？ | 上下文工程 |  |
| `Q19` | 恶意指令被存进记忆，后续召回会不会造成提示词注入？ | Agent 安全 |  |
| `Q20` | BM25 关键词检索和向量检索的结果怎么融合并排序？ | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q21` | 向量召回如何计算距离或相似度？接口分数范围是多少？为什么选余弦相似度？欧氏距离和内积各适合什么场景？ | 向量检索原理 |  |
| `Q22` | Coding Agent 评测用的十段对话怎么从公开测试集中选出？抽样是否区分类别？包含单跳、多跳、对话时序、跨会话等类型时，重测会选哪类？ | Agent 评测；指标口径、基线、测试条件 | PL（计划中，E1–E4）：没跑不报数；SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：只有测试数字，没有评测 |
| `Q23` | 评测提升 8.96 个百分点，比较的基线是什么？是官方基线吗？ | 指标口径、基线、测试条件 | SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：只有测试数字，没有评测 |

### EXP-003｜字节后端日常实习二面（10.13）（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | 问项目一，基本上在问为什么要做这个项目，当时怎么想到要商业化这个产品的，集中在技术选型上。 | 项目动机、商业化、与竞品/通用 AI 对比；技术选型 |  |
| `Q02` | 关于第一个项目：怎么识别用户有没有在专注？当时有调研过竞品吗？你们相比于竞品的优势是什么？ | 项目动机、商业化、与竞品/通用 AI 对比；简历名词具体怎么实现（细到字段/协议） |  |
| `Q03` | 对话理解用的是哪个模型？成本是多少？ | 技术选型；模型调用成本与限流 |  |
| `Q04` | 为什么选pg数据库而不是mysql？server服务端为什么选nestjs架构？ | 技术选型 |  |
| `Q05` | 自定义宠物用的是哪个模型，工程上成本会不会太高，为什么用户不直接用豆包？ | 技术选型；项目动机、商业化、与竞品/通用 AI 对比 |  |

### EXP-004｜Agent oncall／知识库 + 本地生活后端（未注明）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | 请先做个自我介绍，介绍一下基本情况；两个项目都简要讲一下，并重点讲一下你印象比较深或做得比较好的部分。 | 自我介绍；项目 / 实习介绍 |  |
| `Q03` | 这是一个面向 AI 的项目吗？它是企业内的项目，还是类似毕设、课设的项目？ | 个人职责、独立/协作、项目真实性 |  |
| `Q04` | 项目简介中提到致力于降低团队 oncall 人力成本。这个项目做完后你自己有使用吗？它是否依托于某个具体系统？主要是解决某个系统的具体问题，还是把整个 oncall 流程落地？ | 是否上线、真实用户与业务收益 |  |
| `Q05` | 展开讲讲知识库是怎么设计的？ | 知识库建设 |  |
| `Q06` | 输入文档后的向量化和存储是你开发的，还是使用了开源能力？ | 知识库建设；个人职责、独立/协作、项目真实性 |  |
| `Q07` | 知识如何分片？作为输入，如何保证知识设计合理？整个知识框架以什么标准设计？ | RAG 文档切块 | PL（计划中，V2）：讲义入库分块 |
| `Q08` | 知识不断增加后，知识库需要哪些运维手段？你的知识库目前有哪些运维手段？ | 知识库建设 |  |
| `Q09` | 假设系统里有 10 万个 markdown 文件，知识内容通过向量检索，如何保证检索内容不浪费 token，同时又尽量准确？ | 召回优化；上下文工程 | PL（计划中）：还没做，只讲设计 |
| `Q10` | 知识库迭代通常有哪些手段？一方面哪些知识应该进入知识库，另一方面知识进入知识库有哪些方式？系统和业务变化时，如何保证知识时效性？ | 知识库建设 |  |
| `Q11` | agent 的上下文有限，你如何设计多轮对话的上下文记忆？哪些记忆需要记录？记忆如何处理和筛选？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q12` | 多 agent 主要解决什么问题？在这个项目里，为什么单 agent 不行？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q13` | 多 agent 之间如何通信？通信成本如何？遇到异常和错误传播时怎么处理？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q14` | executor 执行过程中因异常退出会怎样？ | Agent 中断恢复 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型 |
| `Q15` | agent 执行时网络断开，恢复后如何保证基于之前状态继续执行？ | Agent 中断恢复 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型 |
| `Q16` | 从被调用方/工具提供方视角看，executor 持续调用时，关于重复执行需要注意什么？ | 工具调用可靠性 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| `Q17` | 智能生活服务平台类似迷你本地生活，是独立项目吗？由你个人完成还是团队完成？ | 个人职责、独立/协作、项目真实性 |  |
| `Q18` | 项目中使用 Redis 和脚本判断用户下单资格，脚本具体做了哪些事情？ | Lua 脚本原子性；秒杀 |  |
| `Q19` | 下单资格判断是先检查库存，再检查用户是否已购吗？ | 秒杀 |  |
| `Q20` | 是否使用用户 ID 作为唯一键？ | 秒杀 |  |
| `Q21` | 支付和关单时乐观锁如何使用？为什么选择乐观锁而不是悲观锁？ | 数据库乐观锁 vs 悲观锁（版本号/CAS） | SH：点赞用事件时间挡旧消息（LWW） |
| `Q22` | 这个系统在实际开发中做过测试吗？ | 测试与上线质量保障 |  |
| `Q23` | 如果实际生产中该平台即将上线活动，要保证平台稳定性，你会如何做质量保障？ | 测试与上线质量保障 |  |

### EXP-006｜字节后端—国际交易与广告（10.9）（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q21` | WebSocket 是做什么的？为什么不用 HTTP 长轮询实现同类需求？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍；技术选型 |  |
| `Q22` | WebSocket 需要维护连接，你们如何评估资源占用与维护成本？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |
| `Q23` | WebSocket 与 HTTP 是什么关系？底层基于 TCP 还是 UDP？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |
| `Q24` | WebSocket 连接建立的过程是怎样的？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |
| `Q25` | 消息的可靠性如何保证？ | 消息不丢 / 可靠投递 | SH：Outbox（关注）/ 状态扫描重发（上传）/ 补偿表 + 对账（点赞），acks=all + 幂等生产者 |
| `Q26` | 接入过程中遇到过哪些印象较深的问题？ | 项目难点与解决过程 |  |

### EXP-007｜字节日常后端一面（45min）（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | Redis 存储待确认操作的具体流程是什么？解决了什么问题？ | 简历名词具体怎么实现（细到字段/协议）；何时引入 Redis、缓存与数据库职责边界 | SH：两级缓存、点赞分片 Set、关注流 ZSet 收件箱 |
| `Q03` | 为什么 Redis 中的 Lua 脚本能够实现原子操作？ | Lua 脚本原子性 |  |
| `Q04` | MySQL 事务有哪些特性？ | 事务 ACID 及实现（undo/redo/锁/MVCC） |  |
| `Q05` | MySQL 事务的原子性、一致性、隔离性和持久性分别是如何实现的？ | 事务 ACID 及实现（undo/redo/锁/MVCC） |  |
| `Q06` | Agent 项目有哪些实际应用场景？目前是否已经投入使用，还是只实现了底层能力？ | 是否上线、真实用户与业务收益 |  |
| `Q07` | 简历中各项性能优化指标的初始值从哪里来？评测集、对照组和改进组是如何设置的？ | 指标口径、基线、测试条件 | SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：只有测试数字，没有评测 |
| `Q08` | 工具调用中，如果有多个写操作，你会如何处理？ | 工具调用可靠性 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| `Q09` | Agent 链路追踪会存储哪些关键信息？ | Agent 链路追踪与可观测性 | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |
| `Q10` | 链路追踪数据存储在哪里？ | Agent 链路追踪与可观测性 | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |
| `Q11` | 为什么选择 MySQL 存储链路追踪数据？ | Agent 链路追踪与可观测性；技术选型 | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |
| `Q12` | 链路追踪数据表建立了哪些索引？ | Agent 链路追踪与可观测性；索引设计原则、成本与验证（EXPLAIN、ICP） | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |
| `Q13` | 如果工具调用或大模型调用失败，有没有补偿机制？ | 工具调用可靠性 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| `Q14` | 如果任务执行到一半机器重启，这个任务还能被重新取出并继续执行吗？ | Agent 中断恢复；异步/定时任务宕机恢复、续跑、防重 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型；PL：单 Worker 启动恢复；SH：视频状态机 + next_dispatch_at 扫描重投 |
| `Q15` | 任务恢复是自动触发的，还是需要用户手动发起？ | Agent 中断恢复 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型 |
| `Q16` | 除了工具并发调用，Agent 请求端到端耗时的降低还做了哪些优化？ | 优化点、重做会怎么改、方案演进；Agent 端到端延迟优化 |  |
| `Q17` | 会话内串行、会话间并行的任务调度具体是如何实现的？ | 简历名词具体怎么实现（细到字段/协议）；并发度控制 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q18` | 请介绍一下个人知识库智能问答系统的应用场景和完整流程。 | 项目 / 实习介绍；RAG 全链路 | PL（计划中，V2）：入库→双路检索→RRF→带引用回答 |
| `Q19` | RAG 检索流程中，为什么需要 rerank？ | Rerank 重排 | PL（计划中，V2）：可选 rerank |
| `Q20` | 你的知识库主要包含哪些资料和文档格式？ | 知识库建设 |  |
| `Q21` | 这些文档是如何切分的？ | RAG 文档切块 | PL（计划中，V2）：讲义入库分块 |
| `Q22` | 对于 Agent 中的工具调用和大模型调用，有没有考虑限流保护？ | 模型调用成本与限流；限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流） |  |
| `Q23` | 你如何理解利用 AI 编程实现需求的完整流程？包含哪些环节？哪些环节需要人工介入？ | AI Coding 实践 |  |
| `Q24` | 使用 AI 编程时，你会先让它输出技术方案再开发，还是直接让它编写代码？ | AI Coding 实践 |  |
| `Q25` | 测试用例主要由 AI 生成，还是由你提供？你会如何参与测试设计？ | AI Coding 实践 |  |

### EXP-008｜字节 TikTok 内容安全平台后端一面（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | Agent 循环架构是自己实现的，还是使用成熟 Agent 框架？ | Harness / Agent Runtime；技术选型 |  |
| `Q02` | 消息会话合并逻辑，消息等待窗口是怎么定义的？ | 简历名词具体怎么实现（细到字段/协议） |  |
| `Q03` | 上下文记忆和长期记忆里面分别存储什么内容？ | Agent 记忆 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| `Q04` | 上下文合并策略是什么？ | 上下文工程 |  |
| `Q05` | 如果扩展平台，让 Agent 做长时间任务执行，Agent Harness 该如何设计？Harness 包含哪些组件（除底层 IAM 外）？ | Harness / Agent Runtime |  |
| `Q06` | 如果重新做一遍这个项目，有哪些地方可以优化？ | 优化点、重做会怎么改、方案演进 |  |
| `Q07` | 从后端架构角度看，项目还有哪些优化点？ | 优化点、重做会怎么改、方案演进 |  |

### EXP-009｜字节中国交易与广告后端（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | 你说你用了几种不同的方式做数据的召回，分别用了哪几种方式，每种方式的特点是什么，为什么要选用这些方式 | 混合检索；技术选型 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q03` | BM25 的基本原理是什么 | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q04` | rrf 是什么，简单介绍一下 | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q05` | 向量检索和关键词检索的权重是怎么设置的，为什么要这样设置 | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q06` | 你说经过了一系列的手段优化整体效果，具体用了哪些方法优化 | 召回优化 | PL（计划中）：还没做，只讲设计 |
| `Q07` | codex 和 deepseek harness 是怎么做数据和知识的检索和查找的？ | AI 开放题 |  |
| `Q08` | 怎么做 rerank 的 | Rerank 重排 | PL（计划中，V2）：可选 rerank |
| `Q09` | 这两个项目都是你自己做的吗，还是网上的 | 个人职责、独立/协作、项目真实性 |  |
| `Q10` | 为什么商铺查询要用 redis，解决了什么问题 | 何时引入 Redis、缓存与数据库职责边界 | SH：两级缓存、点赞分片 Set、关注流 ZSet 收件箱 |
| `Q11` | 最终数据还是存在数据库里吗，那这些商铺的数据新增或者修改的时候 redis 怎么感知的 | 缓存与数据库一致性 | SH：先写库再删缓存，提交后删 + 500 ms 延迟双删 + Pub/Sub 删本地缓存 |
| `Q12` | 要下架一个商铺的数据，是先写数据库再写 redis 吗 | 缓存与数据库一致性 | SH：先写库再删缓存，提交后删 + 500 ms 延迟双删 + Pub/Sub 删本地缓存 |
| `Q13` | 讲讲秒杀系统的设计 | 秒杀 |  |
| `Q14` | redis 扣减库存超时了怎么处理（没考虑过） | 秒杀 |  |
| `Q15` | kafka 组件是什么架构，解决了什么问题 | MQ 作用、选型、Kafka 架构与高性能 |  |
| `Q16` | kafka 如何保证消息不丢 | 消息不丢 / 可靠投递 | SH：Outbox（关注）/ 状态扫描重发（上传）/ 补偿表 + 对账（点赞），acks=all + 幂等生产者 |
| `Q17` | 客服系统具体做了什么 | 项目 / 实习介绍 |  |

### EXP-010｜SupplierLens／WebShop Agent 项目面经（未注明）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | SupplierLens 项目遇到的主要困难是什么？ | 项目难点与解决过程 |  |
| `Q02` | 项目里有没有 HTTP 请求？具体用来做什么？ | 简历名词具体怎么实现（细到字段/协议） |  |
| `Q03` | 简历上的指标是怎么来的？ | 指标口径、基线、测试条件 | SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：只有测试数字，没有评测 |
| `Q04` | Hit@5 具体是什么意思？ | RAG 检索评测 | PL（计划中，E1）：60 题 Recall@5 / MRR，三组对照，没跑不报数 |
| `Q05` | 检索模块做过几种尝试？效果分别怎样？ | 优化点、重做会怎么改、方案演进；召回优化 | PL（计划中）：还没做，只讲设计 |
| `Q27` | 简单介绍一下 WebShop Agent 强化学习优化项目。 | 项目 / 实习介绍 |  |
| `Q28` | 过程奖励模型的打分维度是什么？具体打在什么上面？ | 强化学习优化 Agent |  |
| `Q29` | 训练结束后，得到的是一条最优轨迹吗？ | 强化学习优化 Agent |  |
| `Q30` | 奖励分数具体如何更新模型参数？ | 强化学习优化 Agent |  |
| `Q31` | 采样四条轨迹，是不是把一个全局最优解变成了四个局部最优解？ | 强化学习优化 Agent |  |
| `Q32` | 强化学习项目最大的难点是什么？ | 项目难点与解决过程 |  |

### EXP-011｜字节 Agent／后端开发（1h20min）（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | 系统的分层并发控制是怎么实现的？ | 简历名词具体怎么实现（细到字段/协议）；并发度控制 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q02` | 如何使用信号量控制整个任务生命周期的并发量？ | 并发度控制 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q03` | 为什么选择信号量进行并发控制？ | 并发度控制；技术选型 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q04` | 为什么控制整条任务链路的并发，而不是只控制某一个执行环节？ | 并发度控制；技术选型 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q05` | BGE 向量检索和 BM25 关键词检索分别负责什么？ | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q06` | 为什么同时使用向量检索和关键词检索？ | 混合检索；技术选型 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q07` | 两路检索结果如何融合？ | 混合检索 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| `Q08` | 什么是幂等键？它解决什么问题？ | 接口幂等 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id |
| `Q09` | 活动任务唯一索引解决什么问题？ | 接口幂等 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id |
| `Q10` | 活动任务唯一索引和幂等键有什么区别？ | 接口幂等 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id |
| `Q11` | 为什么不能直接使用唯一索引代替幂等键？ | 接口幂等 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id |
| `Q12` | 请求级幂等和会话级并发控制有什么区别？ | 接口幂等；并发度控制 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id；SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| `Q13` | 如何通过数据库行锁、租约和心跳管理任务执行权？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q14` | Worker 在工程中具体是什么形式，是线程、协程还是独立进程？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q15` | 多个 Worker 如何竞争并获取任务的执行权？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q16` | 多个 Worker 如何分别持有数据库行锁？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q17` | 既然不同 Worker 处理不同数据行，为什么还需要加锁？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q18` | Worker 获取任务锁失败后如何处理？ | 多 Worker 抢任务 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q19` | 为什么不提前对任务进行哈希分片或路由，而是让多个 Worker 抢任务？ | 多 Worker 抢任务；技术选型 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| `Q20` | 什么是数据库事务？ | 事务 ACID 及实现（undo/redo/锁/MVCC） |  |
| `Q21` | 数据库事务的 ACID 四个特性分别是什么？ | 事务 ACID 及实现（undo/redo/锁/MVCC） |  |
| `Q22` | 数据库通过什么机制实现事务的 ACID 特性？ | 事务 ACID 及实现（undo/redo/锁/MVCC） |  |
| `Q23` | 你了解哪些数据库锁？ | MySQL 锁 | SH：关注按 id 顺序加锁防死锁；大 V 的 user_stat 行锁热点 |
| `Q24` | 行锁、页锁和表锁有什么区别？ | MySQL 锁 | SH：关注按 id 顺序加锁防死锁；大 V 的 user_stat 行锁热点 |
| `Q25` | 共享锁和排他锁有什么区别？ | MySQL 锁 | SH：关注按 id 顺序加锁防死锁；大 V 的 user_stat 行锁热点 |
| `Q26` | 乐观锁和悲观锁有什么区别？ | 数据库乐观锁 vs 悲观锁（版本号/CAS） | SH：点赞用事件时间挡旧消息（LWW） |
| `Q27` | MySQL 索引的物理结构和逻辑结构是什么？ | 索引底层 |  |
| `Q28` | B+ 树索引有什么特点？ | 索引底层 |  |
| `Q29` | 二级索引的叶子节点保存的是什么？ | 聚簇索引 / 二级索引 / 回表 / 覆盖索引 |  |
| `Q30` | 为什么使用 Redis Stream 保存和回放任务进度？ | Redis Stream vs Pub/Sub、进度回放；技术选型 |  |
| `Q31` | Redis Stream 如何通过消息 ID 或游标实现进度回放？ | Redis Stream vs Pub/Sub、进度回放 |  |
| `Q32` | Redis Stream 和 Redis Pub/Sub 有什么区别？ | Redis Stream vs Pub/Sub、进度回放 |  |
| `Q33` | 为什么这个场景不使用 Redis Pub/Sub？ | Redis Stream vs Pub/Sub、进度回放 |  |
| `Q34` | 客户端中断并重新连接后，如何获取中间遗漏的消息？ | 推送/流式断线续传与补发 |  |
| `Q35` | SSE 和 WebSocket 有什么区别？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |
| `Q36` | SSE 的数据传输方向是什么？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |
| `Q37` | 主 Agent 和子 Agent 分别负责什么？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q38` | 多个 Agent 之间如何传递上下文和执行结果？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q39` | 多个 Agent 之间使用什么通信协议或调用机制？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q40` | 不使用多 Agent 架构，单 Agent 能不能实现相同功能？ | 多 Agent | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q41` | 为什么选择多 Agent 架构？ | 多 Agent；技术选型 | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |
| `Q42` | 工具调用失败时如何处理？ | 工具调用可靠性 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| `Q43` | 如果 Agent 选择了错误的工具，应该如何处理？ | 工具调用机制 | PL：Tool Registry 声明副作用/外传/可重试/超时，参数 Pydantic 校验，错误回给模型 |
| `Q44` | 工具调用没有报异常，但实际调用错误，系统如何发现？ | 工具调用可靠性 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| `Q45` | 如何记录和观测 Agent 的工具调用过程？ | Agent 链路追踪与可观测性 | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |

### EXP-012｜Go 后端一面与二面（未注明）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | 讲一个你觉得最有技术含量的项目，重点说你负责哪块 | 项目 / 实习介绍；个人职责、独立/协作、项目真实性 |  |
| `Q17` | 挑你项目里最复杂的一个模块，说清楚技术选型和踩坑 | 项目难点与解决过程；技术选型 |  |
| `Q18` | 项目里怎么做限流的，令牌桶和漏桶区别，分布式限流怎么落地 | 限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流） |  |
| `Q27` | 你做过敏感系统（支付/风控类）的稳定性设计么，怎么防资损和误杀 | 稳定性设计 |  |

### EXP-013｜字节客户端开发二面（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q01` | 实习期间，为什么团队会让你负责团队开发工具的建设？尤其你当时还是一名实习生？ | 个人职责、独立/协作、项目真实性 |  |
| `Q02` | 项目实施过程中有没有遇到什么技术难点？是如何解决的？ | 项目难点与解决过程 |  |
| `Q03` | 你的项目为什么使用 WebSocket，而不直接使用 TCP？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍；技术选型 |  |
| `Q04` | TCP 不也有重传、保活和连接管理等机制吗？为什么没有考虑直接使用 TCP？ | WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍 |  |

### EXP-014｜字节秋招后端一面（字节）

| 题号 | 原题 | 知识点 | 接回我的项目 |
|---|---|---|---|
| `Q02` | 实习介绍 | 项目 / 实习介绍 |  |
| `Q03` | 详细描述实习中解决的最关键的问题和难点 | 项目难点与解决过程 |  |
| `Q10` | 实习相关 | 项目 / 实习介绍 |  |
| `Q13` | 项目相关 | 项目 / 实习介绍 |  |
| `Q14` | 描述项目中解决的你觉得困难或复杂的问题 | 项目难点与解决过程 |  |
| `Q15` | 说出一次 RAG 请求从输入到输出的完整路径 | RAG 全链路 | PL（计划中，V2）：入库→双路检索→RRF→带引用回答 |
| `Q16` | 查询改写和召回都解决了什么问题？融合和重排呢？ | 召回优化；Rerank 重排 | PL（计划中）：还没做，只讲设计；PL（计划中，V2）：可选 rerank |

## 四、项目相关知识点 → 可以接回的项目

面试官从八股追到"你项目里怎么做的"时用。依据 2026-12-25 的简历项目（StreamHub、Polaris）；数字和实现细节以代码与 `projects/` 里的复盘为准。

| 知识点 | 接回我的项目 |
|---|---|
| 混合检索：BM25 + 向量、RRF 融合、权重 | PL（计划中，V2）：jieba + ts_rank_cd 关键词与 pgvector 双路 RRF |
| 召回优化：查询改写、元数据过滤、阈值拒答 | PL（计划中）：还没做，只讲设计 |
| Rerank 重排：为什么需要、怎么做 | PL（计划中，V2）：可选 rerank |
| RAG 文档切块：chunk 大小、父子块、重叠、语义完整 | PL（计划中，V2）：讲义入库分块 |
| RAG 全链路：解决什么问题、一次请求从输入到输出 | PL（计划中，V2）：入库→双路检索→RRF→带引用回答 |
| RAG 检索评测：Hit@K、Recall、MRR、评测集代表性 | PL（计划中，E1）：60 题 Recall@5 / MRR，三组对照，没跑不报数 |
| RAG 回答错误排查：召回 vs 生成 | PL（计划中）：引用校验（cite_check） |
| 工具调用机制：谁决定、并行/串行、选错工具、工具多时准确率 | PL：Tool Registry 声明副作用/外传/可重试/超时，参数 Pydantic 校验，错误回给模型 |
| 工具调用可靠性：失败、超时、重试、重复执行、多写操作 | PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测 |
| MCP / Skill / Function Call / A2A / Workflow 的区别与选型 | PL（计划中，V2）：MCP stdio 客户端、SKILL.md 渐进加载 |
| Agent 中断恢复：重启、断网、取消、状态持久化 | PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型 |
| Agent 评测：指标、评测集、LLM Judge、回归验证 | PL（计划中，E1–E4）：没跑不报数 |
| Agent 链路追踪与可观测性：字段、存储、索引 | PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID |
| 异步/定时任务宕机恢复、续跑、防重 | PL：单 Worker 启动恢复；SH：视频状态机 + next_dispatch_at 扫描重投 |
| 多 Worker 抢任务：行锁、租约、心跳 | SH：转码 lease_token 条件更新认领；PL：advisory lock + epoch 防双 worker |
| 接口幂等：幂等键、唯一索引、请求级 vs 会话级 | SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id |
| 消息不丢 / 可靠投递 | SH：Outbox（关注）/ 状态扫描重发（上传）/ 补偿表 + 对账（点赞），acks=all + 幂等生产者 |
| 延迟消息 / 死信队列 / 消费失败重试 | SH：没有延迟消息，消费失败重试 3 次后进 DLQ |
| 超时重试、退避、结果未知的恢复 | PL：网关错误分类 + 全抖动退避，最多 3 次；SH：补偿表重发 |
| 缓存与数据库一致性：更新顺序、删除失败补偿 | SH：先写库再删缓存，提交后删 + 500 ms 延迟双删 + Pub/Sub 删本地缓存 |
| 何时引入 Redis、缓存与数据库职责边界 | SH：两级缓存、点赞分片 Set、关注流 ZSet 收件箱 |
| 深分页优化与游标分页 | SH：所有列表用复合游标（发布时间:id），不用 OFFSET |
| MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁 | SH：关注按 id 顺序加锁防死锁；大 V 的 user_stat 行锁热点 |
| 数据库乐观锁 vs 悲观锁（版本号/CAS） | SH：点赞用事件时间挡旧消息（LWW） |
| 并发度控制：信号量、会话内串行/会话间并行、异步调度器 | SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore |
| 线程池：参数、提交流程、队列、拒绝策略、调优 | SH：推荐召回线程池，关注池 +500 ms 时 p50 43.2 ms vs 无降级 521 ms |
| 项目里的并发、一致性、幂等怎么保证 | SH：点赞 kill -9 消费者 + 停 Kafka 后 Redis 与 MySQL 一致 |
| 指标口径、基线、测试条件 | SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：只有测试数字，没有评测 |
| Agent 记忆：短期/长期分层、存储、抽取、冲突、召回 | PL（计划中，V3）：三层记忆，先归档再压缩 |
| 多 Agent：必要性、分工、通信、上下文传递 | PL（计划中，V4）：LangGraph Supervisor-Researcher，Send 并行 |

