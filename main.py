import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
D=[(-1,-1),(1,-1),(-1,1),(1,1)]
def idx(f,r):return r*4+(f-r%2)//2
def nm(s):r=s//4;f=(s%4)*2+(r%2);return "abcdefgh"[f]+str(r+1)
def gen(b,sd):
 caps=[];m=[]
 for s in range(32):
  p=b[s]
  if p==0 or ((sd==0)!=(p in (1,2))):continue
  k=p in (2,4);r=s//4;f=(s%4)*2+(r%2)
  ds=D if k else ((D[2],D[3]) if sd==0 else (D[0],D[1]))
  for df,dr in ds:
   f2=f+df;r2=r+dr
   if not(0<=f2<=7 and 0<=r2<=7):continue
   mid=idx(f2,r2);mm=b[mid]
   if mm==0 or ((sd==0)!=(mm in (3,4))):continue
   f3=f+2*df;r3=r+2*dr
   if not(0<=f3<=7 and 0<=r3<=7):continue
   to=idx(f3,r3)
   if b[to]!=0:continue
   caps.append((s,mid,to,k,r3))
 if caps:
  for (s,mid,to,k,r3) in caps:
   nb=b[:];nb[mid]=0;nb[s]=0;nb[to]=b[s]
   cr=(not k) and ((sd==0 and r3==7) or (sd==1 and r3==0))
   if cr:m.append(((s,to),(mid,)))
   else:_x(nb,sd,to,(s,to),(mid,),k,m)
  return m
 for s in range(32):
  p=b[s]
  if p==0 or((sd==0)!=(p in (1,2))):continue
  k=p in (2,4);r=s//4;f=(s%4)*2+(r%2)
  ds=D if k else ((D[2],D[3]) if sd==0 else (D[0],D[1]))
  for df,dr in ds:
   f2=f+df;r2=r+dr
   if not(0<=f2<=7 and 0<=r2<=7):continue
   to=idx(f2,r2)
   if b[to]==0:m.append(((s,to),()))
 return m
def _x(b,sd,s,path,caps,k,m):
 r=s//4;f=(s%4)*2+(r%2)
 ds=D if k else ((D[2],D[3]) if sd==0 else (D[0],D[1]))
 aj=0
 for df,dr in ds:
  f2=f+df;r2=r+dr
  if not(0<=f2<=7 and 0<=r2<=7):continue
  mid=idx(f2,r2);mm=b[mid]
  if mm==0 or((sd==0)!=(mm in (3,4))):continue
  f3=f+2*df;r3=r+2*dr
  if not(0<=f3<=7 and 0<=r3<=7):continue
  to=idx(f3,r3)
  if b[to]!=0:continue
  aj=1
  nb=b[:];nb[mid]=0;nb[s]=0;nb[to]=b[s]
  cr=(not k) and ((sd==0 and r3==7) or (sd==1 and r3==0))
  if cr:m.append((path+(to,),caps+(mid,)))
  else:_x(nb,sd,to,path+(to,),caps+(mid,),k,m)
 if not aj:m.append((path,caps))
def ap(b,mv):
 path,caps=mv;pc=b[path[0]];b[path[0]]=0
 for c in caps:b[c]=0
 b[path[-1]]=pc;r=path[-1]//4
 if pc==1 and r==7:b[path[-1]]=2
 if pc==3 and r==0:b[path[-1]]=4
P=[0,0,2,4,6,8,10,12]+[0]*24
def ev(b,sd):
 w=bb=0;wm=bm=0;wk=bk=0
 for s in range(32):
  p=b[s]
  if p==0:continue
  r=s//4
  if p==1:bb+=100+P[r];bm+=1
  elif p==2:bb+=140;bk+=1
  elif p==3:w+=100+P[7-r];wm+=1
  elif p==4:w+=140;wk+=1
 d=w-bb+(wm-bm)*6+(wk-bk)*12
 return d if sd==1 else -d
TT={};LIM=100000;N=0
def key(b,sd):return (tuple(b),sd)
def ng(b,sd,d,a,be):
 global N
 N+=1
 if d<=0:return qu(b,sd,a,be)
 if N>LIM:return ev(b,sd),None
 mv=gen(b,sd)
 if not mv:return -100000,None
 tm=TT.get(key(b,sd))
 if tm and tm in mv:mv.remove(tm);mv.insert(0,tm)
 caps=[x for x in mv if x[1]];qui=[x for x in mv if not x[1]];mv=caps+qui
 best=-999999;rb=None
 for m2 in mv:
  nb=b[:];ap(nb,m2);v,_=ng(nb,1-sd,d-1,-be,-a);v=-v
  if v>best:best=v;rb=m2
  if v>a:a=v
  if a>=be:break
 TT[key(b,sd)]=rb;return best,rb
def qu(b,sd,a,be):
 v=ev(b,sd)
 if v>=be:return be,None
 if v>a:a=v
 mv=[x for x in gen(b,sd) if x[1]]
 if not mv:return a,None
 best=a;rb=None
 for m in mv:
  nb=b[:];ap(nb,m);nv,_=qu(nb,1-sd,-be,-a);nv=-nv
  if nv>best:best=nv;rb=m
  if nv>a:a=nv
  if a>=be:break
 return best,rb
def think(b,sd):
 global N;rb=None
 for d in range(1,10):
  N=0;v,m=ng(b,sd,d,-999999,999999)
  if m is not None:rb=m
  if N>=LIM:break
 return rb
def post(p,bo):
 req=urllib.request.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(req) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   sd=0 if g["colour"]=="b" else 1
   b=[{".":0,"b":1,"B":2,"w":3,"W":4}[ch] for ch in g["position"].split()[0]]
   mv=think(b,sd);ms="".join(nm(s) for s in mv[0])
   if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":ms})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
