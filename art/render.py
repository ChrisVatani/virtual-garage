"""Sprite renderer: original signed-distance models -> pixel PNG layers (base + paint).
Coordinates in metres. x: 0 = front, grows rearwards. y: vehicle's left. z: up."""
import numpy as np, os
from PIL import Image
# ---------- helpers
def poly(px,pz,pts):
    pts=np.array(pts,float); n=len(pts); d=np.full(px.shape,1e9); s=np.ones(px.shape)
    j=n-1
    for i in range(n):
        ex,ez=pts[j]-pts[i]; wx=px-pts[i][0]; wz=pz-pts[i][1]
        t=np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez+1e-12),0,1)
        d=np.minimum(d,(wx-ex*t)**2+(wz-ez*t)**2)
        c1=pz>=pts[i][1]; c2=pz<pts[j][1]; c3=ex*wz>ez*wx
        s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s); j=i
    return s*np.sqrt(d)
def smax(a,b,k): h=np.clip(.5-.5*(b-a)/k,0,1); return b*(1-h)+a*h+k*h*(1-h)
def smin(a,b,k): return -smax(-a,-b,k)
def itp(v,pts): a=np.array(pts,float); return np.interp(v,a[:,0],a[:,1])
def box(p,c,h,r=.01):
    q=np.stack([abs(p[0]-c[0])-h[0]+r,abs(p[1]-c[1])-h[1]+r,abs(p[2]-c[2])-h[2]+r])
    return np.sqrt((np.maximum(q,0)**2).sum(0))+np.minimum(q.max(0),0)-r
def ell(p,c,r):
    k=np.sqrt(sum(((p[i]-c[i])/r[i])**2 for i in range(3))); return (k-1)*min(r)
def cap(p,a,b,r,r2=None):
    a=np.array(a,float);b=np.array(b,float);ba=b-a;pa=[p[i]-a[i] for i in range(3)]
    h=np.clip(sum(pa[i]*ba[i] for i in range(3))/(ba@ba+1e-12),0,1)
    rr=r if r2 is None else r+(r2-r)*h
    return np.sqrt(sum((pa[i]-ba[i]*h)**2 for i in range(3)))-rr
def cyl(p,c,r,hw,rd=.02):
    d1=np.hypot(p[0]-c[0],p[2]-c[2])-r+rd; d2=abs(p[1]-c[1])-hw+rd
    return np.minimum(np.maximum(d1,d2),0)+np.hypot(np.maximum(d1,0),np.maximum(d2,0))-rd
def sym(p): return (p[0],abs(p[1]),p[2])
def inp(px,pz,pts): return poly(px,pz,pts)<0
def line(px,pz,pts,w):
    d=np.full(px.shape,1e9)
    for a,b in zip(pts[:-1],pts[1:]):
        e=np.subtract(b,a); t=np.clip(((px-a[0])*e[0]+(pz-a[1])*e[1])/(e@e+1e-12),0,1)
        d=np.minimum(d,np.hypot(px-a[0]-e[0]*t,pz-a[1]-e[1]*t))
    return d<w/2
