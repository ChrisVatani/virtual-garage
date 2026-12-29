import sys,time
from multiprocessing import Pool
from models import *
import models
J={'guides/01':'e30','guides/11':'gt3rs','guides/22':'sportbike',
 '../assets/placeholders/sedan':'sedan','../assets/placeholders/sports':'sports','../assets/placeholders/hatch':'hatch','../assets/placeholders/suv':'suv','../assets/placeholders/sportbike':'plain','../assets/placeholders/cruiser':'cruiser'}
models.plain=lambda:models.sportbike(False)
def go(kv): d,f=kv; save(*getattr(models,f)(),d); return f
def sheet(out='/tmp/sheet.png',cols=('#c8102e',),k=3,keys=None):
    from PIL import Image
    ds=[d for d,f in J.items() if not keys or f in keys]; rows=[]
    for d in ds:
        r=[]
        for c in cols:
            for v in('iso','side'):
                im=compose(*[np.array(Image.open(f'{d}/{v}_{l}.png')) for l in('base','paint')],c); r.append(im)
        w=sum(i.width for i in r); R=Image.new('RGBA',(w,max(i.height for i in r)),'#8a8796'); x=0
        for i in r: R.alpha_composite(i,(x,0)); x+=i.width
        rows.append(R)
    S=Image.new('RGBA',(rows[0].width,sum(r.height for r in rows))); y=0
    for r in rows: S.paste(r,(0,y)); y+=r.height
    S.resize((S.width*k,S.height*k),0).save(out)
if __name__=='__main__':
    keys=sys.argv[1:]; t=time.time()
    with Pool(4) as p: print(p.map(go,[(d,f) for d,f in J.items() if not keys or f in keys],1),round(time.time()-t))
    sheet(keys=keys)
    sheet('/tmp/cols.png',('#f2f2ef','#101014','#c8102e','#2f6fb0'),2,['e30','gt3rs','sportbike'])
