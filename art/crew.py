"""Mechanics. Same renderer, scale and light as the vehicles. Faces -x. Overalls and cap are the paint layer, so each one gets a color."""
from render import *
from multiprocessing import Pool
S_=.075
def man(la=0,lb=0,arms=((-.05,-.12),(-.05,.12)),hz=0,extra=(),kneel=False,tilt=0,ka=.02,kb=.02):
    """la/lb: how far each foot is ahead (metres). arms: right and left hand as (ahead, height above the hip) or (ahead, height, side)."""
    z=-.42 if kneel else hz; T=[]; hip=.86+z; sh=1.36+z; f=lambda a:-a
    for s,a,k in((-1,la,ka),(1,lb,kb)):
        y=s*.10
        if kneel: kx,kz,fx,fz=((-.30,.42,-.30,.05) if s<0 else (-.10,.08,.30,.07))
        else: kx,kz,fx,fz=f(a*.55+k),.47,f(a),.07+(.06 if k>.1 else 0)
        T+=[(lambda p,y=y,kx=kx,kz=kz:cap(p,(0,y,hip),(kx,y,kz),.085),const('paint')),(lambda p,y=y,kx=kx,kz=kz,fx=fx,fz=fz:cap(p,(kx,y,kz),(fx,y,fz+.05),.075),const('paint')),
            (lambda p,y=y,fx=fx,fz=fz:box(p,(fx-.05,y,fz),(.12,.06,.06),.03),const('trim'))]
    def torso(p,n,px):
        o=np.full(p[0].shape,M['paint']); o[abs(p[2]-hip-.04)<.028]=M['trim']; o[(n[0]<-.5)&(abs(p[2]-sh+.10)<.035)&(abs(p[1]-.08)<.05)]=M['lamp']; o[(n[0]>.5)&(abs(p[2]-sh+.13)<.03)&(abs(p[1])<.11)]=M['lamp']; return o
    T.append((lambda p:box(p,(-tilt*.5,0,(hip+sh)/2+.02),(.105,.185,.29),.07),torso))
    hands=[]
    for s,h in zip((-1,1),arms):
        ax,az=h[0],h[1]; hy=s*(h[2] if len(h)>2 else .22); H=(-ax,hy,hip+az); E_=((-ax*.45+.03),s*.27,(sh+hip+az)/2-.05 if az<.5 else sh+.10); hands.append(H)
        T+=[(lambda p,s=s,E_=E_:cap(p,(-tilt*.6,s*.21,sh-.02),E_,.066),const('paint')),(lambda p,E_=E_,H=H:cap(p,E_,H,.05),const('skin')),(lambda p,H=H:np.sqrt((p[0]-H[0])**2+(p[1]-H[1])**2+(p[2]-H[2])**2)-.062,const('trim'))]
    hx=-.02-tilt; c=(hx,0,sh+.22)
    def face(p,n,px):
        o=np.full(p[0].shape,M['skin']); o[(p[2]<c[2]+.06)&(p[0]>c[0]+.05)]=M['trim']; o[(n[0]<-.6)&(abs(p[2]-c[2]-.005)<.024)&(abs(abs(p[1])-.05)<.024)]=M['dark']; return o
    T+=[(lambda p:cap(p,(hx*.5,0,sh),(hx,0,sh+.12),.055),const('skin')),(lambda p:ell(p,c,(.125,.115,.145)),face),
        (lambda p:np.maximum(ell(p,(c[0],0,c[2]+.045),(.142,.132,.125)),c[2]+.045-p[2]),const('paint')),(lambda p:box(p,(c[0]-.15,0,c[2]+.055),(.075,.095,.014),.01),const('paint'))]
    for e in extra: T+=e(hands,hip)
    return T
