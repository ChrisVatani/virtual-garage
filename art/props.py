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
ALL=dict(cabinet=(64,72),bench=(110,100),peg=(80,100),shelf=(64,84),drums=(56,52),poster=(44,80),tires=(56,56),wheels=(72,96),compressor=(56,52),jack=(48,44))
globals()['jack']=lift
def go(k):
    W,H=ALL[k]; oy=H-(24 if k!='bench' else 30); b,_=render(globals()[k](),0,'iso',size=(W,H),oy=oy); im=Image.fromarray(b); os.makedirs('../assets/props',exist_ok=True); im.save(f'../assets/props/{k}.png',optimize=True); return k,oy,im
if __name__=='__main__':
    with Pool(4) as p: R=p.map(go,ALL,1)
    S=Image.new('RGBA',(sum(i.width for *_,i in R),100),'#8a8796'); x=0
    for k,oy,i in R: S.alpha_composite(i,(x,100-i.height)); x+=i.width
    S.resize((S.width*3,300),0).save('/tmp/props.png'); print({k:oy for k,oy,_ in R})
