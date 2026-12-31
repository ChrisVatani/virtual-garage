"""Furniture for the garage themes and the dream palace. Same renderer, scale and light as props.py.
On screen the viewer sees the -x face (towards the room when on the back wall) and the +y face. z: up, metres."""
from props import *
C_=lambda a,b,r,m:(lambda p:cap(p,a,b,r),const(m) if isinstance(m,str) else m)
def cone(c,r,h,m,rag=0):   # tip up; rag: wavy lower edge for trees
    def f(p):
        a=np.arctan2(p[1]-c[1],p[0]-c[0]); d=np.hypot(p[0]-c[0],p[1]-c[1]); t=np.clip((p[2]-c[2])/h,0,1)
        return np.maximum(d-r*(1-t)*(1+rag*np.sin(a*7+c[2]*5)),np.maximum(c[2]+rag*.35*np.sin(a*5)-p[2],p[2]-c[2]-h))*.72
    return (f,const(m))
def E_(c,r,m): return (lambda p:ell(p,c,r),const(m) if isinstance(m,str) else m)
def ring(c,R,r,m,ax=2):
    o=[i for i in range(3) if i!=ax]
    return (lambda p:np.sqrt((np.hypot(p[o[0]]-c[o[0]],p[o[1]]-c[o[1]])-R)**2+(p[ax]-c[ax])**2)-r,const(m))
planks=lambda m,k=6.,ax=1:pick(m,(lambda p,n:((p[ax]*k)%1)<.10,'walnut'))
leg4=lambda x,y,h,m,r=.03:(lambda p:box((abs(p[0]),abs(p[1]),p[2]),(x,y,h/2),(r,r,h/2)),const(m))
# ---------- luxury
def lbench():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,.42),(.30,1.15,.40),pick('walnut',(lambda p,n:f(p,n)&(((p[1]+1.15)%.575)<.03),'dark'),(lambda p,n:f(p,n)&(abs(p[2]-.62)<.012),'dark'),(lambda p,n:f(p,n)&(abs(p[2]-.70)<.02)&(abs((p[1]+1.15)%.575-.29)<.12),'gold')),.01),B_((0,0,.86),(.34,1.20,.04),'cream',.01),
     B_((.10,.62,1.18),(.03,.34,.21),pick('trim',(lambda p,n:f(p,n)&(abs(p[1]-.62)<.30)&(abs(p[2]-1.18)<.17),'blue'),),.01),B_((.12,.62,.95),(.05,.06,.06),'gold'),B_((-.10,-.10,.92),(.12,.22,.02),'trim'),C_((-.12,-.55,.93),(-.04,-.85,.93),.022,'chrome'),disc((.05,-.95,.97),.07,.07,'gold'),C_((.05,-.95,1.0),(.02,-.99,1.22),.018,'red'),C_((.05,-.95,1.0),(.08,-.92,1.20),.018,'trim')]
def lcab():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,.98),(.26,.55,.96),pick('walnut',(lambda p,n:f(p,n)&(abs(p[1])<.50)&(abs(p[2]-1.34)<.52),'glass'),(lambda p,n:f(p,n)&(abs(p[1])<.02),'gold'),(lambda p,n:f(p,n)&(abs(abs(p[2]-.45)-.17)<.015),'gold'),(lambda p,n:f(p,n)&(abs(p[1])<.48)&(abs((p[2]-.9)%.34)<.025)&(p[2]>.9)&(p[2]<1.8),'lamp'),(lambda p,n:n[2]>.7,'gold')),.01)]
def lbar():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,.48),(.28,.80,.46),pick('walnut',(lambda p,n:f(p,n)&(((p[1]*9)%1)<.18),'dark'),(lambda p,n:p[2]<.09,'gold')),.01),B_((-.03,0,.97),(.36,.86,.04),'cream',.01),B_((.05,-.40,1.20),(.18,.24,.18),pick('chrome',(lambda p,n:f(p,n)&(abs(p[2]-1.13)<.07),'dark'),(lambda p,n:f(p,n)&(abs(p[2]-1.32)<.025),'gold')),.03),disc((-.10,.05,1.04),.05,.05,'lamp'),disc((-.02,.20,1.04),.05,.05,'lamp'),C_((.05,.48,1.02),(.05,.48,1.24),.05,'green'),C_((.05,.48,1.28),(.05,.48,1.36),.02,'gold'),C_((.08,.66,1.02),(.08,.66,1.20),.05,'red'),C_((.08,.66,1.24),(.08,.66,1.32),.02,'gold')]
# ---------- off-road
def rbench():
    return [B_((0,0,.86),(.36,1.15,.05),planks('tan',5.),.01),leg4(.28,1.02,.82,'walnut',.05),B_((.04,0,.24),(.26,1.02,.03),planks('tan',5.)),B_((-.12,-.75,1.0),(.14,.09,.08),'blue',.02),C_((-.32,-.75,1.0),(-.10,-.75,1.0),.022,'chrome'),B_((.05,.10,1.0),(.14,.26,.09),pick('red',(lambda p,n:abs(p[2]-1.0)<.015,'dark')),.01),C_((.05,-.05,1.13),(.05,.25,1.13),.02,'chrome'),disc((.05,.72,.99),.09,.08,'trim'),disc((.05,.72,1.12),.07,.06,'lamp'),disc((.05,.72,1.20),.09,.02,'trim'),B_((.02,-.4,.38),(.18,.24,.11),'green',.02),B_((.02,.45,.36),(.2,.22,.09),'yellow',.02)]
