import re,sys,json
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[]
for i,l in enumerate(L):
    if l.startswith('| QB-BYTE-'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        m=re.match(r'(\d+) 篇｜(\S+?)（',c[8]) if len(c)>8 else None
        out.append({'id':c[0],'cat':c[1],'q':c[2],'plat':int(c[3]),'recent':c[4],'rel':c[7],'n':int(m.group(1)) if m else 0,'line':i+1})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
for o in out: print(o['id'][8:],o['plat'],o['n'],o['cat'],'|',o['q'][:55],'|',o['rel'][:60])
print(len(out), sum(1 for o in out if o['n']))
