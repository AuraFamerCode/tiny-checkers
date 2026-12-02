import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,d):
 try:
  q=U.Request(E+p,json.dumps(d).encode(),{"content-type":"application/json"})
  with U.urlopen(q) as r:return json.load(r)
 except Exception as x:return {"status":"over","legal_moves":[]}
B="abcdefgh"
def X(r,f):return 4*r+f//2
def Y(s):return(s//4,s%4*2+s//4%2)
def W(m):return X(int(m[1])-1,B.index(m[0]))
N={}
for s in range(32):
 r,f=Y(s)
 for d in range(4):
  a,b=r+(1,-1,1,-1)[d],f+(1,1,-1,-1)[d]
  if 0<=a<8 and 0<=b<8:N[s,d]=X(a,b)
D=((0,2),(1,3))
MN=[0,1,3,5,8,11,14,17]
def V(b):
 v=0
 for i,c in enumerate(b):
  r,f=i//4,i%4*2+i//4%2
  if c=="b":v+=100+MN[r]+2*(r>0)
  elif c=="B":v+=130+10-abs(r-3)-abs(f-3)
  elif c=="w":v-=100+MN[7-r]+2*(r<7)
  elif c=="W":v-=130+10-abs(r-3)-abs(f-3)
 return v
def J(b,s,p,path,side,o):
 ds=(0,1,2,3) if p.isupper() else D[side!="b"]
 f=0
 for d in ds:
  m=N.get((s,d))
  t=N.get((m,d)) if m is not None else None
  if t is None or b[m]=="." or b[m].lower()==side or b[t]!=".":continue
  f=1
  c=b[:]
  c[m]="."
  c[s]="."
  c[t]=p
  if (p=="b" and t>27) or (p=="w" and t<4):o.append(path+[t])
  else:J(c,t,p,path+[t],side,o)
 if not f and len(path)>1:o.append(path)
def G(b,side):
 o=[]
 for s in range(32):
  c=b[s]
  if c!="." and c.lower()==side:J(b,s,c,[s],side,o)
 if o:return o
 for s in range(32):
  c=b[s]
  if c.lower()!=side:continue
  for d in ((0,1,2,3) if c.isupper() else D[side!="b"]):
   t=N.get((s,d))
   if t is not None and b[t]==".":o.append([s,t])
 return o
def M(b,path):
 c=b[:]
 p=c[path[0]]
 c[path[0]]="."
 for i in range(1,len(path)):
  a,z=path[i-1],path[i]
  r,f=Y(a)
  q,e=Y(z)
  if abs(r-q)>1:c[X((r+q)//2,(f+e)//2)]="."
  c[z]="B" if p=="b" and z>27 else "W" if p=="w" and z<4 else p
 return c
CN=[0]
LIM=30000
def S(b,side,d,a,be,pl):
 CN[0]+=1
 ms=G(b,side)
 if not ms:return -9000+pl
 if d<1 and len(ms[0])<3:return V(b) if side=="b" else -V(b)
 ms.sort(key=lambda p:-len(p))
 best=-99999
 for p in ms:
  v=-S(M(b,p),"w" if side=="b" else "b",d-1,-be,-a,pl+1)
  if v>best:
   best=v
   if v>a:a=v
   if a>=be:break
 return best
def C(pos,legal):
 b=list(pos.split()[0])
 side=pos.split()[1]
 ms=[(m,[W(m[i:i+2]) for i in range(0,len(m),2)]) for m in legal]
 bs=ms[0][0]
 for d in range(1,12):
  a=-99999
  sc=[]
  for m,p in ms:
   v=-S(M(b,p),"w" if side=="b" else "b",d-1,-99999,-a,1)
   sc.append((v,m))
   if v>a:a=v
   if CN[0]>LIM:break
  sc.sort(key=lambda x:-x[0])
  bs=sc[0][1]
  if CN[0]>LIM:break
  ms=[(m,[W(m[i:i+2]) for i in range(0,len(m),2)]) for v,m in sc]
 return bs
while 1:
 g=P("/game",{})
 while g.get("status")=="your_move":
  CN[0]=0
  try:mv=C(g["position"],g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
 if g.get("status")=="done":break
