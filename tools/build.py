import json,re,sys,collections,os
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=os.path.join(ROOT,'tools','.build')
MAP=os.path.join(ROOT,'tools','map')
items=json.load(open(f'{W}/items.json'))
qb=json.load(open(f'{W}/qb.json'))
for q in qb: q['tier']='QB'
alli={x['id']:x for x in items}
for q in qb: alli[q['id']]=q
TOP={}
for l in open(f'{MAP}/topics.tsv',encoding='utf-8'):
    k,n,e=l.rstrip('\n').split('\t'); TOP[k]={'name':n,'en':e}
M={}
for f in ['exp','web','ml','qb']:
    for l in open(f'{MAP}/{f}.txt'):
        i,t=l.split(); M[i]=t.split(',')
assert set(M)==set(alli), (len(M),len(alli))
CAT={'AG':'AI Agent','AL':'算法','CC':'并发','DB':'MySQL','DS':'分布式','JB':'Java基础','JVM':'JVM','NW':'网络','OS':'OS','OT':'其他','PJ':'项目','RD':'Redis','SP':'Spring'}
CATORDER=['Java基础','并发','JVM','Spring','MySQL','Redis','网络','OS','分布式','AI Agent','项目','算法','其他']
EXPCO={'001':'未注明','002':'未注明','003':'字节','004':'未注明','005':'腾讯','006':'字节','007':'字节','008':'字节','009':'字节','010':'未注明','011':'字节','012':'未注明','013':'字节','014':'字节','015':'字节'}
SPLIT={'AL-other','DS-design-other','NW-misc','OS-misc','OT-misc'}
def text(x):
    return (x.get('q') or x.get('title') or '').strip().replace('|','\\|')
def short(s,n=60):
    s=re.sub(r'\s+',' ',s); return s if len(s)<=n else s[:n]+'…'
# expand split topics
for i,ts in M.items():
    nt=[]
    for t in ts:
        if t in SPLIT:
            k=f'{t}:{i}'
            TOP[k]={'name':short(text(alli[i]),40),'en':'','parent':t}
            nt.append(k)
        else: nt.append(t)
    M[i]=nt
def cat(k): return CAT[k.split('-')[0]]
S=collections.defaultdict(lambda:{'exp_src':set(),'exp_items':[],'web_src':set(),'web_items':[],'ml':0,'ml_items':[],'qb_items':[],'co':collections.Counter(),'mlco':collections.Counter()})
def src(i):
    m=re.match(r'(EXP-\d{3}|WEB-BYTE-\d{3})',i); return m.group(1) if m else None
for i,ts in M.items():
    x=alli[i]
    for t in ts:
        s=S[t]
        if x['tier']=='EXP':
            s['exp_src'].add(src(i)); s['exp_items'].append(i)
        elif x['tier']=='WEB':
            s['web_src'].add(src(i)); s['web_items'].append(i)
        elif x['tier']=='ML':
            s['ml']+=x['n']; s['mlco'][x['co']]+=x['n']; s['ml_items'].append(i)
        else:
            s['ml']+=x['n']; s['mlco']['字节']+=x['n']; s['qb_items'].append(i)
for t,s in S.items():
    for e in s['exp_src']: s['co'][EXPCO[e[4:]]]+=1
    bz=len(s['web_src'])+s['mlco']['字节']
    s['total']=len(s['exp_src'])+len(s['web_src'])+s['ml']
    s['byte_web_ml']=bz
    cos=set(k for k in s['co'])
    if bz: cos.add('字节')
    for c in ('腾讯','百度'):
        if s['mlco'][c]: cos.add(c)
    s['cos']=cos
    s['ncos']=len([c for c in cos if c!='未注明'])
