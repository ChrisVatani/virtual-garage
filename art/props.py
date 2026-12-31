"""Workshop props. Same renderer, scale and light as the vehicles. x: 0 = centre, front faces -x (or +y for left-wall props)."""
from render import *
from multiprocessing import Pool
def mk(fn): return fn
def cabinet():
    def m(p,n,px):
        o=np.full(p[0].shape,M['red']); f=n[0]<-.6; z=p[2]
        for a in(.28,.46,.62,.76,.88): o[f&(abs(z-a)<.02)]=M['dark']
        for a in(.37,.54,.69,.82,.94): o[f&(abs(z-a)<.02)&(abs(p[1])<.36)]=M['chrome']
        o[(n[2]>.7)]=M['trim']; o[z<.14]=M['trim']; return o
    return [(lambda p:box(p,(0,0,.56),(.26,.55,.46),.02),m),(lambda p:box(p,(0,0,.05),(.2,.48,.05),.02),const('trim')),
     (lambda p:box(p,(.05,-.2,1.10),(.14,.24,.09),.02),const('red')),(lambda p:cap(p,(.05,-.32,1.22),(.05,-.08,1.22),.02),const('chrome')),(lambda p:cyl((p[0],p[2]-1.10,p[1]),(0,0,.28),.06,.09),const('blue'))]
def bench():
    def scr(p,n,px):
        o=np.full(p[0].shape,M['trim']); f=(n[0]<-.6)&(abs(p[1]-.55)<.25)&(abs(p[2]-1.27)<.14); o[f]=M['lamp']
        o[f&(((p[2]*14)%1)<.4)&(p[1]>.50)&(p[1]<.76)]=M['steel']; o[f&(abs(p[1]-.40)<.07)&(abs(p[2]-1.25)<.06)]=M['blue']; return o
    leg=lambda x,y:(lambda p:box((p[0],abs(p[1]),p[2]),(x,y,.42),(.04,.04,.42)),const('steel'))
    return [(lambda p:box(p,(0,0,.88),(.34,1.25,.045),.01),const('steel')),leg(-.28,1.17),leg(.28,1.17),
     (lambda p:box(p,(.05,-.70,.62),(.26,.40,.20),.02),lambda p,n,px:np.where((n[0]<-.6)&((abs(p[2]-.62)<.02)|((abs(abs(p[2]-.62)-.10)<.02)&(abs(p[1]+.70)<.1))),M['dark'],M['blue'])),
     (lambda p:box(p,(.05,0,.22),(.24,1.12,.025)),const('steel')),(lambda p:box(p,(.02,.55,1.27),(.03,.29,.18),.01),scr),(lambda p:box(p,(.06,.55,1.0),(.03,.05,.1)),const('trim')),
     (lambda p:box(p,(-.18,.50,.935),(.07,.24,.015)),const('trim')),
     (lambda p:box(p,(-.05,-.15,.97),(.13,.22,.05),.01),const('red')),(lambda p:box(p,(-.05,-.15,1.02),(.10,.19,.01)),const('trim')),
     (lambda p:box(p,(-.12,-.95,1.0),(.10,.08,.07),.02),const('blue')),(lambda p:cap(p,(-.28,-.95,1.02),(-.12,-.95,1.02),.022),const('chrome')),
     (lambda p:cyl((p[0],p[2]-.31,p[1]),(0,0,.6),.09,.07),const('yellow')),(lambda p:cyl((p[0],p[2]-.31,p[1]),(0,0,.3),.07,.06),const('red'))]