def crates():
    m=pick('tan',(lambda p,n:(abs(p[2]%.18)<.02),'walnut'),(lambda p,n:(abs(abs(p[1]+.05)-.0)<.0),'dark'))
    return [B_((0,-.36,.34),(.32,.34,.33),m,.01),B_((.02,.40,.29),(.30,.32,.28),m,.01),B_((.04,-.10,.92),(.27,.30,.24),m,.01),B_((-.26,-.36,.34),(.08,.03,.33),'walnut'),B_((-.24,.40,.29),(.08,.03,.28),'walnut'),disc((0,-.10,1.22),.09,.06,'trim'),disc((0,-.10,1.34),.075,.07,'amber'),disc((0,-.10,1.43),.09,.02,'trim'),ring((0,-.10,1.47),.08,.012,'chrome',0)]
def jerry():
    def j(y,c): return [B_((0,y,.40),(.11,.23,.28),pick(c,(lambda p,n:(n[0]<-.6)&((abs((p[1]-y)*1.2+(p[2]-.40))<.025)|(abs((p[1]-y)*1.2-(p[2]-.40))<.025)),'trim')),.04),C_((0,y-.12,.73),(0,y+.06,.73),.022,c),C_((0,y+.15,.69),(0,y+.19,.75),.035,'trim')]
    return j(-.55,'red')+j(-.03,'green')+j(.49,'yellow')+[B_((0,-.03,.06),(.2,.86,.05),planks('tan'))]
def boards():   # recovery boards and a shovel against the wall
    def b(y,c):
        f=lambda p:(p[0]-.02+(p[2]-.75)*.16,p[1]-y,p[2]-.75)
        return (lambda p:box(f(p),(0,0,0),(.035,.17,.74),.03),lambda p,n,s:np.where((abs(((p[2]*8)%1)-.5)<.2)&(abs(abs(p[1]-y)-.07)<.04),M['trim'],M[c]))
    return [b(-.42,'amber'),b(-.04,'amber'),C_((-.04,.42,.45),(.14,.42,1.55),.022,'tan'),B_((-.09,.42,.24),(.03,.12,.20),'steel',.03),C_((.14,.34,1.56),(.14,.50,1.56),.022,'red')]
def rtires():
    T=[]
    for i,(x,y) in enumerate([(0,0),(.03,.02),(-.02,-.02)]):
        z=.17+i*.33
        T.append((lambda p,x=x,y=y,z=z:np.maximum(np.maximum(np.hypot(p[0]-x,p[1]-y)-.47-.02*np.sign(np.sin(np.arctan2(p[1]-y,p[0]-x)*18)),abs(p[2]-z)-.155),.24-np.hypot(p[0]-x,p[1]-y))*.8,lambda p,n,s,z=z:np.where((n[2]<.5)&(abs(p[2]-z)<.02),M['dark'],M['tire'])))
    f=lambda p:(p[0]+.55+(p[2]-.45)*-.25,p[1]-.42,p[2])
    return T+[(lambda p:np.maximum(np.hypot(f(p)[1],f(p)[2]-.46)-.46,abs(f(p)[0])-.13),lambda p,n,s:np.where(np.hypot(p[1]-.42,p[2]-.46)<.25,np.where(np.hypot(p[1]-.42,p[2]-.46)<.07,M['red'],M['steel']),M['tire']))]
def rocks(): return [E_((0,-.2,.18),(.42,.46,.40),'peg'),E_((-.15,.42,.10),(.30,.32,.26),'peg'),E_((-.42,.0,.04),(.20,.22,.16),'steel'),E_((.18,.30,.30),(.25,.28,.30),'tan')]
def cactus():
    r=pick('green',(lambda p,n:((np.arctan2(p[1],p[0])*3)%1)<.12,'lamp'))
    return [C_((0,0,.05),(0,0,1.45),.17,r),C_((0,.16,.62),(0,.44,.68),.09,'green'),C_((0,.44,.68),(0,.44,1.10),.10,'green'),C_((0,-.16,.82),(0,-.42,.86),.08,'green'),C_((0,-.42,.86),(0,-.42,1.22),.09,'green'),E_((0,0,1.62),(.07,.07,.06),'neon'),E_((-.15,.30,.0),(.22,.18,.12),'peg'),E_((.05,-.34,.0),(.18,.16,.10),'tan')]
