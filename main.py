import os
p='/input/';n,=os.listdir(p);f=open('/output/'+n[:-2]+'out','w');a=open(p+n).read().split()[1:]
while a:
 r,c=map(int,a[:2]);c+=1;g='#'.join(a[2:2+r])+'#'*c;a=a[2+r:];d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if'#'!=g[y]and y not in d:d[y]=d[x]+1;q.append(y)
 print(d.get(g.find('E'),-1),file=f)