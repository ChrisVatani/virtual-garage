/* ---------- sound ---------- all of it is synthesized here: no audio files, no downloads. Off until switched on. */
let AC,FX;
const rnd=(a,b=0)=>{let x=(a*374761393+b*668265263)|0;x=Math.imul(x^x>>>13,1274126177);return((x^x>>>16)>>>0)/4294967296};
const audio=()=>{if(!AC){AC=new(window.AudioContext||window.webkitAudioContext)();FX=fxBus(AC)}if(AC.state==='suspended')AC.resume().catch(()=>{});return AC};
/* every effect goes through one soft low-pass, so nothing is sharp */
function fxBus(ac){const f=ac.createBiquadFilter(),g=ac.createGain();f.type='lowpass';f.frequency.value=3200;g.gain.value=1.1;f.connect(g).connect(ac.destination);return f}
function blip(ac,out,t,f,len,{type='triangle',vol=.05,to=f,atk=.006,cut=0}={}){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(to!==f)o.frequency.exponentialRampToValueAtTime(to,t+len);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+atk);g.gain.exponentialRampToValueAtTime(.0002,t+len);let e=o;if(cut){const q=ac.createBiquadFilter();q.type='lowpass';q.frequency.value=cut;e.connect(q);e=q}e.connect(g).connect(out);o.start(t);o.stop(t+len+.03)}
function hiss(ac,out,t,len,vol,f,q=.8,type='bandpass'){if(!ac.nz){const b=ac.nz=ac.createBuffer(1,ac.sampleRate,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=rnd(i,7)*2-1}const s=ac.createBufferSource(),p=ac.createBiquadFilter(),g=ac.createGain();s.buffer=ac.nz;p.type=type;p.frequency.value=f;p.Q.value=q;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+Math.min(.02,len/4));g.gain.exponentialRampToValueAtTime(.0002,t+len);s.connect(p).connect(g).connect(out);s.start(t,rnd(t*1000|0)*.5,len+.02)}
const FXS={
 tick:(a,o,t)=>blip(a,o,t,880,.05,{vol:.022,to:760}), save:(a,o,t)=>{blip(a,o,t,660,.12);blip(a,o,t+.07,990,.2)}, undo:(a,o,t)=>{blip(a,o,t,620,.1);blip(a,o,t+.07,415,.18)},
 bad:(a,o,t)=>blip(a,o,t,190,.24,{vol:.08,to:130}), hi:(a,o,t)=>{blip(a,o,t,520,.09,{vol:.05,to:780});blip(a,o,t+.09,780,.14,{vol:.05,to:1040})},
 door:(a,o,t)=>{for(let i=0;i<9;i++){blip(a,o,t+i*.075,92+i%2*12,.07,{vol:.05});hiss(a,o,t+i*.075,.05,.02,900)}blip(a,o,t+.72,120,.25,{vol:.09,to:62})},
 badge:(a,o,t)=>[523,659,784,1047].forEach((f,i)=>blip(a,o,t+i*.1,f,.3,{vol:.04})), fanfare:(a,o,t)=>[[0,392,.14],[.15,523,.14],[.3,659,.14],[.45,784,.34],[.82,659,.14],[.98,784,.9],[.98,523,.9],[.98,1047,.9]].forEach(([d,f,l])=>blip(a,o,t+d,f,l,{vol:.034})), cheer:(a,o,t)=>[392,523,659,784].forEach((f,i)=>blip(a,o,t+i*.08,f,.22,{vol:.035})),
 clink:(a,o,t)=>{blip(a,o,t,1870,.09,{vol:.025,type:'sine'});blip(a,o,t+.01,2640,.06,{vol:.014,type:'sine'})}, tap:(a,o,t)=>{blip(a,o,t,240,.07,{vol:.035,to:150});hiss(a,o,t,.03,.018,1900)},
 ratchet:(a,o,t)=>{for(let i=0;i<6;i++){hiss(a,o,t+i*.055,.022,0.072,2300,2.5);blip(a,o,t+i*.055,1250,.02,{vol:0.014,type:'sine'})}}, roll:(a,o,t)=>{hiss(a,o,t,.8,0.078,420,.7);for(let i=0;i<5;i++)blip(a,o,t+.05+i*.14,120,.04,{vol:0.036,to:90})},
 scribble:(a,o,t)=>[0,.11,.19,.33,.42].forEach((d,i)=>hiss(a,o,t+d,.07,0.042+.012*(i%2),2700,1.6)), mug:(a,o,t)=>{blip(a,o,t,1150,.10,{vol:.018,type:'sine'});blip(a,o,t,310,.08,{vol:.03})}, crate:(a,o,t)=>{blip(a,o,t,130,.13,{vol:.055,to:75});hiss(a,o,t,.05,.016,800)},
 arcade:(a,o,t)=>[660,880,740,1100].forEach((f,i)=>blip(a,o,t+i*.09,f,.06,{type:'square',vol:0.024,cut:1600})), hum:(a,o,t)=>{blip(a,o,t,82,1.3,{vol:.05,to:104,atk:.25});hiss(a,o,t,1.3,.01,380)}, lift:(a,o,t)=>{blip(a,o,t,70,1.1,{vol:.05,to:98,atk:.2});hiss(a,o,t,1.1,.012,500)}, down:(a,o,t)=>hiss(a,o,t,.7,0.053,1300,.6)};