# ---------- outdoors
def pine():
    return [C_((0,0,0),(0,0,.7),.11,'walnut'),cone((0,0,.45),.98,1.25,'green',.10),cone((0,0,1.15),.80,1.15,'green',.10),cone((0,0,1.85),.60,1.05,'green',.10),cone((0,0,2.5),.38,.95,'green',.08)]
def tree():
    return [C_((0,0,0),(0,0,1.3),.12,'walnut'),C_((0,0,1.0),(0,.35,1.6),.06,'walnut'),E_((0,0,2.05),(.78,.80,.66),'green'),E_((-.35,.38,1.75),(.46,.48,.40),'green'),E_((.15,-.42,1.85),(.50,.50,.44),'green'),E_((-.10,.10,2.55),(.46,.48,.38),'green')]
def bush():
    dot=pick('green',(lambda p,n:(np.sin(p[0]*31+p[2]*17)*np.sin(p[1]*29+p[2]*23))>.72,'neon'))
    return [E_((0,-.25,.26),(.34,.38,.36),dot),E_((-.05,.28,.22),(.32,.36,.32),dot),E_((.12,.02,.42),(.30,.34,.30),dot)]
def fire():
    T=[E_((.42*np.cos(a),.42*np.sin(a),.05),(.13,.13,.11),'steel') for a in np.arange(0,6.28,.698)]
    T+=[C_((-.24,-.20,.08),(.22,.18,.20),.06,'walnut'),C_((-.24,.20,.08),(.22,-.18,.20),.06,'walnut')]
    return T+[cone((0,0,.12),.22,.62,'amber',.12),cone((-.10,.04,.12),.15,.40,'yellow',.1),cone((-.15,.07,.12),.08,.22,'lamp')]
def tent():
    def f(p):
        w=.95*(1-np.clip(p[2]/1.35,0,1)); return np.maximum(np.maximum(abs(p[1])-w,-p[2]),np.maximum(abs(p[0])-1.05,p[2]-1.33))*.7
    m=pick('amber',(lambda p,n:(n[0]<-.6)&(abs(p[1])<.34*(1-np.clip(p[2]/1.05,0,1))),'dark'),(lambda p,n:(n[0]<-.6)&(abs(abs(p[1])-.36*(1-np.clip(p[2]/1.10,0,1)))<.04)&(p[2]<1.1),'cream'),(lambda p,n:(n[0]>-.6)&(abs(p[0])<.06),'cream'))
    return [(f,m),C_((-1.05,0,1.33),(1.05,0,1.33),.025,'walnut'),C_((-1.05,0,1.30),(-1.50,0,.02),.012,'cream')]
def grill():
    return [leg4(.18,.24,.62,'trim',.02),E_((0,0,.80),(.30,.36,.22),'red'),(lambda p:abs(p[2]-.80)+np.maximum(np.hypot(p[0]/.31,p[1]/.37)-1,0)*.3-.015,const('chrome')),C_((-.28,-.10,.92),(-.28,.10,.92),.02,'walnut'),B_((0,.56,.76),(.20,.16,.02),planks('tan')),C_((0,.56,.80),(0,.56,.95),.035,'red'),disc((0,0,1.03),.035,.02,'trim')]
def picnic():
    return [B_((0,0,.74),(.34,.85,.03),planks('tan',5.,0)),B_((-.62,0,.42),(.13,.85,.03),'tan'),B_((.62,0,.42),(.13,.85,.03),'tan'),(lambda p:cap((p[0],abs(p[1]),p[2]),(-.62,.6,.02),(-.15,.6,.72),.035),const('walnut')),(lambda p:cap((p[0],abs(p[1]),p[2]),(.62,.6,.02),(.15,.6,.72),.035),const('walnut')),(lambda p:box((p[0],abs(p[1]),p[2]),(0,.6,.39),(.68,.03,.03)),const('walnut')),B_((-.05,-.40,.86),(.15,.22,.09),pick('red',(lambda p,n:p[2]>.90,'cream')),.02),disc((-.10,.25,.83),.05,.06,'blue'),disc((.08,.45,.83),.05,.06,'yellow')]
