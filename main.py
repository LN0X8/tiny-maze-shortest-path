import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0];L=open(d+'/'+n).read().split('\n');i=1;out=[]
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());g='\n'.join(L[i+1:i+1+R]);i+=1+R
 s=g.find('S');e=g.find('E');f={s};v={s};k=0
 while f and e not in f:
  k+=1;f={j for x in f for j in(x+1,x-1,x+C+1,x-C-1)if 0<=j<len(g)and g[j]not in'#\n'and j not in v};v|=f
 out.append(str(k if e in f else-1))
open(o+'/'+n[:-3]+'.out','w').write('\n'.join(out))