wrench=lambda k,up=.0:(lambda H,hip:[(lambda p:cap(p,H[k],(H[k][0]-.16,H[k][1],H[k][2]+.05+up),.026),const('chrome')),(lambda p:ell(p,(H[k][0]-.18,H[k][1],H[k][2]+.06+up),(.05,.05,.05)),const('chrome'))])
def board(H,hip): return [(lambda p:box((p[0]+.33,p[1]-.08,p[2]-hip-.28),(0,0,0),(.015,.12,.16),.01),lambda p,n,px:np.where((n[0]>.5)&(abs(p[2]-hip-.26)<.12),M['lamp'],M['tan']))]
def crate(H,hip): return [(lambda p:box(p,(-.36,0,hip+.22),(.15,.22,.13),.02),lambda p,n,px:np.where((abs(p[2]-hip-.22)<.03)&(n[2]<.6),M['trim'],M['yellow']))]
def mug(H,hip): return [(lambda p:np.maximum(np.hypot(p[0]-H[0][0]+.06,p[1]-H[0][1])-.05,abs(p[2]-H[0][2]-.02)-.06),const('lamp'))]
def torch(H,hip): return [(lambda p:cap(p,H[0],(H[0][0]-.10,H[0][1],H[0][2]+.10),.03),const('yellow'))]
c0,c1=(.20,-.05),(-.16,-.08)
POSES={
 'stand0':lambda:man(), 'stand1':lambda:man(hz=-.02,arms=((-.02,-.10),(-.02,-.10))),
 'walk0':lambda:man(.27,-.25,(c1,c0)), 'walk1':lambda:man(.04,-.06,((-.02,-.12),(.04,-.12)),hz=.03,kb=.20), 'walk2':lambda:man(-.25,.27,(c0,c1)), 'walk3':lambda:man(-.06,.04,((.04,-.12),(-.02,-.12)),hz=.03,ka=.20),
 'carry0':lambda:man(.27,-.25,((.34,.12,.18),(.34,.12,.18)),extra=(crate,)), 'carry1':lambda:man(.04,-.06,((.34,.12,.18),(.34,.12,.18)),hz=.03,kb=.20,extra=(crate,)), 'carry2':lambda:man(-.25,.27,((.34,.12,.18),(.34,.12,.18)),extra=(crate,)), 'carry3':lambda:man(-.06,.04,((.34,.12,.18),(.34,.12,.18)),hz=.03,ka=.20,extra=(crate,)),
 'work0':lambda:man(arms=((.36,.16,.14),(.32,.12)),tilt=.07,extra=(wrench(0),)), 'work1':lambda:man(arms=((.30,.34,.16),(.32,.12)),tilt=.05,extra=(wrench(0,.10),)),
 'up0':lambda:man(arms=((.16,.92,.12),(.12,.86,.18)),tilt=-.03,extra=(wrench(0,.1),)), 'up1':lambda:man(arms=((.22,.82,.10),(.12,.88,.18)),tilt=-.03,extra=(wrench(0,.14),)),
 'kneel0':lambda:man(kneel=True,arms=((.42,.14,.10),(.30,.05)),tilt=.08,extra=(torch,)), 'kneel1':lambda:man(kneel=True,arms=((.38,.26,.14),(.30,.05)),tilt=.05,extra=(torch,)),
 'note0':lambda:man(arms=((.24,.30,.02),(.26,.20,.10)),tilt=.03,extra=(board,)), 'note1':lambda:man(arms=((.24,.22,.02),(.26,.20,.10)),tilt=.05,extra=(board,)),
 'mug0':lambda:man(arms=((.20,.22,.16),(-.02,-.12)),extra=(mug,)), 'mug1':lambda:man(arms=((.20,.56,.08),(-.02,-.12)),tilt=-.02,extra=(mug,))}
W,H,OY=48,64,54   # feet at (24, 54)
def go(a):
    k,v=a; b,p=render(POSES[k](),0,v,size=(W,H),oy=OY,ss=6); d=f'../assets/crew/{k}'; os.makedirs(d,exist_ok=True); Image.fromarray(b).save(f'{d}/{v}_base.png',optimize=True); Image.fromarray(p).save(f'{d}/{v}_paint.png',optimize=True); return k,v,compose(b,p,'#3f7fc4')
if __name__=='__main__':
    with Pool(4) as q: R=q.map(go,[(k,v) for v in('iso','rear') for k in POSES],1)
    n=len(POSES); S=Image.new('RGBA',(n*W,2*H),'#66586f')
    for i,(_,_,im) in enumerate(R): S.alpha_composite(im,(i%n*W,i//n*H))
    a=S.crop((0,0,n//2*W,2*H)); b=S.crop((n//2*W,0,n*W,2*H)); O=Image.new('RGBA',(a.width,4*H)); O.paste(a,(0,0)); O.paste(b,(0,2*H)); O.resize((O.width*4,O.height*4),0).save(os.environ.get('SHEET','/tmp/crew.png'))
