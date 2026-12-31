/* ---------- what is wrong with a vehicle ---------- each kind has its own sign (11x11 pixels) and its own effect in the garage */
const PIX={k:'#2a2233',w:'#ffffff',r:'#d8303c',y:'#ecc02c',b:'#3f6fd8',c:'#8cc8f0',g:'#8a94a5',o:'#ee8a24',n:'#4f9a48',t:'#9c6c4f'};
const SIGNS={
 oil:['Oil or leak','.....k.....|....kk.....|....kkk....|...kkkk....|...kkkkk...|..kkkkkkk..|..kwkkkkk..|..kwkkkkk..|..kkwkkkk..|...kkkkk...|....kkk....'],
 tire:['Tires and wheels','...kkkkk...|..kkkkkkk..|.kkkgggkkk.|kkkg...gkkk|kkg..g..gkk|kkg.ggg.gkk|kkg..g..gkk|kkkg...gkkk|.kkkgggkkk.|..kkkkkkk..|.kkkkkkkkk.'],
 battery:['Battery and electrics','..kk...kk..|..kk...kk..|kkkkkkkkkkk|kbbbbbybbbk|kbbbbyybbbk|kbbbyybbbbk|kbbyyyyybbk|kbbbbyybbbk|kbbbyybbbbk|kbbbybbbbbk|kkkkkkkkkkk'],
 spark:['Spark plugs and ignition','.....g.....|....www....|....www....|....www....|...ggggg...|...ggggg...|....ggg....|....ggg.y..|..y..g..yy.|.yy..y.y...|....yyy....'],
 brake:['Brakes','...ggggrr..|..ggkgggrr.|.ggggggggrr|ggkgkkgggrr|gggkkkkgkrr|gggkkkkggrr|gkggkkgggrr|.ggggggggrr|..ggkggkrr.|...ggggrr..|...........'],
 heat:['Cooling and overheating','.....kk....|....kwwk...|....kwwk.r.|....kwwk...|....krrk.r.|....krrk...|....krrk.r.|...krrrrk..|...krrrrk..|...krrrrk..|....kkkk...'],
 gear:['Gearbox, clutch and drivetrain','....ggg....|.gg.ggg.gg.|.ggggggggg.|..ggggggg..|gggg...gggg|ggg.....ggg|gggg...gggg|..ggggggg..|.ggggggggg.|.gg.ggg.gg.|....ggg....'],
 spring:['Suspension','..kkkkkkk..|...bbbbb...|..bb...bb..|...bbbbb...|..bb...bb..|...bbbbb...|..bb...bb..|...bbbbb...|..bb...bb..|...bbbbb...|..kkkkkkk..'],
 chain:['Chain and sprockets','.kkk.......|kg.gk......|k...kkk....|kg.gk.gk...|.kkk...k...|...kg.gkkk.|....kkk..gk|.......k..k|......kg.gk|.......kkk.|...........'],
 smoke:['Exhaust and turbo','......ggg..|.....ggggg.|..gg..ggg..|.gggg......|..gg...gg..|......gggg.|.......gg..|kkkkkk.....|ktttttk....|ktttttk....|kkkkkk.....'],
 noise:['Noise or vibration','........r..|...k..r..r.|..kk...r..r|kkkk.r..r.r|kkkk..r.r.r|kkkk..r.r.r|kkkk..r.r.r|kkkk.r..r.r|..kk...r..r|...k..r..r.|........r..'],
 light:['Lights','...yyyyy...|..yywwyyy..|.yywyyyyyy.|.yywyyyyyy.|.yyyyyyyyy.|..yyyyyyy..|...yyyyy...|....ggg....|....kkk....|....ggg....|.....k.....'],
 body:['Bodywork, glass and paint','.......tt..|......toot.|.....tooot.|....tooot..|...twowt...|..towowt...|..twowt....|.tooot.....|toooot.....|tooot......|.tt........'],
 air:['Air filter','kkkkkkkkkkk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kwtwtwtwtwk|kkkkkkkkkkk'],
 cabin:['Interior and air conditioning','.....c.....|..c..c..c..|...c.c.c...|....ccc....|.....c.....|ccccccccccc|.....c.....|....ccc....|...c.c.c...|..c..c..c..|.....c.....'],
 check:['Inspection','...kkkkk...|.kkkgggkkk.|.kwwwwwwwk.|.kwwwwwnwk.|.kwnwwnwwk.|.kwwnnwwwk.|.kwwnwwwwk.|.kwwwwwwwk.|.kwgggggwk.|.kwwwwwwwk.|.kkkkkkkkk.'],
 fix:['Other repair or service','.......gg..|......gg...|......gg..g|......ggggg|.....gggggg|....gggggg.|...ggg.....|..ggg......|.ggg.......|gwgg.......|ggg........'],
 idle:['Not driven for a long time','.bbbbbb....|.....bb....|....bb.....|...bb......|..bb.......|.bbbbbb.bbb|..........b|.........b.|........bbb|...........|...........'],
 store:['Storage check due','...........|.kkkkkkkkk.|.ktttyttttk|.ktttyttttk|.kkkkkkkkkk|.ktttttttt.|.kttkkkttt.|.kttttttttk|.kttttttttk|.kttttttttk|.kkkkkkkkkk'],
 stop:['Not roadworthy','...rrrrr...|..rrrrrrr..|.rrrrrrrrr.|rrrrrrrrrrr|rwwwwwwwwwr|rwwwwwwwwwr|rwwwwwwwwwr|rrrrrrrrrrr|.rrrrrrrrr.|..rrrrrrr..|...rrrrr...']};
