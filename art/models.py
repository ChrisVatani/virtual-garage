from render import *
A=np.arctan2
def wheel(cx,r,yo,w=.2,rim=.72,spokes=5,two=True,lip='chrome',sp='alu',width=.34,ctr='trim',both=True,mesh=False):
    c=lambda p:(p[0],abs(p[1]) if both else p[1],p[2])
    def d(p):
        q=c(p); b=cyl(q,(cx,yo-w/2,r),r,w/2,.025); cut=cyl(q,(cx,yo,r),r*rim*.93,.03,.005); return np.maximum(b,-cut)
    def m(p,n,px):
        dx,dz=p[0]-cx,p[2]-r; rr=np.hypot(dx,dz)/r; a=A(dz,dx)
        o=np.full(p[0].shape,M['tire'])
        rm=(rr<rim); o[rm]=M['dark']
        k=(a*spokes/(2*np.pi)+.25)%1; k=np.minimum(k,1-k)
        wd=width/2*(1 if not two else .9)
        s=k<wd*(.55+.45*rr/rim)
        if two: s&=~(k<wd*.28)|(rr<.25)
        if mesh:
            g1=((a*14/np.pi+rr*5)%1)<.45; g2=((a*14/np.pi-rr*5)%1)<.45; s=g1|g2
        o[rm&s]=M[sp]; o[(rr>rim*.88)&rm]=M[lip]; o[rr<.15]=M[ctr]
        o[abs(n[1])<.5]=M['tire']; return o
    return d,m
def carbody(S):
    """lower body + greenhouse from three silhouettes, arches cut, flares added"""
    wx=S['wheels']; k=S.get('k',.06)
    def flare(p):
        f=0
        for (cx,r,_,fl,fw) in wx:
            if 'blister' in S:
                q=poly(p[0]-cx,p[2],S['blister']); f=f+fl*np.clip(-q/.045,0,1); continue
            d=np.hypot(p[0]-cx,p[2]-r); f=f+fl*np.clip((r+.05+fw-d)/fw,0,1)**.8*(p[2]>r*.3)
        return f
    def body(p):
        y=abs(p[1]); hw=itp(p[0],S['plan'])*itp(p[2],S['sect'])+flare(p)
        d=smax(poly(p[0],p[2],S['low']),y-hw,k)
        for f in S.get('add',[]): d=smin(d,f((p[0],y,p[2])),.08)
        for f in S.get('cut',[]): d=smax(d,-f((p[0],y,p[2])),.03)
        for (cx,r,yo,fl,fw) in wx: d=np.maximum(d,-np.maximum(np.hypot(p[0]-cx,p[2]-r)-r-.04,.42-y))
        return d
    def cab(p):
        y=abs(p[1]); hw=itp(p[2],S['csect'])*itp(p[0],S['cplan']); return smax(poly(p[0],p[2],S['cab']),y-hw,.05)
    def cm(p,n,px):
        o=np.full(p[0].shape,M[S.get('pillar','paint')]); y=abs(p[1]); w=max(px*1.1,.02)
        side=abs(n[1])>.55
        for g in S['dlo']: o[side&inp(p[0],p[2],g)]=M['glass']
        for l in S.get('blackpill',[]): o[side&line(p[0],p[2],l,w*1.1)]=M['trim']
        z0,z1=S['glassz']; g=~side&(p[2]>z0)&(p[2]<z1)&(y<itp(p[2],S['csect'])-.075)
        o[g&(n[0]<-.25)]=M['glass']; o[g&(n[0]>.18)&(p[0]>S['rgx'][0])&(p[0]<S['rgx'][1])]=M['glass']
        if 'roof' in S:
            rf=(n[2]>.8)&(p[2]>z1-.02); 
            f=S['roof'](p,n,px,rf); o=np.where(f>=0,f,o)
        return o
    def bm(p,n,px): 
        o=np.full(p[0].shape,0); return S['mat'](p,n,px,o,abs(p[1]),max(px*1.05,.018))
    return [(body,bm),(cab,cm)]
