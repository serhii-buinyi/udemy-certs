"""PDF text layer -> chapterN*_questions_only.md + scripts/questions.json"""
import re, json, subprocess, glob, os
P='/Users/serhiibuinyi/Projects/CCSP'
pdf=glob.glob(P+'/CCSP*Practice*.pdf')[0]
CH={1:('Architectural Concepts and Design Requirements (Domain 1)',23,50,143),2:('Cloud Data Security (Domain 2)',52,78,150),
3:('Cloud Platform and Infrastructure Security (Domain 3)',80,104,143),4:('Cloud Application Security (Domain 4)',106,126,112),
5:('Operations (Domain 5)',128,148,112),6:('Legal and Compliance (Domain 6)',150,168,90),
7:('Practice Exam 1',170,195,125),8:('Practice Exam 2',197,219,125)}
def fname(c): return f'chapter{c}'+({7:'_practice_test1',8:'_practice_test2'}.get(c,''))
WORDS={w.strip().lower() for w in open('/usr/share/dict/words')}
hy=[]
def join(a,b):
    if a.endswith('-') and b:
        m=re.search(r"([A-Za-z]+)-$",a); w=re.match(r"[A-Za-z]+",b)
        if m and w:
            j=(m[1]+w[0]).lower(); base=re.sub(r'(s|es|ed|ing)$','',j)
            solid=j not in {'grammleach','crossreferences'} and (j in WORDS or base in WORDS or base+'e' in WORDS or not (m[1].lower() in WORDS and w[0].lower() in WORDS))
            hy.append((m[1]+'-'+w[0],'joined' if solid else 'kept'))
            return a[:-1]+b if solid else a+b
        return a+b
    return (a+' '+b).strip()
def main():
    allq={}
    for c,(title,a,b,exp) in CH.items():
        t=subprocess.run(['pdftotext','-layout','-f',str(a),'-l',str(b),pdf,'-'],capture_output=True,text=True).stdout
        qs={};cur=None;nxt=1;page=a
        for pi,pg in enumerate(t.split('\f')):
            for ln in pg.split('\n'):
                s=ln.strip()
                if not s or 'allitebooks' in s or re.search(r'Chapter \d\s*■',s): continue
                s=s.replace('­','-').replace('ﬁ','fi').replace('ﬂ','fl')
                m=re.match(r'(\d{1,3})\.\s+(.*)',s)
                o=re.match(r'([A-D])\.(?:\s+(.*)|$)',s)
                blank=lambda x: re.sub(r'\s{2,}',' ',re.sub(r'\s{6,}',' ________ ',x)).replace('________ .','________.').replace('________ ,','________,').replace('________ ?','________?')
                if m and int(m[1])==nxt:
                    cur=qs[nxt]=dict(q=blank(m[2]),opts={},page=a+pi);key='q';nxt+=1
                elif cur and o and o[1]=='ABCD'[len(cur['opts'])] and (o[2] or True):
                    key=o[1];cur['opts'][key]=blank(o[2] or '')
                elif cur:
                    # a blank can open a continuation line: pdftotext drops rule lines
                    x=blank(s)
                    if x in('.',',','?'): x='________'+x
                    if key=='q': cur['q']=join(cur['q'],x)
                    else: cur['opts'][key]=join(cur['opts'][key],x)
        assert len(qs)==exp,(c,len(qs))
        for n,q in qs.items():
            assert len(q['opts'])==4 and all(q['opts'].values()),(c,n,q)
        allq[c]=qs
        with open(f'{P}/{fname(c)}_questions_only.md','w') as f:
            f.write(f'# Chapter {c}: {title} — Questions\n\nSource: "CCSP Official (ISC)2 Practice Tests" (2018).\n\n---\n')
            for n,q in qs.items():
                f.write(f"\n## Q{n}\n{q['q']}\n\n"+'\n'.join(f'{k}. {v}' for k,v in q['opts'].items())+'\n\n---\n')
    json.dump(allq,open(P+'/scripts/questions.json','w'),ensure_ascii=False,indent=1)
    print({c:len(q) for c,q in allq.items()},sum(map(len,allq.values())))
    print('hyphens',sorted(set(hy)))
    print('SUSPECT')
    for c,qs in allq.items():
        for n,q in qs.items():
            if not re.search(r'[?.:]$',q['q']) or re.search(r'\s[.,?]|[^\x20-\x7e’‘“”–—®é²™]',q['q']+' '.join(q['opts'].values())) or any(len(v)>200 for v in q['opts'].values()) or '________' in q['q'] and not re.search(r'________[.,? ]',q['q']): print(c,n,q)
main()
