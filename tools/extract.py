import re,sys,json,collections
# 用法：extract.py 输出.json 原始文件1 [原始文件2 ...]
out=sys.argv[1]; srcs=sys.argv[2:]
items=[]
CO={'BYTE':'字节','TX':'腾讯','BD':'百度'}
for src in srcs:
    fn=src.split('/')[-1]
    lines=open(src,encoding='utf-8').read().split('\n')
    cur=None
    def push():
        if cur: items.append(cur)
    for i,l in enumerate(lines):
        m=re.match(r'^### (EXP-\d{3}-Q\d+)｜(.*)$',l)
        if m:
            push(); cur={'id':m.group(1),'tier':'EXP','title':m.group(2),'q':None,'file':fn,'line':i+1}; continue
        if cur and cur['tier']=='EXP' and cur['q'] is None:
            m=re.match(r'^- `raw_question`: (.*)$',l)
            if m: cur['q']=m.group(1)
        if l.startswith('### ') or l.startswith('## ') or l.startswith('# '):
            if cur and cur['tier']=='EXP' and not l.startswith('### EXP'):
                push(); cur=None
        m=re.match(r'^\s+- `(WEB-BYTE-\d{3}-Q\d+)`：(.*)$',l)
        if m:
            push(); cur=None; items.append({'id':m.group(1),'tier':'WEB','title':'','q':m.group(2),'file':fn,'line':i+1}); continue
        m=re.match(r'^- \*\*(ML-(BYTE|TX|BD)-[QP]\d+)\*\*｜\[([^\]]*)\] (.*?) 〔(\d+) 篇｜最近 ([0-9-]+)',l)
        if m:
            push(); cur=None; items.append({'id':m.group(1),'tier':'ML','co':CO[m.group(2)],'title':m.group(3),'q':m.group(4),'n':int(m.group(5)),'recent':m.group(6),'file':fn,'line':i+1}); continue
        # 已有题的新增出现：n 记本次新增篇数
        m=re.match(r'^- \*\*(ML-(BYTE|TX|BD)-U\d+)\*\*｜\[([^\]]*)\] (.*?) → 对应 (.*?) 〔本次 \+(\d+) 篇（累计 (\d+) 篇）｜最近 ([0-9-]+)',l)
        if m:
            push(); cur=None
            items.append({'id':m.group(1),'tier':'ML','co':CO[m.group(2)],'title':m.group(3),'q':m.group(4),'n':int(m.group(6)),'total':int(m.group(7)),'recent':m.group(8),'ref':re.findall(r'`([^`]+)`',m.group(5)),'file':fn,'line':i+1}); continue
    push()
json.dump(items,open(out,'w'),ensure_ascii=False,indent=0)
print(collections.Counter((x['tier'],x.get('co','')) for x in items), len(items))
print([x['id'] for x in items if x['tier']=='EXP' and not x['q']][:50])
