import os
p=os.listdir('/input')[0]
t=list(map(int,open('/input/'+p,'rb').read().split()))
n,m=t[0],t[1]
e=sorted(zip(t[4::3],t[2::3],t[3::3]))
par=list(range(n));sz=[1]*n
tot=c=0
for w,u,v in e:
 while par[u]!=u:par[u]=par[par[u]];u=par[u]
 while par[v]!=v:par[v]=par[par[v]];v=par[v]
 if u!=v:
  if sz[u]<sz[v]:u,v=v,u
  par[v]=u;sz[u]+=sz[v];tot+=w;c+=1
  if c==n-1:break
os.makedirs('/output',exist_ok=1)
open('/output/'+p[:-2]+'out','w').write(str(tot if c==n-1 else -1))