const KIND=[['air',/air.?filter|intake/],['spark',/spark|ignition|misfire|coil(?!over)/],['battery',/batter|alternator|electric|starter|wiring|fuse/],['light',/light|bulb|lamp|\bled\b|blinker/],['brake',/brake|caliper|\babs\b/],['chain',/chain|sprocket/],['tire',/tire|tyre|punctur|wheel|\brims?\b|alignment/],['heat',/coolant|cooling|overheat|radiator|thermostat|water.?pump/],['gear',/transmission|gearbox|gear|differential|clutch|drivetrain|shift|driveshaft|\bdiff\b/],['smoke',/exhaust|smok|turbo|muffler|catalytic/],['oil',/\boil\b|leak|gasket|seal\b|fluid/],['spring',/suspension|shock|coilover|spring|fork|bushing|strut|steering/],['noise',/nois|rattl|squeak|squeal|vibrat|knock|click|whin/],['cabin',/air.?con|\ba\/?c\b|interior|seat|radio|heater|dash/],['body',/dent|scratch|paint|bumper|rust|body|door|crack|window|windscreen|windshield|mirror|glass|panel|fairing/],['check',/inspect|registration|\bmot\b/]];
const kindOf=t=>{t=String(t||'').toLowerCase();return KIND.find(([,r])=>r.test(t))?.[0]||'fix'};
/* problems per vehicle, worst first: {k:kind, lv:0 red | 1 amber, t:text}. Same facts as the dashboard, plus services coming up and deferred repairs. */
function problemsOf(v,ev){const o=[],add=(k,lv,t)=>{const p=o.find(x=>x.k===k);if(p)p.lv=Math.min(p.lv,lv),p.t+=', '+t;else o.push({k,lv,t})},i=idleOf(v);
  if(v.status==='unroad')add('stop',0,'Not roadworthy');
  for(const e of ev)if(live(e)&&e.type==='repair'&&e.data.status!=='done')add(kindOf(e.title),e.data.status==='deferred'?1:0,`${e.title} (${REPAIR_STATUS[e.data.status].toLowerCase()})`);
  for(const s of services(ev))if(s.level!=='ok')add(kindOf(s.category),s.level==='overdue'?0:1,`${s.category} ${s.level==='overdue'?'overdue':'coming up'}`);
  if(v.status==='repair'&&!o.length)add('fix',0,'Under repair');
  if(i.level==='attention'&&!i.muted)add('idle',1,'Not driven for a long time');
  if(storageCheck(v,ev)?.due)add('store',1,'Storage check due'); return o.sort((a,b)=>a.lv-b.lv)}
