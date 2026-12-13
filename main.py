from glob import*
f=glob('/input/*')[0]
o=open('/output/'+f[7:-2]+'out','w')
d=iter(open(f).read().split())
for _ in range(int(next(d))):
 R=int(next(d));next(d)
 g={r+c*1j:h for r in range(R) for c,h in enumerate(next(d)) if h!='#'}
 s=next(p for p in g if g[p]=='S')
 q=[(s,0)];v={s};a=-1
 for p,t in q:
  if g[p]=='E':a=t;break
  for e in 1,-1,1j,-1j:
   x=p+e
   if x in g and x not in v:v.add(x);q+=[(x,t+1)]
 print(a,file=o)