def peg():
    def m(p,n,px):
        o=np.full(p[0].shape,M['peg']); y,z=p[1],p[2]; f=n[0]<-.6
        o[f&(((y*7.0)%1)<.32)&(((z*7.0)%1)<.32)]=M['tan']; o[(abs(y)>1.13)|(abs(z-1.75)>.56)]=M['trim']; return o
    T=[(lambda p:box(p,(.05,0,1.75),(.02,1.17,.60),.005),m)]
    for i in range(5):
        a,l=-.95+i*.17,.30-.03*i
        T+=[(lambda p,a=a,l=l:cap(p,(0,a,2.15),(0,a,2.15-l),.022),const('chrome')),(lambda p,a=a:cap(p,(0,a-.02,2.17),(0,a+.02,2.17),.04),const('chrome'))]
    for i in range(3):
        a=.15+i*.3; T+=[(lambda p,a=a:cap(p,(0,a,2.12),(0,a,1.72),.024),const(['tan','red','yellow'][i])),(lambda p,a=a:box(p,(0,a,2.14),(.03,.09,.04)),const('trim'))]
    T+=[(lambda p:cap(p,(0,-.9,1.45),(0,-.2,1.45),.022),const('alu')),(lambda p:np.maximum(abs(np.hypot(p[1]-.55,p[2]-1.42)-.12)-.025,abs(p[0])-.02),const('red'))]
    return T
def shelf():
    T=[(lambda p,z=z:box(p,(0,0,z),(.22,.75,.02)),const('steel')) for z in(.12,.62,1.12,1.62)]
    T+=[(lambda p:box((abs(p[0]),abs(p[1]),p[2]),(.2,.73,.9),(.025,.025,.9)),const('trim'))]
    cs=['red','yellow','blue','trim','steel','red','peg','blue','yellow','trim','red','peg']; k=0
    for z,ys in((.14,(-.5,-.1,.35)),(.64,(-.58,-.34,-.1,.35)),(1.14,(-.45,.0,.28,.54))):
        for y in ys:
            h=.12+.05*((k*7)%4)/2; w=.10 if len(ys)==4 else .16
            T.append((lambda p,y=y,z=z,h=h,w=w:box(p,(0,y,z+h),(.14,w,h),.02),const(cs[k]))); k+=1
    T+=[(lambda p:cyl((p[0],p[1],p[2]),(0,-.3,1.86),.22,.09),lambda p,n,px:np.where(np.hypot(p[0],p[2]-1.86)<.14,M['alu'],M['tire']))]
    return T
def drums():
    def d(y,x,c): 
        return (lambda p:np.maximum(np.hypot(p[0]-x,p[1]-y)-.29-.012*((abs((p[2]%.29)-.145))<.03),abs(p[2]-.44)-.44),lambda p,n,px:np.where((n[2]>.7)&(np.hypot(p[0]-x+.1,p[1]-y)<.05),M['dark'],np.where((abs(p[2]-.44)<.10)&(n[2]<.5),M['steel'],M[c])))
    return [d(-.32,0,'blue'),d(.33,.05,'yellow')]
def poster():
    def m(p,n,px):
        y,z=p[1],p[2]-1.75; o=np.full(y.shape,M['trim']); f=n[0]<-.6; i=f&(abs(y)<.44)&(abs(z)<.58)
        o[i]=M['steel']; o[i&(abs(z+y*.5-.15)<.06)]=M['red']; o[i&(abs(z+y*.5-.33)<.045)]=M['amber']
        car=i&(z<-.05+.0*y)&(z>-.24)&(abs(y)<.34); o[car]=M['red']; o[i&(z>=-.05)&(z<.07)&(y>-.18+(z+.05)*.8)&(y<.20-(z+.05)*.8)]=M['blue']
        for a in(-.2,.2): o[i&(np.hypot(y-a,z+.24)<.075)]=M['dark']
        o[i&(z<-.40)&(z>-.48)&(((y*9)%1)<.6)&(abs(y)<.34)]=M['trim']; return o
    return [(lambda p:box(p,(.05,0,1.75),(.015,.48,.62),.004),m)]
def tires():
    def t(x,y,k): return (lambda p:np.maximum(np.maximum(np.hypot(p[0]-x,p[1]-y)-.33+.018*(abs((p[2]%.23)-.115)>.095),abs(p[2]-.115*k)-.115*k),.16-np.hypot(p[0]-x,p[1]-y)),lambda p,n,px:np.where((n[2]>.7)&(np.hypot(p[0]-x,p[1]-y)<.20),M['trim'],M['tire']))
    return [t(-.36,0,4),t(.36,.02,3)]