/* on the lift: an open or in-progress repair, or the status Under repair */
const needsLift=(v,ev)=>v.status==='repair'||ev.some(e=>live(e)&&e.type==='repair'&&(e.data.status==='open'||e.data.status==='progress'));
const probs=id=>attention.probs?.get(id)||[], lifted=id=>!!attention.lift?.has(id);
const SGN={};
function sign(k){if(SGN[k])return SGN[k];const c=mkc(11,11),x=c.getContext('2d');SIGNS[k][1].split('|').forEach((r,j)=>[...r].forEach((p,i)=>{if(PIX[p]){x.fillStyle=PIX[p];x.fillRect(i,j,1,1)}}));return SGN[k]=c}
const signImg=k=>`<img class="pix" src="${sign(k).src||=sign(k).toDataURL()}" alt="">`;
/* ---------- the crew ---------- one mechanic, plus one more for every size the room has grown */
const CREW_C=['#3f7fc4','#ffd21f','#3f9c55','#c8553d','#7a5cc0','#2f9c95','#c25a92','#5c6b78','#a8763e','#3a56a8','#8aa63a','#b03a48'],SKIN=['6e3b2a96563cc07a54dc9c72f0bd94','4a281c6b3d2a8c553ba87050c49070','8a5644b57d62dba283f0c4a5ffe2cc'].map(s=>s.match(/.{6}/g).map(h=>rgb('#'+h))),MAXCREW=12,CELL=.3;
const gfx=()=>S.set.gfx||'full', lively=()=>gfx()==='full'&&!REDUCED();
function crewSize(){const P=G.plan,seen=new Set;if(G.crewN?.[0]===G.key+P.n)return G.crewN[1];for(let n=1;n<=P.n;n++){const q=plan(n,P.w<2.5,styleNow()).n;if(q<=P.n)seen.add(q)}G.crewN=[G.key+P.n,Math.min(MAXCREW,seen.size)];return G.crewN[1]}
/* three characters: a round one with a beard, one with a ponytail, a tall one with glasses */
const crewArt=(pose,i)=>'crew_'+'abc'[i%3]+pose;
function crewSprite(pose,face,i){const k='crew|'+pose+face+i;if(SPR[k])return SPR[k];const o=sprite(crewArt(pose,i),face,CREW_C[i%CREW_C.length]),c=mkc(o.width,o.height),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(o,0,0);const n=[2,0,1][(i+(i/3|0))%3];if(n){const d=x.getImageData(0,0,c.width,c.height),a=d.data;for(let q=0;q<a.length;q+=4)for(let s=0;s<5;s++){const f=SKIN[0][s];if(a[q]===f[0]&&a[q+1]===f[1]&&a[q+2]===f[2]){[a[q],a[q+1],a[q+2]]=SKIN[n][s];break}}x.putImageData(d,0,0)}return SPR[k]=c}
const faceTo=(du,dv)=>Math.abs(du)>=Math.abs(dv)?du>0?'iso':'rearF':dv>0?'isoF':'rear';
const footprint=p=>{const b=slotUV(p.slot),bk=isBike(bodyOf(p.v)),L=bk?1.05:2.25,W=bk?.35:.95;return b.dir==='u'?[b.u-L,b.u+L,b.v-W,b.v+W]:[b.u-W,b.u+W,b.v-L,b.v+L]};
function crewGrid(){const{U,V}=G.plan,nu=Math.ceil(U/CELL),nv=Math.ceil(V/CELL),b=new Uint8Array(nu*nv),L=parked(),box=(a,c,d,e)=>{for(let i=Math.max(0,Math.floor(a/CELL));i<=Math.min(nu-1,Math.floor(c/CELL));i++)for(let j=Math.max(0,Math.floor(d/CELL));j<=Math.min(nv-1,Math.floor(e/CELL));j++)b[i*nv+j]=1};
  box(0,.9,0,V);box(0,U,0,.9);box(U-.3,U,0,V);box(0,U,V-.3,V);for(const p of L){const f=footprint(p);box(f[0]-.05,f[1]+.05,f[2]-.05,f[3]+.05)}
  G.grid={nu,nv,b,free:(u,v)=>{const i=Math.floor(u/CELL),j=Math.floor(v/CELL);return i>=0&&j>=0&&i<nu&&j<nv&&!b[i*nv+j]}} }
/* shortest way over the floor, with as few turns as possible */
function route(a,z){const{nu,nv,b}=G.grid,id=(u,v)=>Math.floor(u/CELL)*nv+Math.floor(v/CELL),s=id(...a),t=id(...z);if(b[t]||b[s])return null;const D=new Int32Array(nu*nv).fill(-1),Q=[t];D[t]=0;const N=[nv,-nv,1,-1];
  for(let q=0;q<Q.length&&D[s]<0;q++)for(const n of N){const m=Q[q]+n;if(m>=0&&m<b.length&&!b[m]&&D[m]<0&&(Math.abs(n)>1||Math.floor(m/nv)===Math.floor(Q[q]/nv))){D[m]=D[Q[q]]+1;Q.push(m)}}
  if(D[s]<0)return null;const out=[];let c=s,l=0;while(c!==t){const n=[l,...N].find(n=>n&&D[c+n]===D[c]-1&&(Math.abs(n)>1||Math.floor((c+n)/nv)===Math.floor(c/nv)));if(!n)return null;c+=n;l=n;out.push([(Math.floor(c/nv)+.5)*CELL,(c%nv+.5)*CELL])}return out}
