import re, json, os
S=os.path.dirname(os.path.abspath(__file__))
raw=open(os.path.join(S,'appendix.txt'),encoding='utf-8').read()

# 1. drop running headers/footers page by page
clean=[]
for page in raw.split('\f'):
    lines=page.split('\n')
    keep=[]
    for ln in lines:
        s=ln.strip()
        if re.match(r'^Chapter \d+:.*\s\d{3}$', s):  continue   # right-running header
        if re.match(r'^\d{3}\s+Appendix', s):        continue   # left-running header
        if re.match(r'^Appendix\s*[^\w]*\s*Answers$', s):       continue
        keep.append(ln)
    clean.append('\n'.join(keep))
txt='\n'.join(clean)

# 2. split into chapters on col-0 "Chapter N:" headings
marks=[(m.start(), int(m.group(1))) for m in re.finditer(r'(?m)^Chapter (\d+):', txt)]
chapters={}
for i,(pos,ch) in enumerate(marks):
    end = marks[i+1][0] if i+1<len(marks) else len(txt)
    chapters[ch]=txt[pos:end]

# 3. parse answer entries inside each chapter
answers={}; oddities={}
for ch, body in chapters.items():
    # entry starts at col 0 with "N."
    starts=[(m.start(), int(m.group(1))) for m in re.finditer(r'(?m)^(\d+)\.\s', body)]
    d={}; odd=[]
    for i,(pos,num) in enumerate(starts):
        end = starts[i+1][0] if i+1<len(starts) else len(body)
        blk = body[pos:end]
        blk = re.sub(r'^\d+\.\s*', '', blk)              # strip the number
        blk = re.sub(r'\s*\n\s*', ' ', blk).strip()      # unwrap
        m = re.match(r'^([A-Z])\.\s+(.*)$', blk)
        if m and len(m.group(1))==1:
            d[num]={'letter':m.group(1), 'explanation':m.group(2).strip()}
        else:
            d[num]={'letter':None, 'explanation':blk}
            odd.append(num)
    answers[ch]=d; oddities[ch]=odd

json.dump({str(k):{str(n):v for n,v in d.items()} for k,d in answers.items()},
          open(os.path.join(S,'parsed_answers.json'),'w'), indent=1)

exp={1:111,2:111,3:110,4:100,5:100,6:100,7:109,8:104,9:125,10:125,11:125,12:125}
print(f"{'Ch':>3} {'parsed':>6} {'max#':>5} {'gaps':>5} {'no-letter':>9}")
for ch in sorted(answers):
    d=answers[ch]; ns=sorted(d)
    gaps=[n for n in range(1,max(ns)+1) if n not in d]
    print(f"{ch:>3} {len(d):>6} {max(ns):>5} {str(gaps)[:20]:>5} {oddities[ch]}")
