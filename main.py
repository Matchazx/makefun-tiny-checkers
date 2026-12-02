import json as J,os,urllib.request as U
V=os.environ.get("MAKEFUN_ENV_URL") or exit()
MA=100000;MN=100;KG=180
A_=[s>>2 for s in range(32)];F=[(s&3)*2+(s>>2&1) for s in range(32)]
JP=[[] for _ in range(32)];ST=[[] for _ in range(32)]
for s in range(32):
 r,f=A_[s],F[s]
 for a in(1,-1):
  for b in(-1,1):
   c,d=r+a,f+b
   if 0<=c<8 and 0<=d<8:
    t=c*4+(d>>1);ST[s].append(t);e,g=c+a,d+b
    if 0<=e<8 and 0<=g<8:JP[s].append((e*4+(g>>1),t))
MP,KP=([ord(c)-48 for c in x] for x in("/848000/155247736::7;>>:?@@@000/","*03-063-06936<9339<63960-360-30*"))
nd=ab=0;TT={}
def T(s):return chr(97+F[s])+str(A_[s]+1)
def P(p):
 q=p.split();b=w=k=0
 for i,c in enumerate(q[0]):
  if c!='.':
   v=1<<i
   if c in'bB':b|=v
   else:w|=v
   if c.isupper():k|=v
 return b,w,k,0 if q[1]=='b' else 1,int(q[2])
def K(s,p):return s-p if s>MA-300 else s+p if s<-MA+300 else s
def H(b,w,k,sd):
 sc=0
 for B,sg in((b,1),(w,-1)):
  m=B
  while m:
   l=m&-m;s=l.bit_length()-1;m^=l;kk=k>>s&1;q=s if sg>0 else 31-s;v=KG if kk else MN
   sc+=sg*(v+(KP[q] if kk else MP[q]))
 return sc
def D(f,c,kg,sg,cr,oc,th,cp,pa,ou):
 an=0
 for l,mi in JP[c]:
  if oc>>l&1 or not th>>mi&1:continue
  if not kg and(A_[l]-A_[c])*sg<=0:continue
  an=1;nc=cp|(1<<mi)
  if not kg and A_[l]==cr:
   ou.append((f,l,nc,1,pa+(l,)))
  else:D(f,l,kg,sg,cr,oc&~(1<<mi),th&~(1<<mi),nc,pa+(l,),ou)
 if not an and cp:ou.append((f,c,cp,0,pa))
def G_(b,w,k,sd):
 u,t=(b,w) if sd==0 else (w,b);o=b|w;ou=[];sg=1-2*sd;cr=7-7*sd;m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  D(s,s,k>>s&1,sg,cr,o&~(1<<s),t,0,(s,),ou)
 if ou:return ou
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;kg=k>>s&1
  for t in ST[s]:
   if o>>t&1:continue
   if not kg and(A_[t]-A_[s])*sg<=0:continue
   ou.append((s,t,0,1 if(not kg and A_[t]==cr)else 0,(s,t)))
 return ou
def M(b,w,k,sc,sd,mv,qu):
 fr,to,cp,cr,_=mv;wk=k>>fr&1;sg=1-2*sd;q=to if sd==0 else 31-to;p=fr if sd==0 else 31-fr;ds=0
 if wk:ds+=sg*(KP[q]-KP[p])
 elif cr:ds+=sg*(KG+KP[q]-MN-MP[p])
 else:ds+=sg*(MP[q]-MP[p])
 c=cp
 while c:
  l=c&-c;s=l.bit_length()-1;c^=l;ck=k>>s&1;v=KG if ck else MN;q2=31-s if sd==0 else s
  ds+=sg*(v+(KP[q2] if ck else MP[q2]))
 if sd==0:b2=(b^(1<<fr))|(1<<to);w2=w&~cp
 else:w2=(w^(1<<fr))|(1<<to);b2=b&~cp
 k2=k&~cp
 if wk:k2=(k2^(1<<fr))|(1<<to)
 elif cr:k2|=1<<to
 return b2,w2,k2,sc+ds,1-sd,0 if cp else qu+1
def O(mv,tm,sd):
 mv.sort(key=lambda m:-(m[2].bit_count()*100+(50 if m[3] else 0)+(A_[m[1]]-A_[m[0]])*(1-2*sd)))
 if tm and tm in mv:mv.remove(tm);mv.insert(0,tm)
 return mv
def C(b,w,k,sc,sd,qu,de,al,be,pl):
 global nd,ab
 nd+=1
 if nd>=14000:ab=1;return 0
 if qu>=40:return 0
 mv=G_(b,w,k,sd)
 if not mv:return -MA+pl
 if de<=0 and not mv[0][2]:return sc if sd==0 else -sc
 ke=(b,w,k,sd,qu);en=TT.get(ke);tm=None
 if en:
  tm=en[3]
  if en[0]>=de:
   s=K(en[2],pl)
   if en[1]==1:return s
   if en[1]==2 and s>=be:return s
   if en[1]==3 and s<=al:return s
 O(mv,tm,sd);be2=-MA-1;bm=mv[0];a=al
 for m in mv:
  b2,w2,k2,s2,ns,nq=M(b,w,k,sc,sd,m,qu)
  s=-C(b2,w2,k2,s2,ns,nq,de-1,-be,-a,pl+1)
  if ab:return 0
  if s>be2:
   be2=s;bm=m
   if s>a:
    a=s
    if a>=be:break
 if len(TT)>400000:TT.clear()
 fl=3 if be2<=al else 2 if be2>=be else 1
 TT[ke]=(de,fl,K(be2,-pl),bm)
 return be2
def Y(b,w,k,sc,sd,qu,lg):
 global nd,ab
 mv=G_(b,w,k,sd)
 if len(mv)==1:return "".join(T(s) for s in mv[0][4])
 mn=["".join(T(s) for s in m[4]) for m in mv]
 if set(mn)!=set(lg):return lg[0]
 bm=mv[0];pr=None
 for de in range(2,65):
  nd=0;ab=0;od=list(mv)
  if pr:od.remove(pr);od.insert(0,pr)
  a=-MA;cb=None;cs=-MA
  for m in od:
   b2,w2,k2,s2,ns,nq=M(b,w,k,sc,sd,m,qu)
   s=-C(b2,w2,k2,s2,ns,nq,de-1,-MA,-a,1)
   if ab:break
   if s>cs:cs=s;cb=m
   if s>a:a=s
  if ab or cb is None:break
  bm=cb;pr=cb
 return "".join(T(s) for s in bm[4])
def Q(pa,bo):
 q=U.Request(V+pa,data=J.dumps(bo).encode())
 try:return J.load(U.urlopen(q))
 except Exception:exit()
while True:
 g=Q("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,sd,qu=P(g["position"]);sc=H(b,w,k,sd)
  g=Q("/move",{"game":g["game"],"move":Y(b,w,k,sc,sd,qu,g["legal_moves"])})