/* places to work: [name, where to stand, which way to look, poses, carry something there] */
const STATION={bench:['work','bang'],cabinet:['work','note'],shelf:['note'],coffee:['mug'],vending:['mug'],engine:['work'],changer:['work'],washer:['work'],welder:['note'],sofa:['mug','dance'],arcade:['work','dance'],plant:['dance'],lbench:['work','bang'],lcab:['work','note'],lbar:['mug'],lounge:['mug','dance'],vitrine:['note'],rbench:['work','bang'],crates:['note'],rtires:['work'],jerry:['note'],grill:['work','mug'],fire:['mug','dance'],picnic:['mug'],logs:['bang'],tbench:['work','note'],server:['note'],robarm:['note','work'],printer:['work','note'],holo:['note','work'],charger:['note'],slicks:['work','note'],fuelrig:['work'],pitwall:['note','mug']};
function carJobs(p){const b=slotUV(p.slot),f=footprint(p),lf=lifted(p.v.id),cu=(f[0]+f[1])/2,cv=(f[2]+f[3])/2,m=.42,w=b.dir==='u'?.55:.2;
  return[[f[1]+m,cv+.1],[cu+(b.dir==='u'?1.3:0),f[3]+m],[cu-(b.dir==='u'?1.3:0),f[3]+m],[f[0]-m,cv],[cu,f[2]-m]].filter(q=>G.grid.free(...q)).map(at=>({id:p.v.id,at,look:Math.abs(at[0]-cu)/(f[1]-f[0])>Math.abs(at[1]-cv)/(f[3]-f[2])?[cu-at[0],0]:[0,cv-at[1]],pose:lf?['up']:['kneel','note'],lift:lf})).map(j=>!lf&&probs(p.v.id).some(q=>q.k==='body'||q.k==='noise')?{...j,pose:['bang','note']}:j)}
/* Under a car: only from its open side, between the wheels, and only after a low platform lift has raised it. */
const JACK=10,JT=[0,16,25,95,104,120];
function jackJob(p){if(!lively()||lifted(p.v.id)||isBike(bodyOf(p.v)))return null;const b=slotUV(p.slot),f=footprint(p),at=b.dir==='u'?[(f[0]+f[1])/2,f[3]+.42]:[f[1]+.42,(f[2]+f[3])/2];return G.grid.free(...at)?{id:p.v.id,at,look:b.dir==='u'?[0,-1]:[-1,0],pose:['under']}:null}
const lying=m=>m.pose==='under'&&!m.path&&m.k>=JT[1]&&m.k<JT[4];
/* how far (metres) the creeper has rolled in */
const rollIn=m=>.98*Math.max(0,Math.min(1,(m.k-JT[1])/(JT[2]-JT[1]),(JT[4]-m.k)/(JT[4]-JT[3])));
function jackStep(dt){const J=G.jk||={},want=new Set((G.crew||[]).filter(m=>m.pose==='under'&&!m.path&&m.k<JT[4]).map(m=>m.job?.id));for(const id of new Set([...Object.keys(J),...want])){if(!id)continue;const v=(J[id]||0)+(want.has(id)?1:-1)*dt/100*1.1;if(v<=0)delete J[id];else J[id]=Math.min(JACK,v)}}
/* a low platform lift: far beam, then the mechanic, then the near beam, then the car on top */
function drawJack(x,p,d,side){const b=slotUV(p.slot),k=Math.max(1,Math.min(4,Math.round(p.jk/JACK*4)));drawProp(x,d,'low'+side+k,b.u,b.v,b.dir==='v')}
function pickJob(m){const L=parked(),busy=new Set(G.crew.filter(c=>c!==m).map(c=>c.job?.id)),ok=l=>l.filter(j=>!busy.has(j.id)&&j.id!==m.job?.id),any=l=>l[Math.floor(Math.random()*l.length)],car=ok(L.map(p=>({id:p.v.id,p})));
  const up=car.filter(c=>lifted(c.id)),bad=car.filter(c=>probs(c.id).length),r=Math.random();let c=up.length&&r<.6?any(up):bad.length&&r<.75?any(bad):r<.45&&car.length?any(car):null;
  if(c){const jj=Math.random()<.4&&jackJob(c.p);if(jj)return jj;const j=carJobs(c.p);if(j.length)return j[lifted(c.id)||Math.random()<.6?0:Math.floor(Math.random()*j.length)]}
  const st=ok(G.props.filter(q=>STATION[q[0]]).map(([n,u,v,fl])=>({id:n+u+v,at:fl?[u,1.35]:[1.35,v],look:fl?[0,-1]:[-1,0],pose:STATION[n],carry:['shelf','cabinet','lcab','crates','slicks','jerry'].includes(n)})).filter(q=>G.grid.free(...q.at)));return any(st)||null}
