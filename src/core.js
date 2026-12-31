/* ---------- core: pure logic, no DOM ---------- */
const APP='virtual-garage', SCHEMA=1, KM_PER_MI=1.609344, MAX_FILE=10*1024*1024;
const CATALOG=[
['01','BMW','M3','E30','sedan'],['02','BMW','M3','E36','sedan'],['03','BMW','M3','E46','sedan'],['04','BMW','M3','E92','sedan'],['05','BMW','M3','F80','sedan'],['06','BMW','M3','G80','sedan'],['07','BMW','M4','G82','sedan'],['08','BMW','M4','F82','sedan'],
['09','Porsche','911 GT3','992','sports'],['10','Porsche','911 Turbo S','992','sports'],['11','Porsche','911 GT3 RS','992','sports'],['12','Honda','Civic Type R','FL5','hatch'],['13','Mercedes-AMG','G 63','G-Class','suv'],['14','Tesla','Model 3','','sedan'],['15','Toyota','GR Yaris','','hatch'],['16','Toyota','GR Supra','','sports'],['17','Toyota','Fortuner','','suv'],['18','Toyota','Alphard','','suv'],['19','Ferrari','812 Superfast','','sports'],['20','Mercedes-AMG','GT R','2020','sports'],
['21','Honda','CBR1000RR-R Fireblade','','sportbike'],['22','Ducati','Panigale V4 R','','sportbike'],['23','Ducati','Panigale V4 SP','','sportbike'],['24','Harley-Davidson','Low Rider S','','cruiser'],['25','Harley-Davidson','Road Glide','','cruiser'],['26','Honda','CBR600RR','','sportbike'],['27','Honda','CBR250RR','','sportbike']
].map(([id,make,model,gen,body])=>({id,make,model,gen,body,kind:body==='sportbike'||body==='cruiser'?'bike':'car'}));
const CAT=Object.fromEntries(CATALOG.map(c=>[c.id,c]));
/* catalog entries grouped by make: makes A to Z, catalog order inside each */
const byMake=L=>[...new Set(L.map(c=>c.make))].sort((a,b)=>a.localeCompare(b)).map(m=>[m,L.filter(c=>c.make===m)]);
const BODIES={sedan:'Sedan / coupe',sports:'Sports car',hatch:'Hatchback',suv:'SUV / MPV',sportbike:'Sport bike',cruiser:'Cruiser'};
const OWN_ART=['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27'],APPROVED_ART=['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27'];
const PAINTS=[['White','#f2f2ef'],['Silver','#b9c0c6'],['Grey','#6b7178'],['Black','#101014'],['Beige','#cbb994'],['Gold','#c79a3b'],['Brown','#6a4630'],['Burgundy','#6d1328'],['Red','#c8102e'],['Pink','#e07a9a'],['Orange','#e8641b'],['Yellow','#f0c419'],['Lime','#a5c926'],['Olive','#6c7138'],['Green','#1f7a4a'],['Teal','#138a8a'],['Sky blue','#7fb6dd'],['Blue','#2f6fb0'],['Navy','#1c2f5e'],['Purple','#5b3a8c']];
const RIMS=[['White','#f2f2ef'],['Silver','#c3cad0'],['Gunmetal','#565c66'],['Black','#101014'],['Champagne','#d9c7a0'],['Gold','#c79a3b'],['Bronze','#8a5a34'],['Copper','#b5653a'],['Burgundy','#6d1328'],['Red','#c8102e'],['Pink','#e07a9a'],['Orange','#e8641b'],['Yellow','#f0c419'],['Green','#1f7a4a'],['Teal','#138a8a'],['Blue','#2f6fb0'],['Navy','#1c2f5e'],['Purple','#5b3a8c']];
/* one base color, light to dark: 0 = pale, 50 = the color itself, 100 = nearly black */
const shade=(h,t)=>{const k=Math.abs(t-50)/50*.82,to=t<50?[255,253,248]:[8,7,14];return'#'+[1,3,5].map((i,n)=>Math.round(parseInt(h.slice(i,i+2),16)*(1-k)+to[n]*k).toString(16).padStart(2,'0')).join('')};
/* finds which base color and shade a saved color came from, so the slider reopens where it was left */
const toneOf=(c,L)=>{for(const[n,h]of L)if(h===c)return{n,h,t:50};for(const[n,h]of L)for(let t=0;t<=100;t+=2)if(shade(h,t)===c)return{n,h,t};return{n:'',h:c,t:50}};
const toneName=(c,L)=>{const{n,t}=toneOf(c,L);return n?(t<50?'Light ':t>50?'Dark ':'')+(t===50?n:n.toLowerCase()):c};
const STATUS={active:'Active',temp:'Temporarily stored',long:'Long-term stored',repair:'Under repair',unroad:'Not roadworthy'};
const EST={month:['This month',0],mid:['1–3 months ago',60],long:['4+ months ago',120]};
const SERVICE_CATS=['Oil / filter','Tires','Battery','Brake fluid','Brake pads','Brake discs','Transmission','Differential','Coolant','Spark plugs','Air filter','Suspension','Chain / sprockets','General inspection'];
const MOD_CATS=['Engine','ECU / tune','Turbo','Intake','Exhaust','Intercooler','Fuel','Drivetrain','Clutch','Differential','Quickshifter','Suspension','Brakes','Wheels / tires','Exterior','Aero','Paint / wrap','Interior','Seats','Roll cage','Fairings','Rearsets','Clip-ons','Sliders'];
const REPAIR_STATUS={open:'Open',progress:'In progress',done:'Completed',deferred:'Deferred'};
const MOD_STATUS={installed:'Installed',planned:'Planned',removed:'Removed',replaced:'Replaced'};
const PERF=[['hp','Power','hp'],['tq','Torque','Nm'],['kg','Weight','kg'],['t100','0–100 km/h','s'],['t200','100–200 km/h','s'],['qm','Quarter mile','s'],['trap','Trap speed','km/h'],['vmax','Top speed','km/h'],['brake','Braking 100–0 km/h','m'],['lat','Cornering grip','g']];
const pad=n=>String(n).padStart(2,'0');
const isoDate=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
const today=()=>isoDate(new Date());
const dayNum=s=>{const[y,m,d]=s.split('-').map(Number);return Math.round(Date.UTC(y,m-1,d)/864e5)};
const addDays=(s,n)=>new Date((dayNum(s)+n)*864e5).toISOString().slice(0,10);
const daysBetween=(a,b)=>dayNum(b)-dayNum(a);
const validDate=s=>/^\d{4}-\d\d-\d\d$/.test(s||'')&&+s.slice(0,4)>1885&&addDays(s,0)===s;
const toKm=(v,u)=>u==='mi'?v*KM_PER_MI:v, fromKm=(k,u)=>u==='mi'?k/KM_PER_MI:k;
const uid=()=>(globalThis.crypto&&crypto.randomUUID)?crypto.randomUUID():'x'+Date.now().toString(36)+Math.random().toString(36).slice(2);
const live=e=>!e.deletedAt;
const byNewest=(a,b)=>a.date<b.date?1:a.date>b.date?-1:(a.createdAt<b.createdAt?1:-1);
function officialName(v){ if(v.catalogId){const c=CAT[v.catalogId];return [c.make,c.model,c.gen].filter(Boolean).join(' ')} return [v.custom.make,v.custom.model].filter(Boolean).join(' ')||'Custom vehicle' }
const bodyOf=v=>v.catalogId?CAT[v.catalogId].body:v.custom.body;
const isBike=b=>b==='sportbike'||b==='cruiser';
const displayName=v=>v.nickname||officialName(v);
const artOf=v=>artFor(v.catalogId,bodyOf(v));
const artFor=(cid,body)=>OWN_ART.includes(cid)?'v'+cid:'p_'+body;
const artLabel=v=>APPROVED_ART.includes(v.catalogId)?'Approved art':OWN_ART.includes(v.catalogId)?'Draft art':'Placeholder art';
/* odometer readings: planned mods never count; newest first */
function readings(evs){return evs.filter(e=>live(e)&&e.odo&&!(e.type==='mod'&&e.data.status==='planned')).sort(byNewest)}
function mileage(evs){const r=readings(evs)[0];return r?{km:r.odo.km,date:r.date}:null}
/* Checks a reading against the neighbours in time. A flagged odometer replacement starts a new sequence. */
function checkOdo(evs,date,km,ignoreId,isReset){
  const rs=readings(evs).filter(e=>e.id!==ignoreId).sort((a,b)=>-byNewest(a,b)); let prev=null,next=null;
  // same-day readings count in the order they were entered
  const self=ignoreId&&evs.find(e=>e.id===ignoreId);
  for(const r of rs){ if(r.date<date||(r.date===date&&(!self||r.createdAt<self.createdAt))) prev=r; else { if(!r.odoReset) next=r; break } }
  if(!isReset&&prev&&km<prev.odo.km-.5) return {side:'low',ref:prev};
  if(next&&km>next.odo.km+.5) return {side:'high',ref:next};
  return null }
