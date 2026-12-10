import os,bisect as b
i=os.listdir('/input')[0]
f=open(f'/output/{i[:-2]}out','w')
d=map(int,open('/input/'+i).read().split());n=next
for _ in[0]*n(d):
 l=[]
 for _ in[0]*n(d):j=b.bisect_left(l,x:=n(d));l[j:j+1]=x,
 print(len(l),file=f)