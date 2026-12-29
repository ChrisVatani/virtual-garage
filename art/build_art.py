import sys,time
from multiprocessing import Pool
from models import *
import models
J={'guides/01':'e30','guides/02':'e36','guides/03':'e46','guides/04':'e92','guides/05':'f80','guides/06':'g80','guides/07':'g82','guides/08':'f82','guides/09':'gt3','guides/10':'turbos','guides/11':'gt3rs','guides/12':'civic','guides/13':'g63','guides/14':'model3','guides/15':'gryaris','guides/16':'supra','guides/17':'fortuner','guides/18':'alphard','guides/19':'f812','guides/20':'gtr','guides/21':'cbr1000','guides/22':'sportbike','guides/23':'v4sp','guides/24':'lowrider','guides/25':'roadglide','guides/26':'cbr600','guides/27':'cbr250',
 '../assets/placeholders/sedan':'sedan','../assets/placeholders/sports':'sports','../assets/placeholders/hatch':'hatch','../assets/placeholders/suv':'suv','../assets/placeholders/sportbike':'plain','../assets/placeholders/cruiser':'cruiser'}
models.plain=lambda:models.sportbike(False)
DRAFT={}   # name -> vehicle id: guide renders shown in the app as draft art until a finished version exists
def go(kv):
    d,f=kv; m=getattr(models,f)(); save(*m,d)
    if f in DRAFT:
        import shutil; t=f'../assets/vehicles/{DRAFT[f]}'; os.makedirs(t,exist_ok=True); [shutil.copy(f'{d}/{v}_{l}.png',t) for v in VIEWS for l in('base','paint')]
    return f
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
    sheet(os.environ.get('SHEET','/tmp/sheet.png'),keys=keys)
    if not keys: sheet('/tmp/cols.png',('#f2f2ef','#101014','#c8102e','#2f6fb0'),2,['e30','gt3rs','sportbike'])
