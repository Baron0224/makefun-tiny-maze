O=open;from os import*;f,=listdir('/input')
t=O('/input/'+f).read().split()[1:]
o=''
while t:
 R,C=map(int,t[:2]);g='#'.join(t[2:2+R])+'#'*-~C;t=t[2+R:];d={g.find('S'):0};q=[*d];e=g.find('E')
 for p in q:
  if p==e:break
  for a in 1,-1,C+1,~C:
   if g[n:=p+a]!='#'and n not in d:d[n]=d[p]+1;q+=n,
 o+=f'{d.get(e,-1)}\n'
p=f'/output/{f[:-2]}out';O(p,'w').write(o);chmod(p,420)
