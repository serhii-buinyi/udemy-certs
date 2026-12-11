"""questions.json + answers/N.txt -> questions_only.md + questions_answers.md (validated)."""
import json,re,collections
P='/Users/serhiibuinyi/Projects/CCSP'
Q=json.load(open(P+'/scripts/questions.json'))
T={'1':'Architectural Concepts and Design Requirements (Domain 1)','2':'Cloud Data Security (Domain 2)','3':'Cloud Platform and Infrastructure Security (Domain 3)','4':'Cloud Application Security (Domain 4)','5':'Operations (Domain 5)','6':'Legal and Compliance (Domain 6)','7':'Practice Exam 1','8':'Practice Exam 2'}
X={'7':'_practice_test1','8':'_practice_test2'}
B='________'
# (chapter, question): (text, replacement) - fill-in rules that pdftotext dropped
FIX={(1,32):('requires security',f'requires {B} security'),(1,111):(f'{B} and over',f'{B} and {B} over'),(1,133):None,(2,72):None,(2,129):None,
(2,75):('least database',f'least {B} database'),(3,19):('Type hyper',f'Type {B} hyper'),(3,33):None,(3,38):None,(3,132):None,
(3,93):('of the security model',f'of the {B} security model'),(3,110):('except before',f'except {B} before'),
(4,7):('or formats',f'or {B} formats'),(4,37):('on traffic',f'on {B} traffic'),(4,39):('layer of',f'layer {B} of'),(4,40):('success of attacks',f'success of {B} attacks'),
(4,53):('maximum of ONF',f'maximum of {B} ONF'),(4,55):('a form',f'a {B} form'),(4,57):('a form',f'a {B} form'),(4,70):('both and',f'both {B} and'),
(4,93):None,(4,94):('both and',f'both {B} and'),(4,100):('levels and',f'levels {B} and'),(5,11):('incorporate capabilities',f'incorporate {B} capabilities'),
(5,21):('require hours',f'require {B} hours'),(6,40):('securely data',f'securely {B} data'),(6,47):('problems with as',f'problems with {B} as'),(6,59):None,
(6,82):('will dictate',f'will dictate {B}.'),(6,84):None,(6,88):None,(7,25):('to include as',f'to include {B} as'),(7,63):('layer of',f'layer {B} of'),
(7,117):('it with data',f'it with {B} data'),(8,20):(f'uses encryption',f'uses {B} encryption'),(8,85):('prevent from',f'prevent {B} from'),(6,54):('___________________',B+'.')}
NAMES={(1,53):[('sybex','example'),('benmalisow','janesmith'),('bmalisow','jsmith')],
(3,121):[('Amazon Web Services','Microsoft Azure'),('Netflix','Spotify'),('Verizon','AT&T'),('Nessus','OpenVAS')],
(6,25):[('Tax Counseling Agency','Revenue Guidance Office')],(8,1):[('Cloud Services Corp.','Skyline Cloud Partners')],
(8,77):[('Mozilla','Apache')],(8,108):[('Underwriters Laboratories','Intertek')],(8,125):[('Federal Express','DHL')]}
used=set();stats=[];flag=[];err=[]
for c in Q:
    A={}
    for l in open(f'{P}/scripts/answers/{c}.txt'):
        if not l.strip(): continue
        m=re.match(r'(\d+) ([A-D])(\?)? (.+?)(?: ## (.+))?$',l.strip())
        if not m: err.append((c,l));continue
        n=m[1]
        if n in A: err.append((c,n,'dup'))
        A[n]=(m[2],m[3],m[4],m[5])
        if bool(m[3])!=bool(m[5]): err.append((c,n,'flag/reason mismatch'))
    if set(A)!=set(Q[c]): err.append((c,'mismatch',set(A)^set(Q[c])))
    base=f'{P}/chapter{c}{X.get(c,"")}'
    qo=[f'# Chapter {c}: {T[c]} — Questions\n\nSource: "CCSP Official (ISC)2 Practice Tests" (2018). For personal study.\n\n---\n']
    qa=[f'# Chapter {c}: {T[c]} — Questions, Answers, Explanations\n\nSource: "CCSP Official (ISC)2 Practice Tests" (2018) — questions only. For personal study.\nThe book\'s answer key was not available: answers and explanations here are independently written.\nWhere you see "⚠️ Less certain", read the reason before relying on it.\n\n---\n']
    for n,q in Q[c].items():
        k=(int(c),int(n));s=q['q'];o=dict(q['opts'])
        if k in FIX:
            used.add(k);f=FIX[k]
            if f is None:
                assert s[0].islower(),k
                s=B+' '+s
            else:
                assert s.count(f[0])>=1,(k,s); s=s.replace(f[0],f[1],1)
        for a,b in NAMES.get(k,[]):
            assert a in s+' '.join(o.values()),(k,a)
            s=s.replace(a,b);o={x:v.replace(a,b) for x,v in o.items()}
        if s[0].islower(): err.append((k,'lowercase'))
        body=s+'\n\n'+'\n'.join(f'{x}. {v}' for x,v in o.items())
        L,u,e,why=A[n]
        qo.append(f'\n## Q{n}\n{body}\n\n---\n')
        w=f'\n\n**⚠️ Less certain:** {why}' if u else ''
        qa.append(f'\n## Q{n}\n**Question:** {body}\n\n**Correct Answer:** {L}\n\n**Explanation:** {e}{w}\n\n---\n')
        if u: flag.append((c,n,L,why))
    open(base+'_questions_only.md','w').write(''.join(qo));open(base+'_questions_answers.md','w').write(''.join(qa))
    stats.append((c,len(Q[c]),sum(1 for a in A.values() if a[1]),dict(collections.Counter(a[0] for a in A.values()))))
assert not set(FIX)-used
open(P+'/REVIEW_FLAGGED.md','w').write('# Answers to double-check\n\nNo official answer key was available; these are the answers with the weakest support.\n\n| Ch | Q | Answer | Why |\n|---|---|---|---|\n'+''.join(f'| {c} | {n} | {L} | {w} |\n' for c,n,L,w in flag))
print('ERRORS',err);[print(s) for s in stats];print('total',sum(s[1] for s in stats),'flagged',len(flag))