function snd(n){if(!S.set.sound||document.hidden)return;try{const a=audio();FXS[n](a,FX,a.currentTime+.01)}catch{}}
/* workshop noises: at most one every 1.6 seconds however many mechanics there are */
let amb=0;function crewSnd(n,chance=1,now=false){if(!S.set.sound||!now&&performance.now()<amb||Math.random()>chance)return;amb=performance.now()+1600;snd(n)}
/* ---------- background music ---------- slow, soft arcade tune. composeBar is pure: the same bar number always gives the same notes. */
const BPM=74,STEP=60/BPM/4,CH=[[41,57,60,64,67],[40,55,59,62,67],[38,53,57,60,64],[36,52,55,59,64],[41,57,60,64,69],[43,55,59,62,64],[45,57,60,64,67],[45,55,60,64,67]],PENTA=[72,74,76,79,81,84],hz=n=>440*2**((n-69)/12);
const PAT=[[0,3,6,10,13],[0,3,6,8,11,14],[2,5,8,11,14],[0,4,7,10,12]];
function composeBar(n){const E=[],c=CH[n%8],part=(n>>3)%4,add=(k,s,m,l,v)=>E.push({k,s:s+(s%2?.14:0),m,l,v});
  for(const m of c.slice(1))add('pad',0,m,17,.015);
  add('bass',0,c[0],5,.13);if(part)add('bass',rnd(n,1)<.5?10:8,c[0]+(rnd(n,2)<.3?7:0),4,.09);
  PAT[Math.floor(rnd(n>>1,3)*4)].forEach((s,i)=>{if(rnd(n,10+i)<.84)add('arp',s,c[1+(i*(rnd(n>>2,4)<.5?1:3))%4]+12,2.4,.058-.014*(i%2))});
  if(part>=2&&n%2===0)for(let i=0,s=rnd(n,30)<.5?2:4,p=Math.floor(rnd(n,31)*6);i<4&&s<15;i++){add('lead',s,PENTA[p],3+rnd(n,40+i)*3,.060);s+=[2,3,4,6][Math.floor(rnd(n,50+i)*4)];p=Math.max(0,Math.min(5,p+[-2,-1,1,1][Math.floor(rnd(n,60+i)*4)]))}
  if(part!==0&&n%32<31){add('kick',0,0,2,.13);add('kick',rnd(n,5)<.4?7:10,0,2,.08);add('snap',4,0,1,.020);add('snap',12,0,1,.022);for(let s=2;s<16;s+=4)add('hat',s,0,.5,.009)}
  return E}
