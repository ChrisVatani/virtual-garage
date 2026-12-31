"""Mechanics: three characters. Same renderer, scale and light as the vehicles. Face -x.
Slightly large head, hands and boots on otherwise natural proportions. Overalls and hat are the paint layer, so each one gets a color.
a: round, big beard, cap worn backwards.  b: ponytail, goggles on the cap.  c: tall and thin, bobble hat, round glasses."""
from render import *
from multiprocessing import Pool
WHO=dict(a=dict(leg=.62,body=.47,fat=.200,head=(.220,.232,.230),shirt='lamp',hair='amber',glove='gold'),
         b=dict(leg=.63,body=.44,fat=.155,head=(.215,.222,.232),shirt='carbon',hair='tan',glove='tan'),
         c=dict(leg=.74,body=.48,fat=.140,head=(.203,.205,.238),shirt='peg',hair='dark',glove='gold'))
dist=lambda p,c:np.sqrt(sum((p[i]-c[i])**2 for i in range(3)))
def man(w,la=0,lb=0,arms=((-.04,.02,.34),(-.04,.02,.34)),hz=0,sq=0,extra=(),kneel=False,tilt=0,ka=0,kb=0,lean=0,blink=False,grin=False):
    """la/lb: how far each foot is ahead; ka/kb: how high it is lifted. arms: right and left hand (ahead, height above hip, side). sq: squash."""
    c=WHO[w]; T=[]; hip=c['leg']+hz-sq*.6-(c['leg']-.30 if kneel else 0); sh=hip+c['body']-sq*.5; fat=c['fat']*(1+sq*.9); hr=c['head']; hx=-.03-tilt; hy=lean; hc=(hx,hy,sh+hr[2]*.92); q=hr[1]/.335
    for s,a,k in((-1,la,ka),(1,lb,kb)):
        y=s*.105; hp=(0,y+lean*.2,hip)
        if kneel: fx,fz,kn=((-.26,.0,(-.30,y,.36)) if s<0 else (.36,.02,(-.02,y,.10)))
        else: fx,fz=-a,max(0,hz)+k; kn=((hp[0]+fx)/2-.05-k*.5,y,(hip+fz)/2+.05)
        T+=[(lambda p,hp=hp,kn=kn:cap(p,hp,kn,.092),const('paint')),(lambda p,kn=kn,fx=fx,fz=fz,y=y:cap(p,kn,(fx,y,fz+.12),.080),const('paint')),
            (lambda p,fx=fx,fz=fz,y=y:np.maximum(ell(p,(fx-.045,y,fz+.045),(.140,.082,.085)),fz-p[2]),lambda p,n,px,fz=fz:np.where(p[2]<fz+.035,M['dark'],M['tan']))]
    def torso(p,n,px):
        o=np.full(p[0].shape,M['paint']); bib=p[2]<hip+c['body']*.62; strap=abs(abs(p[1]-lean*.5)-.10)<.035
        o[~bib&~strap]=M[c['shirt']]
        f=n[0]<-.3; o[f&(abs(p[2]-hip-c['body']*.60)<.035)&(abs(abs(p[1]-lean*.5)-.10)<.035)]=M['yellow']
        o[f&(abs(p[1])<.075)&(abs(p[2]-hip-c['body']*.33)<.018)]=M['trim']
        o[(n[0]>.3)&(p[2]<hip+.12)&(abs(p[1]+.09)<.05)&(p[2]>hip+.02)]=M['red']; return o   # rag in the back pocket
    T.append((lambda p:smin(ell(p,(-tilt*.3,lean*.2,hip+c['body']*.30),(fat,fat*1.08,c['body']*.46)),ell(p,(-tilt*.7,lean*.6,sh-.10),(fat*.80,fat*.92,.17)),.10),torso))
    hands=[]
    for s,h in zip((-1,1),arms):
        H=(-h[0],s*h[2]+lean*.3,hip+h[1]); S0=(-tilt*.7,s*fat*.86+lean*.6,sh-.05); E_=((S0[0]+H[0])/2+.04,(S0[1]+H[1])/2+s*.07,(S0[2]+H[2])/2-.03); hands.append(H)
        T+=[(lambda p,S0=S0,E_=E_:cap(p,S0,E_,.066),const(c['shirt'])),(lambda p,E_=E_,H=H:cap(p,E_,H,.050),const('skin')),(lambda p,H=H:dist(p,H)-.074,const(c['glove']))]
    def face(p,n,px):
        x,y,z=(p[0]-hc[0])/q,(p[1]-hc[1])/q,(p[2]-hc[2])/q; o=np.full(x.shape,M['skin']); f=x<0
        o[(x>.04)&(z>-.14)]=M[c['hair']]
        if w=='a': o[(z<-.075-.05*(abs(y)<.05))|((abs(y)>.20)&(z<.06))]=M['amber']
        ey=abs(abs(y)-.125); z=z-.035
        if blink: o[f&(ey<.065)&(abs(z-.01)<.022)]=M['dark']
        else:
            o[f&((ey/.050)**2+((z+.015)/.075)**2<1)]=M['dark']
        if w=='c' and not blink: r=np.hypot(ey,z-.01); o[f&(r>.085)&(r<.135)]=M['tan']; o[f&(r<.055)]=M['dark']
        if grin: o[f&(abs(y)<.11)&(z<-.15)&(z>-.24)]=M['red']
        elif w!='a': o[f&(abs(y-.01)<.065)&(abs(z+.205)<.02)]=M['tan']
        return o
    T+=[(lambda p:ell(p,hc,hr),face),(lambda p:dist(p,(hc[0]-hr[0]-.005,hc[1],hc[2]-.04))-(.045 if w=='a' else .034),const('skin'))]
    for s in(-1,1): T.append((lambda p,s=s:ell(p,(hc[0]+.01,hc[1]+s*hr[1],hc[2]-.02),(.034,.025,.045)),const('skin')))
    if w=='a': T.append((lambda p:ell(p,(hc[0]-hr[0]*.62,hc[1],hc[2]-hr[2]*.72),(.105,.135,.115)),lambda p,n,px:np.where(grin&(n[0]<-.5)&(abs(p[1]-hc[1])<.05)&(abs(p[2]-hc[2]+.11)<.02),M['red'],M['amber'])))
    if w=='b': T+=[(lambda p:cap(p,(hc[0]+hr[0]-.02,hc[1],hc[2]+.03),(hc[0]+hr[0]+.08,hc[1]+lean*-1,hc[2]-.15-hz*.3+sq*.4),.058,.035),const('tan'))]
    top=hc[2]+.165*q
    if w=='c': T+=[(lambda p:np.maximum(ell(p,(hc[0]+.01,hc[1],top-.012),(hr[0]*.93,hr[1]*.97,.195)),top-.012-p[2]),lambda p,n,px:np.where(p[2]<top+.035,M['lamp'],M['paint'])),(lambda p:dist(p,(hc[0]+.02,hc[1],top+.195))-.050,const('lamp'))]
    else:
        T+=[(lambda p:np.maximum(ell(p,(hc[0]+.01,hc[1],top-.012),(hr[0]*.99,hr[1]*1.0,.165)),top-.012-p[2]),const('paint'))]
        if w=='a': T+=[(lambda p:np.maximum(ell(p,(hc[0]+hr[0]*.95,hc[1],top),(.115,.135,.034)),top-.012-p[2]),const('paint'))]
        else: T+=[(lambda p,s=s:ell(p,(hc[0]-hr[0]*.86,hc[1]+s*.062,top+.055),(.038,.050,.042)),lambda p,n,px,s=s:np.where(np.hypot(p[1]-hc[1]-s*.062,p[2]-top-.055)<.036,M['blue'],M['chrome'])) for s in(-1,1)]
    for e in extra: T+=e(hands,hip)
    return T
