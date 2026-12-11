import re, os, glob, unicodedata
S=os.path.dirname(os.path.abspath(__file__)); P='/Users/serhiibuinyi/Projects/CISSP'
raw=open(os.path.join(S,'questions.txt'),encoding='utf-8').read()
pages=raw.split('\f')
chapters={}
cur=None
for pg in pages:
    m=re.search(r'Chapter (\d+)\s*■', pg)
    if m: cur=int(m.group(1))
    if cur is None: continue
    keep=[l for l in pg.split('\n') if not re.search(r'Chapter \d+\s*■', l)]
    chapters.setdefault(cur,[]).append('\n'.join(keep))
chapters={k:'\n'.join(v) for k,v in chapters.items()}
def norm(s):
    s=unicodedata.normalize('NFKD',s).lower()
    return re.sub(r'[^a-z0-9]','',s)
def book_opts(body):
    out={}
    starts=[(m.start(), int(m.group(1))) for m in re.finditer(r'(?m)^\s{0,6}(\d+)\.\s', body)]
    for i,(pos,num) in enumerate(starts):
        blk=body[pos:(starts[i+1][0] if i+1<len(starts) else len(body))]
        opts={}
        for m in re.finditer(r'(?m)^\s+([A-G])\.\s+(.+)$', blk):
            opts.setdefault(m.group(1), m.group(2).strip())
        if num not in out or len(opts)>len(out[num]): out[num]=opts
    return out
print(f"{'Ch':>3} {'cmp':>4} {'match':>5} {'mism':>5} {'nf':>4}  mismatching Qs")
g=[0,0,0]
for ch in range(1,13):
    if ch not in chapters: print(f'{ch:>3}  -- no body'); continue
    bo=book_opts(chapters[ch])
    t=open(glob.glob(f'{P}/chapter{ch}_*questions_answers.md')[0],encoding='utf-8').read()
    h=[(m.end(),int(m.group(1)),'SKIP' in m.group(0).upper()) for m in re.finditer(r'(?m)^## Q(\d+).*$',t)]
    cmp_=mat=mis=nf=0; ex=[]
    for i,(he,n,sk) in enumerate(h):
        if sk: continue
        blk=t[he:(h[i+1][0] if i+1<len(h) else len(t))]
        q=blk.split('**Correct Answer',1)[0]
        md={m.group(1):m.group(2).strip() for m in re.finditer(r'(?m)^([A-G])\.\s+(.+)$', q)}
        b=bo.get(n)
        if not b: nf+=1; continue
        common=[k for k in md if k in b]
        if len(common)<2: nf+=1; continue
        cmp_+=1
        def eq(k):
            a,c=norm(md[k]),norm(b[k])
            return a[:30]==c[:30] or a in c or c in a
        if all(eq(k) for k in common): mat+=1
        else:
            mis+=1
            if len(ex)<8: ex.append(n)
    g[0]+=cmp_; g[1]+=mat; g[2]+=mis
    print(f"{ch:>3} {cmp_:>4} {mat:>5} {mis:>5} {nf:>4}  {ex}")
print(f"\nTOTAL compared={g[0]} match={g[1]} mismatch={g[2]}  ({100*g[1]/max(g[0],1):.1f}% exact)")
