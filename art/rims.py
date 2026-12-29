"""Rim layer: gray shades (index*36) of the rim metal only, drawn over the base when an owner picks a rim colour.
Placeholders: re-rendered with the rim metal swapped for a marker material. Approved art: picked by colour inside the measured rim circle.
usage: rims.py [name ...] (needs no generator; never edits base or paint)"""
import sys; from multiprocessing import Pool
from models import *
import models
YEL=RAMP[M['yellow']].astype(int); SH=np.array([1,3,4,6,7])
_wheel=models.wheel
def marked(*a,**k):
    k={'sp':'alu','lip':'chrome',**k}; k['sp']='yellow'
    if k['lip'] in('alu','chrome','gold','lamp'): k['lip']='yellow'
    return _wheel(*a,**k)
PH=dict(sedan='sedan',sports='sports',hatch='hatch',suv='suv',sportbike='plain',cruiser='cruiser')
def out(rim,k,sh): rim[k,:3]=(sh[k]*36)[:,None]; rim[k,3]=255
DRAFT={}; PH.update({k:k for k in DRAFT})
def placeholder(n):
    models.wheel=marked; models.plain=lambda:models.sportbike(False); prims,L=getattr(models,PH[n])(); d=f'../assets/vehicles/{DRAFT[n]}' if n in DRAFT else f'../assets/placeholders/{n}'
    for v in VIEWS:
        b,_=render(prims,L,v); base=np.array(Image.open(f'{d}/{v}_base.png')); rim=np.zeros_like(b); sh=np.zeros(b.shape[:2],int); k=sh>0
        for q in range(5): m=(b[...,:3].astype(int)==YEL[q]).all(2)&(b[...,3]>0); sh[m]=SH[q]; k|=m
        k&=base[...,3]>0
        if (n,v)==('sports','iso'): k[:,:75]=False      # the far wheel shows through the hood there and reads as a vent
        lo,hi=np.percentile(sh[k],[4,96]); sh=np.clip(np.interp(sh,[lo,max(hi,lo+1)],[1.5,6.6]),0,7).round().astype(int); out(rim,k,sh); Image.fromarray(rim).save(f'{d}/{v}_rim.png',optimize=True)
    return n,int(k.sum())