# ---------- oversized tools
def wrench(k,up): 
    def f(H,hip):
        a=H[k]; b=(a[0]-.17,a[1],a[2]+up); return [(lambda p:cap(p,(a[0]+.06,a[1],a[2]-up*.3),b,.028),const('chrome')),(lambda p:np.maximum(dist(p,b)-.068,.030-dist(p,(b[0]-.05,b[1],b[2]+up*.35))),const('chrome'))]
    return f
def hammer(k,ang):
    def f(H,hip):
        a=H[k]; b=(a[0]-.25*np.cos(ang),a[1],a[2]+.25*np.sin(ang)); d=(np.sin(ang)*.085,0,np.cos(ang)*.085)
        return [(lambda p:cap(p,a,b,.03),const('yellow')),(lambda p:cap(p,(b[0]-d[0],b[1],b[2]-d[2]),(b[0]+d[0],b[1],b[2]+d[2]),.050),const('chrome'))]
    return f
def board(H,hip): return [(lambda p:box((p[0]+.36,p[1]-.02,p[2]-hip-.20),(0,0,0),(.02,.15,.19),.01),lambda p,n,px:np.where((n[0]>.5)&(abs(p[2]-hip-.18)<.14),M['lamp'],M['tan']))]
def crate(H,hip): return [(lambda p:box(p,(-.36,0,hip+.24),(.18,.27,.16),.03),lambda p,n,px:np.where((abs(p[2]-hip-.24)<.035)&(n[2]<.6),M['trim'],M['yellow']))]
def mug(H,hip): return [(lambda p:np.maximum(np.hypot(p[0]-H[0][0]+.08,p[1]-H[0][1])-.060,abs(p[2]-H[0][2]-.03)-.065),lambda p,n,px:np.where((n[2]>.7),M['tan'],M['red']))]
def torch(H,hip): return [(lambda p:cap(p,H[0],(H[0][0]-.17,H[0][1],H[0][2]+.07),.032,.048),lambda p,n,px:np.where(p[0]<H[0][0]-.17,M['lamp'],M['yellow']))]
def under(w,k):
    """Flat on a creeper, feet towards the viewer. The app draws a jacked-up car over the upper half."""
    c=WHO[w]; L=c['leg']; T=[(lambda p:box(p,(-.36,0,.085),(.62,.23,.028),.02),const('red'))]
    for x in(-.86,.18):
        for y in(-.18,.18): T.append((lambda p,x=x,y=y:dist(p,(x,y,.045))-.05,const('tire')))
    T+=[(lambda p:cap(p,(-.02,0,.23),(-.40,0,.24),c['fat']*.78),lambda p,n,px:np.where(p[0]<-.36,M[c['shirt']],M['paint'])),(lambda p:ell(p,(-.76,0,.27),(.19,.17,.17)),const('skin')),(lambda p:np.maximum(ell(p,(-.80,0,.27),(.20,.19,.19)),p[0]+.80),const('paint'))]
    for s in(-1,1): T.append((lambda p,s=s:cap(p,(-.42,s*.17,.26),(-.60,s*.10,.46),.055),const(c['shirt'])))
    for s,up in((-1,k),(1,1-k)):
        kn=(.24,s*.13,.42+.10*up); ft=(.24+L*.75+(.10 if up else 0),s*.15,.09+.24*up)
        T+=[(lambda p,kn=kn,s=s:cap(p,(.0,s*.10,.22),kn,.105),const('paint')),(lambda p,kn=kn,ft=ft:cap(p,kn,ft,.095),const('paint')),
            (lambda p,ft=ft:ell(p,(ft[0]+.04,ft[1],ft[2]+.05),(.10,.105,.165)),lambda p,n,px,ft=ft:np.where(p[0]>ft[0]+.09,M['dark'],M['tan']))]
    return T