# ---------- materials: 5-step ramps, one shared palette
P=dict(
 glass=['#0f1520','#1b2432','#2b3a4d','#435a72','#7f9db4'], tire=['#0b0b10','#14141b','#1e1e27','#2b2b36','#3b3b48'],
 trim=['#0d0d13','#17171f','#23232d','#343440','#4d4d5c'], carbon=['#101116','#1b1c23','#292b34','#3b3e49','#5a5e6b'],
 chrome=['#4b5262','#7a8496','#a5b0bf','#ced7e0','#f4f8fa'], alu=['#3e4351','#626a7b','#8a94a5','#b4bdca','#dde4ea'],
 lamp=['#7d8ea0','#aabccb','#d3e2ea','#edf6f8','#ffffff'], amber=['#8a3c12','#c4621a','#ee8a24','#ffb04a','#ffd58a'],
 red=['#4f0d18','#7d1522','#b41f2c','#e0393e','#ff7a6b'], gold=['#5b3d16','#8a6120','#b98a34','#dcb257','#f6dc93'],
 steel=['#6d7f8c','#93a6b1','#b4c6cf','#ccdbe1','#e6f0f2'], blue=['#26357a','#3450a4','#4a70cc','#5f9be0','#8cc8f0'], yellow=['#7a5f14','#b08c1c','#dcb928','#f2dc48','#fbf08e'], peg=['#6b5a48','#93805f','#b5a27c','#c9b890','#dccfa9'],
 dark=['#060609','#0b0b10','#101017','#16161f','#1e1e29'], tan=['#3b241c','#5a382a','#7c503a','#9c6c4f','#bd8e6d'],
 skin=['#6e3b2a','#96563c','#c07a54','#dc9c72','#f0bd94'], green=['#1f3d2b','#2f5c38','#478246','#6ba855','#9bd070'], neon=['#d9468f','#f0609f','#ff86b4','#ffb0cd','#ffe0ec'],
 cream=['#8b7f70','#b3a795','#d6ccba','#ebe4d6','#fbf7ee'], walnut=['#34211a','#4e3226','#6d4835','#8a5f46','#a97c5d'],
 cyan=['#0f5b7a','#1890b0','#35c4dc','#7be6f2','#d6fbff'], navy=['#0f1430','#1a2148','#283163','#3c4a88','#5b6cb4'], crim=['#3f0a18','#5f1022','#83182e','#a5213a','#bf3247'])
M={'paint':0}; 
for i,k in enumerate(P): M[k]=i+1
RAMP=np.zeros((len(P)+1,5,3),np.uint8)
for k,v in P.items(): RAMP[M[k]]=[[int(c[i:i+2],16) for i in(1,3,5)] for c in v]
def const(n): return lambda p,n_,px: np.full(p[0].shape,M[n])
# ---------- renderer
VIEWS=dict(iso=(192,144,.04,(-.6124,.6124,.5),(.7071,.7071,0),(.35355,-.35355,.86603)),
           rear=(192,144,.04,(.6124,.6124,.5),(.7071,-.7071,0),(-.35355,-.35355,.86603)),
           side=(320,160,.016,(0,1,0),(1,0,0),(0,0,1)))