def logs():
    T=[]
    for r,n in((0,4),(1,3),(2,2)):
        for i in range(n):
            y=(i-(n-1)/2)*.27; z=.14+r*.235
            T.append((lambda p,y=y,z=z:np.maximum(np.hypot(p[1]-y,p[2]-z)-.13,abs(p[0])-.42),lambda p,n_,s,y=y,z=z:np.where(n_[0]<-.6,np.where(abs(np.hypot(p[1]-y,p[2]-z)-.06)<.014,M['tan'],M['peg']),M['walnut'])))
    return T
def lpost():   # post with a warm lantern on an arm
    return [B_((0,0,1.25),(.06,.06,1.25),'walnut'),B_((-.28,0,2.40),(.30,.04,.04),'walnut'),C_((0,0,2.05),(-.30,0,2.38),.03,'walnut'),C_((-.48,0,2.36),(-.48,0,2.22),.012,'trim'),disc((-.48,0,2.19),.10,.025,'trim'),disc((-.48,0,2.05),.085,.12,'yellow'),disc((-.48,0,1.92),.10,.02,'trim'),E_((0,0,0),(.2,.2,.1),'steel')]
# ---------- tech
def server():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,1.0),(.34,.34,.98),pick('trim',(lambda p,n:f(p,n)&(abs(p[1])<.28)&(p[2]>.12)&(p[2]<1.9),'dark'),(lambda p,n:f(p,n)&(abs(p[1])<.28)&(((p[2]*6.5)%1)<.30)&(p[2]>.12)&(p[2]<1.9),'carbon'),(lambda p,n:f(p,n)&(abs(p[1]-.15)<.10)&(((p[2]*6.5)%1)<.30)&(np.sin(np.floor(p[2]*6.5)*5+np.floor(p[1]*18)*3)>.1)&(((p[1]*18)%1)<.6)&(p[2]<1.9),'cyan'),(lambda p,n:f(p,n)&(abs(p[1]+.31)<.02),'cyan')),.01)]
def robarm():
    return [disc((0,0,.09),.34,.09,'trim'),disc((0,0,.24),.22,.08,'amber'),E_((0,0,.42),(.19,.19,.19),'amber'),C_((0,0,.45),(.12,.12,1.25),.12,'amber'),E_((.12,.12,1.28),(.16,.16,.16),'trim'),C_((.12,.12,1.30),(-.42,-.05,1.62),.09,'amber'),E_((-.44,-.06,1.62),(.11,.11,.11),'trim'),C_((-.44,-.06,1.60),(-.56,-.10,1.28),.05,'steel'),C_((-.56,-.10,1.28),(-.64,-.05,1.16),.025,'chrome'),C_((-.56,-.10,1.28),(-.54,-.18,1.16),.025,'chrome')]
def charger():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,.95),(.17,.30,.94),pick('lamp',(lambda p,n:f(p,n)&(abs(p[1])<.20)&(abs(p[2]-1.45)<.22),'dark'),(lambda p,n:f(p,n)&(abs(p[1])<.16)&(abs(p[2]-1.40)<.05),'cyan'),(lambda p,n:f(p,n)&(abs(p[1]+.05+(p[2]-.85)*.35)<.035)&(abs(p[2]-.85)<.16),'cyan'),(lambda p,n:p[2]<.08,'trim')),.05),C_((-.17,.24,1.05),(-.30,.40,.62),.025,'trim'),C_((-.30,.40,.62),(-.20,.36,.22),.025,'trim'),C_((-.20,.36,.22),(-.12,.32,.95),.025,'trim'),B_((-.16,.30,1.08),(.06,.04,.08),'trim')]
def holo():   # projector table with a glowing car outline above it
    car=[(-.52,1.18),(-.50,1.30),(-.26,1.34),(-.10,1.48),(.20,1.48),(.36,1.35),(.52,1.33),(.53,1.18)]
    return [disc((0,0,.40),.44,.36,pick('trim',(lambda p,n:(n[2]<.5)&(abs(p[2]-.62)<.025),'cyan'),(lambda p,n:(n[2]>.6)&(np.hypot(p[0],p[1])<.33),'cyan'))),(lambda p:np.maximum(abs(poly(p[1],p[2],car+[car[0]]))-.022,abs(p[0])-.02),const('cyan')),ring((0,-.27,1.18),.085,.02,'cyan',0),ring((0,.29,1.18),.085,.02,'cyan',0)]
def wscreen():
    def m(p,n,px):
        y,z=p[1],p[2]-1.85; o=np.full(y.shape,M['trim']); i=(n[0]<-.6)&(abs(y)<.86)&(abs(z)<.46); o[i]=M['navy']
        o[i&(y>.1)&(y<.75)&(((y*9)%1)<.6)&(z>-.36)&(z<-.32+.42*abs(np.sin(np.floor(y*9)*1.7)))]=M['cyan']
        o[i&(y<0)&(abs(np.hypot(y+.44,z-.08)-.24)<.03)]=M['cyan']; o[i&(y<0)&(np.hypot(y+.44,z-.08)<.10)]=M['lamp']; o[i&(y<-.12)&(abs(z+.34)<.02)]=M['blue']; o[i&(y>.1)&(abs(z-.36)<.025)]=M['blue']; return o
    return [(lambda p:box(p,(.04,0,1.85),(.03,.90,.50),.01),m)]
