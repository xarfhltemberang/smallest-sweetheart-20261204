import re,json,os
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w[0].isupper()and w!='I']
g=os.getenv;I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 d=json.load(open(I+'/'+f,encoding='utf-8'))
 m={w.lower()for w in W(d['message'])if len(w)>2}
 r=[]
 for h in d['history']:
  if h[0]=='u'and m&{w.lower()for w in W(h[6:])if len(w)>2}:r+=N(h[6:])
 w="vent breathe game woohoo yay company sorry rest".split()["angry anxious bored excited happy lonely sad tired".split().index(d['mood'])]
 s=f"hi {d['name']}, {w}!"
 if r:s+=' '+' '.join(r)
 c=[h[11:]for h in d['history']if h[0]=='c']
 if c and W(c[-1].lower())==W(s.lower()):s+=' again'
 n=N(d['message'])
 open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':s,'remember':[' '.join(n)]if n else[]}))
