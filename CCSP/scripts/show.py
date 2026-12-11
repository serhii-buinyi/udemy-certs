import json,sys
c,a,b=sys.argv[1:];q=json.load(open('/Users/serhiibuinyi/Projects/CCSP/scripts/questions.json'))[c]
for n in range(int(a),int(b)+1):
    x=q[str(n)];print(f"{n}. {x['q']}\n"+' | '.join(k+') '+v for k,v in x['opts'].items()))