def printer():
    f=lambda p,n:n[0]<-.6
    return [B_((0,0,.40),(.32,.42,.38),pick('lamp',(lambda p,n:f(p,n)&(abs(p[1])<.02),'steel'),(lambda p,n:p[2]<.08,'trim')),.03),(lambda p:np.maximum(box(p,(0,0,1.20),(.32,.42,.42),.02),-box(p,(-.10,0,1.20),(.30,.35,.35))),const('trim')),B_((.02,0,.89),(.22,.28,.02),'cyan'),B_((-.02,.0,1.40),(.05,.08,.06),'amber'),E_((0,0,1.02),(.12,.15,.11),'cyan')]
def tbench():
    f=lambda p,n:n[0]<-.6
    scr=lambda y:B_((.10,y,1.22),(.02,.30,.18),pick('trim',(lambda p,n:f(p,n)&(abs(p[1]-y)<.27)&(abs(p[2]-1.22)<.15),'navy'),(lambda p,n:f(p,n)&(abs(p[1]-y)<.22)&(((p[2]*15)%1)<.35)&(p[2]<1.32)&(p[1]-y<.2*np.sin(p[2]*40)),'cyan')))
    return [B_((0,0,.86),(.34,1.15,.035),pick('lamp',(lambda p,n:(n[2]<.5)&(p[2]<.85),'cyan')),.01),B_((.05,-.72,.42),(.26,.34,.40),pick('lamp',(lambda p,n:f(p,n)&(((p[2]*4)%1)<.08),'steel')),.02),B_((.05,.98,.42),(.24,.05,.40),'lamp'),scr(-.38),scr(.28),B_((.12,-.05,.94),(.04,.5,.05),'trim'),B_((-.14,-.05,.90),(.07,.24,.012),'trim'),B_((-.05,.78,.95),(.13,.16,.05),'amber',.02),C_((-.05,.78,1.0),(-.05,.78,1.12),.02,'chrome')]
# ---------- motorsport pits
def slicks():   # racing tires on a two-storey trolley, coloured bands on the sidewall
    T=[]
    for z in(.42,1.02):
        for i,c in enumerate(('red','yellow','lamp')):
            y=(i-1)*.50; T.append((lambda p,y=y,z=z:np.maximum(np.hypot(p[1]-y,p[2]-z)-.245,abs(p[0])-.17),lambda p,n,s,y=y,z=z,c=c:np.where((n[0]<-.6)&(abs(np.hypot(p[1]-y,p[2]-z)-.19)<.022),M[c],np.where((n[0]<-.6)&(np.hypot(p[1]-y,p[2]-z)<.13),np.where(np.hypot(p[1]-y,p[2]-z)<.04,M['red'],M['steel']),M['tire']))))
        T+=[C_((-.14,-.80,z-.27),(-.14,.80,z-.27),.025,'red'),C_((.14,-.80,z-.27),(.14,.80,z-.27),.025,'red')]
    return T+[(lambda p:box((abs(p[0]),abs(p[1]),p[2]),(.17,.80,.72),(.025,.025,.62)),const('red')),(lambda p:cyl((abs(p[0]),abs(p[1])-.80,p[2]),(.17,0,.07),.07,.03),const('trim'))]
def tscreen():   # timing screen
    def m(p,n,px):
        y,z=p[1],p[2]-1.85; o=np.full(y.shape,M['trim']); i=(n[0]<-.6)&(abs(y)<.86)&(abs(z)<.48); o[i]=M['dark']; r=np.floor((z+.48)*7.3); b=((z+.48)*7.3)%1
        j=i&(b>.28)&(b<.78); o[j&(y>-.80)&(y<-.70)]=M['yellow']; o[j&(y>-.62)&(y<-.62+.34+.10*np.sin(r*3))]=M['lamp']; o[j&(y>.02)&(y<.32)&(((y*13)%1)<.65)]=M['green']; o[j&(y>.44)&(y<.78)&(((y*13)%1)<.65)]=np.where(r[j&(y>.44)&(y<.78)&(((y*13)%1)<.65)]%3==0,M['neon'],M['amber']); o[i&(z>.36)]=M['red']; return o
    return [(lambda p:box(p,(.04,0,1.85),(.03,.90,.52),.01),m)]