def mirror(x,y,z,s=1): return [(lambda p:box(sym(p),(x,y,z),(.07*s,.10*s,.055*s),.03),const('paint')),(lambda p:box(sym(p),(x+.02,y-.12,z-.03),(.03,.06,.02),.01),const('trim'))]
def inter(z=.75,x0=1.6,x1=3): return []
# ============ 01 BMW M3 E30
def e30():
    W=[(.79,.304,.83,.062,.16),(3.355,.304,.84,.07,.16)]
    def mat(p,n,px,o,y,w):
        x,_,z=p; fr=(n[0]<-.45)&(x<.5); sd=abs(n[1])>.5; bk=(n[0]>.45)&(x>4)
        g=fr&(z>.515)&(z<.705); o[g&(y<.70)]=M['trim']
        for hy in(.585,.405): 
            r=np.hypot(y-hy,z-.612); o[g&(r<.088)]=M['chrome']; o[g&(r<.068)]=M['lamp']
        kd=g&(y<.145); o[kd]=M['chrome']; o[g&(y>.028)&(y<.118)&(z>.545)&(z<.685)]=M['dark']
        o[fr&(abs(z-.50)<w*.45)]=M['trim']
        o[fr&(z>.40)&(z<.46)&(y>.44)&(y<.64)]=M['amber']
        o[fr&(z>.225)&(z<.355)&(y<.40)]=M['dark']; o[fr&(abs(z-.29)<w*.4)&(y<.40)]=M['paint']
        o[fr&(z>.27)&(z<.345)&(y>.47)&(y<.62)]=M['lamp']
        # side trim, doors
        o[sd&(abs(z-.45)<w*.5)&(x>1.24)&(x<2.92)]=M['trim']
        o[sd&(abs(z-.47)<w*.5)&((x<.34)|(x>3.86))]=M['trim']
        o[sd&line(x,z,[(1.45,.87),(1.45,.36),(1.49,.24)],w)&(z>.24)]=M['trim']
        o[sd&line(x,z,[(2.67,.88),(2.69,.60),(2.66,.45),(2.58,.24)],w)]=M['trim']
        o[sd&(x>2.46)&(x<2.62)&(abs(z-.77)<w*.6)]=M['trim']
        o[sd&(x>.02)&(x<.13)&(abs(z-.415)<.025)]=M['amber']
        o[bk&(z>.60)&(z<.80)&(y>.32)&(y<.72)]=M['red']; o[bk&(z>.60)&(z<.66)&(y>.32)&(y<.72)]=M['amber']
        o[sd&(x>4.17)&(z>.60)&(z<.76)]=M['red']
        o[(n[2]>.6)&(x>.2)&(x<.27)&(y<.05)]=M['chrome']
        o[(n[2]>.6)&(x>1.38)&(x<1.47)&(y<.62)]=M['trim']
        o[z<.17]=M['trim']; return o
    S=dict(wheels=W,k=.045,
      blister=[(-.47,.0),(-.45,.44),(-.36,.60),(-.26,.665),(.30,.665),(.42,.60),(.50,.42),(.52,.0)],
      low=[(.085,.725),(.12,.755),(.55,.805),(1.42,.875),(2.6,.885),(3.66,.895),(3.72,.925),(4.20,.94),(4.265,.90),(4.25,.54),(4.345,.52),(4.345,.33),(4.28,.235),(3.8,.19),(.7,.165),(.04,.16),(.015,.20),(.02,.34),(.0,.36),(.0,.485),(.10,.505)],
      plan=[(0,.72),(.12,.785),(.5,.80),(2,.805),(3.9,.80),(4.25,.775),(4.35,.75)],
      sect=[(.15,.93),(.3,.985),(.6,1),(.80,.985),(.93,.94)],
      cab=[(1.38,.82),(1.42,.87),(1.97,1.30),(2.12,1.345),(2.45,1.368),(2.85,1.36),(3.04,1.325),(3.68,.915),(3.72,.86)],
      csect=[(.84,.745),(.90,.74),(1.30,.60),(1.38,.575)], cplan=[(1.3,.94),(2,1),(3.1,1),(3.8,.94)],
      dlo=[[(1.56,.895),(2.03,1.283),(2.62,1.30),(2.62,.895)],[(2.68,.895),(2.68,1.30),(2.97,1.283),(3.40,.95),(3.38,.895)]],
      blackpill=[[(2.65,.89),(2.65,1.31)],[(2.63,.89),(2.63,1.31)],[(2.67,.89),(2.67,1.31)],[(1.49,.893),(2.02,1.30),(2.99,1.30),(3.44,.945),(3.42,.89),(1.49,.89)]],glassz=(.90,1.31),rgx=(2.95,3.7),mat=mat)
    pr=carbody(S)
    pr+=[(lambda p:box(sym(p),(4.10,0,1.055),(.14,.70,.018),.02),const('paint')),(lambda p:box(sym(p),(4.12,.68,.99),(.10,.025,.07),.015),const('paint'))]
    pr+=[(lambda p:box(p,(.06,0,.165),(.085,.74,.016),.01),const('paint'))]
    pr+=mirror(1.60,.86,.945)
    pr+=[(lambda p:cap(p,(4.28,-.45,.235),(4.36,-.45,.235),.03),const('chrome'))]
    for (cx,r,yo,_,_) in W: pr.append(wheel(cx,r,yo,.205,.78,spokes=10,two=False,width=.42,sp='alu',lip='lamp'))
    return pr,4.35
