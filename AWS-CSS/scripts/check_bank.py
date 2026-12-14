"""Check bank files written so far (any size). Usage: python3 -I scripts/check_bank.py AWS-CSS_DIR"""
import sys,re,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); import build
C=build.C; err=[]; allq=[]
for k in range(6):
    if not (C/f'bank/d{k+1}.txt').exists(): continue
    try: qs=build.load(k)
    except AssertionError as a: print('FORMAT',a); continue
    allq+=qs; need=build.NT*build.PER[k]
    multi=sum(len(q['right'])>1 for q in qs)
    print(f"d{k+1}: {len(qs)}/{need}  multi-select {multi}  skills {dict(sorted(collections.Counter(q['skill'][:3] for q in qs).items()))}")
    for q in qs:
        o=q['right']+q['wrong']
        if len({x.lower().strip() for x in o})!=len(o): err.append(q['id']+' dup options')
        if len(q['question'])>600 or any(len(x)>600 for x in o): err.append(q['id']+' too long')
        if len(q['right'])>1 and not re.search(r'\(Choose (TWO|THREE)\)',q['question']): err.append(q['id']+' missing Choose N')
        if len(q['right'])>1 and {'TWO':2,'THREE':3}.get(re.search(r'Choose (\w+)',q['question']).group(1))!=len(q['right']): err.append(q['id']+' Choose N mismatch')
L=lambda q:[len(x) for x in q['right']+q['wrong']]
s=[q for q in allq if len(q['right'])==1]
lon=[q['id'] for q in s if L(q)[0]==max(L(q)) and L(q).count(max(L(q)))==1]
print('single-answer: correct uniquely longest',len(lon),'of',len(s),'(chance ~25%)')
print('much longer than every wrong option:',[q['id'] for q in s if L(q)[0]>1.4*max(L(q)[1:])])
W=lambda q:set(re.findall(r'\w{4,}',(q['question']+' '.join(q['right'])).lower()))
for i,a in enumerate(allq):
    for b in allq[:i]:
        x,y=W(a),W(b); j=len(x&y)/len(x|y)
        if j>.33: print(f'similar {j:.2f}',b['id'],'|',a['id'],a['question'][:70])
print('ERRORS',err or 'none')