function startJob(m,now){const j=pickJob(m);if(!j){m.until=now+2500;m.pose='stand';return}const path=route([m.u,m.v],j.at);if(!path){m.until=now+1500;m.pose='stand';return}m.carry=!!m.job?.carry&&!j.carry;m.job=j;m.path=path;m.pose=m.carry?'carry':'walk'}
const atJob=(m,now)=>{if(m.path&&m.carry)crewSnd('crate');m.path=null;m.face=faceTo(...m.job.look);m.pose=m.job.pose[Math.floor(Math.random()*m.job.pose.length)];m.k=0;m.until=m.pose==='under'?Infinity:now+5000+Math.random()*7000;m.emo=probs(m.job.id).length?'!':'';m.t0=m.f};
/* everyone jumps when a repair is finished, and a tapped mechanic waves */
function act(m,pose,ms){m.path=null;m.job=null;m.carry=false;m.pose=pose;m.face=['iso','isoF'][m.i%2];m.emo=pose==='wave'?'hi':'star';m.t0=m.f;m.until=performance.now()+ms}
function poke(x,y){if(!lively())return false;const d=G.d,c=(G.crew||[]).map(m=>[m,...proj(d,m.u,m.v)]).filter(([,a,b])=>Math.abs(x-a)<11&&y>b-46&&y<b+5).sort((a,b)=>b[2]-a[2])[0];if(!c)return false;act(c[0],'wave',2200);snd('hi');return true}
/* called after every rebuild and every saved change: the right number of people, nobody inside a car */
function syncCrew(){if(!G.plan)return;if(G.dream){G.crew=[];G.crewRoom=null;G.jk={};return crewLoop()}crewGrid();const n=gfx()==='simple'?0:crewSize(),C=G.crew||=[],now=performance.now(),R=curRoom();if(G.crewRoom!==R){C.length=0;G.crewRoom=R}C.length=Math.min(C.length,n);const down=[...G.liftWas||[]].filter(id=>!lifted(id)&&G.crewWas===R&&parked().some(p=>p.v.id===id)&&evOf(id).some(e=>e.type==='repair'&&e.data.status==='done'));G.liftWas=new Set(attention.lift);G.crewWas=R;if(down.length&&lively())G.cheer=true;if(G.liftN!=null&&G.crewWas===R&&attention.lift.size>G.liftN)snd('lift');G.liftN=attention.lift.size;for(const m of C)if(m.pose==='under'){const p=parked().find(p=>p.v.id===m.job?.id);const j=p&&jackJob(p);if(!j||j.at[0]!==m.u||j.at[1]!==m.v){m.pose='stand';m.until=now}}const ck=[...attention.lift||[]].join()+'|'+[...(attention.probs||new Map).keys()].join(),calmKey=ck!==G.crewKey;G.crewKey=ck;
  for(let i=0;i<n;i++){const isNew=!C[i],m=C[i]||(C[i]={i,u:0,v:0,face:'iso',pose:'stand',f:0,until:0});
    if(isNew||!lively()&&(m.path||calmKey)||!G.grid.free(m.u,m.v)||(m.job?.p&&!S.vehicles.has(m.job.id))){m.job=null;m.path=null;let j=null;for(let k=0;k<6&&!j;k++)j=pickJob(m);if(j){[m.u,m.v]=j.at;m.job=j;atJob(m,now);m.until=now+1500+i*900}else{const q=freeSpot(i);m.u=q[0];m.v=q[1];m.pose='stand';m.until=now+2000}}
    else if(m.path){const z=route([m.u,m.v],m.job.at);if(z)m.path=z;else{m.path=null;m.pose='stand';m.until=now+800}}} crewLoop()}
