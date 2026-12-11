import re, json, os, glob
S=os.path.dirname(os.path.abspath(__file__))
P='/Users/serhiibuinyi/Projects/CISSP'
ans=json.load(open(os.path.join(S,'parsed_answers.json')))
for ch in (1,8):
    f=glob.glob(f'{P}/chapter{ch}_questions*answers.md')[0]
    t=open(f,encoding='utf-8').read()
    parts=re.split(r'(?m)^## Q(\d+).*$', t)
    blocks={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
    match=mis=miss=0; bad=[]
    for n,b in blocks.items():
        m=re.search(r'\*\*Correct Answer:\*\*\s*([A-Z])', b)
        if not m: miss+=1; continue
        p=ans[str(ch)].get(str(n),{}).get('letter')
        if p is None: miss+=1
        elif p==m.group(1): match+=1
        else: mis+=1; bad.append((n, m.group(1), p))
    print(f'Ch{ch}: agree={match} disagree={mis} unparsed={miss}  {bad[:12]}')