# ============ 11 Porsche 911 GT3 RS (992)
def gt3rs():
    W=[(.985,.35,.93,.02,.16),(3.442,.367,.945,.02,.16)]
    def mat(p,n,px,o,y,w):
        x,_,z=p; sd=abs(n[1])>.5; fr=(n[0]<-.35)&(x<.6)
        e=((x-.40)/.20)**2+((y-.70)/.135)**2+((z-.655)/.150)**2; hl=(e<1)&(x<.62)   # upright oval lamps
        o[hl]=M['trim']; o[(e<.74)&hl]=M['lamp']
        for a,b in((-.05,-.05),(-.05,.05),(.05,-.05),(.05,.05)): o[(np.hypot(y-.70-a,z-.665-b)<.020)&hl]=M['alu']
        o[fr&(z>.17)&(z<.40)&(y<.82)&(x<.35)]=M['dark']; o[fr&(z>.18)&(z<.39)&(abs(y-.40)<w*.8)]=M['paint']
        o[fr&(z>.415)&(z<.445)&(y>.50)&(y<.80)]=M['lamp']
        # bonnet nostrils
        t=(n[2]>.55); q=t&(x>.78)&(x<1.14)&(y>.10+.12*(1.14-x))&(y<.42); o[q]=M['dark']
        o[t&(x>1.30)&(x<1.41)&(y<.6)]=M['trim']
        o[t&(x>.20)&(x<.25)&(y<.04)]=M['gold']
        # louvres above front wheels
        for xx in(.86,.95,1.04,1.13): o[t&(y>.66)&(y<.86)&(abs(x-xx)<w*.5)]=M['dark']
        # fender rear cut-out
        o[sd&inp(x,z,[(1.38,.25),(1.38,.60),(1.47,.68),(1.52,.60),(1.50,.25)])]=M['dark']
        o[sd&line(x,z,[(1.60,.88),(1.58,.55),(1.64,.30)],w)]=M['trim']
        o[sd&line(x,z,[(2.60,.92),(2.68,.62),(2.60,.34)],w)]=M['trim']
        o[sd&(x>2.38)&(x<2.55)&(abs(z-.76)<w*.7)]=M['trim']
        o[sd&inp(x,z,[(2.82,.50),(3.0,.80),(3.08,.80),(3.0,.48)])]=M['dark']
        o[sd&(z<.27)&(x>1.35)&(x<3.05)]=M['carbon']
        # engine lid, tail lights
        o[t&(x>3.62)&(x<3.98)&(y<.48)&(((x*(1/(w*2.4)))%1)<.5)]=M['dark']
        bk=(n[0]>.3)&(x>4.2); o[bk&(abs(z-.70)<.03)]=M['red']; o[sd&(x>4.20)&(abs(z-.71)<.028)]=M['red']; o[bk&(z<.48)]=M['carbon']
        o[z<.16]=M['carbon']; return o
    def roof(p,n,px,rf):
        y=abs(p[1]); return np.where(rf&(y>.12)&(y<.40),M['carbon'],-1)
    fend=lambda p:ell(p,(.90,.735,.50),(.74,.20,.335)); hips=lambda p:ell(p,(3.42,.74,.55),(.98,.215,.40))
    S=dict(wheels=W,k=.09,
      low=[(.02,.36),(.03,.47),(.09,.545),(.45,.65),(1.0,.755),(1.40,.84),(2.4,.89),(3.3,.945),(3.9,.925),(4.32,.835),(4.42,.79),(4.40,.68),(4.53,.60),(4.55,.40),(4.42,.20),(3.6,.14),(1,.12),(.06,.115),(.02,.15)],
      plan=[(0,.62),(.12,.80),(.35,.90),(1.0,.93),(1.7,.885),(2.4,.885),(3.0,.92),(3.5,.945),(4.1,.91),(4.38,.82),(4.5,.70)],
      sect=[(.1,.97),(.35,1),(.62,.985),(.80,.88),(.98,.70)],
      add=[fend,hips],
      cab=[(1.26,.76),(1.38,.84),(1.92,1.20),(2.14,1.272),(2.35,1.285),(2.65,1.262),(3.1,1.165),(3.7,.985),(4.15,.85),(3.9,.78)],
      csect=[(.78,.80),(.90,.775),(1.20,.60),(1.32,.52)],cplan=[(1.24,.88),(1.8,1),(2.7,1),(3.3,.86),(4.1,.60)],
      dlo=[[(1.56,.895),(1.98,1.165),(2.20,1.225),(2.58,1.215),(2.56,.905)],[(2.64,.91),(2.66,1.205),(2.95,1.13),(3.26,1.0),(3.16,.925)]],
      blackpill=[[(2.58,.90),(2.60,1.215)],[(2.62,.90),(2.64,1.21)],[(1.49,.89),(1.96,1.185),(2.20,1.24),(2.60,1.23),(2.96,1.15),(3.32,.99),(3.18,.91),(1.49,.88)]],glassz=(.85,1.22),rgx=(2.95,3.60),roof=roof,mat=mat)
    pr=carbody(S)
    pr+=[(lambda p:box(p,(.05,0,.125),(.11,.90,.015),.008),const('carbon'))]
    # swan-neck wing
    def wing(p):
        x=p[0]; z=p[2]-1.27-.12*(x-4.20)-.25*(x-4.2)**2; return smax(np.maximum(abs(x-4.20)-.24,abs(p[1])-.90),abs(z)-.022,.01)*.8
    pr+=[(wing,const('paint')),(lambda p:box(sym(p),(4.42,0,1.345),(.09,.89,.014),.008),const('carbon')),
         (lambda p:np.maximum(poly(p[0],p[2],[(3.98,1.24),(4.06,1.305),(4.52,1.36),(4.56,1.33),(4.52,1.13),(4.36,1.11),(4.10,1.17)]),abs(abs(p[1])-.915)-.016),const('carbon'))]
    pr+=[(lambda p:cap(sym(p),(3.95,.42,.88),(3.98,.42,1.31),.026),const('trim')),(lambda p:cap(sym(p),(3.98,.42,1.31),(4.15,.42,1.31),.026),const('trim'))]
    pr+=mirror(1.60,.96,.955)
    pr+=[(lambda p:cap(sym(p),(4.42,.09,.30),(4.52,.09,.30),.055),const('chrome'))]
    for (cx,r,yo,_,_) in W: pr.append(wheel(cx,r,yo,.27,.80,spokes=10,two=False,width=.40,sp='carbon',lip='alu',ctr='red'))
    return pr,4.55