function freeSpot(i){const{U,V}=G.plan;for(let k=0;k<200;k++){const q=[1.35+((i*2.1+k*.7)%(U-2)),1.35+((i*3.3+k*1.1)%(V-2))];if(G.grid.free(...q))return q}return[1.35,1.35]}
const crewOn=()=>lively()&&(ui.view==='garage'||dreaming())&&!document.hidden&&!document.querySelector('dialog[open]')&&!!G.st;
/* Paces itself: a frame may use about a tenth of the time, so a slow phone gets fewer frames instead of a warm battery. */
let crewT=0,crewMs=8,crewLast=0;const crewGap=()=>Math.max(100,Math.min(450,crewMs*9));
function crewLoop(){if(crewT||!crewOn())return;crewT=setTimeout(()=>{crewT=0;if(!crewOn())return;const now=performance.now(),dt=Math.min(500,now-crewLast);crewLast=now;crewStep(now,dt);G.dirty=true;if(!raf)G.quiet=true;requestAnimationFrame(()=>{const a=performance.now();setTimeout(()=>{crewMs=crewMs*.8+(performance.now()-a)*.2;crewLoop()})});frame()},crewGap())}
function crewStep(now,dt=100){G.f=(G.f||0)+1;if(G.cheer){G.cheer=false;snd('cheer');for(const m of G.crew||[])act(m,'cheer',2800)}jackStep(dt);for(const m of G.crew||[]){m.f++;m.k=(m.k||0)+dt/100;if(S.set.sound&&!m.path)workSnd(m,dt);if(m.pose==='under'&&!m.path&&m.k>JT[5]){m.pose='stand';m.until=now}
  if(m.path){let left=dt/1000;while(left>0&&m.path.length){const[u,v]=m.path[0],du=u-m.u,dv=v-m.v,d=Math.abs(du)+Math.abs(dv);if(d<=left){m.u=u;m.v=v;left-=d;m.path.shift();if(d>.001)m.face=faceTo(du,dv)}else{if(Math.abs(du)>.001){const s=Math.min(left,Math.abs(du));m.u+=Math.sign(du)*s;left-=s;m.face=faceTo(du,0)}else{m.v+=Math.sign(dv)*left;left=0;m.face=faceTo(0,dv)}}}if(!m.path.length)atJob(m,now)}
  else if(now>m.until)startJob(m,now)}}
/* the sound that fits what the mechanic is doing on this frame; pass: a moment in the lift job has just gone by */
const TOOL={bang:[8,5,'tap',.6],up:[24,9,'ratchet',.6],kneel:[24,5,'clink',.4],note:[30,8,'scribble',.6],mug:[28,0,'mug',.5]};
function workSnd(m,dt){const pass=t=>m.k>=t&&m.k-dt/100<t;if(m.pose==='under'){if(pass(.5))crewSnd('hum',1,true);else if(pass(JT[1])||pass(JT[3]))crewSnd('roll',1,true);else if(pass(JT[4]))crewSnd('down',1,true);else if(lying(m)&&m.f%22===1)crewSnd(m.f%44===1?'ratchet':'clink',.6)}
  else if(m.pose==='work'){if(m.f%24===9)crewSnd(String(m.job?.id).startsWith('arcade')?'arcade':m.f%48===9?'ratchet':'clink',.6)}else{const t=TOOL[m.pose];if(t&&m.f%t[0]===t[1])crewSnd(t[2],t[3])}}
const crewFrame=m=>!m.path&&m.pose==='under'&&!lying(m)?'kneel'+(m.f>>1)%2:m.path?m.pose+[0,1,2,3][(m.f>>1)%4]:m.pose+(m.pose==='mug'?(m.f%28>20?1:0):m.pose==='stand'?(m.f%16>12?1:0):m.pose==='bang'?(m.f%8>4?1:0):m.pose==='cheer'?((m.f+m.i)>>1)%2:(m.f>>2)%2);
/* little cartoon marks over a mechanic's head: 5 to 9 pixels wide */
const EMO={'!':['.yy.','yyyy','yyyy','yyyy','.yy.','....','.yy.','.yy.'],'?':['.www.','ww.ww','...ww','..ww.','..w..','.....','..w..'],hi:['w.w.w','w.w..','www.w','w.w.w','w.w.w'],note:['..www','..w.w','..w.w','www.w','ww.ww','...ww'],star:['...y...','...y...','yyyyyyy','.yyyyy.','..yyy..','.yy.yy.','.y...y.'],pow:['y..y..y','.y.y.y.','..www..','yywwwyy','..www..','.y.y.y.','y..y..y'],drop:['..b.','.bb.','bbbb','bbbb','.bb.']};
function drawEmo(x,m,d){if(!lively())return;const t=m.f-(m.t0||0),[a,b]=proj(d,m.u,m.v);let k='',dx=0,dy=m.i%3===2?-49:-44;
  if(m.path){if(m.carry&&m.f%30<8){k='drop';dx=9;dy=-42+(m.f%30>>1)}}
  else if(m.emo&&t<16){k=m.emo;dy-=Math.round(Math.abs(Math.sin(t/3))*4)+(m.pose==='cheer'?7:0);}
  else if(m.pose==='bang'){if(m.f%8>4){k='pow';const s=m.face==='isoF'||m.face==='rear'?1:-1;dx=s*18;dy=m.face.startsWith('iso')?-18:-30}}
  else if(m.pose==='dance'||m.pose==='mug'&&m.f%28<20){k='note';dx=Math.round(Math.sin(m.f/4)*3)+(m.i%2?9:-9);dy-=(m.f%20)>>2}
  else if(m.pose==='note'&&m.f%50<18)k='?';
  else if(m.pose==='up'&&m.f%36<9){k='drop';dx=11;dy=-44+(m.f%36>>1)}
  if(!k)return;const s=EMO[k],w=s[0].length,X=Math.round(a+dx-w/2),Y=Math.max(1,Math.round(b+dy-s.length/2)),C={w:'#fff',y:'#ffd84a',b:'#8fd4f5'};
  x.fillStyle='#17121f';s.forEach((r,j)=>[...r].forEach((p,i)=>p!=='.'&&x.fillRect(X+i-1,Y+j-1,3,3)));s.forEach((r,j)=>[...r].forEach((p,i)=>{if(p!=='.'){x.fillStyle=C[p];x.fillRect(X+i,Y+j,1,1)}}))}