def wheels():   # wall-hung, faces +y
    T=[]
    for i,(x,z) in enumerate([(-.75,1.95),(0,1.95),(.75,1.95)]):
        def m(p,n,px,x=x,z=z,i=i):
            r=np.hypot(p[0]-x,p[2]-z); a=(np.arctan2(p[2]-z,p[0]-x)*[5,8,6][i]/6.2832)%1; o=np.full(r.shape,M['dark']); o[(a<.42)|(r<.08)]=M[['alu','gold','steel'][i]]; o[r>.22]=M['chrome']; o[r>.26]=M['tire']; return o
        T.append((lambda p,x=x,z=z:cyl(p,(x,-.02,z),.33,.10),m))
    return T
def compressor():
    return [(lambda p:cap(p,(-.35,0,.48),(.35,0,.48),.24),const('blue')),(lambda p:box(p,(.05,0,.86),(.22,.14,.14),.03),const('trim')),(lambda p:cyl(p,(-.20,.12,.86),.17,.03),const('red')),
      (lambda p:box((abs(p[0]),abs(p[1]),p[2]),(.38,.14,.14),(.03,.03,.14)),const('trim')),(lambda p:cap(p,(.45,.1,.75),(.45,.1,.80),.05),const('lamp'))]
def lift():  # floor jack
    return [(lambda p:box(p,(0,0,.12),(.42,.15,.05),.02),const('red')),(lambda p:cap(p,(.38,0,.16),(.62,0,.85),.025),const('chrome')),(lambda p:cap(p,(-.30,0,.22),(-.30,0,.27),.08),const('trim')),
      (lambda p:cyl(sym(p),(-.35,.17,.07),.07,.03),const('trim')),(lambda p:cyl(sym(p),(.35,.17,.07),.07,.03),const('trim'))]
# ---------- second set: keeps big rooms from repeating themselves
B_=lambda c,h,m,r=.02:(lambda p:box(p,c,h,r),const(m) if isinstance(m,str) else m)
C_=lambda a,b,r,m:(lambda p:cap(p,a,b,r),const(m))
def pick(d,*rules):
    def m(p,n,px):
        o=np.full(p[0].shape,M[d]); 
        for t,k in rules: o[t(p,n)]=M[k]
        return o
    return m
def disc(c,r,h,m): return (lambda p:np.maximum(np.hypot(p[0]-c[0],p[1]-c[1])-r,abs(p[2]-c[2])-h),const(m) if isinstance(m,str) else m)
def vending():
    fr=lambda p,n:n[0]<-.6
    m=pick('red',(lambda p,n:fr(p,n)&(abs(p[1]+.12)<.28)&(abs(p[2]-1.15)<.52),'glass'),(lambda p,n:fr(p,n)&(abs(p[1]+.12)<.25)&(((p[2]*5)%1)<.55)&(abs(p[2]-1.15)<.48)&(((p[1]*9)%1)<.6)&((np.floor(p[2]*5)+np.floor(p[1]*9))%3==0),'yellow'),(lambda p,n:fr(p,n)&(abs(p[1]+.12)<.25)&(((p[2]*5)%1)<.55)&(abs(p[2]-1.15)<.48)&(((p[1]*9)%1)<.6)&((np.floor(p[2]*5)+np.floor(p[1]*9))%3==1),'blue'),(lambda p,n:fr(p,n)&(abs(p[1]+.12)<.25)&(((p[2]*5)%1)<.55)&(abs(p[2]-1.15)<.48)&(((p[1]*9)%1)<.6)&((np.floor(p[2]*5)+np.floor(p[1]*9))%3==2),'lamp'),
      (lambda p,n:fr(p,n)&(abs(p[1]-.32)<.06)&(abs(p[2]-1.2)<.18),'trim'),(lambda p,n:fr(p,n)&(abs(p[1]+.1)<.24)&(abs(p[2]-.34)<.08),'dark'),(lambda p,n:fr(p,n)&(p[2]>1.72),'lamp'))
    return [B_((0,0,.95),(.36,.45,.93),m)]