const lastDrive=evs=>{const d=evs.filter(e=>live(e)&&e.type==='drive').sort(byNewest)[0];return d?d.date:null};
/* idle state. Unknown stays unknown: it is never 0 days and never an alert. */
function idle(v,evs,acts,set,now=today()){
  const ld=lastDrive(evs), est=v.lastDrivenEstimate; let days=null,estd=false,basis=null;
  if(ld){days=Math.max(0,daysBetween(ld,now));basis=ld}
  else if(est&&EST[est.bucket]){days=EST[est.bucket][1]+Math.max(0,daysBetween(est.asOf,now));estd=true;basis='est:'+est.bucket+est.asOf}
  const T=set.idleDays; let level='unknown';
  if(days!=null) level=v.status!=='active'?'stored':days>=T?'attention':days>=T/2?'monitor':'ok';
  const a=acts.filter(a=>a.vehicleId===v.id&&a.kind==='idle'&&a.basis===basis).sort((x,y)=>x.at<y.at?1:-1)[0];
  const muted=!!a&&(a.action==='dismiss'||a.until>now);
  return {days,est:estd,basis,level,muted,action:a||null,lastDriven:ld} }
/* One service record can cover several jobs, each with its own next-due point. Older records hold a single job in category + nextDate/nextKm. */
const serviceItems=e=>Array.isArray(e.data.items)&&e.data.items.length?e.data.items.map(category=>({category,...(e.data.due&&e.data.due[category])})):[{category:e.category,nextDate:e.data.nextDate,nextKm:e.data.nextKm}];
function cleanItems(l){const seen=new Set();return l.map(s=>String(s||'').trim()).filter(s=>{const k=s.toLowerCase();return s&&!seen.has(k)&&seen.add(k)})}
/* Latest record per service category decides what is due. */
function services(evs,now=today()){
  const seen={},out=[],m=mileage(evs);
  for(const e of evs.filter(e=>live(e)&&e.type==='service').sort(byNewest))for(const{category,nextDate,nextKm}of serviceItems(e)){
    const k=category.toLowerCase(); if(seen[k])continue; seen[k]=1; if(!nextDate&&nextKm==null)continue;
    const dd=nextDate?daysBetween(now,nextDate):null, dk=nextKm!=null&&m?nextKm-m.km:null;
    const over=(dd!=null&&dd<0)||(dk!=null&&dk<=0), near=(dd!=null&&dd<=30)||(dk!=null&&dk<=1000);
    out.push({event:e,category,nextDate,nextKm,days:dd,km:dk,level:over?'overdue':near?'soon':'ok'}) }
  const r={overdue:0,soon:1,ok:2}; return out.sort((a,b)=>r[a.level]-r[b.level]||(a.days??1e6)-(b.days??1e6)) }