# ============ generic placeholder cars (deliberately unbranded)
def generic(L,H,W2,wb,fo,r,low,cab,dlo,csect,rg,k=.07,gz=None,rail=False,doors=(),hl=(.55,.68,.38,.72)):
    W=[(fo,r,W2-.01,.03,.12),(fo+wb,r,W2-.01,.03,.12)]
    def mat(p,n,px,o,y,w):
        x,_,z=p; fr=(n[0]<-.35)&(x<.6); sd=abs(n[1])>.5; bk=(n[0]>.35)&(x>L-.6)
        o[(fr|(sd&(x<.35)))&(z>hl[0])&(z<hl[1])&(y>hl[2])]=M['lamp']
        o[fr&(z>hl[0]+.01)&(z<hl[1]-.01)&(y<hl[2]-.06)]=M['trim']; o[fr&(z>.22)&(z<hl[0]-.13)&(y<.55)]=M['dark']
        o[(bk|(sd&(x>L-.30)))&(z>hl[0]+.08)&(z<hl[1]+.12)&(y>.42)]=M['red']
        for d in doors: o[sd&line(x,z,d,w)]=M['trim']
        o[z<.24]=M['trim']; return o
    zs=[c[1] for c in cab]
    S=dict(wheels=W,k=k,low=low,plan=[(0,W2*.80),(.25,W2*.95),(.8,W2),(L-.8,W2),(L-.2,W2*.95),(L,W2*.86)],sect=[(.15,.94),(.4,1),(.7,.99),(1.1,.93)],
      cab=cab,csect=csect,cplan=[(0,.95),(L*.45,1),(L*.8,1),(L,.94)],dlo=dlo,glassz=gz,rgx=rg,mat=mat)
    pr=carbody(S)+mirror(dlo[0][0][0]+.10,W2+.03,dlo[0][0][1]+.05)
    for (cx,rr,yo,_,_) in W: pr.append(wheel(cx,rr,yo,.22,.70,spokes=5,two=False,width=.42,sp='alu',lip='alu'))
    if rail: pr.append((lambda p:cap(sym(p),(1.9,.62,H+.015),(L-.6,.62,H+.005),.022),const('trim')))
    return pr,L
