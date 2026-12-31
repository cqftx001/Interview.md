import json,re,sys,collections
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=os.path.join(ROOT,'tools','.build')
MAP=os.path.join(ROOT,'tools','map')
items=json.load(open(f'{W}/items.json')); qb=json.load(open(f'{W}/qb.json'))
for q in qb: q['tier']='QB'
alli={x['id']:x for x in items}
for q in qb: alli[q['id']]=q
M=json.load(open(f'{W}/M.json'))['M']
TOP={}
for l in open(f'{MAP}/topics.tsv',encoding='utf-8'):
    k,n,e=l.rstrip('\n').split('\t'); TOP[k]={'name':n,'en':e}
EXPCO={'001':'未注明','002':'未注明','003':'字节','004':'未注明','005':'腾讯','006':'字节','007':'字节','008':'字节','009':'字节','010':'未注明','011':'字节','012':'未注明','013':'字节','014':'字节','015':'字节'}
EXPTITLE={'001':'Java 后端 + Agent 项目','002':'AI Agent 记忆与检索项目深挖','003':'字节后端日常实习二面（10.13）','004':'Agent oncall／知识库 + 本地生活后端','005':'腾讯 IEG 后端一面','006':'字节后端—国际交易与广告（10.9）','007':'字节日常后端一面（45min）','008':'字节 TikTok 内容安全平台后端一面','009':'字节中国交易与广告后端','010':'SupplierLens／WebShop Agent 项目面经','011':'字节 Agent／后端开发（1h20min）','012':'Go 后端一面与二面','013':'字节客户端开发二面','014':'字节秋招后端一面','015':'字节 Agent 开发一面（12.21）'}
def text(x): return re.sub(r'\s+',' ',(x.get('q') or x.get('title') or '')).strip().replace('|','\\|')
# 原题里"围绕候选人自己项目"的题（含不带 PJ 标签的项目技术追问）
CTX={'001':range(1,9),'002':range(2,24),'003':range(1,6),'004':list(range(2,24)),'006':range(21,27),'007':list(range(2,26)),'008':range(1,8),'009':list(range(2,18)),'010':list(range(1,6))+list(range(27,33)),'011':range(1,46),'012':[2,17,18,27],'013':range(1,5),'014':[2,3,10,13,14,15,16]}
def isctx(i):
    m=re.match(r'EXP-(\d{3})-Q(\d+)',i)
    return bool(m) and m.group(1) in CTX and int(m.group(2)) in CTX[m.group(1)]
