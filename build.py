import base64,glob,json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode(); r=lambda p:open('src/'+p,encoding='utf8').read()
A={}
for p in sorted(glob.glob('assets/*/*/*.png')+glob.glob('assets/props/*.png')):
    s=p.split('/'); A[{'vehicles':'v','crew':'crew_'}.get(s[1],'p_')+s[2]+'/'+s[3][:-4] if len(s)==4 else 'prop/'+s[2][:-4]]=b(p,'image/png')
F=''.join(f"@font-face{{font-family:{n};font-weight:{w};src:url({b('assets/fonts/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in[('Barlow',400,'barlow-latin-400-normal.woff2'),('Barlow',500,'barlow-latin-500-normal.woff2'),('Barlow',600,'barlow-latin-600-normal.woff2'),('Silkscreen',400,'silkscreen-latin-400-normal.woff2')])
h=r('index.html')
for k,v in(('/*FONTS*/',F),('/*CSS*/',r('style.css')),('/*ASSETS*/',json.dumps(A)),('/*JS*/',"'use strict';\n"+r('specs.js')+r('core.js')+r('garage.js')+r('looks.js')+r('dream.js')+r('sound.js')+r('crew.js')+r('pages.js')+r('ui.js'))): h=h.replace(k,v,1)
open('virtual-garage.html','w',encoding='utf8').write(h); print(len(h)//1024,'KB',len(A),'images')
# ---------- web version (docs/, served by GitHub Pages): same page plus install + offline support
import hashlib
v=hashlib.sha256(h.encode()).hexdigest()[:10]
tags='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="icon-192.png"><meta name="theme-color" content="#3450a4"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Garage"><meta name="robots" content="noindex"><meta http-equiv="Content-Security-Policy" content="default-src \'self\' \'unsafe-inline\' data: blob:; connect-src \'self\'; form-action \'none\'">'
w=h.replace('<title>',tags+'<title>',1).replace('</script></body>',"\nif('serviceWorker'in navigator){let had=!!navigator.serviceWorker.controller;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had)newVersion();had=true});navigator.serviceWorker.register('sw.js').then(r=>document.addEventListener('visibilitychange',()=>document.visibilityState==='visible'&&r.update().catch(()=>{}))).catch(()=>{})}</script></body>",1)
assert w.count('sw.js')==1 and 'manifest.webmanifest' in w
open('docs/index.html','w',encoding='utf8').write(w)
json.dump(dict(name='Virtual Garage',short_name='Garage',id='./',start_url='./',scope='./',display='standalone',background_color='#c6d5dd',theme_color='#3450a4',icons=[dict(src=f'icon-{s}.png',sizes=f'{s}x{s}',type='image/png') for s in(192,512)]),open('docs/manifest.webmanifest','w'),indent=1)
open('docs/sw.js','w').write("""/* Offline copy of the app files. Your records are in IndexedDB and are never touched here. */
const C='vg-app-%s',F=['./','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('vg-app-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(caches.open(C).then(c=>c.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
"""%v)