function storageCheck(v,evs,now=today()){
  if(v.status!=='temp'&&v.status!=='long') return null;
  const last=evs.filter(e=>live(e)&&e.type==='service'&&e.category==='Storage check').sort(byNewest)[0];
  const from=[v.statusSince,last&&last.date].filter(Boolean).sort().pop(); if(!from) return null;
  const every=v.status==='long'?60:90, d=daysBetween(from,now); return {days:d,every,due:d>=every} }
const norm=s=>String(s||'').toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
function matches(q,...f){const t=norm(f.join(' ')),c=t.replace(/ /g,'');return norm(q).split(' ').filter(Boolean).every(w=>t.includes(w)||c.includes(w))}
const vehicleText=v=>[v.nickname,officialName(v),...['year','generation','variant','plate'].map(k=>v.details&&v.details[k])].join(' ');
const eventText=e=>[e.title,e.category,e.notes,...Object.values(e.data||{}).filter(x=>typeof x==='string')].join(' ');
function sniff(b){const h=[...b.slice(0,12)].map(x=>x.toString(16).padStart(2,'0')).join('');
  if(h.startsWith('ffd8ff'))return'image/jpeg'; if(h.startsWith('89504e470d0a1a0a'))return'image/png'; if(h.startsWith('25504446'))return'application/pdf'; if(h.startsWith('52494646')&&h.slice(16)==='57454250')return'image/webp'; return null}