GROUPS=[('项目拷打：介绍、职责、真实性、动机、落地','Project grilling: intro, ownership, authenticity, motivation, production use',['PJ-intro','PJ-role','PJ-why','PJ-landing']),
('实现细节：名词怎么实现、整体链路、数据与表设计、中间件作用','Implementation details: how it works, request flow, data model, middleware',['PJ-impl','PJ-arch','PJ-data','PJ-middleware']),
('技术选型：为什么选 A 不选 B','Technology choices: why A over B',['PJ-choice']),
('难点：最难的问题与解决过程','Hardest problems and how you solved them',['PJ-difficulty']),
('指标与评测：口径、基线、测试条件','Metrics: definitions, baselines, test conditions',['PJ-metrics']),
('异常兜底、一致性与测试','Failure handling, consistency and testing',['PJ-fallback','PJ-consistency','PJ-test']),
('改进与扩展：优化点、重做怎么改、场景扩展','Improvements: what you would change, how the design extends',['PJ-improve','PJ-scene-extend'])]
# 知识点 -> 可以接回的项目（2026-12-25 起：SH = StreamHub，PL = Polaris；2026-12-29 起 Polaris 已全部完成）
HOOK={
'AG-hybrid':'PL：jieba + ts_rank 关键词与 pgvector 双路各取 20，RRF k=60；E1 命中@5 关键词 87.5% / 向量 97.5% / 混合 100%（40 题）','AG-recall-opt':'PL：查询改写、本地精排、父子块已做但默认关（POLARIS_RAG），E1 测不出作用；向量不可用退回关键词并标 complete=false','AG-rerank':'PL：本地精排对 RRF 前 20 打分（权重是配置值），默认关；E1 回放命中@5 不变、首位差别不显著；记忆召回的 MMR 是去冗余','AG-chunk':'PL：不跨标题和页，约 1000 字、重叠 120，代码表格保持完整','AG-rag-pipeline':'PL：独立进程解析 → 分块 → 双路检索 → RRF → 服务端校验引用','AG-rag-eval':'PL：E1 测试集 40 题，命中@k、MRR、答对、引用正确，三组只差检索方式，每题一次、模型评分','AG-rag-debug':'PL：引用对照执行日志校验，研究图 cite_check 核对原文；E1 发现空片段排第一并修复',
'AG-tool':'PL：Tool Registry 声明副作用/外传/可重试/超时，参数 Pydantic 校验，错误回给模型','AG-tool-reliability':'PL：有副作用且不可重试的超时返回 outcome_unknown → NEEDS_ATTENTION；连续相同调用检测','AG-mcp-skill':'PL：自写 MCP Host 加载 4 个 stdio server，锁文件固定工具描述；SKILL.md 三级加载','AG-recovery':'PL：模型响应与 PENDING 调用同事务写执行日志，启动恢复不重复调用模型','AG-eval':'PL：E1–E4 报告由存下的结果生成，CI 检查没被手改；每题一次、模型评分、没有人工复核','AG-observability':'PL：OTel trace（trace id = run_id）+ JSON 日志，不含消息内容；SH：Prometheus + Grafana、请求 ID',
'DS-async-recovery':'PL：执行日志续跑，单进程重启扫描或多 Worker 租约到期接管；SH：视频状态机 + next_dispatch_at 扫描重投','DS-task-claim':'SH：转码 lease_token 条件更新认领；PL：多 Worker 用 SKIP LOCKED + run 租约 + epoch，单进程用 advisory lock','DS-idempotent':'SH：点赞状态真翻转才改计数；PL：Idempotency-Key、UUIDv5 invocation_id','DS-mq-reliable':'SH：Outbox（关注）/ 状态扫描重发（上传）/ 补偿表 + 对账（点赞），acks=all + 幂等生产者','DS-mq-delay':'SH：没有延迟消息，消费失败重试 3 次后进 DLQ','DS-retry':'PL：网关错误分类 + 全抖动退避，最多 3 次；SH：补偿表重发','RD-consistency':'SH：先写库再删缓存，提交后删 + 500 ms 延迟双删 + Pub/Sub 删本地缓存','RD-why':'SH：两级缓存、点赞分片 Set、关注流 ZSet 收件箱','DB-pagination':'SH：所有列表用复合游标（发布时间:id），不用 OFFSET','DB-locks':'SH：关注按 id 顺序加锁防死锁；大 V 的 user_stat 行锁热点','DB-optimistic':'SH：点赞用事件时间挡旧消息（LWW）','CC-limit':'SH：推荐三路独立线程池（SynchronousQueue，满了返回空）、转码 Semaphore','CC-threadpool':'SH：推荐召回线程池，关注池 +500 ms 时 p50 43.2 ms vs 无降级 521 ms','PJ-consistency':'SH：点赞 kill -9 消费者 + 停 Kafka 后 Redis 与 MySQL 一致','PJ-metrics':'SH：5001 对 1、p50 43.2 vs 521.3 ms、两边一致、详情回源 0 / 1 次（单机 4 核，只做前后对比）；PL：E1–E4 数字要带题量和评分方式（见速记 0.2）','AG-memory':'PL：三层记忆，先归档再压缩，带版本的事实，遗忘不复活；E2 答对 7 → 28 → 38（40 题）','AG-multi':'PL：研究图 supervisor / researcher（Send 并行）/ writer 三种角色的独立 run，不直接通信'}
out=[];A=out.append
A('# 项目类问题汇总（project-questions）')
A('')
A('> 由 `raw/面经.md` 和 `raw/面经_*.md` 生成，生成日期 2026-12-21。只收"围绕候选人自己项目"的问题：项目拷打、技术选型、难点、改进，以及项目里的技术追问。')
A('> `EXP` 是原题原文；`WEB-BYTE`、`ML-BYTE`、`QB-BYTE`、`ML-TX`、`ML-BD` 是网页改写题，只能当题型参考，不能说成现场原话。')
A('> "接回我的项目"一列按 2026-12-25 的简历项目写（SH = StreamHub，PL = Polaris），具体实现以代码和 `projects/<项目>/00_项目考点速记.md` 为准；Polaris 到 2026-12-28 已全部完成，数字要带题量和评分方式。')
A('')
A('## 一、追问模式频率（面灵字节后端题单，按篇数）')
A('')
A('面灵把 125 篇字节后端面经里的项目追问归成了 17 类模式（`ML-BYTE-P01`～`P17`）。篇数是原文给出的数字，加上 2026-12-16 增量里同一模式的新增篇数（`ML-BYTE-U26`～`U37`）。')
A('')
A('| 模式 | 篇数 | 典型问法（原文例子） | Interview Q (EN) |')
A('|---|---:|---|---|')
EN={'P01':'Pick one project/internship and explain background, goals and what you built.','P02':'Which part did you own? Solo or team? Frontend or backend?','P03':'What exactly does this term on your résumé mean, and how is it implemented?','P04':'Why this design? Why A instead of B? What are the trade-offs?','P05':'Walk through one user request end to end.','P06':'Where is data stored, how are tables designed, how large is it?','P07':'What does the cache/thread pool/lock/MQ do in your project, and what changed?','P08':'How are your metrics defined, and what is the baseline?','P09':'How do you handle failures, conflicts and edge cases?','P10':'How did you find, diagnose and fix the bottleneck?','P11':'Is it in production with real users, or a demo?','P12':'How did you measure QPS/P99/latency, under what conditions?','P13':'How did the design evolve? Would it still work elsewhere? What would you redo?','P14':'What is the advantage over similar products or a general AI?','P15':'How do you guarantee concurrency safety, consistency and idempotency?','P16':'Where did the idea come from, and why build it?','P17':'What does your team do, and what is the internal tech stack?'}
UADD={}
for x in items:
    if x['tier']=='ML' and '-U' in x['id']:
        for r in x['ref']: UADD[r]=UADD.get(r,0)+x['n']
