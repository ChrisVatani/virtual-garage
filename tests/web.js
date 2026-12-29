/* The installable web version, served from a subfolder like GitHub Pages does. node tests/web.js */
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),a=require('assert');
const D=path.resolve(__dirname,'../docs'),M={html:'text/html',js:'text/javascript',png:'image/png',webmanifest:'application/manifest+json'};
const s=http.createServer((q,r)=>{let f=q.url.split('?')[0].replace(/^\/virtual-garage\//,'');f=path.join(D,f||'index.html');if(!q.url.startsWith('/virtual-garage/')||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':M[f.split('.').pop()]});r.end(fs.readFileSync(f))});
s.listen(0,async()=>{const u=`http://localhost:${s.address().port}/virtual-garage/`,b=await chromium.launch(),c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}),p=await c.newPage(),errs=[],out=[];
 p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>/^http/.test(r.url())&&!r.url().startsWith(u)&&out.push(r.url()));
 try{await p.goto(u);await p.waitForSelector('body.ready');await p.evaluate(()=>navigator.serviceWorker.ready);await p.tap('.ghost');await p.tap('#agrid [data-id="01"]');await p.tap('[data-act=addgo]');await p.waitForSelector('#dAdd',{state:'hidden'});
  const cdp=await c.newCDPSession(p),{installabilityErrors:ie}=await cdp.send('Page.getInstallabilityErrors');console.log('install errors',JSON.stringify(ie));
  await p.evaluate(async()=>{const d=new Uint8Array([137,80,78,71,13,10,26,10]);const m=sniff(d);if(m!=='image/png')throw 1});
  const [dl]=await Promise.all([p.waitForEvent('download'),(async()=>{await p.tap('[data-v=set]');await p.tap('[data-act=backup]')})()]);a.ok(fs.statSync(await dl.path()).size>200);
  s.closeAllConnections();await new Promise(r=>s.close(r));await p.reload();await p.waitForSelector('body.ready');a.equal(await p.evaluate(()=>S.vehicles.size),1);a.deepEqual(errs,[]);a.deepEqual(out,[]);console.log('ok: opens with the server off, vehicle kept, backup downloads, no outside requests, no errors')}
 catch(e){console.log('FAIL',e.message,errs,out);process.exitCode=1}await b.close();s.listening&&s.close()});