def render(prims,L,view,ss=4,size=None,oy=None):
    W,H,s,c,r,u=VIEWS[view]; W,H=size or (W,H); c,r,u=map(np.array,(c,r,u))
    ctr=np.array([L/2,0,0.]); oy=oy or (H*.655 if view!='side' else H-10)
    jj,ii=np.meshgrid(np.arange(W*ss),np.arange(H*ss)); X=((jj+.5)/ss-W/2)*s; Y=(oy-(ii+.5)/ss)*s
    X=X.ravel();Y=Y.ravel(); o=(ctr+c*6)[:,None]+r[:,None]*X+u[:,None]*Y
    def D(p):
        d=np.stack([f(p) for f,_ in prims]); return d
    # bounding cull
    act=np.arange(X.size); t=np.zeros(X.size); hit=np.zeros(X.size,bool)
    for k in range(110):
        p=o[:,act]-c[:,None]*t[act]; d=D(p).min(0); h=d<.0012; hit[act[h]]=True
        t[act]+=np.where(h,0,np.clip(d*.75,.001,.6)); act=act[(~h)&(t[act]<12)]
        if not act.size:break
    idx=np.where(hit)[0]; p=o[:,idx]-c[:,None]*t[idx]; e=.004
    dd=D(p); who=dd.argmin(0)
    n=np.stack([D(p+np.eye(3)[:,[a]]*e).min(0)-D(p-np.eye(3)[:,[a]]*e).min(0) for a in range(3)]); n/=np.linalg.norm(n,axis=0)+1e-9
    mat=np.zeros(idx.size,int)
    for i,(_,m) in enumerate(prims):
        q=who==i
        if q.any(): mat[q]=m(tuple(p[:,q]),n[:,q],s)
    l=-.45*r+.8*u+.5*c; l/=np.linalg.norm(l)
    dif=np.clip(l@n,0,1); hv=l+c; hv/=np.linalg.norm(hv); sp=np.clip(hv@n,0,1)**40
    ao=np.clip(p[2]/.5,0,1)*.12-.12
    v=.16+.70*dif+.12*np.clip(n[2],0,1)+.30*sp+ao
    # glass: dark gradient with two diagonal reflections instead of plain lighting
    gl=mat==M['glass']; st=((p[0]*1.0+p[2]*1.15)%1.25); gv=.22+.22*np.clip((p[2]-.9)/.45,0,1)+np.where((st<.16)|((st>.22)&(st<.27)),.24,0)
    v=np.where(gl,gv+.10*(n[0]<-.3),v)
    N=W*ss*H*ss; Ma=np.full(N,-1);V=np.zeros(N);T=np.full(N,99.); Ma[idx]=mat;V[idx]=v;T[idx]=t[idx]
    f=lambda a:a.reshape(H,ss,W,ss).transpose(0,2,1,3).reshape(H,W,-1)
    Ma,V,T=f(Ma),f(V),f(T); cov=(Ma>=0).mean(2)
    cnt=np.stack([(Ma==k).sum(2) for k in range(len(P)+1)],2); m=cnt.argmax(2); a=cov>=.5
    sel=Ma==m[...,None]; v=(V*sel).sum(2)/np.maximum(sel.sum(2),1); z=np.where(Ma>=0,T,0).sum(2)/np.maximum((Ma>=0).sum(2),1); z[~a]=99
    # selective outline: silhouette and depth steps go darker
    zp=np.pad(z,1,constant_values=99); edge=np.zeros_like(a)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): edge|=(zp[1+dy:H+1+dy,1+dx:W+1+dx]-z)>(.22 if view!='side' else .16)
    v=np.where(edge&a,v-(.20 if view!='side' else .16),v)
    base=np.zeros((H,W,4),np.uint8); paint=base.copy()
    q=np.clip((v*5.2).astype(int),0,4); b=a&(m>0); base[b,:3]=RAMP[m[b],q[b]]; base[b,3]=255
    g=np.clip((v*8.4).astype(int),0,7); pm=a&(m==0); paint[pm,:3]=(g[pm]*36)[:,None]; paint[pm,3]=255
    return base,paint
def ramp(hexc):
    """8 paint shades from one colour. Mirrored in app JS (paintRamp)."""
    c=np.array([int(hexc[i:i+2],16) for i in(1,3,5)],float); lum=c@[.3,.59,.11]/255
    out=[]
    for i in range(8):
        k=(i-4.6)
        if k<0: t=-k/4.6; dk=np.array([14,12,30.]); f=t*(.80 if lum<.75 else .56); o=c*(1-f)+dk*f*(1 if lum>.12 else .5)
        else: t=k/2.4; hi=np.array([255,250,240.]) ; o=c+np.maximum(hi-c,0)*t*(.26 if lum>.12 else .30)
        if lum<=.12: o=o+np.array([20,21,28.])*(i/7)
        out.append(np.clip(o,0,255))
    return np.array(out).astype(np.uint8)
def compose(base,paint,hexc):
    o=base.copy(); m=paint[...,3]>0; o[m,:3]=ramp(hexc)[paint[m,0]//36]; o[m,3]=255; return Image.fromarray(o)
def save(prims,L,d):
    os.makedirs(d,exist_ok=True)
    for v in VIEWS:
        b,p=render(prims,L,v); Image.fromarray(b).save(f'{d}/{v}_base.png',optimize=True); Image.fromarray(p).save(f'{d}/{v}_paint.png',optimize=True)
