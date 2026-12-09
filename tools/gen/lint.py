import re,sys
sys.path.insert(0,'.')
from content import LECTURES
texts=[]
for l in LECTURES:
    texts.append((l['n'],'H',l['bridge'][0])); texts += [(l['n'],'B',b) for b in l['bridge'][1]]
    texts.append((l['n'],'SUB',l['sub'])); texts.append((l['n'],'A',l['assumption'][1]))
    for s in l['slides']:
        texts.append((l['n'],'H',s['h'])); texts += [(l['n'],'B',b) for b in s['b']]
        for c in s['concepts']: texts.append((l['n'],'C',c['title']))
    texts += [(l['n'],'S',b) for b in l['summary']]
mode=sys.argv[1]
for n,k,t in texts:
    if mode=='h' and k=='H': print(n,t)
    if mode=='long' and len(t.split())>30: print(n,k,len(t.split()),t)
    if mode=='this' and re.search(r'\b(this|that|these|those)\b',t,re.I): print(n,k,t)
    if mode=='not' and re.search(r', not\b|rather than|instead of| not a | but not',t): print(n,k,t)
    if mode=='hy':
        for w in re.findall(r"\b[A-Za-z]+-[A-Za-z-]+\b",t): print(n,w)
