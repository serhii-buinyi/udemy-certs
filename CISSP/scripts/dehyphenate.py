"""Repair PDF line-break hyphens left in explanations ("sys- tems" -> "systems").

Three cases:
  1. joining yields a real word            -> join      (sys- tems     -> systems)
  2. suspended hyphen before or/and/to/nor -> leave      (rule- or      -> rule- or)
  3. otherwise a genuine compound          -> close gap  (third- party  -> third-party)
"""
import re, glob, sys, os
WORDS={w.strip().lower() for w in open('/usr/share/dict/words',encoding='utf-8',errors='ignore')}
EXTRA={'systems','statements','misstatement','processing','information','privacy',
       'encryption','unencrypted','implementation','assigned','connectionless',
       'responsibility','becoming','requirements','organizations'}
WORDS|=EXTRA
SUSPEND={'or','and','to','nor'}
dry='--write' not in sys.argv
counts={'join':0,'keep':0,'close':0}; examples={'join':[],'close':[]}
def fix(m):
    a,b=m.group(1),m.group(2)
    if (a+b).lower() in WORDS:
        counts['join']+=1
        if len(examples['join'])<10: examples['join'].append(f'{a}- {b} -> {a}{b}')
        return a+b
    if b.lower() in SUSPEND:
        counts['keep']+=1; return m.group(0)
    counts['close']+=1
    if len(examples['close'])<10: examples['close'].append(f'{a}- {b} -> {a}-{b}')
    return f'{a}-{b}'
for f in sorted(glob.glob('chapter*_questions_answers.md')):
    t=open(f,encoding='utf-8').read()
    new=re.sub(r'\b([A-Za-z]+)- ([a-z]+)\b', fix, t)
    if new!=t and not dry: open(f,'w',encoding='utf-8').write(new)
print(counts)
for k in ('join','close'):
    for e in examples[k]: print(' ',e)
print('DRY RUN' if dry else 'WRITTEN')