def pex(x):
    raw=open(os.path.join(ROOT,'raw',x['file']),encoding='utf-8').read().split('\n')[x['line']-1]
    m=re.search(r'— 例：(.*?) · 来源',raw)
    return m.group(1) if m else ''
for k in sorted(EN):
    x=alli['ML-BYTE-'+k]
    ex=''
    raw=open(os.path.join(ROOT,'raw','面经.md'),encoding='utf-8').read().split('\n')[x['line']-1]
    m=re.search(r'— 例：(.*?) · 来源',raw)
    ex=m.group(1) if m else ''
    A(f'| `{k}` {x["q"]} | {x["n"]+UADD.get("ML-BYTE-"+k,0)} | {ex} | {EN[k]} |')
A('')
ENTX={'P01':'Give an overview of your project/internship: what you built, the architecture, your role.','P02':'What was the hardest part or biggest technical challenge? Walk me through one case.','P03':'How exactly is this feature implemented (flow, auth, rules, state machine)?','P04':'Why did you design it this way, and why this technology?','P05':'Walk me through the overall architecture and call chain.','P06':'Where do your QPS/TPS and load-test numbers come from?','P07':'How is this metric defined? How did you get the X% improvement?','P08':'What are the key fields, data structures and storage?','P09':'Where does the data come from, how are results used, and what problem does it solve?','P10':'If you moved to multiple machines or real high traffic, what would break?','P11':'Tell me about your paper, research or lab project.','P12':'Which part did you build yourself? Did you do it alone? What is your role in the team?','P13':'How does your agent implement memory, tool registration and experiments?','P14':'How did you locate the bottleneck and optimize performance?','P15':'How do you handle exceptions and failures, and how do you troubleshoot in production?','P16':'How does it compare with similar products or open-source solutions?','P17':'How did you design the cache (tiers, TTL levels)?','P18':'What is the tech stack and language of the project?','P19':'How did you integrate and choose the LLM, and what data did you use?','P20':'Where did the requirement come from, and why build it?','P21':'What does your team do, and what is the development process?','P22':'How does AI improve productivity in your team or internship?','P23':'How do you use thread pools and control concurrency in the project?','P24':'What Redis/MySQL knowledge did you use in the project?'}
ENBD={'P01':'Pick one project or internship and explain the background, goals and what you built.','P02':'Why this technology or approach? What were the alternatives? Are you reinventing the wheel?','P03':'How exactly is the core mechanism implemented, down to the algorithm, fields and rules?','P04':'What was the hardest part, and how did you solve it?','P05':'What does the platform do, who are the users, and why is this module needed?','P06':'Walk me through the overall architecture and the full request flow.','P07':'What is the scale: users, QPS, data volume, resource usage?','P08':'How did you measure effect and performance: before/after, load tests, tail latency?','P09':'How did you choose and train the model in your AI project?','P10':'Is it self-study or real business, research or industry? Is it launched or open-sourced?','P11':'How do you manage sessions and state?','P12':'How exactly do you use cache, the database and concurrency in the project?','P13':'How did you verify the refactor and release, and how do you find production issues?','P14':'Which part were you personally responsible for?','P15':'Which design patterns did you use, and how is the code organized?','P16':'(Low-level project) Explain each layer of your memory pool / tcmalloc in detail.','P17':'How does it compare with mature products, and how is it deployed?','P18':'How did you adopt new technology or a new way of working?','P19':'In your agent project, how do you handle tolerance in comparison, approval expiry and feedback attribution?','P20':'How would you improve it further?'}
for co,pre,en,n in [('腾讯','ML-TX-',ENTX,69),('百度','ML-BD-',ENBD,53)]:
    A(f'### {co}：面灵{co}后端题单的项目追问模式（{n} 篇）')
    A('')
    A('| 模式 | 篇数 | 典型问法（原文例子） | Interview Q (EN) |')
    A('|---|---:|---|---|')
    for k in sorted(en):
        x=alli[pre+k]
        A(f'| `{pre[3:]}{k}` {x["q"]} | {x["n"]} | {pex(x)} | {en[k]} |')
    A('')
