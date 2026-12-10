from bisect import*
import os
f=os.listdir('/input')[0]
*a,=map(int,open('/input/'+f).read().split())
o=open('/output/%sout'%f[:-2],'w')
k=0
for x in a[1:]:
 if k:j=bisect_left(d,x);d[j:j+1]=x,;k-=1;k<1and print(len(d),file=o)
 else:k=x;d=[]