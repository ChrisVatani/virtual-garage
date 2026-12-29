"""Turn a guided generator draft (magenta = paint) into base + paint layers on the true pixel grid and shared palette.
usage: import_draft.py draft.png vehicle_id view"""
import sys; from render import *
from collections import deque
src,vid,view=sys.argv[1:4]; opt=sys.argv[4:]; W,H=(192,144) if view=='iso' else (320,160)
im=np.array(Image.open(src).convert('RGB')).astype(float); h,w,_=im.shape
WIN={('22','iso'):(64,42,64,48),('22','side'):(80,66,160,90)}   # small vehicles are drafted from a tighter crop
win=WIN.get((vid,view)); x0,y0,ww,wh=win or (0,0,W,H)
if not win and view=='side' and abs(w/h-16/9)<.02: pad=round(h*50/900); im=im[pad:h-pad]; h=im.shape[0]   # side guides are sent padded to 16:9
C=np.full((H,W,3),255.)
for y in range(wh):
    for x in range(ww):   # median of the inner part of each cell: ignores blended borders
        cx,cy=(x+.5)*w/ww,(y+.5)*h/wh; r=max(1,int(w/ww*.28)); C[y0+y,x0+x]=np.median(im[max(0,int(cy)-r):int(cy)+r+1,max(0,int(cx)-r):int(cx)+r+1].reshape(-1,3),0)
bgm=C.min(2)>232; out=np.zeros((H,W),bool); q=deque([(y,x) for y in range(H) for x in(0,W-1)]+[(y,x) for x in range(W) for y in(0,H-1)])
while q:
    y,x=q.popleft()
    if 0<=y<H and 0<=x<W and bgm[y,x] and not out[y,x]: out[y,x]=True; q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
a=~out
gA=(np.array(Image.open(f'guides/{vid}/{view}_base.png'))[...,3]|np.array(Image.open(f'guides/{vid}/{view}_paint.png'))[...,3])>0
a&=~((C.min(2)>215)&~gA)   # background seen through gaps (under a wing, between spokes)
HOLES={('09','side'):(255,58,300,96),('09','iso'):(100,30,154,66),('11','side'):(262,66,290,96),('11','iso'):(106,34,154,66)}   # wing gaps the guide does not show as open
if (vid,view) in HOLES: hx0,hy0,hx1,hy1=HOLES[vid,view]; a[hy0:hy1,hx0:hx1]&=~(C[hy0:hy1,hx0:hx1].min(2)>200)
# keep the largest connected shape only
lab=np.zeros((H,W),int);best=(0,0);n=0
for y,x in zip(*np.where(a)):
    if lab[y,x]:continue
    n+=1;c=0;q=deque([(y,x)]);lab[y,x]=n
    while q:
        i,j=q.popleft();c+=1
        for di in(-1,0,1):
            for dj in(-1,0,1):
                k,l=i+di,j+dj
                if 0<=k<H and 0<=l<W and a[k,l] and not lab[k,l]:lab[k,l]=n;q.append((k,l))
    best=max(best,(c,n))
a&=lab==best[1]
R,G,B=C[...,0],C[...,1],C[...,2]; mag=a&(np.minimum(R,B)-G>38)&(np.minimum(R,B)>.55*np.maximum(R,B))
lum=C.mean(2)
if view=='iso' and vid in('07','08'):   # faint brightness noise on flat panels: take the local median unless the pixel really differs
    for _ in range(4):
        l0=lum.copy()
        for y,x in zip(*np.where(mag)):
            nb=[l0[i,j] for i in range(max(0,y-2),min(H,y+3)) for j in range(max(0,x-2),min(W,x+3)) if mag[i,j] and abs(l0[i,j]-l0[y,x])<9]; lum[y,x]=np.median(nb)
lo,hi=np.percentile(lum[mag],[1,99.5]); sh=np.clip(np.interp(lum,[lo,np.percentile(lum[mag],50),hi],[1.0,4.7,7]),0,7).round().astype(int)
for _ in range(2):   # despeckle: a lone shade takes the median of its painted neighbours
    s0=sh.copy()
    for y,x in zip(*np.where(mag)):
        nb=[s0[i,j] for i in range(max(0,y-1),min(H,y+2)) for j in range(max(0,x-1),min(W,x+2)) if (i,j)!=(y,x) and mag[i,j]]
        if len(nb)>4 and sum(n==s0[y,x] for n in nb)<2: sh[y,x]=int(np.median(nb))
for _ in range(3 if view=='side' and vid!='01' else 0):   # calm one-step noise on large panels; real edges differ by more or are longer
    s0=sh.copy()
    for y,x in zip(*np.where(mag)):
        nb=[s0[i,j] for i in range(max(0,y-1),min(H,y+2)) for j in range(max(0,x-1),min(W,x+2)) if (i,j)!=(y,x) and mag[i,j]]
        if len(nb)==8:
            m=max(set(nb),key=nb.count)
            if nb.count(m)>=5 and abs(m-s0[y,x])==1: sh[y,x]=m
