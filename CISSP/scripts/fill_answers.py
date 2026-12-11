import re, json, os, sys, glob
S=os.path.dirname(os.path.abspath(__file__))
P='/Users/serhiibuinyi/Projects/CISSP'
ans=json.load(open(os.path.join(S,'parsed_answers.json')))
targets=[2,3,4,5,6,7,9,10,11,12]
dry = '--write' not in sys.argv
summary=[]
for ch in targets:
    f=glob.glob(f'{P}/chapter{ch}_*questions_answers.md')[0]
    t=open(f,encoding='utf-8').read()
    # locate each question block: header start -> next header start
    hdrs=[(m.start(), m.end(), int(m.group(1)), 'SKIP' in m.group(0).upper())
          for m in re.finditer(r'(?m)^## Q(\d+).*$', t)]
    out=[]; last=0
    filled=special=skipped=badletter=notbd=0; problems=[]
    for i,(hs,he,num,isskip) in enumerate(hdrs):
        nxt = hdrs[i+1][0] if i+1<len(hdrs) else len(t)
        out.append(t[last:he]); blk=t[he:nxt]; last=nxt
        if isskip:
            out.append(blk); skipped+=1; continue
        rec=ans[str(ch)].get(str(num))
        if rec is None:
            out.append(blk); problems.append((num,'no-appendix-entry')); continue
        if 'TBD' not in blk:
            out.append(blk); notbd+=1; continue
        letter, expl = rec['letter'], rec['explanation']
        if letter:
            opts=set(re.findall(r'(?m)^([A-Z])\.\s', blk))
            if letter not in opts:
                problems.append((num, f'letter {letter} not in options {sorted(opts)}')); badletter+=1
            blk=blk.replace('**Correct Answer:** TBD', f'**Correct Answer:** {letter}',1)
            filled+=1
        else:
            kind = 'ORDERING' if re.search(r'\border\b', expl[:120], re.I) else 'MATCHING'
            blk=blk.replace('**Correct Answer:** TBD', f'**Correct Answer:** {kind}',1)
            special+=1
        blk=blk.replace('**Explanation:** TBD', '**Explanation:** '+expl, 1)
        out.append(blk)
    out.append(t[last:])
    new=''.join(out)
    if not dry:
        open(f,'w',encoding='utf-8').write(new)
    left=new.count('TBD')
    summary.append((ch, filled, special, skipped, left, badletter, problems))
print(f"{'Ch':>3} {'filled':>6} {'special':>7} {'skipped':>7} {'TBD left':>8} {'bad':>4}  problems")
for ch,f_,sp,sk,left,bl,pr in summary:
    print(f"{ch:>3} {f_:>6} {sp:>7} {sk:>7} {left:>8} {bl:>4}  {pr[:6]}")
print('\nDRY RUN' if dry else '\nWRITTEN')
