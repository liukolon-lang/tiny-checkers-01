import json,os,sys,random,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")
NM=[];AD=[];JP=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;NM.append("abcdefgh"[f]+str(r+1));AD.append([]);JP.append([])
 for df,dr in ((1,1),(-1,1),(1,-1),(-1,-1)):
  f2,r2=f+df,r+dr
  if 0<=f2<8 and 0<=r2<8:
   m=r2*4+f2//2;AD[i].append((m,dr));f3,r3=f2+df,r2+dr
   if 0<=f3<8 and 0<=r3<8:JP[i].append((m,r3*4+f3//2,dr))
V={".":0,"b":1,"B":2,"w":-1,"W":-2}
SQ=(3,6,6,3,7,12,12,7,9,15,15,9,11,17,17,11,11,17,17,11,9,15,15,9,7,12,12,7,3,6,6,3)
random.seed(987654321)
Z=[[random.getrandbits(64) for _ in range(32)] for _ in range(5)]
H=[0]
def dfs(b,pos,pc,s,path,mids,out):
 for mid,l,dr in JP[pos]:
  if abs(pc)==1 and (pc==1)!=(dr>0):continue
  if b[mid]*s<0 and b[l]==0:
   cap=b[mid];b[mid]=0;b[pos]=0;cr=abs(pc)==1 and (l>=28 or l<4);b[l]=pc*2 if cr else pc
   if cr:out.append((path+[l],mids+[mid]))
   else:
    n=len(out);dfs(b,l,pc,s,path+[l],mids+[mid],out)
    if len(out)==n:out.append((path+[l],mids+[mid]))
   b[mid]=cap;b[l]=0;b[pos]=pc
def gen(b,s):
 out=[]
 for i,p in enumerate(b):
  if p*s>0:dfs(b,i,p,s,[i],[],out)
 if out:return out
 for i,p in enumerate(b):
  if p*s<=0:continue
  for j,dr in AD[i]:
   if p==1 and dr<0 or p==-1 and dr>0:continue
   if b[j]==0:out.append(([i,j],[]))
 return out
def do(b,mv):
 path,mids=mv;pc=b[path[0]];tk=[b[x] for x in mids];b[path[0]]=0;H[0]^=Z[pc+2][path[0]]
 for x,y in zip(mids,tk):b[x]=0;H[0]^=Z[y+2][x]
 e=path[-1];cr=abs(pc)==1 and (e>=28 or e<4);np=pc*2 if cr else pc;b[e]=np;H[0]^=Z[np+2][e]
 return pc,tk
def un(b,mv,st):
 path,mids=mv;pc,tk=st;e=path[-1];H[0]^=Z[b[e]+2][e];b[e]=0;b[path[0]]=pc;H[0]^=Z[pc+2][path[0]]
 for x,y in zip(mids,tk):b[x]=y;H[0]^=Z[y+2][x]
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+SQ[i]+(i//4)*3+(6 if i<4 else 0)
  elif p==-1:t-=100+SQ[31-i]+(7-i//4)*3+(6 if i>=28 else 0)
  elif p:t+=(315 if 9<=i<=22 else 300)*(1 if p>0 else -1)
 return t*s
N=[0];BUD=[25000]
class TO(Exception):pass
TT={}
def cs(b,mv):return sum(abs(b[x])*3+1 for x in mv[1])
def qs(b,s,a,be):
 ms=gen(b,s)
 if not ms:return -99999+s
 if not ms[0][1]:return ev(b,s)
 N[0]+=1
 if N[0]>BUD[0]:raise TO
 ms.sort(key=lambda mv:-cs(b,mv))
 best=-10**9
 for mv in ms:
  st=do(b,mv)
  try:v=-qs(b,-s,-be,-a)
  finally:un(b,mv,st)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def ab(b,s,d,a,be,ply):
 ms=gen(b,s)
 if not ms:return -99999+ply
 if d==0:return qs(b,s,a,be) if ms[0][1] else ev(b,s)
 N[0]+=1
 if N[0]>BUD[0]:raise TO
 k=(H[0],s)
 h=TT.get(k);tm=h[3] if h else None
 if h and h[0]>=d:
  if h[2]==0:return h[1]
  if h[2]==1:a=max(a,h[1])
  else:be=min(be,h[1])
  if a>=be:return h[1]
 ms.sort(key=lambda mv:(tuple(mv[0])==tm,cs(b,mv)),reverse=True)
 best=-10**9;fl=2;bm=None
 for n,mv in enumerate(ms):
  st=do(b,mv)
  try:
   if n==0:v=-ab(b,-s,d-1,-be,-a,ply+1)
   else:
    v=-ab(b,-s,d-1,-a-1,-a,ply+1)
    if a<v<be:v=-ab(b,-s,d-1,-be,-a,ply+1)
  finally:un(b,mv,st)
  if v>best:best=v;bm=mv
  if v>a:a=v;fl=0 if v<be else fl
  if a>=be:fl=1;break
 TT[k]=(d,best,fl,tuple(bm[0]) if bm else tm)
 return best
def choose(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 N[0]=0;TT.clear();bm=ms[0];H[0]=0
 for i,p in enumerate(b):
  if p:H[0]^=Z[p+2][i]
 for d in range(1,22):
  try:
   a=-10**9;cur=bm
   for mv in ms:
    st=do(b,mv)
    try:v=-ab(b,-s,d-1,-10**9,-a,1)
    finally:un(b,mv,st)
    if v>a:a=v;cur=mv
   bm=cur;ms.remove(bm);ms.insert(0,bm)
  except TO:break
 return bm
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(p+": "+str(e))
if U:
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=[V[c] for c in f[0]];s=1 if f[1]=="b" else -1
   mv=choose(b,s);g=post("/move",{"game":g["game"],"move":"".join(NM[x] for x in mv[0])})