def cos_str(s):
    parts=[]
    b=s['co'].get('字节',0)
    if b or s['byte_web_ml']:
        sub=[]
        if b: sub.append(f'原题{b}')
        if s['web_src']: sub.append(f'网页{len(s["web_src"])}')
        if s['mlco']['字节']: sub.append(f'面灵{s["mlco"]["字节"]}')
        parts.append('字节（'+'/'.join(sub)+'）')
    if s['co'].get('腾讯') or s['mlco']['腾讯']:
        sub=[]
        if s['co'].get('腾讯'): sub.append(f'原题{s["co"]["腾讯"]}')
        if s['mlco']['腾讯']: sub.append(f'面灵{s["mlco"]["腾讯"]}')
        parts.append('腾讯（'+'/'.join(sub)+'）')
    if s['mlco']['百度']: parts.append(f'百度（面灵{s["mlco"]["百度"]}）')
    if s['co'].get('未注明'): parts.append(f'未注明（原题{s["co"]["未注明"]}）')
    return '、'.join(parts)
def keyf(t):
    s=S[t]; return (-s['total'],-s['ncos'],-len(s['exp_src']),t)
ranked=sorted(S,key=keyf)
json.dump({t:{'total':S[t]['total'],'exp':len(S[t]['exp_src']),'web':len(S[t]['web_src']),'ml':S[t]['ml'],'cat':cat(t),'name':TOP[t]['name']} for t in S},open(f'{W}/stats.json','w'),ensure_ascii=False,indent=0)
def anchor(t): return t.lower().replace(':','-')
def name(t): return TOP[t]['name']
STATUS='⬜ 未开始'
OUT=sys.argv[1]
# 重新生成时保留已手动更新的状态
OLD={}
_p=os.path.join(OUT,'index','topics.md')
if os.path.exists(_p):
    for _l in open(_p,encoding='utf-8'):
        _m=re.search(r'topics-detail\.md#([^)]+)\).*\|\s*([^|]+?)\s*\|\s*$',_l)
        if _m and _m.group(2)[:1] in "⬜🟡✅🔁": OLD[_m.group(1)]=_m.group(2)  # 后出现的"按分类清单"为准
def st(t): return OLD.get(anchor(t),STATUS)
os.makedirs(OUT+'/index',exist_ok=True)
nexp=sum(1 for x in alli.values() if x['tier']=='EXP');nweb=sum(1 for x in alli.values() if x['tier']=='WEB')
nml=sum(1 for x in alli.values() if x['tier']=='ML');nqb=len(qb)
def nmlc(c,u=False): return sum(1 for x in alli.values() if x['tier']=='ML' and x['co']==c and ('-U' in x['id'])==u)
L=[]
A=L.append
A('# 知识点索引（topics）')
A('')
A('> 由 `raw/面经.md`（v12，2026-12-11）、`raw/面经_2026-12.md`（面灵腾讯/百度后端题单 + 字节增量，2026-12-16）和 `raw/面经_2026-12-21.md`（字节 Agent 开发一面原题）生成，生成日期 2026-12-21。面经负责回答"考什么、考多少次"。')
A('> 每个知识点的全部原始问法、来源 ID 和中英对照问法见 [topics-detail.md](topics-detail.md)。')
A('')
A('## 统计口径（只数原文实际出现的次数，不估算）')
A('')
A(f'原文里共有 4 层题目，口径不同，所以分列统计：')
A('')
A('| 列名 | 数什么 | 原文范围 |')
A('|---|---|---|')
A(f'| 原题场次 | 有几套原始面经问到这个知识点（同一套里问多次只算 1） | `EXP-001`～`EXP-015`，15 套，{nexp} 条原题 |')
A(f'| 网页篇数 | 有几篇网页面经提要问到这个知识点 | `WEB-BYTE-001`～`187`，187 篇，{nweb} 条改写题 |')
A(f'| 面灵题次 | 面灵各公司后端题单里，归到这个知识点的各题"篇数"之和 | 字节：`ML-BYTE` {nmlc("字节")} 条 + 已并入 `QB-BYTE` 主题的 {sum(1 for q in qb if q["n"])} 条 + 12-16 增量 `ML-BYTE-U` {nmlc("字节",True)} 条（只计本次新增篇数）；腾讯：`ML-TX` {nmlc("腾讯")} 条；百度：`ML-BD` {nmlc("百度")} 条 |')
A('| 合计 | 上面三列相加，用于排序 | |')
A('')
A('需要知道的边界：')
A('- 网页提要和面灵题单都来自面灵网站，同一篇面经可能同时出现在两批里，所以"合计"对字节题可能有重复，偏高。')
A('- `ML-BYTE-U` 是 12-16 字节增量里"已有题又出现了"的记录，篇数只记这次新增的部分，和原条目相加就是累计篇数，不会重复计。')
A('- 腾讯题单 69 篇、百度题单 53 篇，各公司题单内部已去重；面灵上转载同一篇的少数情况可能让个别题篇数差 1。')
A('- 面灵题次是"题的出现篇数之和"：同一篇面经在同一知识点下问了两道题，会算 2。')
A('- `QB-BYTE` 表里的"考察次数（跨公司）"是平台统计，不是本库原文出现次数，没有计入，只在 topics-detail.md 里作参考。')
A('- 涉及公司：网页提要和 `ML-BYTE`/`QB-BYTE` 是字节，`ML-TX` 是腾讯，`ML-BD` 是百度；原题里 EXP-005 是腾讯，EXP-001/002/004/010/012 原文没写公司，记为"未注明"，不做推断。')
A('- 排序：合计 → 涉及公司数（不含未注明）→ 原题场次。')
A('- 一道题同时考两个知识点时，两个知识点都计 1 次。')
A('')
A('状态：⬜ 未开始　🟡 学习中　✅ 已掌握　🔁 需复习（错题本里出现过）')
A('')
A('## 分类汇总')
A('')
A('| 分类 | 知识点数 | 合计次数 | 原题场次之和 | 最高频知识点 |')
A('|---|---:|---:|---:|---|')
for c in CATORDER:
    ts=[t for t in ranked if cat(t)==c]
    if not ts: continue
    A(f'| [{c}](#{c.lower().replace(" ","-")}) | {len(ts)} | {sum(S[t]["total"] for t in ts)} | {sum(len(S[t]["exp_src"]) for t in ts)} | {name(ts[0])}（{S[ts[0]]["total"]}） |')