def arcade():
    pr=[(.38,0),(-.34,0),(-.38,.85),(-.20,1.0),(-.02,1.45),(-.26,1.55),(-.26,1.80),(.38,1.80)]
    m=pick('yellow',(lambda p,n:(abs(p[1])<.27)&(n[0]<-.3)&(p[2]>1.02)&(p[2]<1.42),'glass'),(lambda p,n:(abs(p[1])<.2)&(n[0]<-.3)&(p[2]>1.08)&(p[2]<1.34)&(((p[1]*12+p[2]*9)%2)<.7),'neon'),(lambda p,n:(abs(p[1])<.27)&(n[0]<-.5)&(p[2]>1.57)&(p[2]<1.77),'neon'),(lambda p,n:(abs(p[1])<.27)&(p[2]>.84)&(p[2]<1.01)&(n[2]>.5),'trim'),(lambda p,n:(n[0]<-.6)&(abs(p[1])<.14)&(abs(p[2]-.45)<.13),'dark'))
    return [(lambda p:np.maximum(poly(p[0],p[2],pr),abs(p[1])-.33),m),C_((-.27,-.12,.93),(-.27,-.12,1.03),.022,'chrome'),C_((-.27,-.12,1.05),(-.27,-.12,1.05),.045,'red'),C_((-.28,.08,.94),(-.28,.08,.94),.035,'blue'),C_((-.28,.18,.94),(-.28,.18,.94),.035,'red')]
def sofa():
    T=[B_((.05,0,.24),(.36,.85,.14),'red',.05),B_((.32,0,.55),(.11,.85,.33),'red',.07),B_((.0,-.84,.42),(.38,.10,.22),'red',.07),B_((.0,.84,.42),(.38,.10,.22),'red',.07),B_((-.04,-.36,.42),(.30,.35,.07),'red',.05),B_((-.04,.36,.42),(.30,.35,.07),'red',.05),B_((.12,.52,.60),(.07,.17,.15),'yellow',.05)]
    return T+[(lambda p:box((abs(p[0]),abs(p[1]),p[2]),(.28,.78,.05),(.03,.03,.05)),const('trim'))]
def coffee():
    return [B_((0,0,.44),(.26,.55,.44),pick('blue',(lambda p,n:(n[0]<-.6)&(abs(p[1])<.02),'dark'),(lambda p,n:(n[2]>.7),'steel'),(lambda p,n:(n[0]<-.6)&(abs(abs(p[1])-.1)<.02)&(abs(p[2]-.6)<.08),'chrome'))),B_((.04,-.22,1.08),(.17,.18,.20),pick('trim',(lambda p,n:(n[0]<-.6)&(abs(p[1]+.22)<.10)&(abs(p[2]-1.02)<.08),'dark'),(lambda p,n:(n[0]<-.6)&(abs(p[1]+.22)<.12)&(abs(p[2]-1.19)<.03),'amber'))),disc((-.06,-.22,.99),.05,.05,'glass'),disc((-.05,.16,.94),.05,.05,'lamp'),disc((.06,.30,.94),.05,.05,'red'),disc((-.08,.38,.94),.05,.05,'yellow')]
