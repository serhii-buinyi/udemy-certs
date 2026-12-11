"""Usage: python3 -I scripts/validate.py CGRC_DIR"""
import csv,json,sys,re,collections
from pathlib import Path
C=Path(sys.argv[1]).resolve(); err=[]; ref=next(csv.reader(open(C.parent/'CCSP/mixed_domain_practice_exam_1_udemy_import.csv')))
names=[f'domain{i}' for i in range(1,8)]+['domain2_3']+[f'full_test{i}' for i in range(1,5)]
key={}; 
for l in (x for i in range(1,8) for x in (C/f'bank/d{i}.txt').read_text().splitlines()):
    p=l.split('|'); key[p[1]]=p[2]
for n in names:
    qs=json.loads((C/f'questions/{n}.json').read_text()); R=list(csv.reader(open(C/f'udemy/{n}_udemy_import.csv',newline='')))
    if R[0]!=ref: err.append(n+' header')
    if len(R)-1!=len(qs): err.append(n+' rows')
    for q,r in zip(qs,R[1:]):
        if len(r)!=17 or r[2+2*(int(r[14])-1)]!=key[r[0]]: err.append(q['id']+' key')
        if len({o.lower() for o in q['options']})!=4: err.append(q['id']+' dup options')
        if len(r[0])>600 or any(len(o)>600 for o in q['options']): err.append(q['id']+' too long')
    print(n,len(qs),'positions',[c for _,c in sorted(collections.Counter(q['correct'] for q in qs).items())],[c for _,c in sorted(collections.Counter(q['domain'] for q in qs).items())])
T=[{q['id'] for q in json.loads((C/f'questions/full_test{i}.json').read_text())} for i in range(1,5)]
if len(set().union(*T))!=500: err.append('overlap between full tests')
A=json.loads((C/'questions/all_questions.json').read_text())
print('ERRORS',err or 'none')
L=lambda q:[len(o) for o in q['options']]
lon=[q for q in A if L(q)[q['correct']]==max(L(q)) and L(q).count(max(L(q)))==1]; sh=[q for q in A if L(q)[q['correct']]==min(L(q)) and L(q).count(min(L(q)))==1]
print('correct uniquely longest',len(lon),'uniquely shortest',len(sh),'of',len(A),'| much longest',[q['id'] for q in A if L(q)[q['correct']]>1.35*max(x for i,x in enumerate(L(q)) if i!=q['correct'])])
W=lambda s:set(re.findall(r'\w{4,}',s.lower()))
for i,a in enumerate(A):
    for b in A[:i]:
        x,y=W(a['question']+a['options'][a['correct']]),W(b['question']+b['options'][b['correct']]); j=len(x&y)/len(x|y)
        if j>.33: print(f'{j:.2f}',b['id'],b['question'][:80],'||',a['id'],a['question'][:80])