def POSES(w):
    m=lambda **k:man(w,**k); fwd,bk,mid=(.26,.10,.30),(-.26,.08,.32),(.0,.0,.36); hold=((.34,.14,.24),)*2
    return {
 'stand0':lambda:m(), 'stand1':lambda:m(sq=0.032,arms=((-.04,-.01,.38),)*2,blink=True),
 'walk0':lambda:m(la=.29,lb=-.27,kb=.05,arms=(bk,fwd),tilt=.03), 'walk1':lambda:m(la=.02,lb=-.03,kb=.17,arms=(mid,mid),hz=.035,lean=-0.018), 'walk2':lambda:m(la=-.27,lb=.27,ka=.05,arms=(fwd,bk),tilt=.03), 'walk3':lambda:m(la=-.03,lb=.02,ka=.17,arms=(mid,mid),hz=.035,lean=0.018),
 'carry0':lambda:m(la=.24,lb=-.24,arms=hold,tilt=-.06,extra=(crate,)), 'carry1':lambda:m(la=.02,lb=-.03,kb=.15,arms=hold,hz=.05,tilt=-.05,lean=-0.024,extra=(crate,)), 'carry2':lambda:m(la=-.24,lb=.24,arms=hold,tilt=-.06,extra=(crate,)), 'carry3':lambda:m(la=-.03,lb=.02,ka=.15,arms=hold,hz=.05,tilt=-.05,lean=0.024,extra=(crate,)),
 'work0':lambda:m(arms=((.38,.14,.20),(.34,.10,.26)),tilt=.08,extra=(wrench(0,.02),)), 'work1':lambda:m(arms=((.32,.40,.26),(.34,.10,.26)),tilt=.04,sq=-0.018,extra=(wrench(0,.20),)),
 'bang0':lambda:m(arms=((.10,.82,.36),(.30,.10,.28)),tilt=-.05,sq=-0.036,extra=(hammer(0,1.9),)), 'bang1':lambda:m(arms=((.36,.16,.22),(.30,.10,.28)),tilt=.10,sq=0.036,blink=True,extra=(hammer(0,-.25),)),
 'up0':lambda:m(arms=((.22,.92,.30),(.10,.86,.36)),tilt=-.07,sq=-0.023,extra=(wrench(0,.22),)), 'up1':lambda:m(arms=((.30,.78,.26),(.10,.88,.36)),tilt=-.05,sq=0.013,extra=(wrench(0,.14),)),
 'kneel0':lambda:m(kneel=True,arms=((.42,.16,.20),(.20,.02,.32)),tilt=.10,extra=(torch,)), 'kneel1':lambda:m(kneel=True,arms=((.38,.36,.24),(.20,.02,.32)),tilt=.05,lean=0.030,extra=(torch,)),
 'note0':lambda:m(arms=((.26,.36,.10),(.30,.12,.16)),tilt=.03,extra=(board,)), 'note1':lambda:m(arms=((.10,.62,.24),(.30,.12,.16)),lean=-0.030,sq=0.009,extra=(board,)),
 'mug0':lambda:m(arms=((.24,.24,.24),(-.02,.12,.33)),extra=(mug,)), 'mug1':lambda:m(arms=((.30,.50,.10),(-.02,.12,.33)),tilt=-.07,blink=True,extra=(mug,)),
 'wave0':lambda:m(arms=((.04,.80,.42),(-.04,.02,.34)),lean=0.024,grin=True), 'wave1':lambda:m(arms=((.04,.86,.24),(-.04,.02,.34)),lean=-0.012,sq=0.013,grin=True),
 'cheer0':lambda:m(arms=((.0,.95,.40),)*2,hz=.10,la=.08,lb=-.10,ka=.03,kb=.08,grin=True), 'cheer1':lambda:m(arms=((.10,.40,.42),)*2,sq=0.054,blink=True,grin=True),
 'dance0':lambda:m(arms=((.10,.74,.36),(-.05,.10,.42)),lean=0.060,ka=.10,sq=0.018,grin=True), 'dance1':lambda:m(arms=((-.05,.10,.42),(.10,.74,.36)),lean=-0.060,kb=.10,sq=0.018,grin=True),
 'under0':lambda:under(w,0), 'under1':lambda:under(w,1)}
