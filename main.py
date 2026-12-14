import glob;e=open(a:=glob.glob('/input/*')[0]).read().split()[1:];p=open(a.replace('in','out'),'w')
while e:
 b,c=map(int,e[0:2]);n='#'.join(e[2:2+b]);e=e[2+b:];r=[n.find('S')];s={r[0]:0}
 for a in r:
  for j in(a-1,a+1,a-c-1,a+c+1):
   if j in range(len(n))and n[j]>'#'and j not in s:r+=[j];s[j]=s[a]+1
 print(s.get(n.find('E'),-1), file=p)
