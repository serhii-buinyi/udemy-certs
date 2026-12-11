import re, os, glob, sys
P='/Users/serhiibuinyi/Projects/CISSP'
KEYS={
 (2,20):('ordering','C, B, A, D'),
 (2,36):('matching','1=B, 2=A, 3=C, 4=C'),
 (3,36):('matching','1=C, 2=A, 3=D, 4=E, 5=F, 6=B'),
 (3,110):('matching','1=C, 2=D, 3=A, 4=E, 5=B'),
 (4,7):('matching','1=D, 2=A, 3=C, 4=B'),
 (4,86):('ordering','D, B, C, G, F, E, A'),
 (5,8):('ordering','E, C, B, A, D'),
 (5,75):('matching','1=B, 2=A, 3=C, 4=B, 5=B'),
 (5,81):('matching','1=B, 2=A, 3=C, 4=A, 5=C'),
 (6,9):('matching','1=C, 2=A, 3=B'),
 (6,55):('matching','1=B, 2=C, 3=A, 4=D'),
 (6,71):('ordering','D, C, E, B, F, A'),
 (7,19):('matching','1=C, 2=B, 3=A, 4=D'),
 (7,53):('matching','1=B, 2=D, 3=C, 4=A'),
 (9,36):('matching','1=C, 2=A, 3=B'),
 (9,48):('matching','A=1, B=2, C=3, D=1, E=2'),
 (10,25):('ordering','B, C, A'),
 (10,90):('matching','1=B, 2=D, 3=A, 4=C, 5=B, 6=A'),
 (10,109):('matching','1=B, 2=A, 3=E, 4=D, 5=C'),
 (11,43):('matching','1=B, 2=A, 3=C'),
 (11,64):('matching','1=D, 2=C, 3=B, 4=A'),
 (12,11):('matching','1=C, 2=D, 3=B, 4=A'),
 (12,109):('ordering','A, C, B, D'),
 (12,118):('matching','1=D, 2=A, 3=E, 4=B, 5=C'),
}
NOTE={(12,109):" (Book erratum: the appendix reprints the options in question order A, B, C, D, but its own"
                " rationale ranks checklist review < tabletop exercise < parallel test < full interruption test,"
                " giving A, C, B, D.)"}
dry='--write' not in sys.argv
done=0
for ch in sorted({c for c,_ in KEYS}):
    f=glob.glob(f'{P}/chapter{ch}_*questions_answers.md')[0]
    t=open(f,encoding='utf-8').read()
    h=[(m.start(),m.end(),int(m.group(1))) for m in re.finditer(r'(?m)^## Q(\d+).*$',t)]
    out=[]; last=0
    for i,(hs,he,n) in enumerate(h):
        nxt=h[i+1][0] if i+1<len(h) else len(t)
        out.append(t[last:he]); blk=t[he:nxt]; last=nxt
        if (ch,n) in KEYS:
            kind,key=KEYS[(ch,n)]
            new=f'**Correct Answer:** {key}'
            if not re.search(r'\*\*Correct Answer:\*\* (MATCHING|ORDERING)', blk):
                print(f'  !! Ch{ch} Q{n}: placeholder not found'); out.append(blk); continue
            blk=re.sub(r'\*\*Correct Answer:\*\* (MATCHING|ORDERING)', new.replace('\\','\\\\'), blk, count=1)
            if (ch,n) in NOTE:
                blk=blk.replace('**Explanation:** ', '**Explanation:** '+NOTE[(ch,n)].strip()+' ',1)
            done+=1
        # repair ch4 Q7 missing item list
        if (ch,n)==(4,7) and 'TCP ports' not in blk:
            blk=blk.replace('lettered protocol provided:\n\n',
                            'lettered protocol provided:\n\nTCP ports:\n1. 23\n2. 25\n3. 143\n4. 515\n\nProtocols:\n',1)
        out.append(blk)
    out.append(t[last:])
    if not dry: open(f,'w',encoding='utf-8').write(''.join(out))
print(f'{done} keys applied.', 'DRY RUN' if dry else 'WRITTEN')
