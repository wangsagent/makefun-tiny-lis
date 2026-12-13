o=open;from os import*;from bisect import*
i=getenv('MAKEFUN_INPUT_DIR','/input');f=listdir(i)[0];a=map(int,o(i+'/'+f).read().split());w=o(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for x in map(next,[a]*next(a)):p=bisect(d,x-1);d[p:p+1]=x,
 print(len(d),file=w)
