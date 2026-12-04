import json,math,os
L=math.log
def med(a):a=sorted(a);n=len(a);return(a[n//2]+a[(n-1)//2])/2
def slope(y):
 n=len(y);m=(n-1)/2;u=sum(y)/n
 return sum((i-m)*(v-u)for i,v in enumerate(y))/sum((i-m)**2 for i in range(n))
def drift(G):
 s=sorted(slope([L(v+1)for v in g['daily_visits']])for g in G if g['visits']>=25000);n=len(s);k=n//4
 return sum(s[k:n-k])/(n-2*k)if n else 0
def feats(g,D):
 v=g['visits'];z=[x for x in g['daily_visits'][-14:]if x>0]or[1];h=len(z);u=[L(x)for x in z];w=u[-12:];n=len(w)
 r=med([(w[j]-w[i])/(j-i)for i in range(n)for j in range(i+1,n)]or[0])
 lv=med(w[-3:]);lo=L(max(1,1e5-v));q=slope(u)if h>4 else 0;c=max(-.3,min(.5,r*n/(n+3)))
 return[1,lv-lo,r,h/14,L((g['favorites']+1)/(v+1)),L(g['avg_session_min']+1),max(w)-med(w),r*D*30]+[L(sum(math.exp(c*(1-a**t)/(1-a))for t in range(1,31)))+lv-lo for a in(.85,.95)]+[q,sum((u[i+1]>u[i])-(u[i+1]<u[i])for i in range(h-1))/max(1,h-1),h<5,q*D*30]
W=[-0.66,0.18,-0.526,2.4,1.19,0.624,-1.87,8.17,0.493,0.649,12.6,0.209,1.75,-1.84]
def rank(G,W=W):
 D=drift(G);E=[g for g in G if g['visits']<25e3];E.sort(key=lambda g:-sum(a*b for a,b in zip(W,feats(g,D))))
 return[g['id']for g in E][:0 if D<-.017 else 3 if D<-.001 else 5 if D<.015 else 10]
e=os.environ.get;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f.endswith('.in'):open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'ranked':rank(json.load(open(I+'/'+f))['games'])}))
