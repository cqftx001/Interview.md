import re,sys,json
src=sys.argv[1]
lines=open(src,encoding='utf-8').read().split('\n')
items=[]
cur=None
def push():
    if cur: items.append(cur)
for i,l in enumerate(lines):
    m=re.match(r'^### (EXP-\d{3}-Q\d+)｜(.*)$',l)
    if m:
        push(); cur={'id':m.group(1),'tier':'EXP','title':m.group(2),'q':None,'line':i+1}; continue
    if cur and cur['tier']=='EXP' and cur['q'] is None:
        m=re.match(r'^- `raw_question`: (.*)$',l)
        if m: cur['q']=m.group(1)
    if l.startswith('### ') or l.startswith('## ') or l.startswith('# '):
        if cur and cur['tier']=='EXP' and not l.startswith('### EXP'):
            push(); cur=None
    m=re.match(r'^\s+- `(WEB-BYTE-\d{3}-Q\d+)`：(.*)$',l)
    if m:
        push(); cur=None; items.append({'id':m.group(1),'tier':'WEB','title':'','q':m.group(2),'line':i+1}); continue
    m=re.match(r'^- \*\*(ML-BYTE-[QP]\d+)\*\*｜\[([^\]]*)\] (.*?) 〔(\d+) 篇｜最近 ([0-9-]+)',l)
    if m:
        push(); cur=None; items.append({'id':m.group(1),'tier':'ML','title':m.group(2),'q':m.group(3),'n':int(m.group(4)),'recent':m.group(5),'line':i+1}); continue
push()
json.dump(items,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter(x['tier'] for x in items), len(items))
print([x['id'] for x in items if x['tier']=='EXP' and not x['q']][:50])
