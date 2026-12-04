import json as j,os,re
W=re.compile(r'[^\W_]+').findall
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
def n(x):return x!='I' and x[0].isupper()
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  c=j.load(open(I+'/'+f,encoding='utf-8'))
  m={x.lower() for x in W(c['message']) if len(x)>2}
  u=[h[6:] for h in c['history'] if h[:6]=='user: ']
  p=[h[11:] for h in c['history'] if h[:11]=='companion: ']
  r=list(dict.fromkeys(x for l in u if any(len(y)>2 and y.lower() in m for y in W(l)) for x in W(l) if n(x)))
  t=c['name']+', '+M[c['mood']]+'! tell me more.'
  if r:t+=' i remember '+' and '.join(r)+'.'
  if p and ' '.join(x.lower() for x in W(t))==' '.join(x.lower() for x in W(p[-1])):t+=' again.'
  b=['met '+x for x in dict.fromkeys(x for x in W(c['message']) if n(x))]
  open(O+'/'+f[:-3]+'.out','w').write(j.dumps({'reply':t,'remember':b})+'\n')
