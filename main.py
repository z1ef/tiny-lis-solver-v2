import os,bisect
m=map(int,open('/input/'+(f:=os.listdir('/input')[0])).read().split());o=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(m):
 d=[]
 for _ in[0]*next(m):j=bisect.bisect_left(d,x:=next(m));d[j:j+1]=x,
 print(len(d),file=o)