def pitwall():   # the engineers' stand: roof, two stools, a row of monitors
    f=lambda p,n:n[0]<-.6
    T=[B_((0,0,.12),(.36,1.05,.10),pick('trim',(lambda p,n:(n[2]<.5)&(((p[1]*3.2)%1)<.5),'yellow'))),B_((.05,0,1.05),(.16,1.0,.04),'lamp'),(lambda p:box((p[0],abs(p[1]),p[2]),(.22,.98,1.15),(.04,.04,1.05)),const('steel')),B_((-.02,0,2.24),(.40,1.10,.05),pick('red',(lambda p,n:(n[2]>.6)&(((p[1]*2.0+.25)%1)<.22),'lamp'))),B_((.05,0,.60),(.10,.95,.40),pick('lamp',(lambda p,n:f(p,n)&(abs(p[2]-.6)<.07),'red')))]
    for y in(-.66,-.22,.22,.66): T.append(B_((.10,y,1.42),(.02,.19,.14),pick('trim',(lambda p,n,y=y:f(p,n)&(abs(p[1]-y)<.16)&(abs(p[2]-1.42)<.11),'navy'),(lambda p,n,y=y:f(p,n)&(abs(p[1]-y)<.13)&(abs(p[2]-1.40-.05*np.sin(p[1]*30))<.02),'cyan'))))
    for y in(-.45,.45): T+=[disc((-.26,y,.80),.13,.03,'red'),C_((-.26,y,.2),(-.26,y,.78),.025,'chrome')]
    return T
def fuelrig():
    return [B_((0,0,.10),(.30,.42,.08),'trim'),(lambda p:np.maximum(np.hypot(p[0],p[1]+.08)-.25,abs(p[2]-.98)-.42),pick('lamp',(lambda p,n:(abs(p[2]-.98)<.13)&(n[2]<.5),'red'),(lambda p,n:(abs(abs(p[2]-.98)-.17)<.02)&(n[2]<.5),'trim'))),E_((0,-.08,1.40),(.24,.24,.12),'lamp'),(lambda p:box((abs(p[0]),abs(p[1]+.08),p[2]),(.18,.18,.35),(.025,.025,.25)),const('steel')),C_((-.10,-.08,.5),(-.22,.25,.30),.035,'trim'),C_((-.22,.25,.30),(-.20,.36,.95),.035,'trim'),C_((-.20,.36,.95),(-.24,.30,1.18),.045,'red'),C_((0,.36,.15),(0,.36,1.15),.025,'steel')]
def slights():   # start lights, all red
    T=[B_((.05,0,2.45),(.05,.80,.05),'trim')]
    for i in range(5):
        y=(i-2)*.32; T.append(B_((-.0,y,2.15),(.07,.13,.26),pick('dark',(lambda p,n,y=y:(n[0]<-.6)&((p[1]-y)**2+(abs(p[2]-2.15)-.12)**2<.0072),'red')),.02))
    return T
def helmets():
    T=[B_((.05,0,1.30),(.16,.75,.025),'steel'),B_((.05,0,1.85),(.16,.75,.025),'steel')]
    for z,cs in((1.47,('red','yellow','blue')),(2.02,('lamp','amber','green'))):
        for i,c in enumerate(cs):
            y=(i-1)*.46; T.append((lambda p,y=y,z=z:ell(p,(.02,y,z),(.17,.155,.155)),pick(c,(lambda p,n,y=y,z=z:(n[0]<-.35)&(abs(p[2]-z-.01)<.045),'glass'),(lambda p,n,y=y,z=z:abs(p[1]-y)<.022,'trim'))))
    return T
# ---------- the dream palace
def column():
    R=lambda p:np.hypot(p[0],p[1])
    sh=(lambda p:np.maximum(R(p)-.21-.012*np.cos(np.arctan2(p[1],p[0])*12)-.02*np.clip((2.4-p[2])/2.4,-1,1),abs(p[2]-2.35)-1.95),pick('cream'))
    return [B_((0,0,.10),(.36,.36,.10),'cream',.01),disc((0,0,.27),.31,.07,'gold'),disc((0,0,.37),.27,.04,'cream'),sh,disc((0,0,4.32),.27,.05,'gold'),(lambda p:np.maximum(R(p)-.24-(p[2]-4.36)*.42,abs(p[2]-4.53)-.17)*.8,pick('gold',(lambda p,n:(np.sin(np.arctan2(p[1],p[0])*8)>.55)&(p[2]<4.62),'cream'))),B_((0,0,4.78),(.36,.36,.08),'cream',.01)]