gd=f'guides/{vid}'; gp=np.array(Image.open(f'{gd}/{view}_paint.png')); gs=gp[...,0]/36.; both=mag&(gp[...,3]>0)   # keep the guide's light-to-dark volume
if view=='iso' and vid in('05','06','07','08','09','10'):   # smooth the guide's shading step map first, so it adds volume without mottling the drawn detail
    of=np.round((gs-gs[both].mean())*.45).astype(int)
    for _ in range(6):
        o0=of.copy()
        for y,x in zip(*np.where(both)):
            nb=[o0[i,j] for i in range(max(0,y-2),min(H,y+3)) for j in range(max(0,x-2),min(W,x+3)) if both[i,j]]; of[y,x]=max(sorted(set(nb)),key=nb.count)
    sh[both]=np.clip(sh[both]+of[both],0,7)
elif view=='iso': sh[both]=np.clip(np.round(sh[both]+(gs[both]-gs[both].mean())*.45),0,7)
paint=np.zeros((H,W,4),np.uint8); paint[mag,:3]=(sh[mag]*36)[:,None]; paint[mag,3]=255
pal=RAMP[1:].reshape(-1,3).astype(float); bm=a&~mag; base=np.zeros_like(paint)
c=C[bm].copy(); g=np.minimum(c[:,0],c[:,2])>c[:,1]+12; c[g]=c[g].mean(1,keepdims=True)    # neutralise leftover magenta fringe
base[bm,:3]=pal[((c[:,None]-pal[None])**2@np.array([.3,.5,.2])).argmin(1)]; base[bm,3]=255
d=f'../assets/vehicles/{vid}'; o=np.array(Image.open(f'{gd}/{view}_base.png'))[...,3]|np.array(Image.open(f'{gd}/{view}_paint.png'))[...,3]
print('overlap with guide outline: %.1f%%'%(100*(a&(o>0)).sum()/(a|(o>0)).sum()),'paint px',mag.sum(),'base px',bm.sum())
# tyres and arches come from the measured guide, so a draft can never resize the wheels
WH={'01':(4.35,[(.79,.304,.83),(3.355,.304,.84)]),'02':(4.433,[(.745,.312,.85),(3.445,.312,.86)]),'03':(4.492,[(.77,.327,.885),(3.501,.327,.895)]),'04':(4.615,[(.80,.338,.90),(3.561,.338,.91)]),'05':(4.671,[(.80,.334,.91),(3.612,.334,.92)]),'06':(4.794,[(.85,.339,.925),(3.707,.339,.935)]),'07':(4.794,[(.85,.339,.92),(3.707,.339,.93)]),'08':(4.671,[(.80,.334,.91),(3.612,.334,.92)]),'09':(4.55,[(.985,.343,.905),(3.442,.361,.925)]),'10':(4.55,[(.985,.343,.905),(3.442,.361,.945)]),'11':(4.55,[(.985,.35,.93),(3.442,.367,.945)]),'22':(2.07,[(.31,.30,.065),(1.785,.334,.10)])}
if vid in WH:
    L,ws=WH[vid]; _,_,sc,_c,r_,u_=VIEWS[view]; oy=H*.655 if view=='iso' else H-10; gB=np.array(Image.open(f'{gd}/{view}_base.png'))
    jj,ii=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5)
    for cx,r,yo in ws:
        X=(jj-W/2)*sc-yo*r_[1]; Y=(oy-ii)*sc-yo*u_[1]          # solve for x,z on the wheel plane
        xx=X/r_[0]; zz=(Y-xx*u_[0])/u_[2]; dd=np.hypot(xx+L/2-cx,zz-r)
        k=(dd>r*.86)&(dd<r+(.02 if vid=='22' else .10))&(gB[...,3]|gp[...,3]>0)&~((vid not in('01','11','22'))&(dd>r)&(gB[...,:3].max(2)>70)); base[k]=gB[k]; paint[k]=gp[k]
if (vid,view)==('22','iso'):   # the draft crop ended above the front wheel: that part comes from the guide
    gB=np.array(Image.open(f'{gd}/iso_base.png')); yy,xx=np.mgrid[:H,:W]; k=(yy>=84)&(xx<92)|(yy>=88); base[k]=gB[k]; paint[k]=gp[k]
if (vid,view)==('22','side'):   # drop the made-up badge on the fairing
    yy,xx=np.mgrid[:H,:W]; box=(yy>116)&(yy<129)&(xx>149)&(xx<164); k=box&(base[...,3]>0); v=int(np.median(paint[box&(paint[...,3]>0)][:,0])); base[k]=0; paint[k]=(v,v,v,255)
if (vid,view)==('02','side'):   # red seats came over from the style reference: neutral dark instead
    yy,xx=np.mgrid[:H,:W]; b=base.astype(int); k=(yy<96)&(xx>110)&(xx<250)&(b[...,0]-b[...,2]>14)&(b[...,3]>0); base[k,:3]=pal[((pal-np.array([34,36,44]))**2).sum(1).argmin()]
out=opt[0] if opt else d; os.makedirs(out,exist_ok=True)
Image.fromarray(base).save(f'{out}/{view}_base.png',optimize=True); Image.fromarray(paint).save(f'{out}/{view}_paint.png',optimize=True)