def engine():
    T=[B_((0,0,.92),(.34,.22,.20),'alu',.03),B_((.02,0,.66),(.28,.16,.09),'trim',.03)]
    for s in(-1,1): T+=[(lambda p,s=s:box((p[0],(p[1]-s*.21)*.8+(p[2]-1.13)*.6*s,-(p[1]-s*.21)*.6*s+(p[2]-1.13)*.8),(0,0,0),(.32,.12,.07),.02),const('red'))]
    for i in range(4): T+=[C_((-.24+i*.16,-.24,.98),(-.24+i*.16,-.40,.74),.035,'chrome'),C_((-.24+i*.16,0,1.10),(-.24+i*.16,0,1.24),.04,'chrome')]
    return T+[(lambda p:np.maximum(np.hypot(p[1],p[2]-.86)-.15,abs(p[0]+.38)-.035),const('trim')),C_((.36,0,.9),(.55,0,.9),.04,'blue'),C_((.55,0,.1),(.55,0,.98),.05,'blue'),C_((.55,-.35,.08),(.55,.35,.08),.045,'blue'),C_((.55,0,.08),(-.40,0,.08),.045,'blue'),C_((-.4,-.2,.05),(-.4,.2,.05),.045,'trim')]
def changer():
    return [B_((0,0,.40),(.34,.40,.36),'red',.04),disc((0,0,.80),.30,.03,'steel'),(lambda p:np.maximum(np.maximum(np.hypot(p[0],p[1])-.33,abs(p[2]-.93)-.10),.19-np.hypot(p[0],p[1])),const('tire')),disc((0,0,.93),.19,.07,'alu'),C_((.38,0,.6),(.38,0,1.55),.06,'steel'),C_((.38,0,1.52),(-.02,.06,1.52),.05,'steel'),C_((-.02,.06,1.55),(-.02,.06,1.10),.035,'chrome'),B_((-.36,.2,.10),(.08,.05,.02),'trim')]
def washer():
    return [B_((0,0,.76),(.30,.48,.16),'blue',.03),B_((0,0,.915),(.25,.43,.01),'glass'),(lambda p:box((p[0]-.30,p[1],p[2]-1.18),(0,0,0),(.03,.48,.28),.02),const('yellow')),(lambda p:box((abs(p[0]),abs(p[1]),p[2]),(.25,.42,.31),(.03,.03,.31)),const('trim')),disc((.0,0,.3),.17,.24,'red'),C_((.1,-.2,.92),(.02,-.2,1.12),.02,'chrome'),C_((.02,-.2,1.12),(-.08,-.2,1.06),.02,'chrome')]
def welder():
    return [disc((.14,-.16,.78),.125,.60,'blue'),disc((.14,.16,.70),.125,.52,'amber'),C_((.14,-.16,1.38),(.14,-.16,1.50),.05,'chrome'),C_((.14,.16,1.22),(.14,.16,1.34),.05,'chrome'),B_((-.12,0,.42),(.17,.24,.20),pick('yellow',(lambda p,n:(n[0]<-.6)&(abs(p[2]-.48)<.06)&(abs(p[1])<.16),'dark'),(lambda p,n:(n[0]<-.6)&(abs(p[2]-.32)<.03)&(abs(abs(p[1])-.1)<.03),'red'))),B_((0,0,.17),(.32,.30,.03),'trim'),(lambda p:cyl((p[0],abs(p[1]),p[2]),(.22,.33,.13),.13,.03),const('trim')),C_((-.12,.1,.64),(-.30,.24,.66),.025,'trim'),C_((-.30,.24,.66),(-.34,.24,.30),.025,'trim')]
def crane():
    return [C_((.30,0,.1),(.30,0,1.55),.06,'yellow'),C_((.30,0,1.55),(-.62,0,1.86),.055,'yellow'),C_((.26,0,.75),(-.12,0,1.66),.04,'chrome'),C_((.35,-.36,.09),(-.62,-.36,.09),.045,'yellow'),C_((.35,.36,.09),(-.62,.36,.09),.045,'yellow'),C_((.35,-.36,.09),(.35,.36,.09),.045,'yellow'),C_((-.60,0,1.83),(-.60,0,1.30),.018,'chrome'),(lambda p:np.sqrt((np.hypot(p[1],p[2]-1.22)-.07)**2+(p[0]+.60)**2)-.025,const('red'))]