def stair():   # climbs to the back wall: u from 4.4 (low) to 0 (high), 3.6 m wide
    N=11; T=[]; L=.36; H=.21
    def st(p):
        i=np.clip(np.floor((p[0]+2.2)/L),0,N); h=(i+1)*H; d=np.maximum(np.maximum(abs(p[1])-1.75,abs(p[0])-2.2),np.maximum(p[2]-h,-p[2]))
        j=np.clip(i+1,0,N); d2=np.maximum(np.maximum(abs(p[1])-1.75,np.maximum((j*L-2.2)-p[0],p[0]-2.2)),np.maximum(p[2]-(j+1)*H,-p[2])); return np.minimum(d,d2)*.7
    T.append((st,pick('cream',(lambda p,n:(abs(p[1])<.95)&((n[2]>.6)|(n[0]<-.6)),'crim'),(lambda p,n:(abs(abs(p[1])-.99)<.05)&((n[2]>.6)|(n[0]<-.6)),'gold'),(lambda p,n:(n[1]>.6)&(abs(p[2]-((p[0]+2.2)*H/L-.02))<.04),'gold'))))
    z=lambda x:(x+2.2)*H/L+.15
    for s in(-1,1):
        T+=[(lambda p,s=s:cap(p,(-2.2,s*1.66,z(-2.2)+.82),(2.05,s*1.66,z(2.05)+.82),.05),const('gold')),(lambda p,s=s:np.maximum(np.hypot(((p[0]+2.2)%.36)-.18,p[1]-s*1.66)-.03,np.maximum(np.maximum(p[2]-z(p[0])-.82,z(p[0])-.2-p[2]),abs(p[0]+.07)-2.12))*.7,const('gold')),B_((-2.28,s*1.66,.62),(.14,.14,.62),'cream',.02),E_((-2.28,s*1.66,1.40),(.17,.17,.17),'gold')]
    return T
def chand():
    T=[C_((0,0,2.05),(0,0,3.4),.02,'gold'),E_((0,0,2.0),(.13,.13,.16),'gold'),E_((0,0,.42),(.12,.12,.16),'lamp')]
    for R,z,n in((.95,1.15,12),(.60,1.62,8)):
        T.append(ring((0,0,z),R,.045,'gold'))
        for i in range(n):
            a=i*6.2832/n+.2; x,y=R*np.cos(a),R*np.sin(a); T+=[C_((x,y,z+.04),(x,y,z+.17),.045,'lamp'),E_((x,y,z-.15),(.05,.05,.11),'lamp')]
        for i in range(4): a=i*1.5708+.6; T.append(C_((0,0,2.0),(R*np.cos(a),R*np.sin(a),z),.018,'gold'))
    bead=lambda R,z0,z1:(lambda p:np.maximum(abs(np.hypot(p[0],p[1])-R*np.sqrt(np.clip((p[2]-z0+.02)/(z1-z0),0,1)))-.03,np.maximum(z0-p[2],p[2]-z1))*.6,pick('lamp',(lambda p,n:((np.arctan2(p[1],p[0])*4.4)%1)<.35,'steel')))
    return T+[bead(.58,.52,1.10)]
def fountain():
    T=[(lambda p:np.maximum(np.hypot(p[0],p[1])-.95,abs(p[2]-.22)-.22),pick('cream',(lambda p,n:(n[2]>.6)&(np.hypot(p[0],p[1])<.82),'cyan'),(lambda p,n:(n[2]<.5)&(abs(p[2]-.30)<.03),'gold'))),C_((0,0,.4),(0,0,1.0),.12,'gold'),(lambda p:np.maximum(ell(p,(0,0,1.18),(.50,.50,.24)),p[2]-1.16),pick('cream',(lambda p,n:n[2]>.7,'cyan'))),C_((0,0,1.1),(0,0,1.45),.06,'gold'),(lambda p:np.maximum(ell(p,(0,0,1.60),(.26,.26,.16)),p[2]-1.58),pick('gold',(lambda p,n:n[2]>.7,'cyan')))]
    for R0,z0,R1,z1 in((.0,1.95,.24,1.56),(.27,1.55,.46,1.12),(.50,1.14,.74,.44)):
        for i in range(8):
            a=i*.7854+.3; T.append((lambda p,a=a,R0=R0,z0=z0,R1=R1,z1=z1:cap(p,(R0*np.cos(a),R0*np.sin(a),z0),(R1*np.cos(a),R1*np.sin(a),z1),.02),const('lamp')))
    return T