def sedan():
    return generic(4.65,1.42,.90,2.80,.85,.335,
     [(0,.45),(.03,.62),(.2,.74),(1.4,.93),(3.7,1.0),(4.5,1.02),(4.62,.92),(4.65,.55),(4.55,.25),(3.9,.18),(.7,.17),(.05,.18)],
     [(1.3,.88),(1.45,.94),(2.15,1.37),(2.5,1.42),(3.05,1.41),(3.4,1.35),(4.05,1.0),(4.1,.92)],
     [[(1.72,.985),(2.22,1.32),(2.68,1.36),(2.68,.99)],[(2.77,.99),(2.77,1.36),(3.25,1.33),(3.72,1.04),(3.66,1.0)]],
     [(.88,.80),(1.0,.785),(1.42,.60)],(3.2,4.1),gz=(.97,1.36),doors=[[(1.62,.96),(1.62,.45),(1.7,.28)],[(2.73,.98),(2.76,.6),(2.72,.28)],[(3.62,1.0),(3.45,.72),(3.3,.55)]])
def sports():
    return generic(4.50,1.25,.96,2.62,.95,.345,
     [(0,.38),(.04,.50),(.25,.60),(1.0,.74),(1.5,.80),(3.0,.90),(4.1,.93),(4.42,.88),(4.50,.60),(4.42,.25),(3.7,.14),(.6,.13),(.02,.14)],
     [(1.35,.74),(1.55,.80),(2.25,1.19),(2.55,1.25),(2.9,1.23),(3.95,.93),(4.0,.84)],
     [[(1.85,.87),(2.32,1.14),(2.70,1.18),(2.98,1.15),(3.35,.95),(3.2,.90)]],
     [(.74,.84),(.90,.80),(1.25,.55)],(3.0,3.95),k=.1,gz=(.85,1.19),hl=(.50,.62,.45,.72),doors=[[(1.75,.83),(1.72,.5),(1.8,.26)],[(3.0,.9),(3.02,.6),(2.9,.26)]])