W,H,OY=48,64,54   # feet at (24, 54)
def go(a):
    w,k,v=a; b,p=render(POSES(w)[k](),0,v,size=(W,H),oy=OY,ss=6); d=f'../assets/crew/{w}{k}'; os.makedirs(d,exist_ok=True); Image.fromarray(b).save(f'{d}/{v}_base.png',optimize=True); Image.fromarray(p).save(f'{d}/{v}_paint.png',optimize=True); return w,k,v,compose(b,p,dict(a='#3f7fc4',b='#ffd21f',c='#3f9c55')[w])
if __name__=='__main__':
    K=list(POSES('a')); n=len(K); K0=os.environ.get('ONLY'); J=[(w,k,v) for w in WHO for v in('iso','rear') for k in K if (v=='rear' or k[:5]!='under') and (not K0 or k in K0.split())]
    with Pool(4) as q: R=q.map(go,J,2)
    S=Image.new('RGBA',(n*W,6*H),'#66586f')
    for w,k,v,im in R: S.alpha_composite(im,(K.index(k)*W,('abc'.index(w)*2+(v=='rear'))*H))
    m=n//2*W; S.crop((0,0,m,6*H)).resize((m*3,18*H),0).save(os.environ['SHEET']+'1.png'); S.crop((m,0,n*W,6*H)).resize(((n*W-m)*3,18*H),0).save(os.environ['SHEET']+'2.png')