/* where a mechanic goes in the back-to-front order of the vehicles */
function crewIndex(m,L){let at=0;L.forEach((p,i)=>{const f=p.fp;if((m.u>=f[1]-.02&&m.v>f[2]-.9)||(m.v>=f[3]-.02&&m.u>f[0]-.9))at=i+1});return at}
/* ---------- effects ---------- */
const PUFF={heat:['#ffffff','#dfe9ef'],smoke:['#4a4356','#6a6278'],tire:['#e8eef2','#b9cad3'],brake:['#ff7a6b','#7a6a80'],air:['#c9b890','#a08a64']};
function floorFx(x,p,d){const b=slotUV(p.slot),n=b.in?-1:1,at=(a,s=0)=>b.dir==='u'?proj(d,b.u+a*n,b.v+s):proj(d,b.u+s,b.v+a*n);for(const{k}of probs(p.v.id)){
  if(k==='oil'){const bk=isBike(bodyOf(p.v)),[a,c]=at(p.up?.5:bk?1.1:2.5),g=lively()?Math.min(3,((G.f||0)/40|0)%5):2;x.fillStyle='rgba(14,10,22,.72)';for(let j=-4;j<=4;j++){const w=Math.round(Math.sqrt(1-(j/4.6)**2)*(9+g));x.fillRect(Math.round(a)-w,Math.round(c)+j,w*2,1)}x.fillStyle='rgba(150,190,240,.75)';x.fillRect(Math.round(a)-5,Math.round(c)-2,5,1);x.fillRect(Math.round(a)-7,Math.round(c)-1,2,1);x.fillStyle='rgba(200,130,210,.6)';x.fillRect(Math.round(a)+1,Math.round(c)+2,5,1)}
  if(k==='chain'||k==='gear'){const[a,c]=at(isBike(bodyOf(p.v))?.2:1.6,isBike(bodyOf(p.v))?.7:1.25),s=sign(k);x.drawImage(s,Math.round(a)-5,Math.round(c)-6)}
  if(k==='stop'){const[a,c]=at(isBike(bodyOf(p.v))?1.45:2.75),i=IMG['prop/cones'];x.drawImage(i,Math.round(a-i.width/2),Math.round(c)-PROP_OY.cones)}}}
