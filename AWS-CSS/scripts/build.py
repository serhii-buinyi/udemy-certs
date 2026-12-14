"""Build six 65-question tests (1-2 easy, 3-4 mixed, 5-6 hard) from bank/d1..d6.txt. Usage: python3 -I scripts/build.py AWS-CSS_DIR
Line format: skill|K|question|correct x K|wrong ...|explanation
K=1: 4 options (1 right, 3 wrong). K=2: 5 options (2 right). K=3: 6 options (3 right)."""
import csv,json,random,sys
from pathlib import Path
C=Path(sys.argv[1]); rng=random.Random(2026)
D=['Detection','Incident Response','Infrastructure Security','Identity and Access Management','Data Protection','Security Foundations and Governance']
PER=[10,9,12,13,12,9]   # per 65-question test: official 16/14/18/20/18/14 %
NT=6; NOPT={1:4,2:5,3:6}
H=['Question','Question Type']+[x for i in range(1,7) for x in(f'Answer Option {i}',f'Explanation {i}')]+['Correct Answers','Overall Explanation','Domain']
for d in('udemy','questions'): (C/d).mkdir(exist_ok=True)
def w(name,qs):
    (C/f'questions/{name}.json').write_text(json.dumps(qs,indent=1,ensure_ascii=False))
    with open(C/f'udemy/{name}_udemy_import.csv','w',newline='',encoding='utf-8') as f:
        c=csv.writer(f); c.writerow(H)
        for q in qs:
            o=q['options']+['']*(6-len(q['options']))
            c.writerow([q['question'],'multiple-choice' if len(q['correct'])==1 else 'multi-select']+[x for v in o for x in(v,'')]+[','.join(str(i+1) for i in q['correct']),q['explanation'],q['domain']])
def difficulty(q):
    """Higher = harder: multi-answer, long scenario stems, long options, qualifiers; reserve set was the easier pool."""
    import re
    s=2.0*(len(q['right'])-1)+len(q['question'])/100+sum(map(len,q['right']+q['wrong']))/(80*len(q['right']+q['wrong']))
    s+=0.5*bool(re.search(r'\b(MOST|LEAST|BEST|FIRST)\b',q['question']))
    return s-1.5*q['id'].startswith('scs-r')
def load(k,sub=''):
    p=C/f'bank/{sub}d{k+1}.txt'; qs=[]
    for n,l in enumerate(p.read_text().splitlines(),1):
        if not l.strip(): continue
        s,K,q,*o,e=l.split('|'); K=int(K)
        assert len(o)==NOPT[K],(p.name,n,len(o))
        qs.append(dict(id=f'scs-{(sub or "d")[0]}{k+1}-{len(qs)+1:02d}',domain=D[k],skill=s,question=q,right=o[:K],wrong=o[K:],explanation=e))
    return qs
if __name__=='__main__':
    tests=[[] for _ in range(NT)]; allq=[]
    for k in range(6):
        qs=load(k)+load(k,'reserve/'); assert len(qs)==NT*PER[k],(k+1,len(qs),NT*PER[k])
        for q in qs:
            q['diff']=difficulty(q)
        allq+=qs
        s=sorted(qs,key=lambda q:q.pop('diff')); third=len(s)//3   # easy / middle / hard thirds
        for tier,(a,b) in enumerate([(0,third),(third,2*third),(2*third,len(s))]):
            g=sorted(s[a:b],key=lambda q:q['skill'])          # same skill -> alternate between the pair of tests
            for i,q in enumerate(g): tests[2*tier+i%2].append(q)
    for t in tests:                            # balance the correct-answer position within each test
        singles=[q for q in t if len(q['right'])==1]; slots=[i%4 for i in range(len(singles))]; rng.shuffle(slots); it=iter(slots)
        for q in t:
            r,wr=q.pop('right'),q.pop('wrong'); n=len(r)+len(wr)
            pos=sorted([next(it)]) if len(r)==1 else sorted(rng.sample(range(n),len(r)))
            rng.shuffle(wr); rr=iter(r); ww=iter(wr)
            q['options']=[next(rr) if i in pos else next(ww) for i in range(n)]; q['correct']=pos
    for i,t in enumerate(tests,1): rng.shuffle(t); w(f'test{i}',t)
    for k in range(6):                         # per-domain practice sets (own RNG, so tests above are unchanged)
        d=[]
        for sub in ('extra/',):                        # domain sets: the selected best MIT-licensed questions (not in the mock tests)
          if (C/f'bank/{sub}d{k+1}.txt').exists():
            for q in load(k,sub):
                r,wr=q.pop('right'),q.pop('wrong'); rr=random.Random(q['question'])
                o=r+wr; rr.shuffle(o); q['options']=o; q['correct']=sorted(o.index(x) for x in r); d.append(q)
        random.Random(100+k).shuffle(d); w(f'domain{k+1}',d)
    (C/'questions/all_questions.json').write_text(json.dumps(allq,indent=1,ensure_ascii=False))
    L=['# AWS Certified Security - Specialty (SCS-C03): question bank by domain\n']
    for k,dom in enumerate(D):
        L.append(f'\n## Domain {k+1}: {dom}\n')
        for n,q in enumerate([q for q in allq if q['domain']==dom],1):
            L.append(f"**{n}.** {q['question']} _(skill {q['skill']})_\n"); L+=[f"- {'ABCDEF'[i]}. {o}" for i,o in enumerate(q['options'])]
            L.append(f"\n**Answer: {', '.join('ABCDEF'[i] for i in q['correct'])}.** {q['explanation']}\n")
    (C/'SCS_questions_by_domain.md').write_text('\n'.join(L))
    print('built',len(allq),'questions,',NT,'tests')