def plant():
    T=[(lambda p:np.maximum(np.hypot(p[0],p[1])-.17-.06*np.clip(p[2]/.4,0,1),abs(p[2]-.2)-.2),const('amber')),C_((0,0,.35),(0,0,1.0),.025,'tan')]
    for i in range(11):
        a=i*2.4; r=.16+.06*(i%3); z=.62+i*.085; T.append((lambda p,a=a,r=r,z=z:ell(p,(np.cos(a)*r,np.sin(a)*r,z),(.17,.17,.075)),const('green')))
    return T
def exting():
    return [(lambda p:cap(p,(-.10,0,.75),(-.10,0,1.05),.085),const('red')),C_((-.10,0,1.12),(-.10,0,1.20),.035,'trim'),C_((-.10,.04,1.18),(-.12,.13,.92),.022,'trim'),B_((-.02,0,1.62),(.012,.13,.13),pick('red',(lambda p,n:(abs(p[1])<.05)&(abs(p[2]-1.62)<.08),'lamp')))]
def clock():
    def m(p,n,px):
        r=np.hypot(p[1],p[2]-2.0); o=np.full(r.shape,M['lamp']); o[r>.21]=M['red']; a=np.arctan2(p[1],p[2]-2.0); o[(r>.15)&(r<.20)&(abs(((a/(np.pi/2))+.5)%1-.5)<.13)]=M['trim']; o[(abs(p[1])<.022)&(p[2]>2.0)&(r<.16)]=M['dark']; o[(abs(p[2]-2.0)<.022)&(p[1]>0)&(r<.12)]=M['dark']; return o
    return [(lambda p:np.maximum(np.hypot(p[1],p[2]-2.0)-.27,abs(p[0])-.05),m)]
def neon():
    CAR=[(-.85,1.72),(-.80,1.90),(-.45,1.96),(-.22,2.16),(.28,2.16),(.52,1.96),(.82,1.92),(.86,1.72)]
    def m(p,n,px):
        y,z=p[1],p[2]; o=np.full(y.shape,M['dark']); o[line(y,z,CAR,.075)|line(y,z,[(-.85,1.72),(.86,1.72)],.07)]=M['neon']; 
        for a in(-.5,.5): r=np.hypot(y-a,z-1.72); o[r<.19]=M['dark']; o[(r<.17)&(r>.10)]=M['blue']
        return o
    return [(lambda p:box(p,(.03,0,1.90),(.03,1.02,.40),.02),m)]
def trophy():
    T=[B_((0,0,1.55),(.16,.72,.03),'tan')]
    for y,h in((-.42,.0),(0,.08),(.42,-.02)):
        T+=[B_((0,y,1.62),(.07,.07,.04),'trim'),C_((0,y,1.68),(0,y,1.78+h),.025,'gold'),(lambda p,y=y,h=h:ell(p,(0,y,1.86+h),(.10,.10,.11)),const('gold')),(lambda p,y=y,h=h:np.sqrt((np.hypot(abs(p[1]-y)-.11,p[2]-1.88-h)-.05)**2+p[0]**2)-.02,const('gold'))]
    return T
def flag():
    def m(p,n,px):
        c=(np.floor(p[1]*4.2+50)+np.floor(p[2]*4.2+.06*np.sin(p[1]*5)))%2; o=np.where(c>0,M['lamp'],M['dark']); return o
    return [(lambda p:box(p,(.02+.02*np.sin(p[1]*9),0,1.85),(.02,.72,.42),.005),m),C_((0,-.80,2.30),(0,.80,2.30),.025,'chrome')]
def poster2():
    def m(p,n,px):
        y,z=p[1],p[2]-1.75; o=np.full(y.shape,M['trim']); i=(n[0]<-.6)&(abs(y)<.44)&(abs(z)<.58); o[i]=M['yellow']; o[i&(z>.30)]=M['blue']; o[i&(np.hypot(y,z-.28)<.2)&(z<.32)]=M['lamp']
        for a in(-.20,.20): r=np.hypot(y-a,z+.16); o[i&(r<.13)]=M['dark']; o[i&(r<.06)]=M['steel']
        o[i&line(y,z,[(-.22,-.12),(-.12,.06),(.14,.04),(.2,-.14)],.09)]=M['red']; o[i&line(y,z,[(-.12,.06),(-.17,.14)],.05)]=M['dark']; o[i&(z<-.40)&(z>-.48)&(((y*7)%1)<.6)&(abs(y)<.34)]=M['trim']; return o
    return [(lambda p:box(p,(.05,0,1.75),(.015,.48,.62),.004),m)]
