import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
M=100000;D=16000
S=[[-1]*32 for _ in range(4)];J=[[-1]*32 for _ in range(4)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[d][s]=x*4+(y-x%2)//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[d][s]=x*4+(y-x%2)//2
P=[0]*32;Q=[0]*32;A=[0,2,4,7,11,16,22,0]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6) else(4 if f==4 else 0)
 P[s]=m;Q[s]=3*(min(f,7-f)+min(r,7-r))-6
T={};N=[0];L=[0];X=[0]
def j(q,k,o,t,a,z,v,w):
 y=0;d=(0,1,2,3) if k else range(w*2,w*2+2)
 for i in d:
  l=J[i][q]
  if l<0 or(o>>l)&1:continue
  m=S[i][q]
  if not(t>>m)&1:continue
  y=1;c=a|(1<<m)
  if not k and((w==0 and l>=28)or(w==1 and l<4)):v.append((z,l,c,1))
  else:j(l,k,o&~(1<<m),t&~(1<<m),c,z,v,w)
 if not y and a:v.append((z,q,a,0))
def g(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;v=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  j(q,(K>>q)&1,o&~b,t,0,q,v,s)
 if v:return v
 m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  k=(K>>q)&1;d=(0,1,2,3) if k else range(s*2,s*2+2)
  for i in d:
   y=S[i][q]
   if y<0 or(o>>y)&1:continue
   v.append((q,y,0,1 if(not k and((s==0 and y>=28)or(s==1 and y<4)))else 0))
 return v
def ev(B,W,K):
 a=0;p=0;m=B
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if(K>>q)&1:a+=300;p+=Q[q]
  else:a+=100;p+=P[q]
 m=W
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if(K>>q)&1:a-=300;p-=Q[31-q]
  else:a-=100;p-=P[31-q]
 n=(B|W).bit_count()
 return a+p+a*(24-n)//96
def k(B,W,K,s,q,m):
 f,t,y,c=m;X=(1<<f)|(1<<t)
 if s==0:B2=B^X;W2=W&~y
 else:W2=W^X;B2=B&~y
 K2=K&~y
 if(K>>f)&1:K2^=X
 elif c:K2|=1<<t
 return B2,W2,K2,1-s,0 if y else q+1
def n(B,W,K,s,q,y,d,A_,B_,p):
 N[0]+=1
 if L[0]>0 and N[0]>=L[0]:X[0]=1;return 0
 if q>=40 or y>=400:return 0
 ms=g(B,W,K,s)
 if not ms:return -M+p
 if p>=128 or(d<=0 and ms[0][2]==0):
  z=ev(B,W,K);return z if s==0 else -z
 key=(B,W,K,s,q,400-y if 400-y<32 else 32);z=T.get(key);tm=None
 if z:
  d0,s0,fl,m0=z
  if d0>=d:
   if fl==0:return s0
   if fl==1 and s0>=B_:return s0
   if fl==2 and s0<=A_:return s0
  tm=m0
 def o(m):
  f,t,c,cr=m
  if tm and f==tm[0] and t==tm[1]:return 999999
  if c:return 500000+(c.bit_count()+2*(c&K).bit_count())*100+(50 if cr else 0)
  return 400000 if cr else 0
 ms.sort(key=o,reverse=True)
 a0=A_;bt=-M-1;bm=ms[0]
 for m in ms:
  B2,W2,K2,s2,q2=k(B,W,K,s,q,m)
  z=-n(B2,W2,K2,s2,q2,y+1,d-1,-B_,-A_,p+1)
  if X[0]:return 0
  if z>bt:bt=z;bm=m
  if z>A_:A_=z
  if A_>=B_:break
 T[key]=(d,bt,2 if bt<=a0 else(1 if bt>=B_ else 0),bm)
 return bt
def r(B,W,K,s,q,y):
 ms=g(B,W,K,s)
 if len(ms)==1:return ms[0]
 o=ms[:];bt=ms[0]
 for d in range(1,65):
  N[0]=0;L[0]=D if d>1 else 0;X[0]=0;A_=-M-1;sc=[]
  for m in o:
   B2,W2,K2,s2,q2=k(B,W,K,s,q,m)
   z=-n(B2,W2,K2,s2,q2,y+1,d-1,-M-1,-A_,1)
   if X[0]:break
   sc.append((z,m))
   if z>A_:A_=z
  if X[0]:break
  sc.sort(key=lambda x:-x[0]);o=[m for z,m in sc];bt=o[0]
  if sc[0][0]>=M-200:break
 return bt
def p(pos):
 f=pos.split();s=f[0]
 B=sum(1<<i for i,c in enumerate(s) if c in'bB')
 W=sum(1<<i for i,c in enumerate(s) if c in'wW')
 K=sum(1<<i for i,c in enumerate(s) if c in'BW')
 return B,W,K,0 if f[1]=='b' else 1,int(f[2])
def c(ph):
 ss=[];cp=0
 for i in range(0,len(ph),2):
  r=int(ph[i+1])-1;f=ord(ph[i])-97
  ss.append(r*4+(f-r%2)//2)
 for x,y in zip(ss,ss[1:]):
  if abs(x//4-y//4)==2:cp|=1<<((x+y)//2)
 return ss[0],ss[-1],cp
def h(g):
 B,W,K,s,q=p(g["position"]);m=r(B,W,K,s,q,g["plies"]);f,t,cc,_=m
 for mv in g["legal_moves"]:
  ff,tt,xx=c(mv)
  if ff==f and tt==t and xx==cc:return mv
 return g["legal_moves"][0]
def t(ph,bd):
 rq=u.Request(U+ph,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(rq) as z:return json.load(z)
 except u.HTTPError as ex:sys.exit(ex)
while True:
 E=t("/game",{})
 if E["status"]=="done":break
 while E["status"]=="your_move":
  E=t("/move",{"game":E["game"],"move":h(E)})
