import json,os,urllib.request as r
U=os.getenv("MAKEFUN_ENV_URL")
M,V,N=99999,275,12000
A,E,O=4294967295,252645135,4042322160
PM=[ord(c)-98 for c in"ajfjbbbacggdfiiehllimpplqrrrbbba"]
def st(q,d):
 r,f=q>>2,(q&3)*2+(q>>2&1);a,b=((1,-1),(1,1),(-1,-1),(-1,1))[d];x,y=r+a,f+b
 return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1
CR=(15<<28,15)
F0=16843009
F7=0x80808080
SH=((4,5),(3,4),(-4,-3),(-5,-4))
def sh(m,d):
 a,b=SH[d];m&=~F7 if d in(0,2)else~F0
 return((m&E)<<a|(m&O)<<b)&A if a>=0 else(m&E)>>-a|(m&O)>>-b
def jp(q,o,t,k,n,f,l,ms,cs,s,r):
 z=len(ms)
 for d in range(f,l+1):
  p=st(q,d)
  if p<0:continue
  e=st(p,d)
  if e<0 or(o>>e)&1:continue
  if not(t>>p)&1:continue
  v=k|(1<<p)
  if not n and(r>>e)&1:ms.append(s|(e<<5)|1024);cs.append(v)
  else:jp(e,o&~(1<<p),t&~(1<<p),v,n,f,l,ms,cs,s,r)
 if k and len(ms)==z:ms.append(s|(q<<5));cs.append(k)
def cp(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;cr=CR[s];f=0 if s==0 else 2;ms,cs=[],[]
 v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;g=(k>>q)&1
  jp(q,o&~l,t,0,g,0 if g else f,3 if g else f+1,ms,cs,q,cr)
 return ms,cs
def gn(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;n=u&~k;y=u&k;f=(0,1)if s==0 else(2,3)
 for u_,ds in((n,f),(y,range(4))):
  for d in ds:
   z=sh(u_,d)&t
   if z and sh(z,d)&~o:return cp(b,w,k,s)
 cr=CR[s];ms,cs=[],[]
 for u_,ds in((n,f),(y,range(4))):
  for d in ds:
   e=sh(u_,d)&~o;a,b=SH[d]
   while e:
    l=e&-e;q=l.bit_length()-1;e^=l
    z=q-(a if(q>>2)&1 else b)
    ms.append(z|(q<<5)|(1024 if u_ is n and(cr>>q)&1 else 0));cs.append(0)
 return ms,cs
def ev(b,w,k,s):
 x=sum(((V if(k>>i)&1 else 100)+PM[i])if(b>>i)&1 else(-(V if(k>>i)&1 else 100)-PM[31-i])if(w>>i)&1 else 0 for i in range(32))
 return x if s==0 else-x
T={};NN=[0];LM=[10**9]
def sr(b,w,k,s,d,a,e,p):
 NN[0]+=1
 if NN[0]>=LM[0]:raise ValueError
 ms,cs=gn(b,w,k,s);n=len(ms)
 if n==0:return-M+p
 z=cs[0]!=0
 if p>=100 or(d<=0 and not z):return ev(b,w,k,s)
 X=b|(w<<32)|(k<<64)|(s<<96)
 t=T.get(X)
 if t:tm,tc=t
 else:tm,tc=-1,0
 sc=[]
 for i in range(n):
  m,c=ms[i],cs[i]
  v=1<<30 if m==tm and c==tc else(1<<29)+c.bit_count()*16+(8 if k&c else 0)+(4 if m&1024 else 0)if c else 1<<28 if m&1024 else 0
  sc.append((-v,m,c))
 sc.sort()
 B=-M-1;bm,bc=ms[0],cs[0]
 for _,m,c in sc:
  nb,nw,nk=mk(b,w,k,s,m,c)
  v=-sr(nb,nw,nk,s^1,d-1,-e,-a,p+1)
  if v>B:B,bm,bc=v,m,c
  if v>a:a=v
  if a>=e:break
 T[X]=(bm,bc)
 return B
def mk(b,w,k,s,m,c):
 f=m&31;t=(m>>5)&31;F=1<<f;G=1<<t
 if s==0:nb=(b&~F)|G;nw=w&~c
 else:nw=(w&~F)|G;nb=b&~c
 nk=k&~F&~c
 if(k>>f)&1 or(m&1024):nk|=G
 return nb,nw,nk
def rt(b,w,k,s):
 ms,cs=gn(b,w,k,s);n=len(ms)
 if n==1:return[(ms[0],cs[0])]
 o=list(range(n));B=[(ms[0],cs[0])];NN[0]=0;LM[0]=N;d=1
 while d<=64:
  try:
   z=[]
   for i in o:
    m,c=ms[i],cs[i];nb,nw,nk=mk(b,w,k,s,m,c)
    v=-sr(nb,nw,nk,s^1,d-1,-M-1,M+1,1)
    z.append((-v,i))
   z.sort();o=[i for _,i in z];B=[(ms[i],cs[i])for i in o]
  except ValueError:break
  d+=1
 return B
def ps(p,b):
 try:
  with r.urlopen(U+p,json.dumps(b).encode())as x:return json.load(x)
 except Exception as e:return{"status":"error","code":getattr(e,"code",0)}
def pp(p):
 f=p.split();b=w=k=0
 for i,ch in enumerate(f[0]):
  if ch!=".":t=1<<i;b|=t if ch in"bB"else 0;w|=t if ch in"wW"else 0;k|=t if ch.isupper()else 0
 return b,w,k,0 if f[1]=="b" else 1
def mk2(t):
 q=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2)];c=0
 for a,b in zip(q,q[1:]):
  x,y=a>>2,b>>2
  if abs(y-x)==2:
   A=(a&3)*2+(x&1);B=(b&3)*2+(y&1)
   c|=1<<st(a,(0 if y>x else 2)+(1 if B>A else 0))
 return(q[0],q[-1],c)
def mn():
 while 1:
  x=ps("/game",{})
  if x.get("status")=="done":break
  while x.get("status")=="your_move":
   b,w,k,s=pp(x["position"]);l=x["legal_moves"];d={mk2(t):t for t in l};o=rt(b,w,k,s);ok=0
   for m,c in o:
    s=d.get((m&31,(m>>5)&31,c))
    if not s:continue
    y=ps("/move",{"game":x["game"],"move":s})
    if y.get("status")in("your_move","over"):x,ok=y,1;break
   if not ok:
    x=ps("/resign",{"game":x["game"]});break
mn()
