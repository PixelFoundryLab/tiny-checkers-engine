import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,d):
 r=u.Request(E+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
F="abcdefgh"
N=[];J=[]
for i in range(32):
 r=i>>2;k=i&3;f=2*k+(r&1);n=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df
  if 0<=a<8 and 0<=c<8:
   t=(a<<2)+((c-(a&1))//2);n.append((t,dr))
   a2=r+2*dr;c2=f+2*df
   if 0<=a2<8 and 0<=c2<8:j.append((t,(a2<<2)+((c2-(a2&1))//2),dr))
 N.append(n);J.append(j)
def sq(s):
 return ((int(s[1])-1)<<2)+((ord(s[0])-97-((int(s[1])-1)&1))//2)
def jp(b,i,p,pa,ca,out,s):
 f=1 if s==0 else -1;y=False
 for m,l,dr in J[i]:
  if b[m] and (b[m]<3)!=(s==0) and not b[l] and (p%2==0 or dr==f):
   y=True;q=b[m];b[m]=0;b[i]=0;b[l]=p
   r=l>>2
   if p%2 and (r==7 if s==0 else r==0):out.append((pa+(l,),ca+(m,)))
   else:jp(b,l,p,pa+(l,),ca+(m,),out,s)
   b[l]=0;b[i]=p;b[m]=q
 if not y and ca:out.append((pa,ca))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==0):jp(b,i,p,(i,),(),c,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==0):
   for t,dr in N[i]:
    if not b[t] and (p%2==0 or dr==(1 if s==0 else -1)):m.append(((i,t),()))
 return m
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+4*(i>>2)+(8 if i<4 else 0)
  elif p==2:t+=155
  elif p==3:t-=100+4*(7-(i>>2))+(8 if i>27 else 0)
  elif p==4:t-=155
 return t if s==0 else -t
D=6;LM=20000;NC=[0]
class C(Exception):pass
def ap(b,pa,ca):
 p=b[pa[0]];b[pa[0]]=0
 for c in ca:b[c]=0
 r=pa[-1]>>2
 if p%2 and (r==7 or r==0):p+=1
 b[pa[-1]]=p
def un(b,pa,ca,p0,cp):
 b[pa[-1]]=0;b[pa[0]]=p0
 for c,v in zip(ca,cp):b[c]=v
def qs(b,s,a,be):
 NC[0]+=1
 if NC[0]>LM:raise C
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 mv=gen(b,s)
 if mv and mv[0][1]:
  for pa,ca in mv:
   p0=b[pa[0]];cp=[b[c] for c in ca];ap(b,pa,ca)
   v=-qs(b,1-s,-be,-a)
   un(b,pa,ca,p0,cp)
   if v>a:a=v
   if a>=be:break
 return a
def sr(b,s,d,a,be):
 NC[0]+=1
 if NC[0]>LM:raise C
 if d==0:return qs(b,s,a,be)
 mv=gen(b,s)
 if not mv:return -10000-d
 mv.sort(key=lambda m:-len(m[1]))
 w=-99999
 for pa,ca in mv:
  p0=b[pa[0]];cp=[b[c] for c in ca];ap(b,pa,ca)
  v=-sr(b,1-s,d-1,-be,-a)
  un(b,pa,ca,p0,cp)
  if v>w:w=v
  if w>a:a=w
  if a>=be:break
 return w
def choose(pos,legal):
 if len(legal)==1:return legal[0]
 z=pos.split();b=bytearray(0 if c=='.' else 1 if c=='b' else 2 if c=='B' else 3 if c=='w' else 4 for c in z[0]);s=0 if z[1]=='b' else 1
 best=legal[0];bv=-10**9;NC[0]=0
 for lm in legal:
  pa=tuple(sq(lm[k:k+2]) for k in range(0,len(lm),2))
  ca=[]
  for a,c in zip(pa,pa[1:]):
   if abs((a>>2)-(c>>2))==2:
    r=(a>>2+c>>2)//2;f=(2*(a&3)+((a>>2)&1)+2*(c&3)+((c>>2)&1))//2;ca.append((r<<2)+((f-(r&1))//2))
  ca=tuple(ca)
  p0=b[pa[0]];cp=[b[c] for c in ca];ap(b,pa,ca)
  try:v=-sr(b,1-s,D-1,-10**9,10**9)
  except C:v=-10**8
  un(b,pa,ca,p0,cp)
  if v>bv:bv=v;best=lm
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=choose(g["position"],g["legal_moves"])
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:
   for mv in g["legal_moves"]:
    try:g=post("/move",{"game":g["game"],"move":mv});break
    except Exception:pass
   else:sys.exit("move failed")
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
