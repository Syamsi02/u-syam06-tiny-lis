from bisect import*
import os
p='/input/'
f=os.listdir(p)[0]
a=list(map(int,open(p+f).read().split()))
i=1;o=[]
while i<len(a):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o+=[len(d)]
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o))+'\n')