def blueprint():
    def m(p,n,px):
        y,z=p[1],p[2]-1.78; o=np.full(y.shape,M['steel']); i=(n[0]<-.6)&(abs(y)<.72)&(abs(z)<.44); o[i]=M['blue']; L=line(y,z,[(-.55,-.12),(-.52,.04),(-.24,.08),(-.08,.24),(.26,.24),(.42,.06),(.56,.02),(.56,-.12),(-.55,-.12)],.05)
        for a in(-.32,.34): L|=abs(np.hypot(y-a,z+.12)-.10)<.025
        o[i&L]=M['lamp']; o[i&(abs(z+.33)<.02)&(((y*8)%1)<.6)]=M['steel']; return o
    return [(lambda p:box(p,(.05,0,1.78),(.015,.76,.48),.004),m)]
def window():
    def m(p,n,px):
        y,z=p[1],p[2]-1.85; o=np.full(y.shape,M['lamp']); i=(abs(y)<.62)&(abs(z)<.48); o[i]=M['blue']; o[i&(z<-.16+.12*np.sin(y*4+1))]=M['green']; o[i&(np.hypot((y-.25)*.6,z-.22)<.09)]=M['lamp']; o[i&((abs(y)<.03)|(abs(z)<.03))]=M['lamp']; return o
    return [B_((.02,0,1.85),(.03,.70,.56),m,.01),B_((-.06,0,1.27),(.08,.74,.03),'steel')]
def mop():
    return [(lambda p:np.maximum(np.hypot(p[0],p[1])-.19-.05*np.clip(p[2]/.36,0,1),abs(p[2]-.20)-.18),pick('yellow',(lambda p,n:n[2]>.8,'glass'))),C_((.05,.05,.2),(.25,.18,1.35),.025,'tan'),disc((-.1,-.42,.33),.20,.33,pick('steel',(lambda p,n:(n[2]>.7),'trim'),(lambda p,n:abs(p[2]-.5)<.02,'trim')))]
def cat(f=0):
    return [(lambda p:np.maximum(np.hypot(p[0]*1.2,p[1])-.34,abs(p[2]-.05)-.05),const('red')),(lambda p:ell(p,(.02,.03,.18),(.15,.23,.11)),const('amber')),(lambda p:ell(p,(-.05,-.19,.23+.02*f),(.09,.09,.085)),const('amber')),C_((-.05,-.24,.29+.02*f),(-.05,-.25,.34+.02*f),.022,'amber'),C_((-.05,-.14,.29+.02*f),(-.05,-.13,.34+.02*f),.022,'amber'),C_((.03,.24,.15),(-.14,.24+.05*f,.15+.10*f),.03,'amber'),C_((-.14,.24+.05*f,.15+.10*f),(-.21,.12+.14*f,.15+.16*f),.028,'lamp')]
def cat1(): return cat(1)
def cones():
    T=[]
    for x,y in((-.1,-.28),(.1,.26)):
        T+=[(lambda p,x=x,y=y:np.maximum((np.hypot(p[0]-x,p[1]-y)-.15+.24*np.clip(p[2],0,.6))*.9,abs(p[2]-.28)-.26),pick('amber',(lambda p,n:abs(p[2]-.30)<.055,'lamp'))),B_((x,y,.02),(.18,.18,.02),'trim')]
    return T