const okItems=d=>d.items===undefined||(Array.isArray(d.items)&&d.items.length>0&&d.items.every(s=>typeof s==='string'&&s)&&(!d.due||typeof d.due==='object'&&Object.values(d.due).every(x=>x&&(x.nextDate==null||validDate(x.nextDate))&&(x.nextKm==null||isFinite(x.nextKm)))));
/* referential + shape checks used before a restore touches anything */
function checkBackup(b){
  if(!b||b.app!==APP) return 'This is not a Virtual Garage backup.';
  if(b.schema>SCHEMA) return 'This backup comes from a newer version of Virtual Garage.';
  const d=b.data; for(const k of['vehicles','events','documents','alertActions','parking']) if(!d||!Array.isArray(d[k])) return 'The backup is incomplete: "'+k+'" is missing.';
  if(!d.settings||typeof d.settings!=='object') return 'The backup is incomplete: "settings" is missing.';
  const ids=new Set(d.vehicles.map(v=>v&&v.id)); if(ids.size!==d.vehicles.length||ids.has(undefined)) return 'The backup contains duplicate or unnamed vehicles.';
  for(const v of d.vehicles) if((v.catalogId&&!CAT[v.catalogId])||(!v.catalogId&&!(v.custom&&BODIES[v.custom.body]))||!/^#[0-9a-f]{6}$/i.test(v.color)||(v.rim!=null&&!/^#[0-9a-f]{6}$/i.test(v.rim))||!STATUS[v.status]||!okFactory(v.factory)) return 'The backup contains a vehicle this version cannot read.';
  const ev=new Set(); for(const e of d.events){ if(!ids.has(e.vehicleId)||!e.id||!validDate(e.date)||!e.data||typeof e.data!=='object'||(e.odo&&!isFinite(e.odo.km))||!okItems(e.data)) return 'The backup contains a damaged record.'; ev.add(e.id)}
  for(const x of[...d.documents,...d.alertActions,...d.parking.map(p=>({id:p.id,vehicleId:p.id}))]) if(!x.id||!ids.has(x.vehicleId)) return 'The backup contains records that belong to no vehicle.';
  for(const x of d.documents) if(typeof x.base64!=='string'||(x.eventId&&!ev.has(x.eventId))) return 'The backup contains a damaged upload.';
  return null }
/* ---------- performance and the game rating ---------- */
/* Newest measured value per figure, the one before it, and the factory figure the owner typed in. Nothing is estimated. */
function perfNow(v,evs){
  const F=(v.factory&&v.factory.values)||{},P=evs.filter(e=>live(e)&&e.type==='performance'&&e.data.values).sort(byNewest),o={};
  for(const[k]of PERF){const m=P.filter(e=>e.data.values[k]!=null).map(e=>({v:e.data.values[k],date:e.date,id:e.id})),f=F[k]??null;
    o[k]={factory:f,now:m[0]||null,prev:m[1]||null,cur:m[0]?m[0].v:f,from:m[0]?'measured':f!=null?'factory':null}}
  const pw=(h,w)=>h!=null&&w!=null?h/w*1000:null;
  o.pw={factory:pw(o.hp.factory,o.kg.factory),cur:pw(o.hp.cur,o.kg.cur),from:!o.hp.from||!o.kg.from?null:o.hp.from===o.kg.from?o.hp.from:'mixed'};
  return o }
const RATE={accel:['Acceleration','t100','s to 100 km/h','a 0–100 km/h time'],handling:['Handling','lat','g cornering grip','a cornering grip figure'],braking:['Braking','brake','m from 100 km/h','a braking distance'],pw:['Power to weight','pw','hp per tonne','power and weight'],mods:['Performance mods','mods','','']};
const WEIGHTS={accel:30,handling:25,braking:15,pw:20,mods:10};
/* Game benchmarks chosen for this app, not facts about any vehicle: [value worth 0 points, value worth 100 points], straight line between. */
const SCALE={all:{accel:[12,2.5],handling:[.5,1.6],braking:[55,28],pw:[40,1000]},
  sedan:{accel:[10,3],handling:[.75,1.2],braking:[45,31],pw:[80,400]},sports:{accel:[7,2.5],handling:[.9,1.6],braking:[40,28],pw:[150,550]},hatch:{accel:[10,4],handling:[.75,1.15],braking:[45,32],pw:[70,300]},suv:{accel:[13,4],handling:[.6,1],braking:[50,34],pw:[50,300]},
  sportbike:{accel:[6,2.6],handling:[.9,1.5],braking:[48,34],pw:[200,1150]},cruiser:{accel:[8,3.5],handling:[.5,.95],braking:[55,38],pw:[100,450]}};
const PERF_MODS=['Engine','ECU / tune','Turbo','Intake','Exhaust','Intercooler','Fuel','Drivetrain','Clutch','Differential','Quickshifter','Suspension','Brakes','Wheels / tires','Aero'];
function rating(v,evs,set={}){
  const p=perfNow(v,evs),mode=set.ratingMode==='all'?'all':'class',sc=SCALE[mode==='all'?'all':bodyOf(v)],W={...WEIGHTS,...set.weights};
  const parts=Object.keys(RATE).map(k=>{
    if(k==='mods'){const n=new Set(evs.filter(e=>live(e)&&e.type==='mod'&&e.data.status==='installed'&&PERF_MODS.includes(e.category)).map(e=>e.category)).size;return{k,weight:W[k],value:n,from:'count',points:Math.min(100,n*20)}}
    const x=p[RATE[k][1]],s=sc[k];return{k,weight:W[k],value:x.cur,from:x.from,scale:s,points:x.cur==null?null:Math.round(Math.max(0,Math.min(1,(x.cur-s[0])/(s[1]-s[0])))*100)}});
  const measured=parts.filter(x=>x.k!=='mods'&&x.points!=null&&x.weight>0),use=parts.filter(x=>x.points!=null),w=use.reduce((a,x)=>a+x.weight,0);
  if(!measured.length||!w)return{stars:null,score:null,parts,mode,missing:4};
  const score=use.reduce((a,x)=>a+x.points*x.weight,0)/w,missing=parts.filter(x=>x.points==null&&x.weight>0).length;
  return{stars:Math.round(score/10)/2,score,parts,mode,missing} }
const okFactory=f=>f==null||(typeof f==='object'&&f.values&&typeof f.values==='object'&&Object.values(f.values).every(x=>typeof x==='number'&&isFinite(x)&&x>0));
/* Money spent on services, repairs and modifications. Currencies are never added together; planned mods are not spending. */
const isPlanned=e=>e.type==='mod'&&e.data.status==='planned';
function spend(evs,from=''){
  const by={}; let missing=0,planned=0;
  for(const e of evs){ if(!live(e)||!['service','repair','mod'].includes(e.type)||e.category==='Storage check'||e.date<from&&!isPlanned(e)) continue;
    if(isPlanned(e)){planned++;continue}
    if(e.data.cost==null){missing++;continue}
    const cur=e.data.currency||'?', r=by[cur]||(by[cur]={cur,total:0,service:0,repair:0,mod:0,n:0,vehicles:{}});
    r.total+=e.data.cost;r[e.type]+=e.data.cost;r.n++;r.vehicles[e.vehicleId]=(r.vehicles[e.vehicleId]||0)+e.data.cost }
  return {list:Object.values(by).sort((a,b)=>b.n-a.n||(a.cur<b.cur?-1:1)),missing,planned} }
const periodStart=(p,now=today())=>p==='all'?'':p==='year'?now.slice(0,4)+'-01-01':addDays(now,-364);
/* CSV: quoted where needed, and text that a spreadsheet would run as a formula is made plain text. The mark at the start keeps Thai readable in Excel. */
const cell=v=>{if(v==null)return'';if(typeof v==='number')return String(+v.toFixed(2));let s=String(v);if(/^\s*[=+\-@]|^[\t\r]/.test(s))s="'"+s;return /[",\r\n]/.test(s)?'"'+s.replace(/"/g,'""')+'"':s};
const csv=rows=>'\ufeff'+rows.map(r=>r.map(cell).join(',')).join('\r\n')+'\r\n';
const TYPE_CSV={drive:'Drive',odometer:'Mileage',service:'Service',repair:'Repair',mod:'Modification',doc:'File',performance:'Performance',inspect:'Inspection'};
function recordsCsv(vehicles,events,docs,unit){
  const V=new Map(vehicles.map(v=>[v.id,v])),D={};for(const d of docs)if(d.eventId)(D[d.eventId]=D[d.eventId]||[]).push(d.name);
  const km=k=>k==null?null:Math.round(fromKm(k,unit)), head=['Date','Vehicle','Model','Type','Title','Category','Status','Odometer','Odometer unit','Workshop','Parts','Brand','Part number','Cost','Currency','Next due','Completed',...PERF.map(([,l,u])=>`${l} (${u})`),'Test conditions','Test device','Data source','Notes','Files','Times corrected','Sample data','Vehicle ID','Record ID'];
  const rows=events.filter(e=>live(e)&&V.has(e.vehicleId)).sort((a,b)=>-byNewest(a,b)).map(e=>{const v=V.get(e.vehicleId),d=e.data,x=d.values||{};
    return [e.date,displayName(v),officialName(v),TYPE_CSV[e.type]||e.type,e.title,e.category,e.type==='repair'?REPAIR_STATUS[d.status]:e.type==='mod'?MOD_STATUS[d.status]:'',e.odo?e.odo.value:null,e.odo?e.odo.unit:'',d.workshop,d.parts,d.brand,d.partno,d.cost,d.cost!=null?d.currency:'',
      e.type==='service'?serviceItems(e).filter(i=>i.nextDate||i.nextKm!=null).map(i=>i.category+': '+[i.nextDate,i.nextKm!=null&&km(i.nextKm)+' '+unit].filter(Boolean).join(' or ')).join('; '):'',d.doneDate,
      ...PERF.map(([k])=>x[k]),d.conditions,d.device,d.source,[e.notes,d.impact&&'Impact: '+d.impact].filter(Boolean).join(' '),(D[e.id]||[]).join('; '),(e.revisions||[]).length,e.sample?'Yes':'',v.id,e.id]});
  return csv([head,...rows]) }
function vehiclesCsv(vehicles,events,fields,unit,priv){
  const F=fields.filter(([k])=>priv||!/plate|vin/i.test(k)),by={};for(const e of events)(by[e.vehicleId]=by[e.vehicleId]||[]).push(e);
  const head=['Vehicle','Model','Status','Archived','Mileage','Unit','Mileage date','Last driven',...F.map(f=>f[1]),...PERF.map(([,l,u])=>`Factory ${l} (${u})`),'Factory figures source','Notes','Records','Sample data','Vehicle ID'];
  return csv([head,...vehicles.map(v=>{const ev=by[v.id]||[],m=mileage(ev),d=v.details||{};return [displayName(v),officialName(v),STATUS[v.status],v.archived?'Yes':'',m?Math.round(fromKm(m.km,unit)):null,m?unit:'',m?m.date:'',lastDrive(ev),...F.map(([k])=>d[k]),...PERF.map(([k])=>v.factory&&v.factory.values[k]),v.factory&&v.factory.source,d.notes,ev.filter(live).length,v.sample?'Yes':'',v.id]})]) }
/* 8 paint shades from one colour (same maths as art/render.py) */
function paintRamp(hex){const c=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)),lum=(c[0]*.3+c[1]*.59+c[2]*.11)/255,dk=[14,12,30],hi=[255,250,240],o=[];
  for(let i=0;i<8;i++){const k=i-4.6;o.push(c.map((x,j)=>{let r;if(k<0){const f=-k/4.6*(lum<.75?.8:.56);r=x*(1-f)+dk[j]*f*(lum>.12?1:.5)}else r=x+Math.max(0,hi[j]-x)*(k/2.4)*(lum>.12?.26:.30); if(lum<=.12)r+=[20,21,28][j]*i/7;return Math.max(0,Math.min(255,r))|0}))}return o}
if(typeof module!=='undefined')module.exports={perfNow,rating,WEIGHTS,SCALE,spend,periodStart,csv,recordsCsv,vehiclesCsv,CATALOG,byMake,serviceItems,cleanItems,checkOdo,idle,services,mileage,lastDrive,storageCheck,matches,checkBackup,addDays,daysBetween,validDate,paintRamp,toKm,fromKm,sniff,today,APP};