A('## 二、按问题类型')
A('')
A('同一类里先列原题（EXP），再列网页改写题。一道题可以同时属于几类。')
A('')
for g,en,keys in GROUPS:
    A(f'### {g}')
    A(f'*{en}*')
    A('')
    ids=[i for i,ts in M.items() if any(t in keys for t in ts) and not re.match(r'ML-\w+-[PU]\d',i) and not i.startswith('QB')]
    exp=[i for i in ids if i.startswith('EXP')]; oth=[i for i in ids if not i.startswith('EXP')]
    A('| 来源 | 问题 | 同时涉及的知识点 |')
    A('|---|---|---|')
    def key(i): return i
    for i in sorted(exp)+sorted(oth):
        co=EXPCO[i[4:7]] if i.startswith('EXP') else (alli[i].get('co','字节')+'·改写')
        other=[TOP[t]['name'].split('：')[0] for t in M[i] if not t.startswith('PJ-') and t in TOP]
        A(f'| `{i}`（{co}） | {text(alli[i])} | {"；".join(other) or "—"} |')
    A('')
A('## 三、原题里的项目追问链（按面经，保留原顺序）')
A('')
A('这些题都在问候选人自己的项目，但很多落在具体技术点上（幂等、行锁、Redis Stream、记忆、混合检索……）。看追问能走多深，按这个练。')
A('')
cur=None
for i in sorted(alli):
    if not isctx(i): continue
    s=i[4:7]
    if s!=cur:
        if cur: A('')
        cur=s
        A(f'### EXP-{s}｜{EXPTITLE[s]}（{EXPCO[s]}）')
        A('')
        A('| 题号 | 原题 | 知识点 | 接回我的项目 |')
        A('|---|---|---|---|')
    ts=M[i]
    names='；'.join(TOP[t]['name'].split('：')[0] for t in ts if t in TOP)
    hook='；'.join(dict.fromkeys(HOOK[t] for t in ts if t in HOOK)) or ''
    A(f'| `{i[8:]}` | {text(alli[i])} | {names} | {hook} |')
A('')
A('## 四、项目相关知识点 → 可以接回的项目')
A('')
A('面试官从八股追到"你项目里怎么做的"时用。依据 2026-12-25 的简历项目（StreamHub、Polaris）；数字和实现细节以代码与 `projects/` 里的复盘为准。')
A('')
A('| 知识点 | 接回我的项目 |')
A('|---|---|')
for t,h in HOOK.items():
    A(f'| {TOP[t]["name"]} | {h} |')
A('')
open(sys.argv[1]+'/index/project-questions.md','w').write('\n'.join(out)+'\n')
print(len(out))