def hatch():
    return generic(4.10,1.46,.88,2.56,.80,.325,
     [(0,.45),(.03,.64),(.2,.78),(1.1,.95),(3.6,1.05),(3.98,1.05),(4.06,.90),(4.10,.55),(4.02,.25),(3.4,.18),(.7,.17),(.04,.18)],
     [(1.0,.88),(1.12,.96),(1.80,1.40),(2.15,1.46),(3.35,1.42),(3.62,1.36),(4.0,1.04),(4.0,.95)],
     [[(1.40,1.0),(1.88,1.35),(2.42,1.395),(2.42,1.02)],[(2.51,1.02),(2.51,1.395),(3.25,1.35),(3.48,1.10),(3.40,1.05)]],
     [(.88,.80),(1.02,.79),(1.46,.62)],(3.45,4.0),gz=(1.0,1.385),doors=[[(1.36,.97),(1.36,.45),(1.44,.28)],[(2.46,1.0),(2.50,.6),(2.46,.28)]])
def suv():
    return generic(4.80,1.82,.95,2.80,.88,.395,
     [(0,.55),(.02,.90),(.12,1.02),(1.25,1.14),(4.6,1.18),(4.74,1.10),(4.80,.60),(4.70,.36),(4.0,.28),(.8,.28),(.05,.34)],
     [(1.15,1.05),(1.28,1.14),(1.85,1.74),(2.1,1.82),(4.35,1.80),(4.55,1.74),(4.76,1.16),(4.74,1.05)],
     [[(1.58,1.20),(1.98,1.68),(2.62,1.72),(2.62,1.21)],[(2.72,1.21),(2.72,1.72),(3.52,1.71),(3.52,1.21)],[(3.62,1.21),(3.62,1.71),(4.30,1.68),(4.44,1.24)]],
     [(1.05,.89),(1.2,.88),(1.82,.72)],(4.35,4.8),gz=(1.18,1.70),rail=True,hl=(.80,.98,.50,.75),doors=[[(1.50,1.16),(1.50,.6),(1.58,.42)],[(2.67,1.18),(2.70,.42)],[(3.57,1.18),(3.52,.80)]])
# ============ motorcycles
def bwheel(cx,r,w,**k):
    a=dict(rim=.76,spokes=5,two=True,width=.40,sp='alu',lip='trim',ctr='trim'); a.update(k); return wheel(cx,r,w/2,w,**a)
