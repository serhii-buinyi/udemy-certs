"""Build domain banks and 4 full tests from bank/d1..d7.txt. Usage: python3 -I scripts/build.py CGRC_DIR
Line format: task|question|correct|wrong|wrong|wrong|explanation"""
import csv,json,random,sys,collections
from pathlib import Path
C=Path(sys.argv[1]); rng=random.Random(2026)
D=['Security and Privacy Governance, Risk Management, and Compliance Program','Scope of the System','Selection and Approval of Framework, Security, and Privacy Controls','Implementation of Security and Privacy Controls','Assessment/Audit of Security and Privacy Controls','System Compliance','Compliance Maintenance']
PER=[20,12,18,21,20,18,16]   # per 125-question test: official 16/10/14/17/16/14/13 %
H=['Question','Question Type']+[x for i in range(1,7) for x in(f'Answer Option {i}',f'Explanation {i}')]+['Correct Answers','Overall Explanation','Domain']
for d in('udemy','questions'): (C/d).mkdir(exist_ok=True)
def w(name,qs):
    (C/f'questions/{name}.json').write_text(json.dumps(qs,indent=1,ensure_ascii=False))
    with open(C/f'udemy/{name}_udemy_import.csv','w',newline='',encoding='utf-8') as f:
        c=csv.writer(f); c.writerow(H)
        for q in qs: c.writerow([q['question'],'multiple-choice']+[x for o in q['options'] for x in(o,'')]+['']*4+[str(q['correct']+1),q['explanation'],q['domain']])
tests=[[] for _ in range(4)]; allq=[]
for k,dom in enumerate(D):
    qs=[]
    for n,l in enumerate((C/f'bank/d{k+1}.txt').read_text().splitlines(),1):
        t,q,*o,e=l.split('|'); assert len(o)==4,(k,n)
        qs.append(dict(id=f'cgrc-d{k+1}-{n:02d}',domain=dom,task=t,question=q,o=o,explanation=e))
    assert len(qs)==4*PER[k],(k+1,len(qs))
    slots=[i%4 for i in range(len(qs))]; rng.shuffle(slots)
    for q,pos in zip(qs,slots):
        o=q.pop('o'); wr=o[1:]; rng.shuffle(wr); wr.insert(pos,o[0]); q['options']=wr; q['correct']=pos
    w(f'domain{k+1}',qs); allq+=qs
    s=sorted(qs,key=lambda q:q['task'])
    for i in range(0,len(s),4):           # neighbours (same topic) go to different tests
        g=s[i:i+4]; rng.shuffle(g)
        for t,q in zip(tests,g): t.append(q)
for i,t in enumerate(tests,1): rng.shuffle(t); w(f'full_test{i}',t)
m=[q for q in allq if q['domain'] in D[1:3]]; rng.shuffle(m); w('domain2_3',m)   # combined to fit 6 tests per course
(C/'questions/all_questions.json').write_text(json.dumps(allq,indent=1,ensure_ascii=False))
L=['# CGRC question bank: 500 questions by domain\n']
for k,dom in enumerate(D):
    L.append(f'\n## Domain {k+1}: {dom}\n')
    for n,q in enumerate([q for q in allq if q['domain']==dom],1):
        L.append(f"**{n}.** {q['question']} _(task {q['task']})_\n"); L+=[f"- {'ABCD'[i]}. {o}" for i,o in enumerate(q['options'])]
        L.append(f"\n**Answer: {'ABCD'[q['correct']]}.** {q['explanation']}\n")
(C/'CGRC_questions_by_domain.md').write_text('\n'.join(L))