# ---------- lifts. post_l stands at -y with its arm toward +y; post_r is the other side
def post(s):
    y=-s*.0
    return [B_((0,y,1.25),(.13,.10,1.25),pick('blue',(lambda p,n:abs(p[1])<.02,'trim')),.02),B_((0,y,.03),(.26,.18,.03),'trim'),B_((0,s*.10,1.22),(.16,.06,.16),'yellow',.02),C_((-.05,s*.14,1.20),(-.75,s*.62,1.24),.05,'yellow'),C_((.05,s*.14,1.20),(.75,s*.62,1.24),.05,'yellow'),disc((-.75,s*.62,1.28),.09,.03,'trim'),disc((.75,s*.62,1.28),.09,.03,'trim'),B_((0,y,2.52),(.15,.12,.03),'yellow')]
def post_l(): return post(1)
def post_r(): return post(-1)
def low(side,k):   # low platform lift, one side: beam under the sill, two parallel swing arms, foot plates. k = 1..4, how far up
    z=.60*k/4; y=side*.76; r=.62; dx=np.sqrt(max(r*r-(z-.06)**2,0)); T=[(lambda p:box(p,(0,y,z),(.98,.075,.05),.015),lambda p,n,px:np.where(abs(p[0])>.90,M['yellow'],M['steel']))]
    for x in(-.80,.80):
        a=(x+dx*.5,y,.06); b=(x-dx*.5,y,z)
        T+=[(lambda p,a=a,b=b:cap(p,a,b,.078),const('blue')),(lambda p,a=a:box(p,(a[0],y,.025),(.19,.14,.03),.01),const('carbon')),(lambda p,a=a:cyl(p,(a[0],y,.07),.06,.10),const('chrome'))]
    return T
for _k in range(1,5): globals()[f'lowf{_k}']=lambda k=_k:low(-1,k); globals()[f'lown{_k}']=lambda k=_k:low(1,k)
def table():   # motorcycle table lift
    return [B_((0,0,.62),(1.08,.30,.045),pick('red',(lambda p,n:(n[2]>.7)&(abs(p[1])<.2),'trim'))),B_((0,0,.05),(.80,.28,.05),'trim')]+[C_((-.6,s*.22,.10),(.6,s*.22,.58),.035,'steel') for s in(-1,1)]+[C_((.6,s*.22,.10),(-.6,s*.22,.58),.035,'steel') for s in(-1,1)]+[B_((-1.12,0,.72),(.04,.13,.10),'yellow')]
NEW=dict(vending=(64,88),arcade=(56,84),sofa=(84,64),coffee=(64,68),engine=(64,68),changer=(60,72),washer=(64,72),welder=(56,72),crane=(76,88),plant=(48,68),exting=(28,68),clock=(32,72),neon=(80,88),trophy=(56,80),flag=(60,84),poster2=(44,80),blueprint=(60,84),window=(60,84),mop=(48,68),cat=(40,36),cat1=(40,36),cones=(48,40),post_l=(72,92),post_r=(72,92),table=(100,72),**{f'low{s}{k}':(84,72) for s in 'fn' for k in range(1,5)})
ALL=dict(cabinet=(64,72),bench=(110,100),peg=(80,100),shelf=(64,84),drums=(56,52),poster=(44,80),tires=(56,56),wheels=(72,96),compressor=(56,52),jack=(48,44),**NEW)
globals()['jack']=lift
def go(k):
    W,H=ALL[k]; oy=H-(24 if k!='bench' else 30); b,_=render(globals()[k](),0,'iso',size=(W,H),oy=oy); im=Image.fromarray(b); os.makedirs('../assets/props',exist_ok=True); im.save(f'../assets/props/{k}.png',optimize=True); return k,oy,im
if __name__=='__main__':   # python3 props.py [name ...]
    import sys
    with Pool(4) as p: R=p.map(go,sys.argv[1:] or ALL,1)
    w=1; x=y=0; S=Image.new('RGBA',(640,300),'#8a8796')
    for k,oy,i in R:
        if x+i.width>640: x=0;y+=98
        S.alpha_composite(i,(x,y+96-i.height if y+96<=300 else 0)); x+=i.width
    S.resize((1920,900),0).save(os.environ.get('SHEET','/tmp/props.png')); print({k:oy for k,oy,_ in R})