function airFx(x,p,d){if(gfx()!=='full')return;const b=slotUV(p.slot),bk=isBike(bodyOf(p.v)),L=bk?.85:2,n=b.in?-1:1,t=lively()?G.f||0:6,h=(p.up||0)+Math.round(p.jk||0),pt=(a,s,z)=>{const q=b.dir==='u'?proj(d,b.u+a*n,b.v+s,z):proj(d,b.u+s,b.v+a*n,z);return[Math.round(q[0]),Math.round(q[1]-h)]};
  probs(p.v.id).slice(0,3).forEach(({k},i)=>{const T=t+i*7;
   if(PUFF[k]){const o=k==='heat'?pt(L*.8,0,.95):k==='smoke'?pt(-L*1.05,.3,.35):k==='air'?pt(L*.6,0,.9):pt(L*.62,bk?0:.95,.3);for(let j=0;j<4;j++){const q=(T+j*7)%28;if(q>23)continue;const r=1+(q>>3),dx=Math.round(Math.sin((q+j*5)/4)*2);x.globalAlpha=q>16?.45:.85;x.fillStyle=PUFF[k][j%2];const X=o[0]+dx+(k==='tire'||k==='brake'?q>>1:0),Y=o[1]-(k==='tire'?q>>2:q);x.fillRect(X-r,Y-r+1,r*2+1,r*2-1);x.fillRect(X-r+1,Y-r,r*2-1,r*2+1)}x.globalAlpha=1}
   else if(k==='oil'){const o=pt(p.up?.5:bk?1:2.2,0,.25),q=T%12,H=h+6;if(q<8){x.fillStyle='#17121f';x.fillRect(o[0],o[1]+Math.round(q/8*H),2,3)}}
   else if(k==='battery'){if(T%14<5){const o=pt(L*.6,0,1.15);x.fillStyle=T%2?'#fff6b0':'#ecc02c';for(const[a,c,w]of[[2,-10,2],[1,-8,2],[0,-6,4],[2,-4,2],[1,-2,2],[0,0,1]])x.fillRect(o[0]+a,o[1]+c,w,2)}}
   else if(k==='spark'){const o=pt(L*.7,0,.95);x.fillStyle='#ffd84a';for(let j=0;j<6;j++){const q=(T*2+j*3)%12;x.fillRect(o[0]+Math.round((j-2.5)*q*.5),o[1]-Math.round(q*1.4-q*q*.12),q<5?2:1,1)}}
   else if(k==='noise'){const o=pt(L*.9,0,.7),q=(T>>1)%4;x.fillStyle='#d8303c';for(let j=1;j<=q;j++){const r=j*3;for(let a=-r;a<=r;a++)x.fillRect(o[0]+(b.dir==='u'?-1:1)*(4+r-Math.round(Math.abs(a)*.4)),o[1]+a,1,1)}}
   else if(k==='light'){if(T%10<5)for(const s of bk?[0]:[-.6,.6]){const o=pt(L*1.08,s,.62);x.fillStyle='rgba(255,236,140,.45)';x.fillRect(o[0]-4,o[1]-2,9,5);x.fillRect(o[0]-2,o[1]-4,5,9);x.fillStyle='#fffbe0';x.fillRect(o[0]-1,o[1]-1,3,3)}}
   else if(k==='idle'||k==='store'){const o=pt(0,0,bk?1.2:1.5);x.fillStyle=isDark()?'#a9c4ff':'#3450a4';for(let j=0;j<3;j++){const q=(T+j*14)%42,s=2+(q>>4),X=o[0]+6+Math.round(Math.sin(q/6)*2)+(q>>2),Y=o[1]-q*.6|0;if(q>38)continue;x.fillRect(X,Y,s+2,1);x.fillRect(X,Y+s+1,s+2,1);for(let a=0;a<s;a++)x.fillRect(X+s-a,Y+1+a,1,1)}}
   else if(k==='cabin'){const o=pt(-L*.1,0,1.5);x.fillStyle='#cfeaf7';for(let j=0;j<5;j++){const q=(T+j*6)%24;x.fillRect(o[0]+(j-2)*5+Math.round(Math.sin(q/4)),o[1]-10+q,2,2)}} })}
/* signs above the roof: red ring = act now, amber ring = coming up */
function drawSigns(x,p,d){const P=probs(p.v.id);if(!P.length||S.set.labels==='hidden'||(ui.sel&&ui.sel!==p.v.id))return;const L=P.slice(0,3),w=17,s=spriteOf(p).box,bob=lively()?[0,1,1,0][((G.f||0)>>2)%4]:0,X=p.px+s[0]+(s[2]>>1)-(L.length*w>>1),Y=Math.max(1,p.py+s[1]-20-bob);
  L.forEach(({k,lv},i)=>{const a=X+i*w;x.fillStyle=lv?'#d08a12':'#c0202e';x.fillRect(a+1,Y,15,17);x.fillRect(a,Y+1,17,15);x.fillStyle='#fdfbf4';x.fillRect(a+2,Y+1,13,15);x.fillRect(a+1,Y+2,15,13);x.drawImage(sign(k),a+3,Y+3)});
  x.fillStyle=L[0].lv?'#d08a12':'#c0202e';const m=X+(L.length*w>>1);x.fillRect(m-2,Y+17,5,1);x.fillRect(m-1,Y+18,3,1);x.fillRect(m,Y+19,1,1)}