function musicBus(ac){const inn=ac.createGain(),low=ac.createBiquadFilter(),dl=ac.createDelay(1),fb=ac.createGain(),wet=ac.createGain(),out=ac.createGain();low.type='lowpass';low.frequency.value=2600;dl.delayTime.value=STEP*3;fb.gain.value=.34;wet.gain.value=.3;inn.connect(low).connect(out);inn.connect(dl);dl.connect(fb).connect(dl);dl.connect(wet).connect(low);out.connect(ac.destination);return{inn,low,out}}
function playNote(ac,B,t,{k,m,l,v}){const f=hz(m),len=l*STEP;if(k==='pad'){for(const d of[-1.5,1.5]){const o=ac.createOscillator(),g=ac.createGain(),q=ac.createBiquadFilter();o.type='triangle';o.frequency.value=f;o.detune.value=d*3;q.type='lowpass';q.frequency.value=850;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v/1.6,t+.7);g.gain.setValueAtTime(v/1.6,t+len-.8);g.gain.linearRampToValueAtTime(0,t+len+.3);o.connect(q).connect(g).connect(B.low);o.start(t);o.stop(t+len+.35)}}
  else if(k==='bass')blip(ac,B.low,t,f,len,{vol:v,atk:.02,type:'triangle',cut:420});else if(k==='arp')blip(ac,B.inn,t,f,len,{type:'square',vol:v,cut:1300});else if(k==='lead')blip(ac,B.inn,t,f,len,{vol:v,atk:.03});
  else if(k==='kick')blip(ac,B.low,t,105,.2,{vol:v,to:46,type:'sine'});else if(k==='snap')hiss(ac,B.low,t,.09,v,1700,.9);else hiss(ac,B.low,t,.035,v,7000,.7,'highpass')}
const LOUD={soft:.8,more:1.5},MU={bar:0,at:0,t:0,on:false};
const musicWanted=()=>!!LOUD[S.set.music]&&!document.hidden;
function musicTick(){const a=AC;if(!MU.on||a.state!=='running')return;if(MU.at<a.currentTime)MU.at=a.currentTime+.12;while(MU.at<a.currentTime+2.4){for(const e of composeBar(MU.bar))playNote(a,MU.B,MU.at+e.s*STEP,e);MU.at+=16*STEP;MU.bar=(MU.bar+1)%64}}
/* starts, stops or changes the level to match the settings; always fades */
function musicSync(){const want=musicWanted();if(!want&&!MU.on)return;try{if(want){if(!navigator.userActivation||navigator.userActivation.hasBeenActive){const a=audio();if(!MU.on){MU.on=true;MU.at=0;MU.B=musicBus(a);MU.B.out.gain.value=0;clearInterval(MU.t);MU.t=setInterval(musicTick,400);a.onstatechange=musicTick;musicTick()}fadeTo(LOUD[S.set.music],1.6)}}else{MU.on=false;clearInterval(MU.t);const B=MU.B;fadeTo(0,.6);setTimeout(()=>B.out.disconnect(),900)}}catch{}}
function fadeTo(v,s){const g=MU.B.out.gain,t=AC.currentTime;g.cancelScheduledValues(t);g.setValueAtTime(g.value,t);g.linearRampToValueAtTime(v,t+s)}
/* browsers allow sound only after a tap or a key press */
for(const e of['pointerup','keydown'])addEventListener(e,()=>{if(typeof db!=='undefined'&&db&&LOUD[S.set.music]&&(!MU.on||AC.state!=='running'))musicSync()},true);
const soundOn=()=>!!(S.set.sound||LOUD[S.set.music]);
function renderSound(){const b=$('#snb');if(!b)return;const on=soundOn();b.innerHTML=ic(on?'snd':'sndoff');b.title=on?'Turn sound off':'Turn on sound and music';b.setAttribute('aria-label',b.title)}
async function toggleSound(){const on=soundOn(),w=S.set.soundWas||{sound:true,music:'soft'};if(!on)try{audio()}catch{}await saveSet(on?{sound:false,music:'',soundWas:{sound:!!S.set.sound,music:S.set.music||''}}:{...w});renderSound();musicSync();if(!on)snd('hi')}