def piano():
    # grand piano seen from its curved side, lid open, keys towards -x
    pts=[(-.72,-.74),(-.72,.74),(-.10,.74),(.25,.42),(.62,.28),(.98,-.02),(.98,-.60),(.86,-.74)]
    body=lambda p:np.maximum(poly(p[0],p[1],pts),abs(p[2]-.84)-.13)
    lid=lambda p:np.maximum(poly(p[0]*1.0,p[1]*.72-.02+(p[2]-1.0)*.0-.0,[(-.42,-.60),(-.42,.52),(-.06,.52),(.25,.28),(.6,.18),(.94,-.04),(.94,-.60)]),abs(p[2]-(1.0+(p[1]+.74)*.62))-.02)*.8
    return [(body,pick('dark',(lambda p,n:(n[2]>.7)&(p[0]>-.40),'gold'),(lambda p,n:(n[2]>.7)&(p[0]<-.52),'lamp'),(lambda p,n:(n[2]>.7)&(p[0]<-.58)&(((p[1]*9)%1)<.32),'dark'))),(lid,const('dark')),C_((.3,.38,.95),(.3,.25,1.60),.015,'gold'),C_((-.5,.55,.05),(-.5,.55,.75),.055,'dark'),C_((-.5,-.55,.05),(-.5,-.55,.75),.055,'dark'),C_((.72,-.3,.05),(.72,-.3,.75),.055,'dark'),B_((-.40,0,1.12),(.02,.36,.14),'dark'),B_((-1.22,0,.48),(.18,.36,.05),'crim',.03),(lambda p:box((abs(p[0]+1.22),abs(p[1]),p[2]),(.13,.30,.22),(.02,.02,.22)),const('gold'))]
def statue():   # golden wings on a marble plinth
    T=[B_((0,0,.10),(.36,.36,.10),'cream',.01),B_((0,0,.62),(.27,.27,.46),pick('cream',(lambda p,n:abs(p[2]-.98)<.035,'gold'),(lambda p,n:abs(p[2]-.25)<.03,'gold')),.01),B_((0,0,1.12),(.33,.33,.05),'cream',.01),C_((0,0,1.16),(0,0,1.75),.10,'gold'),E_((0,0,1.98),(.09,.09,.12),'gold')]
    for s in(-1,1):
        for i in range(4): T.append(C_((.03,s*.08,1.72-i*.09),(.10,s*(.72-i*.12),2.25-i*.26),.055-i*.006,'gold'))
    return T
def vase():
    T=[(lambda p:np.maximum(np.hypot(p[0],p[1])-(.15+.13*np.sin(np.clip(p[2],0,1)*3.0+.1)),abs(p[2]-.45)-.45)*.8,pick('navy',(lambda p,n:(abs(p[2]-.62)<.03)|(abs(p[2]-.20)<.03)|(p[2]>.86),'gold')))]
    for i in range(9):
        a=i*2.4; r=.10+.030*i; T+=[E_((r*np.cos(a),r*np.sin(a),1.32-.030*i),(.14,.14,.12),'neon' if i%3 else 'cream'),]
    return T+[E_((0,0,1.08),(.26,.26,.17),'green')]
W=dict(lbench=(108,96,30),lcab=(64,88,24),lbar=(84,84,26),rbench=(108,92,30),crates=(72,68,24),jerry=(72,52,22),boards=(60,72,22),rtires=(72,60,28),rocks=(68,44,22),cactus=(52,68,22),
 pine=(76,116,28),tree=(80,96,24),bush=(52,40,20),fire=(52,48,22),tent=(112,84,38),grill=(60,56,22),picnic=(88,60,32),logs=(56,44,22),lpost=(48,84,20),
 server=(56,84,24),robarm=(60,72,24),charger=(48,76,24),holo=(60,64,24),wscreen=(76,88,24),printer=(64,76,24),tbench=(108,92,30),
 slicks=(76,68,26),tscreen=(76,88,24),pitwall=(100,104,32),fuelrig=(52,72,22),slights=(68,92,24),helmets=(68,84,22),
 column=(40,152,24),stair=(172,176,60),chand=(76,112,28),fountain=(80,80,30),piano=(108,88,34),statue=(64,84,24),vase=(48,60,22))
def go2(k):
    w,h,b=W[k]; im=Image.fromarray(render(globals()[k](),0,'iso',size=(w,h),oy=h-b)[0]); im.save(f'../assets/props/{k}.png',optimize=True); a=np.array(im)[...,3]>0; return k,h-b,im,bool(a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any())
if __name__=='__main__':   # python3 themes.py [name ...]
    import sys
    with Pool(4) as p: R=p.map(go2,sys.argv[1:] or W,1)
    x=y=0; rh=0; S=Image.new('RGBA',(860,560),'#8a8796')
    for k,oy,i,cut in R:
        if cut: print('TOUCHES EDGE',k)
        if x+i.width>860: x=0;y+=rh;rh=0
        S.alpha_composite(i,(x,y)); x+=i.width; rh=max(rh,i.height)
    S.crop((0,0,860,y+rh)).resize((1720,2*(y+rh)),0).save(os.environ.get('SHEET','/tmp/themes.png')); print({k:oy for k,oy,_,_ in R})