def disc(cx,r,rd,y): return (lambda p:cyl(sym(p),(cx,y,r),rd,.008,.003),lambda p,n,px:np.where(np.hypot(p[0]-cx,p[2]-r)<rd*.6,M['trim'],M['chrome']))
def sportbike(v4r=True):
    L=2.07; f=(.31,.30); b=(1.785,.334)
    pr=[bwheel(*f,.13,sp='gold' if v4r else 'alu',lip='gold' if v4r else 'alu'),bwheel(*b,.20,sp='gold' if v4r else 'alu',lip='gold' if v4r else 'alu'),disc(*f,.165,.075),disc(*b,.12,.105)]
    pr+=[(lambda p:cap(sym(p),(f[0]+.01,.115,f[1]),(.56,.115,.80),.027,.036),lambda p,n,px:np.where(p[2]<.52,M['trim'],M['gold']))]
    pr+=[(lambda p:np.maximum(np.maximum(abs(np.hypot(p[0]-f[0],p[2]-f[1])-.300)-.034,abs(p[1])-.085),.43-p[2]-.30*(p[0]-.3)),const('paint'))]
    # engine + belly
    pr+=[(lambda p:box(p,(1.04,0,.47),(.28,.15,.24),.05),const('trim'))]
    # main fairing
    side=[(.27,.86),(.36,.94),(.60,1.03),(.80,.95),(1.06,.86),(1.20,.70),(1.10,.54),(1.26,.32),(1.22,.17),(.80,.145),(.64,.24),(.60,.52),(.50,.70),(.30,.79)]
    hwf=lambda p:itp(p[0],[(.25,.09),(.42,.19),(.7,.225),(1.2,.20)])*itp(p[2],[(.15,.55),(.35,.9),(.7,1),(.9,.9),(1.03,.5)])
    def fm(p,n,px):
        x,_,z=p; y=abs(p[1]); w=max(px,.012); o=np.zeros(x.shape,int); sd=abs(n[1])>.45
        o[sd&inp(x,z,[(.66,.62),(.98,.70),(1.02,.56),(.90,.50),(.70,.50)])]=M['dark']       # side vent
        o[sd&line(x,z,[(.66,.44),(1.10,.44)],w)]=M['trim']
        o[sd&inp(x,z,[(.80,.24),(1.06,.24),(1.04,.33),(.84,.35)])]=M['trim'] 
        hl=(x<.47)&(z>.80)&(z<.885)&(y>.03); o[hl]=M['dark']; o[(x<.47)&(z>.855)&(z<.885)&(y>.035)]=M['lamp']
        o[(x<.40)&(z>.76)&(z<.80)]=M['dark']
        if v4r: o[sd&line(x,z,[(.58,.90),(.86,.86)],w*1.2)]=M['chrome']; o[sd&(z<.235)]=M['trim']
        return o
    pr+=[(lambda p:smax(poly(p[0],p[2],side),abs(p[1])-hwf(p),.05),fm)]
    pr+=[(lambda p:smax(poly(p[0],p[2],[(.36,.93),(.48,1.06),(.62,1.125),(.70,1.12),(.68,.99)]),abs(p[1])-.13,.04),const('glass'))]
    # tank, seat, tail
    pr+=[(lambda p:smax(poly(p[0],p[2],[(.72,.86),(.82,1.0),(.98,1.03),(1.14,.99),(1.26,.84),(1.24,.74),(.8,.74)]),abs(p[1])-itp(p[0],[(.72,.15),(1.0,.165),(1.26,.09)]),.07),lambda p,n,px:np.where((abs(p[1])<.05)&(n[2]>.7)&(p[0]<.95),M['trim'],0))]
    pr+=[(lambda p:box(p,(1.38,0,.825),(.17,.115,.03),.025),const('trim'))]
    pr+=[(lambda p:smax(poly(p[0],p[2],[(1.14,.66),(1.22,.80),(1.44,.815),(1.54,.90),(1.80,.985),(1.86,.965),(1.80,.90),(1.60,.78),(1.36,.68)]),abs(p[1])-itp(p[0],[(1.2,.13),(1.5,.12),(1.9,.05)]),.035),lambda p,n,px:np.where((p[0]>1.80),M['red'],np.where((abs(n[1])>.5)&inp(p[0],p[2],[(1.50,.80),(1.62,.88),(1.74,.90),(1.62,.82)]),M['dark'],0)))]
    pr+=[(lambda p:cap(p,(1.24,0,.74),(1.40,0,.40),.055),const('trim'))]
    # swingarm (left bar + right), chain
    pr+=[(lambda p:cap(sym(p),(1.14,.12,.43),(1.785,.13,.334),.070,.045),const('alu')),(lambda p:cap(p,(1.16,.155,.37),(1.785,.155,.29),.012),const('trim'))]
    pr+=[(lambda p:cap(p,(1.02,0,.21),(1.30,0,.235),.075),const('alu'))]
    pr+=[(lambda p:cap(sym(p),(.60,.12,.93),(.70,.33,.90),.016),const('trim')),(lambda p:cap(sym(p),(.48,.20,1.03),(.44,.31,1.06),.03),const('trim'))]
    if v4r:  # winglets + footpeg
        pr+=[(lambda p:box(sym(p),(.56,.285,.735),(.10,.085,.010),.006),const('carbon')),(lambda p:box(sym(p),(.56,.365,.70),(.10,.010,.055),.006),const('carbon'))]
    pr+=[(lambda p:cap(sym(p),(1.27,.12,.42),(1.30,.23,.43),.014),const('alu'))]
    pr+=[(lambda p:cap(p,(1.82,0,.94),(1.99,0,.78),.012),const('trim'))]
    return pr,L
