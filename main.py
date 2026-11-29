import json,math,os,glob
def M(a):
 s=sorted(a);l=len(s);return(s[l//2]if l%2 else(s[l//2-1]+s[l//2])/2)if l else 0.
def S(a):
 if not a:return 0.
 b=M(a);return M([y for y in a if y>=b])
def C(t,v):
 s=sorted(v);L=[math.log(x)for x in s];B=None
 for i in range(len(s)-1):
  if L[i+1]-L[i]>.8 and s[i]<.2*M(s[i+1:]):
   if B is None or s[i]>B:B=s[i]
 A=[(x,math.log(y))for x,y in zip(t,v)if B is None or y>B]
 F=[x for x,y in zip(t,v)if B is not None and y<=B]
 V=[b for _,b in A]
 n=len(A)
 if n<15 or A[-1][0]-A[0][0]<14:return'insufficient_data',None
 G=[0]*n
 for i in range(n):
  if i==0:
   if abs(V[0]-V[1])>.8 and abs(V[1]-V[2])<.3:G[0]=1
  elif i==n-1:
   if abs(V[-1]-V[-2])>.8 and abs(V[-2]-V[-3])<.3:G[-1]=1
  else:
   a,b,c=V[i-1],V[i],V[i+1]
   if abs(b-a)>.6 and abs(b-c)>.6 and abs(c-a)<.3:
    p=M(V[max(0,i-5):i]+V[i+1:i+6])
    if abs(a-p)<.35 and abs(c-p)<.35 and not any(abs(x-b)<.3 for x in V[max(0,i-8):i]+V[i+1:i+9]):G[i]=1
 D=[(x,y)for (x,y),g in zip(A,G)if not g];m=len(D);T=[x[0]for x in D];Y=[x[1]for x in D]
 nb=96;sp=(T[-1]-T[0])/nb or 1;bb=[[]for _ in range(nb)]
 for i in range(m):
  bb[min(nb-1,int((T[i]-T[0])/sp))].append(Y[i])
 U=[T[0]+(b+.5)*sp for b in range(nb)if bb[b]];W=[M(q)for q in bb if q];Wb=[M(q)if q else None for q in bb]
 def rf(t0):
  x=[max(0.,u-t0)for u in U];n=len(U)
  sx=sum(x);sxx=sum(v*v for v in x);sy=sum(W);sxy=sum(a*b for a,b in zip(x,W));syy=sum(w*w for w in W)
  den=n*sxx-sx*sx
  if den<=0:return 0,0,1e18
  s=(n*sxy-sx*sy)/den;a=(sy-s*sx)/n;rss=syy-a*sy-s*sxy
  se=((rss/(n-2)/(sxx-sx*sx/n))**.5)if rss>0 else 0
  return(99 if se==0 else s/se),s,rss
 def ft():
  B=len(U)
  if B<12:return None
  bt=-1;bs=0;btst=0
  for j in range(3,B-3):
   tst,s,rss=rf(U[j])
   if s>0 and tst>btst:btst=tst;bt=j;bs=s
  return(btst,bs,U[bt])if bt>=0 else None
 def okon(t0):
  pr=[i for i in range(m)if T[i]<t0];po=[i for i in range(m)if T[i]>=t0]
  return len(pr)>=6 and pr and T[pr[-1]]-T[pr[0]]>=10 and len(po)>=7 and po and T[po[-1]]-T[po[0]]>=14
 def lab(t0):
  pv=[Y[i]for i in range(m)if T[i]>=t0];rv=[T[i]for i in range(m)if T[i]>=t0];q=len(pv)
  e1=S(pv[:max(1,q//4)]);l1=S(pv[-max(1,q//4):]);pt=rv[-1]-rv[0]
  for i in range(q):
   w=pv[i:i+5]
   if len(w)>=3 and S(w)>=l1-.1:pt=rv[i]-rv[0];break
  return'sustained_rise'if l1-e1>.15 and pt>.3*(rv[-1]-rv[0])else'step_stable'
 def psl(t0):
  q=[(x,y)for x,y in zip(T,Y)if x>=t0];n=len(q)
  if n<5:return 9
  mx=sum(x for x,_ in q)/n;my=sum(y for _,y in q)/n
  sxx=sum((x-mx)**2 for x,_ in q)
  return sum((x-mx)*(y-my)for x,y in q)/sxx if sxx>0 else 9
 def rs(t0):
  a=[w for u,w in zip(U,W)if u<t0];b=[w for u,w in zip(U,W)if u>=t0]
  if not a or not b:return 1e18
  ma=sum(a)/len(a);mb=sum(b)/len(b)
  return sum((w-ma)**2 for w in a)+sum((w-mb)**2 for w in b)
 PN,QN,LN=(60,15,30)if m>2000 else(30,5,10)
 def d(k):return S(Y[k:k+QN])-S(Y[max(0,k-PN):k])
 def d2(k):
  p=Y[k:k+QN];q=sorted(Y[max(0,k-PN):k])
  return M(p)-q[len(q)*9//10-1]if len(p)>=3 and q else-9.
 def dl(k):
  p=Y[k:k+LN]
  return S(p)-S(Y[max(0,k-PN):k])if len(p)>=5 else d(k)
 def rt(k,p):
  P=S(Y[max(0,k-30):k])
  if p-P<.3:return 0
  o=[Y[j]for j in range(k)if T[j]<T[k]-14]
  if len(o)<4:return 0
  b=-1e9
  for j in range(max(1,len(o)-9)):b=max(b,S(o[j:j+10]))
  return b-P>.3 and abs(b-p)<.2
 def wb(k):
  j=k
  while j>0 and T[j]-T[j-1]<=3:
   if S(Y[j:j+3])-S(Y[max(0,j-5):j])>.1:j-=1
   else:break
  return j
 st=max(1,m//2000);X=[];res=None
 for k in range(6,m,st):
  if T[k-1]-T[0]>=10 and len(Y[k:k+QN])>=3 and d(k)>.15 and d2(k)>0 and dl(k)>.15:
   k2=k;P=S(Y[max(0,k-30):k])
   for g in range(k+1,min(m,k+5)):
    if T[g]-T[g-1]>4 and M(Y[k:g])<=P+.1:k2=g;break
   if k2!=k and not(d(k2)>.15 and d2(k2)>0 and dl(k2)>.15):continue
   if k2 not in X:X.append(k2)
 for k in X:
  P=S(Y[max(0,k-30):k]);p=S(Y[k:k+QN]);u=Y[k+2:k+4]
  w=Y[max(0,k-PN-10):max(0,k-10)]
  pc=M(w)if len(w)>=15 else M(Y[max(0,k-PN):k])
  if u and M(u)<=pc+.08:continue
  j=k
  while j<m and Y[j]>P+.075:j+=1
  e=j-k;z=T[j-1]-T[k]if e else 0;a=M(Y[j:j+5])if j<m else P
  r=T[k]-T[0]<10 or(F and any(T[k]-15<=f<=T[k] for f in F))
  if e and Y[k]>=max(Y[k:j])-1e-9 and e<=6 and z<=6 and Y[j-1]<Y[k]-.15 and a<=P+.15 and r:continue
  if e and e<=4 and z<1.5 and j<m and Y[j]<P+.06 and a<=P+.15:continue
  if rt(k,p):continue
  q=m-k;Q=T[-1]-T[k]
  if q>=7 and Q>=14 and k>=6 and T[k-1]-T[0]>=10:
   O=Y[k:];R=T[k:];pk=-1e9
   for i in range(len(O)):
    w=O[i:i+7]
    if len(w)>=4:pk=max(pk,S(w))
   N=R[-1]-R[0]
   e1=S([y for y,u in zip(O,R)if u<=R[0]+.25*N]or O[:5])
   l1=S([y for y,u in zip(O,R)if u>=R[-1]-.25*N]or O[-5:])
   on=T[wb(k)]
   if pk-P<.12:continue
   if l1-P<.5*(pk-P) and pk-l1>.25:res=('spike_recovery',on);break
   pt=Q
   for i in range(len(O)):
    w=O[i:i+5]
    if len(w)>=3 and S(w)>=l1-.1:pt=R[i]-R[0];break
   res=('sustained_rise',on)if l1-e1>.2 and pt>.3*Q else('step_stable',on)
   break
  break
 if res:
  if res[0]!='spike_recovery':
   f=ft()
   if f and f[0]>5 and f[1]*(U[-1]-f[2])>.2 and f[2]<res[1]-1 and rf(f[2])[2]<rs(res[1])and psl(res[1])<.03:
    o2=f[2]
    if not okon(o2):return res
    if lab(o2)=='sustained_rise':return'sustained_rise',o2
  return res
 if m>=15:
  B=Y[:-8];P0=S(B);m0=M(B);g0=1.4826*M([abs(x-m0)for x in B]);h=min(.45,max(.3,3*g0))
  j=m-1;lw=0;rg=[]
  while j>=0:
   if Y[j]>P0+.15:rg.append(j);lw=0
   else:
    lw+=1
    if lw>=2:break
   j-=1
  rg.sort();tl=[i for i in rg if Y[i]>P0+h]
  if tl and Y[-1]>P0+.15 and not rt(rg[0],S([Y[i]for i in tl])):
   f=rg[0];md=(T[f-1]+T[f])/2 if f>0 else T[f]
   if(2<=len(tl)<=5 and T[-1]-md<7)or(len(tl)>5 and T[-1]-md<14)or(2<=len(tl)<7 and T[-1]-md>=7):return'insufficient_data',None
 G0=M(Y)
 for k in range(6,m-1):
  if T[k-1]-T[0]<10:continue
  j=min(nb-1,int((T[k]-T[0])/sp));cb=Wb[j-1]if j>0 and Wb[j-1]is not None else G0
  if Y[k]<=cb+.25 or Y[k+1]<=cb+.25:continue
  P=S(Y[max(0,k-30):k]);e=0
  while k+e<m and Y[k+e]>P+.25:e+=1
  if 2<=e<=8 and T[k+e-1]-T[k]>=.5 and max(Y[k:k+e])>=P+.4 and m-k>=7 and T[-1]-T[k]>=14:
   a=M(Y[k+e:k+e+8])if k+e<m else P
   if a<=P+.15 and not rt(k,max(Y[k:k+e]))and not(F and any(T[k]-15<=f<=T[k] for f in F)):return'spike_recovery',T[k]
 f=ft()
 if f and f[0]>5 and f[1]*(U[-1]-f[2])>.25:
  o2=f[2]
  if not okon(o2):return'no_change',None
  P0=S(Y[:max(1,m//3)]);L1=S(Y[-max(1,m//3):])
  if L1-P0>.2:return lab(o2),o2
 return'no_change',None
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for p in sorted(glob.glob(I+'/*.in')):
 d=json.load(open(p));l,o=C(d['timestamps'],d['values'])
 open(O+'/'+p.split('/')[-1][:-3]+'.out','w').write(json.dumps({'label':l,'onset_time':o})+chr(10))
