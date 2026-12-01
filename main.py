import json as j,os,urllib.request as u
V=os.environ["MAKEFUN_ENV_URL"]
M=100000
b=[1<<i for i in range(64)]
g=[2*s+(s//4)%2 for s in range(32)]
S=[[q+8*d+e if 0<=q//8+d<8 and 0<=q%8+e<8 else -1 for d,e in((1,-1),(1,1),(-1,-1),(-1,1))]for q in range(64)]
J=[[S[S[q][d]][d] if S[q][d]>=0 else -1 for d in range(4)]for q in range(64)]
R=[0]*64;k=[0]*64
for s,(x,y) in enumerate(zip('5eae66657bb8add9cggdhkkglmmm6665','06936c936cf9cif99fic9fc639c63960')):R[g[s]]=int(x,36)-6;k[g[s]]=int(y,36)-6
A=int('01'*8,16)
I=A<<7
H=(255<<56,255)
T=2**64-1
D=(7,9,-9,-7)
TT={}
n=0;o=0;a=0
def W(f,s,w,d,t,o,e,sd,out):
 y=0
 for h in d:
  l=J[s][h]
  if l>=0 and not(o>>l)&1:
   m=S[s][h]
   if(e>>m)&1:
    y=1;v=t|b[m];z=(not w)and((H[sd]>>l)&1)
    if z:out.append(f|(l<<6)|(1<<12)|(v<<13))
    else:W(f,l,w,d,v,o&~b[m],e&~b[m],sd,out)
 if not y and t:out.append(f|(s<<6)|(t<<13))
def U(z,v,e,d,sd,K,out):
 s=D[d];o=T^e;u=A if d%2==0 else I;w=A^I^u
 if s>0:m=((z&~u)<<s)&v;q=((m<<s)&e)&~w
 else:m=((z&~u)>>-s)&v;q=((m>>-s)&e)&~w
 while q:
  l=(q&-q).bit_length()-1;q&=q-1;f=l-2*s;w=(K>>f)&1
  y=(0,1,2,3)if w else((0,1)if sd==0 else(2,3))
  if d in y:W(f,f,w,y,0,o&~b[f],v,sd,out)
def C(B,W,K,sd):
 z=B if sd==0 else W;v=W if sd==0 else B;e=T^(B|W);out=[];m=z&K
 for d in((0,1)if sd==0 else(2,3)):U(z&~K,v,e,d,sd,K,out)
 for d in range(4):U(m,v,e,d,sd,K,out)
 return list(set(out))
def Q(B,W,K,sd):
 z=B if sd==0 else W;e=T^(B|W);out=[];w=(0,1)if sd==0 else(2,3)
 for x,y in((z&~K,w),(z&K,(0,1,2,3))):
  for d in y:
   s=D[d];u=A if d%2==0 else I
   q=(((x&~u)<<s)&T&e)if s>0 else((x&~u)>>-s&e)
   while q:
    l=(q&-q).bit_length()-1;q&=q-1;f=l-s;h=(K>>f)&1
    out.append(f|(l<<6)|(((not h and((H[sd]>>l)&1))<<12)))
 return out
def E(B,W,K,sd):
 r=B&~K;s=B&K;w=W&~K;x=W&K
 m=100*(r.bit_count()-w.bit_count())+130*(s.bit_count()-x.bit_count());p=0
 for v,y,z in((r,R,1),(s,k,1),(w,R,-1),(x,k,-1)):
  while v:
   l=(v&-v).bit_length()-1;v&=v-1;p+=z*y[l if z>0 else 63-l]
 q=m+p+int(m*(24-(B|W).bit_count())/96)
 return q if sd==0 else -q
def P(B,W,K,sd,code):
 f=code&63;l=(code>>6)&63;w=(code>>12)&1;p=code>>13;y=(K>>f)&1
 if sd==0:B2=(B&~b[f])|b[l];W2=W&~p
 else:W2=(W&~b[f])|b[l];B2=B&~p
 K2=K&~p&~b[f]
 if y or w:K2|=b[l]
 return B2,W2,K2
def F(B,W,K,sd,d,al,be,pl,q):
 global n,a
 n+=1
 if n>o:a=1;return 0
 if q>=40:return 0
 v=C(B,W,K,sd)
 if not v:
  if d<=0:return E(B,W,K,sd)
  v=Q(B,W,K,sd)
  if not v:return -M+pl
 h=(B,W,K,sd,q);e=TT.get(h);r=e[3] if e and e[0]>=d else -1
 if r>=0 and(e[2]==0 or(e[1]>=be if e[2]==1 else e[1]<=al)):return e[1]
 z=[]
 for code in v:
  p=code>>13
  if code==r:s=1<<30
  elif p:s=(1<<27)+p.bit_count()*400+(p&K and 300)+((code>>12)&1)*100
  elif(code>>12)&1:s=1<<26
  else:s=0
  z.append((-s,code))
 z.sort();a0=al;u=-M-1;bc=0
 for _,code in z:
  B2,W2,K2=P(B,W,K,sd,code);p=code>>13;w=(code>>12)&1
  s=-F(B2,W2,K2,sd^1,d-1,-be,-al,pl+1,0 if p else q+1)
  if a:return 0
  if s>u:u=s;bc=code
  if s>al:al=s
  if al>=be:
   break
 if len(TT)<4e5 and(not e or d>=e[0]):TT[h]=(d,u,(u<=a0)*2+(u>=be),bc)
 return u
def q(s):return (int(s[1])-1)*8+ord(s[0])-97
def c(p,l):
 global n,a,o
 B=W=K=0;s=p.split()
 for i,h in enumerate(s[0]):
  if h!='.':
   y=b[g[i]]
   if h.isupper():K|=y;h=h.lower()
   if h=='b':B|=y
   else:W|=y
 sd=0 if s[1]=='b' else 1;u=int(s[2])if len(s)>2 else 0
 d={}
 for m in l:
  t=[q(m[i:i+2])for i in range(0,len(m),2)];w=0
  for x,y in zip(t,t[1:]):
   if abs(y-x)in(14,18):w|=b[(x+y)//2]
  f,h=t[0],t[-1];y=(K>>f)&1;z=1 if(not y and((H[sd]>>h)&1))else 0
  d[m]=f|(h<<6)|(z<<12)|(w<<13)
 if len(d)==1:return list(d)[0]
 r=list(d);R=r[0];o=30000
 for e in range(1,17):
  n=0;a=0;z=[]
  for m in r:
   y=d[m];B2,W2,K2=P(B,W,K,sd,y);p=y>>13
   s=-F(B2,W2,K2,sd^1,e-1,-M-1,M+1,1,0 if p else u+1)
   if a:break
   z.append((s,m))
  if a:break
  z.sort(reverse=True);r=[m for _,m in z];R=z[0][1]
 return R
def p(a,y):
 with u.urlopen(u.Request(V+a,data=j.dumps(y).encode()))as s:return j.load(s)
while(y:=p("/game",{}))["status"]!="done":
 while y["status"]=="your_move":y=p("/move",{"game":y["game"],"move":c(y["position"],y["legal_moves"])})