def cruiser():
    L=2.36; f=(.36,.325); b=(1.98,.325)
    pr=[bwheel(*f,.13,spokes=9,two=False),bwheel(*b,.19,spokes=9,two=False),disc(*f,.15,.075)]
    pr+=[(lambda p:cap(sym(p),(f[0],.11,f[1]),(.68,.11,.95),.03),lambda p,n,px:np.where(p[2]<.55,M['trim'],M['chrome']))]
    pr+=[(lambda p:np.maximum(np.maximum(abs(np.hypot(p[0]-f[0],p[2]-f[1])-.355)-.013,abs(p[1])-.085),-(p[2]-.45)+.25*(.36-p[0])),const('paint'))]
    pr+=[(lambda p:np.maximum(np.maximum(abs(np.hypot(p[0]-b[0],p[2]-b[1])-.365)-.018,abs(p[1])-.115),-(p[2]-.42)-.12*(p[0]-1.98)),lambda p,n,px:np.where((p[0]>2.27),M['red'],0))]
    pr+=[(lambda p:smax(ell(p,(1.02,0,.80),(.34,.165,.155)),-(p[2]-.70),.04),lambda p,n,px:np.where((np.hypot(p[0]-.98,p[2]-.80)<.05)&(abs(n[1])>.6),M['chrome'],np.where((abs(p[1])<.035)&(n[2]>.7),M['trim'],0)))]
    pr+=[(lambda p:smax(poly(p[0],p[2],[(1.28,.70),(1.36,.78),(1.42,.70),(1.62,.68),(1.78,.76),(1.88,.80),(1.86,.74),(1.66,.62),(1.32,.62)]),abs(p[1])-.15,.04),const('trim'))]
    pr+=[(lambda p:smax(poly(p[0],p[2],[(1.34,.62),(1.62,.62),(1.56,.42),(1.38,.42)]),abs(p[1])-.13,.03),const('paint'))]
    fin=lambda a,c:(lambda p:np.maximum(cap(p,(1.08,0,.42),a,.095),-1),lambda p,n,px:np.where((((p[0]*c+p[2])*18)%1)<.42,M['trim'],M['chrome']))
    pr+=[fin((.94,0,.66),-.5),fin((1.24,0,.66),.5)]
    pr+=[(lambda p:box(p,(1.12,0,.33),(.24,.13,.12),.05),lambda p,n,px:np.where(np.hypot(p[0]-1.02,p[2]-.34)<.08,M['chrome'],M['alu']))]
    pr+=[(lambda p:cap(p,(.78,0,.80),(.86,0,.26),.028),const('trim')),(lambda p:cap(p,(.86,0,.25),(1.98,0,.27),.03),const('trim'))]
    pr+=[(lambda p:cap(p,(1.15,-.19,.33),(2.15,-.20,.30),.045),const('chrome')),(lambda p:cap(p,(1.15,.15,.32),(1.98,.14,.31),.022),const('trim'))]
    pr+=[(lambda p:cap(sym(p),(.70,.06,.98),(.78,.30,1.06),.016),const('chrome')),(lambda p:cap(sym(p),(.78,.30,1.06),(.88,.38,1.05),.022),const('trim'))]
    pr+=[(lambda p:cyl((p[1],p[0],p[2]),(0,.60,.88),.095,.07,.04),lambda p,n,px:np.where(p[0]<.56,M['lamp'],M['trim'])),(lambda p:ell(sym(p),(.74,.26,1.16),(.03,.06,.035)),const('chrome'))]
    pr+=[(lambda p:cap(sym(p),(1.75,.14,.62),(1.95,.14,.34),.026),const('chrome')),(lambda p:cap(p,(.95,.1,.28),(1.05,.26,.28),.014),const('trim'))]
    return pr,L
