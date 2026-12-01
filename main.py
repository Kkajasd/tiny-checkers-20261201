import json,os,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
M,V,N=100000,275,12000
# N fixed: clock-safe
E,O=0x0F0F0F0F,0xF0F0F0F0
PM=[ord(c)-48 for c in"/848000/155247736::7;>>:?@@@000/"]
PK=[ord(c)-58 for c in"4:=7:@=7:@C=@FC==CF@=C@:7=@:7=:4"]
S1=[[sum((i>>t&1)*(V+PK[4*g+t]if i>>t+4&1 else 100+PM[4*g+t])for t in range(4))for i in range(256)]for g in range(8)]
def st(q,d):
 a=1-(d>1)*2;b=(d%2)*2-1;x=(q>>2)+a;y=(q&3)*2+(q>>2&1)+b
 return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1
CR=(0xF0000000,15)
SH=(4,3,-4,-5)
def sh(m,d):
 a=SH[d];b=a+1;m&=~0x80808080 if d in(0,2)else~0x01010101
 return((m&E)<<a|(m&O)<<b)&4294967295 if a>=0 else(m&E)>>-a|(m&O)>>-b
def cp(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;cr=CR[s];f=2*s;ms,cs=[],[]
 def jp(q,o,t,k,n,f,l,s):
  y=0
  for d in range(f,l+1):
   p=st(q,d)
   if p<0:continue
   e=st(p,d)
   if e<0 or(o>>e)&1 or not(t>>p)&1:continue
   y=1;z=k|(1<<p)
   if not n and(cr>>e)&1:ms.append(s|(e<<5)|1024);cs.append(z)
   else:jp(e,o&~(1<<p),t&~(1<<p),z,n,f,l,s)
  if not y and k:ms.append(s|(q<<5));cs.append(k)
 v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;g=(k>>q)&1
  jp(q,o&~l,t,0,g,f*(1-g),3 if g else f+1,q)
 return ms,cs
def gn(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;n=u&~k;y=u&k;f=range(2*s,2*s+2)
 for d in range(4):
  z=sh(y|n if d in f else y,d)&t
  if z and sh(z,d)&~o:return cp(b,w,k,s)
 cr=CR[s];ms,cs=[],[]
 for u_,ds in((n,f),(y,range(4))):
  for d in ds:
   e=sh(u_,d)&~o;a=SH[d];b=a+1
   while e:
    l=e&-e;q=l.bit_length()-1;e^=l
    z=q-(a if(q>>2)&1 else b)
    ms.append(z|(q<<5)|(1024 if u_ is n and(cr>>q)&1 else 0));cs.append(0)
 return ms,cs
def ev(b,w,k,s):
 x=0
 for g in range(8):
  h=4*g;x+=S1[g][(b>>h&15)|((k>>h&15)<<4)];q=(w>>h&15)|((k>>h&15)<<4);x-=S1[7-g][((q&17)<<3)|((q&34)<<1)|((q&68)>>1)|((q&136)>>3)]
 p=(b|w).bit_count()
 return(x+x*(24-p)//96)*(1,-1)[s]
NN=[0];LM=[10**9]
class AB(Exception):pass
def sr(b,w,k,s,d,a,e,p,q):
 NN[0]+=1
 if NN[0]>=LM[0]:raise AB
 if q>=40:return 0
 ms,cs=gn(b,w,k,s);n=len(ms)
 if n==0:return-M+p
 z=cs[0]!=0
 if d<=0 and not z:return ev(b,w,k,s)
 sc=[]
 for i in range(n):
  m,c=ms[i],cs[i]
  v=(1<<29)+(c.bit_count()<<4)+8*(k&c!=0)+4*(m&1024!=0)if c else 1<<28 if m&1024 else((m>>5&31)>>2 if s==0 else 7-((m>>5&31)>>2))
  sc.append((-v,m,c))
 sc.sort()
 B=-M-1
 for _,m,c in sc:
  nb,nw,nk=mk(b,w,k,s,m,c)
  v=-sr(nb,nw,nk,s^1,d-1,-e,-a,p+1,0 if c else q+1)
  if v>B:B=v
  if v>a:a=v
  if a>=e:break
 return B
def mk(b,w,k,s,m,c):
 f=m&31;t=m>>5&31;F=1<<f;G=1<<t;n=k&~F&~c
 if(k>>f)&1 or m&1024:n|=G
 return((b&~F|G,w&~c,n)if s==0 else(b&~c,w&~F|G,n))
def rt(b,w,k,s,q):
 ms,cs=gn(b,w,k,s);n=len(ms)
 o=list(range(n));B=[(ms[0],cs[0])];NN[0]=0;d=1
 while d<=64:
  LM[0]=10**9 if d==1 else N
  try:
   a=-M-1;z={}
   for i in o:
    m,c=ms[i],cs[i];nb,nw,nk=mk(b,w,k,s,m,c)
    v=-sr(nb,nw,nk,s^1,d-1,-M-1,M+1,1,0 if c else q+1)
    z[i]=v
    if v>a:a=v
   o.sort(key=lambda x:-z[x]);B=[(ms[i],cs[i])for i in o]
  except AB:break
  d+=1
 return B
def ps(p,b):
 try:
  with r.urlopen(U+p,json.dumps(b).encode())as x:return json.load(x)
 except:return{}
def pp(p):
 f=p.split();b=w=k=0
 for i,ch in enumerate(f[0]):
  if ch!=".":t=1<<i;b|=t if ch in"bB"else 0;w|=t if ch in"wW"else 0;k|=t if ch.isupper()else 0
 return b,w,k,f[1]!="b",int(f[2])
def mk2(t):
 q=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2)];c=0
 for a,b in zip(q,q[1:]):
  x,y=a>>2,b>>2
  if abs(y-x)==2:
   A=(a&3)*2+(x&1);B=(b&3)*2+(y&1)
   c|=1<<((x+y)//2*4+((A+B)//2>>1))
 return(q[0],q[-1],c)
def ch(x):
 b,w,k,s,q=pp(x["position"]);l=x["legal_moves"];d={mk2(t):t for t in l}
 o=[d.get((m&31,(m>>5)&31,c))for m,c in rt(b,w,k,s,q)]
 return o[0]or l[0],[s for s in o if s]
def mn():
 while 1:
  x=ps("/game",{})
  if x.get("status")=="done":break
  if x.get("status")not in("your_move","over"):break
  while x.get("status")=="your_move":
   v,o=ch(x);ok=0
   for s in[v]+o:
    y=ps("/move",{"game":x["game"],"move":s})
    if y.get("status")in("your_move","over"):x,ok=y,1;break
   if not ok:
    x=ps("/resign",{"game":x["game"]});break
mn()
