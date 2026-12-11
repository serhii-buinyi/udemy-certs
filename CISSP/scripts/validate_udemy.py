import csv, json, glob, re, os, sys
P='/Users/serhiibuinyi/Projects/CISSP'; OUT=P+'/udemy_json'
HDR=['Question','Question Type','Answer Option 1','Explanation 1','Answer Option 2','Explanation 2','Answer Option 3','Explanation 3','Answer Option 4','Explanation 4','Answer Option 5','Explanation 5','Answer Option 6','Explanation 6','Correct Answers','Overall Explanation','Domain']
tot=dict(rows=0,err=0); allq=[]
print(f"{'Ch':>3} {'rows':>5} {'opts2-6':>8} {'idxOK':>6} {'dup':>4} {'blank':>6} {'hdr':>4}")
for f in sorted(glob.glob(OUT+'/chapter*_udemy_import.csv'), key=lambda p:int(re.search(r'chapter(\d+)',p).group(1))):
    ch=int(re.search(r'chapter(\d+)',f).group(1))
    rows=list(csv.reader(open(f,encoding='utf-8')))
    hdr_ok = rows[0]==HDR
    body=rows[1:]
    j=json.load(open(f'{OUT}/chapter{ch}.json',encoding='utf-8'))
    errs=[]; badopt=badidx=blank=0
    seen={}
    for i,r in enumerate(body):
        if len(r)!=17: errs.append(f'row{i} cols={len(r)}'); continue
        opts=[r[2+2*k] for k in range(6)]
        n=len([o for o in opts if o.strip()])
        # options must be contiguous from the left
        if n<2 or n>6 or any(o.strip() for o in opts[n:]): badopt+=1
        try: idx=int(r[14])
        except: badidx+=1; continue
        if not (1<=idx<=n): badidx+=1
        if not r[0].strip() or not r[15].strip() or not r[16].strip(): blank+=1
        if r[1]!='multiple-choice': errs.append(f'row{i} type')
        seen.setdefault(r[0],[]).append(i)
    dup=sum(1 for k,v in seen.items() if len(v)>1)
    if len(body)!=len(j): errs.append(f'csv{len(body)} != json{len(j)}')
    tot['rows']+=len(body); tot['err']+=badopt+badidx+blank+len(errs)
    allq+= [r[0] for r in body if len(r)==17]
    print(f"{ch:>3} {len(body):>5} {'OK' if badopt==0 else badopt:>8} {'OK' if badidx==0 else badidx:>6} {dup:>4} {'OK' if blank==0 else blank:>6} {'OK' if hdr_ok else 'BAD':>4}  {errs[:3] if errs else ''}")
print(f"\nTOTAL rows={tot['rows']} errors={tot['err']}")
import collections
c=collections.Counter(allq)
print('cross-chapter duplicate question texts:', sum(1 for k,v in c.items() if v>1))