# x, radius, wheel face y, rim radius / tire radius
WH={'01':(4.35,[(.79,.304,.83),(3.355,.304,.84)],.80),'02':(4.433,[(.745,.312,.85),(3.445,.312,.86)],.82),'03':(4.492,[(.77,.327,.885),(3.501,.327,.895)],.82),'04':(4.615,[(.80,.338,.90),(3.561,.338,.91)],.82),'05':(4.671,[(.80,.334,.91),(3.612,.334,.92)],.82),'06':(4.794,[(.85,.339,.925),(3.707,.339,.935)],.82),'07':(4.794,[(.85,.339,.92),(3.707,.339,.93)],.82),'08':(4.671,[(.80,.334,.91),(3.612,.334,.92)],.82),'09':(4.55,[(.985,.343,.905),(3.442,.361,.925)],.84),'10':(4.55,[(.985,.343,.905),(3.442,.361,.945)],.84),'11':(4.55,[(.985,.35,.93),(3.442,.367,.945)],.84),'12':(4.594,[(0.905,0.324,0.92),(3.64,0.324,0.92)],0.86),'13':(4.87,[(0.8,0.392,0.94),(3.69,0.392,0.94)],0.8),'14':(4.694,[(0.841,0.334,0.905),(3.716,0.334,0.905)],0.82),'15':(3.995,[(0.83,0.319,0.88),(3.39,0.319,0.88)],0.84),'16':(4.379,[(0.93,0.334,0.905),(3.4,0.334,0.905)],0.84),'17':(4.795,[(0.94,0.388,0.905),(3.685,0.388,0.905)],0.74),'18':(4.995,[(0.93,0.364,0.91),(3.93,0.364,0.91)],0.76),'19':(4.657,[(0.93,0.35,0.955),(3.65,0.364,0.955)],0.84),'20':(4.551,[(0.92,0.338,0.965),(3.55,0.352,0.965)],0.84),'21':(2.07,[(0.31,0.3,.065),(1.765,0.334,.09)],.82),'23':(2.07,[(0.31,0.3,.065),(1.785,0.334,.09)],.82),'24':(2.355,[(0.36,0.325,.065),(1.975,0.322,.09)],.82),'25':(2.41,[(0.36,0.325,.065),(1.985,0.325,.09)],.82),'26':(2.07,[(0.31,0.3,.065),(1.685,0.326,.09)],.82),'27':(2.07,[(0.31,0.295,.065),(1.7,0.31,.09)],.82),'22':(2.07,[(.31,.30,.065),(1.785,.334,.10)],.84)}
def approved(vid):
    L,ws,rr=WH[vid]; d=f'../assets/vehicles/{vid}'; n=[]
    for view in VIEWS:
        W,H,sc,_,r_,u_=VIEWS[view]; oy=H*.655 if view!='side' else H-10; b=np.array(Image.open(f'{d}/{view}_base.png')); c=b[...,:3].astype(int)
        R,G,B=c[...,0],c[...,1],c[...,2]; lum=c@np.array([.3,.59,.11]); jj,ii=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5); k=np.zeros((H,W),bool)
        for cx,r,yo in ws:
            X=(jj-W/2)*sc-yo*r_[1]; Y=(oy-ii)*sc-yo*u_[1]; xx=X/r_[0]; zz=(Y-xx*u_[0])/u_[2]; px,pz=xx+L/2-cx,zz-r; q=(np.hypot(px,pz)<r*rr)&(b[...,3]>0)
            if vid=='22':
                q&=(R-B>25)&(R-G<70)                                       # gold metal only: discs, hub and swingarm stay
                if cx<1: q&=~((pz>.0)&(abs(px-pz*.5)<(.055 if view=='side' else .07)))   # fork leg
            elif vid in('21','23','24','25','26','27'):                    # outside the brake disc, without fork leg and swingarm
                rr_=np.hypot(px,pz)/r; q&=(rr_>(.60 if cx<1 else .42))&(lum>(0 if (vid,view)==('23','iso') else 24))&((vid=='24')|~(R-B>40))&~(B-R>45)
                if cx<1: q&=~((pz>.0)&(abs(px-pz*.5)<(.05 if view=='side' else .07)))
                else: q&=~((px<.0)&(abs(pz+px*(.0 if vid in('24','25') else .15))<(.045 if view=='side' else .06)))
                if vid=='27' and cx>1: q&=~((px<.03)&(pz>.0)&(pz<.17)&(rr_<.76))   # tire hugger
                if vid=='25' and cx>1: q&=pz<-.09                          # exhaust in front of the wheel
            else: q&=(lum>(45 if vid in('01','16','17') else 24))&~(R-B>40)&~(B-R>45)     # not the gaps, calipers, or the badge
            k|=q
        lo,hi=np.percentile(lum[k],[4,96]); sh=np.clip(np.interp(lum,[lo,hi],[1.5,6.6]),0,7).round().astype(int); rim=np.zeros_like(b); out(rim,k,sh)
        Image.fromarray(rim).save(f'{d}/{view}_rim.png',optimize=True); n.append(int(k.sum()))
    return vid,n
if __name__=='__main__':
    if len(sys.argv)>1:
        with Pool(4) as p: print(p.map(placeholder,sys.argv[1:],1))
        sys.exit()
    print([approved(v) for v in WH])
    with Pool(4) as p: print(p.map(placeholder,PH,1))
    ds=[f'../assets/vehicles/{v}' for v in WH]+[f'../assets/placeholders/{v}' for v in PH if v not in DRAFT]; S=Image.new('RGBA',(1920,9*200),'#b9cad3')
    for i,d in enumerate(ds):
        for j,c in enumerate((None,'#d11f2e','#101014')):
            for v,x0,box in(('side',0,(0,60,320,160)),('iso',440,(30,30,130,130))):
                l={a:np.array(Image.open(f'{d}/{v}_{a}.png')) for a in('base','paint','rim')}; im=np.array(compose(l['base'],l['paint'],'#f2f2ef'))
                if c: m=l['rim'][...,3]>0; im[m,:3]=ramp(c)[l['rim'][m,0]//36]
                f=Image.fromarray(im).crop(box); f=f.resize((f.width*(1 if v=='side' else 2),f.height*(1 if v=='side' else 2)),0); f=f if v=='iso' else f.resize((440,138),0) if 0 else f
                S.alpha_composite(f,(j*640+x0,i*200))
    S.save('/tmp/rims.png')