A('')
A('## 总榜 Top 60（不含"项目"和"其他"分类，二者另见下方）')
A('')
A('| # | 知识点 | 分类 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |')
A('|---:|---|---|---:|---:|---:|---:|---|---|')
r=0
for t in ranked:
    if cat(t) in ('项目','其他'): continue
    r+=1
    if r>60: break
    s=S[t]
    A(f'| {r} | [{name(t)}](topics-detail.md#{anchor(t)}) | {cat(t)} | {s["total"]} | {len(s["exp_src"])} | {len(s["web_src"])} | {s["ml"]} | {cos_str(s)} | {st(t)} |')
A('')
A('## 按分类的完整清单')
A('')
for c in CATORDER:
    ts=[t for t in ranked if cat(t)==c]
    A(f'### {c}')
    A('')
    A('| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |')
    A('|---:|---|---:|---:|---:|---:|---|---|')
    for j,t in enumerate(ts,1):
        s=S[t]
        A(f'| {j} | [{name(t)}](topics-detail.md#{anchor(t)}) | {s["total"]} | {len(s["exp_src"])} | {len(s["web_src"])} | {s["ml"]} | {cos_str(s)} | {st(t)} |')
    A('')
A('## 按公司看')
A('')
A('字节的数据量远大于其他公司，下面分开列，方便看非字节面经问了什么。')
A('')
for co,lab in [('腾讯','腾讯：面灵腾讯后端题单（69 篇），面灵题次前 40'),('百度','百度：面灵百度后端题单（53 篇），面灵题次前 40')]:
    A(f'### {lab}')
    A('')
    ts=[t for t in ranked if S[t]['mlco'][co] and cat(t)!='其他']
    ts.sort(key=lambda t:(-S[t]['mlco'][co],keyf(t)))
    A(f'| # | 知识点 | 分类 | {co}面灵题次 | 全库合计 | 状态 |')
    A('|---:|---|---|---:|---:|---|')
    for j,t in enumerate(ts[:40],1):
        A(f'| {j} | [{name(t)}](topics-detail.md#{anchor(t)}) | {cat(t)} | {S[t]["mlco"][co]} | {S[t]["total"]} | {st(t)} |')
    A('')
for co,lab in [('腾讯','腾讯（EXP-005，腾讯 IEG 后端一面，22 题）'),('未注明','公司未注明（EXP-001/002/004/010/012，共 149 题）')]:
    A(f'### {lab}')
    A('')
    ts=[t for t in ranked if S[t]['co'].get(co)]
    ts.sort(key=lambda t:(-S[t]['co'][co],keyf(t)))
    A('| 知识点 | 分类 | 该公司原题场次 | 全库合计 |')
    A('|---|---|---:|---:|')
    for t in ts:
        A(f'| [{name(t)}](topics-detail.md#{anchor(t)}) | {cat(t)} | {S[t]["co"][co]} | {S[t]["total"]} |')
    A('')
A('### 字节：原题场次 ≥ 2 的知识点')
A('')
A('字节原题共 9 套（EXP-003/006/007/008/009/011/013/014/015）。')
A('')
A('| 知识点 | 分类 | 字节原题场次 | 网页篇数 | 面灵题次 |')
A('|---|---|---:|---:|---:|')
ts=[t for t in ranked if S[t]['co'].get('字节',0)>=2]
ts.sort(key=lambda t:(-S[t]['co']['字节'],keyf(t)))
for t in ts:
    s=S[t]; A(f'| [{name(t)}](topics-detail.md#{anchor(t)}) | {cat(t)} | {s["co"]["字节"]} | {len(s["web_src"])} | {s["ml"]} |')
A('')
open(OUT+'/index/topics.md','w').write('\n'.join(L)+'\n')
# detail
D=[]; A=D.append
A('# 知识点明细（topics-detail）')
A('')
A('> 每个知识点合并了哪些原始问法。`EXP` 为原题原文；`WEB-BYTE`、`ML-BYTE`、`QB-BYTE`、`ML-TX`、`ML-BD` 为网页改写题（不是逐字原题，不能当真实追问）。原文在 `raw/面经.md` 和 `raw/面经_*.md`，可按 ID 搜索。')
A('> 代表问法的英文是为面试练习写的对照翻译，不是原文。')
A('')
for c in CATORDER:
    ts=[t for t in ranked if cat(t)==c]
    A(f'## {c}')
    A('')
    for t in ts:
        s=S[t]
        A(f'<a id="{anchor(t)}"></a>')
        A(f'### {name(t)}')
        A('')
        A(f'- 合计 {s["total"]}｜原题场次 {len(s["exp_src"])}｜网页篇数 {len(s["web_src"])}｜面灵题次 {s["ml"]}｜涉及公司：{cos_str(s)}')
        if TOP[t].get('en'):
            A(f'- 代表问法：{TOP[t]["name"]}')
            A(f'- Interview Q (EN)：{TOP[t]["en"]}')
        A('- 原始问法：')
        for i in s['exp_items']:
            A(f'  - `{i}`（{EXPCO[i[4:7]]}）{text(alli[i])}')
        for i in s['web_items']:
            A(f'  - `{i}`（字节·改写）{text(alli[i])}')
        for i in s['ml_items']:
            x=alli[i]
            if '-U' in i:
                A(f'  - `{i}`（{x["co"]}·改写，12-16 新增 {x["n"]} 篇，累计 {x["total"]} 篇，对应 {"、".join("`"+r+"`" for r in x["ref"])}）{text(x)}')
            else:
                A(f'  - `{i}`（{x["co"]}·改写，{x["n"]} 篇，最近 {x["recent"]}）{text(x)}')
        for i in s['qb_items']:
            q=alli[i]
            A(f'  - `{i}`（字节·改写，面灵 {q["n"]} 篇；平台跨公司考察 {q["plat"]} 次，仅供参考）{q["q"]}')
        A('')
open(OUT+'/index/topics-detail.md','w').write('\n'.join(D)+'\n')
json.dump({'M':M},open(f'{W}/M.json','w'))
print('topics',len(S))
for t in ranked[:40]: print(S[t]['total'],len(S[t]['exp_src']),len(S[t]['web_src']),S[t]['ml'],t,name(t))
