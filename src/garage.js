/* ---------- sprites ---------- */
const IMG={},SPR={},PROP_OY={cabinet:48,bench:70,peg:76,shelf:60,drums:28,poster:56,tires:32,wheels:72,compressor:28,jack:20,vending:64,arcade:60,sofa:40,coffee:44,engine:44,changer:48,washer:48,welder:48,crane:64,plant:44,exting:44,clock:48,neon:64,trophy:56,flag:60,poster2:56,blueprint:60,window:60,mop:44,cat:12,cat1:12,cones:16,post_l:68,post_r:68,table:48,low:48,lounge:48,ltable:20,vitrine:60,planter:60,art1:64,art2:60,sculpt:40,flamp:60,bow:20,bowg:20,lbench:66,lcab:64,lbar:58,rbench:62,crates:44,jerry:30,boards:50,rtires:32,rocks:22,cactus:46,pine:88,tree:72,bush:20,fire:26,tent:46,grill:34,picnic:28,logs:22,lpost:64,server:60,robarm:48,charger:52,holo:40,wscreen:64,printer:52,tbench:62,slicks:42,tscreen:64,pitwall:72,fuelrig:50,slights:68,helmets:62,column:128,stair:116,chand:84,fountain:50,piano:54,statue:60,vase:38};
const mkc=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
async function loadArt(){await Promise.all(Object.entries(ASSETS).map(([k,s])=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>{IMG[k]=i;ok()};i.onerror=()=>no(Error('art '+k));i.src=s})))}
function sprite(art,view,hex,rim){ const k=art+view+hex+(rim||''); if(SPR[k])return SPR[k];
  if(view==='isoF'||view==='rearF'){const o=sprite(art,view.slice(0,-1),hex,rim),c=mkc(o.width,o.height),x=c.getContext('2d',{willReadFrequently:true});x.setTransform(-1,0,0,1,c.width,0);x.drawImage(o,0,0);x.setTransform(1,0,0,1,0,0);c.al=new Uint8Array(o.al.length);for(let y=0;y<c.height;y++)for(let q=0;q<c.width;q++)c.al[y*c.width+q]=o.al[y*c.width+c.width-1-q];c.box=[c.width-o.box[0]-o.box[2],...o.box.slice(1)];return SPR[k]=c}
  const b=IMG[`${art}/${view}_base`],p=IMG[`${art}/${view}_paint`],c=mkc(b.width,b.height),x=c.getContext('2d',{willReadFrequently:true});
  x.drawImage(p,0,0); const d=x.getImageData(0,0,c.width,c.height),a=d.data,r=paintRamp(hex);
  for(let i=0;i<a.length;i+=4) if(a[i+3]){const s=r[Math.round(a[i]/36)];a[i]=s[0];a[i+1]=s[1];a[i+2]=s[2]}
  x.putImageData(d,0,0); x.drawImage(b,0,0);
  if(rim){const g=mkc(c.width,c.height),y=g.getContext('2d',{willReadFrequently:true});y.drawImage(IMG[`${art}/${view}_rim`],0,0);const e=y.getImageData(0,0,c.width,c.height),f=e.data,q=paintRamp(rim);for(let i=0;i<f.length;i+=4)if(f[i+3]){const s=q[Math.round(f[i]/36)];f[i]=s[0];f[i+1]=s[1];f[i+2]=s[2]}y.putImageData(e,0,0);x.drawImage(g,0,0)}
  const m=x.getImageData(0,0,c.width,c.height).data; let x0=1e9,x1=0,y0=1e9,y1=0; const al=new Uint8Array(c.width*c.height);
  for(let y=0;y<c.height;y++)for(let q=0;q<c.width;q++) if(m[(y*c.width+q)*4+3]){al[y*c.width+q]=1;x0=Math.min(x0,q);x1=Math.max(x1,q);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  c.box=[x0,y0,x1-x0+1,y1-y0+1]; c.al=al; const ks=Object.keys(SPR); if(ks.length>520) delete SPR[ks[0]]; return SPR[k]=c }
/* paints every <canvas class="spr"> under root: cropped, whole-number scale */
function paintSprites(root){ for(const el of root.querySelectorAll('canvas.spr')){ const{art,color,rim,view,w,h,s}=el.dataset,im=sprite(art,view||'iso',color,rim),[x,y,bw,bh]=im.box,W=+w,H=+h,k=+s||1;
  el.width=W;el.height=H;el.style.width=W*k+'px';el.style.height=H*k+'px';el.getContext('2d').drawImage(im,x,y,bw,bh,Math.round((W-bw)/2),view==='side'?H-bh-2:Math.round((H-bh)/2),bw,bh)}}
/* ---------- isometric workshop ---------- u: from back wall to the front, v: along the back wall, z: up (metres) */
const K=.04,A7=.70711,A3=.35355,A8=.86603,COLS=5,U0=1.5,V0=1;let WH=3.2; // wall height: the dream palace is taller
const DG=['111101101101111','010110010010111','111001111100111','111001111001111','101101111001001','111100111001111','111100111101111','111001001001001','111101111101111','111101111001111'];
const LET=['010101111101101','110101110101110','011100100100011','110101101101110','111100110100111','111100110100100','011100101101011','101101111101101'];
const G={cam:{x:0,y:0,z:2},anim:null,rows:1,door:0,doorT:0,hover:null,drag:null,arrive:null,view:null,dirty:true};
/* Where the bays are. 'face' is the standard. 'walls': noses out along the back wall and the left wall, a driving lane between, islands of four once both walls are full.
   Bays are only ever added at the end of the list, so a parked vehicle keeps its place when the room grows. 'rows': the tight block of rows.
   'face': one row of five first, then the row facing it, then longer rows and more pairs, noses to a shared lane, so the next pair stands back to back with the last. 'back': free-standing pairs, tails together, a lane all round.
   'court': four sides, all noses to the middle (up to 32 bays; more use 'face'). Its bays spread out as it grows; the other formats never move a bay. */
const STYLES={walls:'Along the walls',face:'Face to face',back:'Back to back',court:'Courtyard',rows:'Tight rows'};
function plan(need,bike,style){
  const w=bike?1.9:3,dp=bike?3.4:5.4,B=[],back=n=>{for(let i=B.filter(b=>b.wall==='b').length;i<n;i++)B.push({u:U0+dp/2,v:V0+i*w+w/2,dir:'u',wall:'b'})};
  if(style==='rows'){const n=need<=5?1:need<=10?2:need<=20?4:need<=40?8:Math.ceil(need/10)*2;for(let i=0;i<n*COLS;i++)B.push({u:U0+Math.floor(i/COLS)*5.4+2.7,v:V0+(i%COLS)*3+1.5,dir:'u'});return{B,w:3,dp:5.4,U:U0+n*5.4+1,V:V0+COLS*3+.8,door:1.9,n:B.length}}
  if(style==='court'&&need<=32){const n=Math.max(2,Math.ceil(need/4)),s=U0+dp+.6,e=s+n*w+.6+dp/2,at=i=>s+(i+.5)*w; for(let i=0;i<n;i++)B.push({u:U0+dp/2,v:at(i),dir:'u'},{u:e,v:at(i),dir:'u',in:1},{u:at(i),v:1.5+dp/2,dir:'v'},{u:at(i),v:e,dir:'v',in:1}); return{B,w,dp,U:e+dp/2+1,V:e+dp/2+1,door:2.6,n:B.length} }
  if(style==='face'&&need<=5)style='walls'; // one row, one way
  if(style==='face'||style==='back'||style==='court'){ const bk=style==='back',lane=bike?4:6,v0=V0+(bk?1.2:0),u0=bk?bike?4.6:5.6:U0,step=2*dp+lane+.3,N=16; let n=Math.max(8,need+need%2); if(n>N&&n%N&&n%N<8)n+=8-n%N; if(!bk)n=n<=10?10:n<=N?n:Math.ceil(n/8)*8;
    for(let i=0;i<n;i++){const k=Math.floor(i/N),j=i%N,[c,far]=bk||!k&&j>9?[j>>1,j%2]:k?[j%8,j>>3]:[j%5,j<5?0:1],v=v0+(c+.5)*w,a=u0+k*step; B.push(bk?{u:a+(far?.5:1.5)*dp+(far?0:.3),v,c,dir:'u',in:far}:{u:a+(far?1.5*dp+lane:.5*dp),v,c,dir:'u',in:far})}
    return{B,w,dp,U:Math.max(...B.map(b=>b.u))+dp/2+(bk?bike?2.6:3.6:1),V:v0+Math.max(...B.map(b=>b.c+1))*w+(bk?2:.8),door:bk?2.1:U0+dp+(lane-3.3)/2,n,step,lanes:bk?[]:[...new Set(B.map(b=>+(b.u-(b.in?dp+lane:0)+dp/2+lane/2).toFixed(2)))].filter(u=>B.some(b=>b.u>u))} }
  back(5); if(need<=5)return{B,w,dp,U:U0+dp+1,V:V0+5*w+.8,door:1.9,n:5};
  const door=U0+dp+.5,l0=door+3.6; let ln=0,k=0; const left=n=>{while(ln<n)B.push({u:l0+ln++*w+w/2,v:1.5+dp/2,dir:'v',wall:'l'})};
  left(3); for(let b=6;b<9&&B.length<need;b++){back(b);left(b-2)}
  const cols=B.filter(b=>b.wall==='b').length; while(B.length<need){if(k)left(ln+3);const u=l0+1.5+k++*(dp+(bike?3:5));for(let i=0;i<4;i++)B.push({u:u+dp/2,v:1.5+dp+(bike?2.6:4.2)+i*w+w/2,dir:'u'})}
  return{B,w,dp,U:Math.max(...B.map(b=>b.u+(b.dir==='u'?dp:w)/2))+1,V:Math.max(V0+cols*w,...B.map(b=>b.v+(b.dir==='u'?w:dp)/2))+.8,door,n:B.length} }
const styleNow=()=>STYLES[S.set.layout]?S.set.layout:'face';
const slotUV=s=>G.plan.B[s]||G.plan.B[0];
function dims(){const{U,V}=G.plan;return{U,V,W:Math.ceil((U+V)*A7/K)+24,H:Math.ceil((U+V)*A3/K+WH*A8/K)+30,ox:Math.ceil(U*A7/K)+12,oy:Math.ceil(WH*A8/K)+12}}
const proj=(d,u,v,z=0)=>[d.ox+A7*(v-u)/K,d.oy+(A3*(u+v)-A8*z)/K];
const hash=(a,b)=>{let h=(a*374761393+b*668265263)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967296};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const PAL=Object.fromEntries(Object.entries({w1:'#b9cad3',w1d:'#94a8b4',w1l:'#dbe7eb',w2:'#96a9b6',w2d:'#74889a',w2l:'#b7c8d1',b1:'#4a70cc',b1d:'#3450a4',b2:'#34509c',b2d:'#283c7c',cap:'#d5e1e6',capd:'#a9bac5',out:'#3a2b3d',out2:'#2c2030',f:'#66586f',f2:'#6b5d74',fs:'#82748a',fd:'#4c4055',y:'#ecd23f',yd:'#b89f33',lamp:'#fff6d8',dr:'#a8b7c1',drd:'#7d8e9b',sky:'#a9d3ea',sky2:'#cfe8f3',r1:'#c8473f',r1d:'#8f2c33',n1:'#4d9a63',n1d:'#2f6b46',o1:'#dd9a2e',o1d:'#a86c1c',nsky:'#1b2147',star:'#cfd8ff',gr:'#7d8a63'}).map(([k,v])=>[k,rgb(v)]));
/* fl: on the left wall, so the picture is mirrored. These were drawn for the left wall already. */
const NOFLIP=new Set(['wheels','compressor','jack']),WALLP=new Set(['wscreen','tscreen','slights','helmets','art1','art2','window','flag','poster2','blueprint','trophy','poster','neon','clock','exting','peg']);
function drawProp(x,d,n,u,v,fl){const i=IMG['prop/'+n],[sx,sy]=proj(d,u,v),X=Math.round(sx-i.width/2),Y=Math.round(sy-(PROP_OY[n]??PROP_OY.low));if(fl&&!NOFLIP.has(n)){x.save();x.translate(X+i.width,Y);x.scale(-1,1);x.drawImage(i,0,0);x.restore()}else x.drawImage(i,X,Y)}
const GLOWP=new Set(['neon','arcade','vending','fire','lpost','flamp','holo','wscreen','tbench','server','tscreen','pitwall','slights','crates']);
/* paint and wear on the floor: lane arrows, a rug in the lounge, tire marks, stains */
function floorPaint(x,d,T){const{U,V,lanes=[],w}=G.plan,S_=K*.9,px=(u,v)=>{const[a,b]=proj(d,u,v);x.fillRect(Math.round(a),Math.round(b),1,1)};
  const area=(u0,u1,v0,v1,f)=>{for(let u=u0;u<u1;u+=S_)for(let v=v0;v<v1;v+=S_){const c=f(u-u0,v-v0);if(c){x.fillStyle=c;px(u,v)}}};
  if(!T||T.arrow)for(const l of lanes)for(let v=3.2,i=0;v<V-3;v+=6.2,i++){const s=(lanes.indexOf(l)%2)?-1:1;area(l-.6,l+.6,v,v+2.2,(a,b)=>{const q=s>0?b:2.2-b,c=Math.abs(a-.6);return(q<1.3?c<.13:c<(2.2-q)*.62)?T?T.arrow:'#8f8298':0})}
  if(T)return;
  if(V>20)area(.35,2.0,15.9,18.9,(a,b)=>{const e=Math.min(a,1.65-a,b,3-b);return e<.1?'#d5e1e6':e<.2?'#3450a4':Math.floor(b/.3)%2?'#8f2c33':'#a63a3f'});
  const n=Math.min(26,Math.round(U*V/34));for(let i=0;i<n;i++){const cu=2+hash(i,7)*(U-4),cv=2+hash(i,11)*(V-4),r=.18+hash(i,13)*.3;if(i%4===3){area(cu,cu+.12,cv,cv+1.5+r*4,(a,b)=>hash(b*30|0,i)>.35?'#5b4d64':0);area(cu+1.2,cu+1.32,cv,cv+1.5+r*4,(a,b)=>hash(b*30|0,i+9)>.35?'#5b4d64':0)}else area(cu-r,cu+r,cv-r,cv+r,(a,b)=>Math.hypot(a-r,b-r)<r*(.7+.3*Math.sin(Math.atan2(a-r,b-r)*3+i))?'#5b4d64':0)}}
/* wall caps, walls, floor and front edge of any room; wall(along,height,left) and floor(u,v) return a palette name, or nothing where you look straight through, or a ready color.
   L.open: no solid walls, only a fence this high. Returns where the L.glow colors are, so they keep shining at night. */
function roomPixels(x,d,pal,wall,floor,L){const{U,V}=d,T=.24,G_=new Set(L?.glow),gl=[],im=x.createImageData(d.W,d.H),o=im.data;
  for(let py=0;py<d.H;py++)for(let px=0;px<d.W;px++){ const X=(px+.5-d.ox)*K/A7,Y=(py+.5-d.oy)*K; let k=null,z,a;
    // wall caps, then wall ends, walls, floor, front skirt
    const s2=(Y+A8*WH)/A3,cu=(s2-X)/2,cv=(s2+X)/2;
    if(!L?.open)if((cu>-T&&cu<=0&&cv>-T&&cv<=V)||(cv>-T&&cv<=0&&cu>-T&&cu<=U)) k=(cu<-T+.07||cv<-T+.07)?'capd':'cap';
    if(!k){ const WH_=L?.open||WH,eu=V-X; if(eu>-T&&eu<=0){z=(A3*(eu+V)-Y)/A8; if(z>-.35&&z<WH_)k='out2'} const ev=X+U; if(!k&&ev>-T&&ev<=0){z=(A3*(ev+U)-Y)/A8;if(z>-.35&&z<WH_)k='out'} }
    if(!k){ if(X>=0&&X<=V){z=(A3*X-Y)/A8;if(z>=0&&z<=WH)k=wall(X,z,false)} else if(X<0&&-X<=U){z=(-A3*X-Y)/A8;if(z>=0&&z<=WH)k=wall(-X,z,true)} }
    if(!k){ const s=Y/A3,u=(s-X)/2,v=(s+X)/2; if(u>=0&&u<=U&&v>=0&&v<=V) k=floor(u,v); }
    if(!k){ const v=X+U; if(v>=0&&v<=V){z=(A3*(U+v)-Y)/A8;if(z<0&&z>-.35)k=z>-.05?'fs':'out'} const u=V-X; if(!k&&u>=0&&u<=U){z=(A3*(V+u)-Y)/A8;if(z<0&&z>-.35)k=z>-.05?'fs':'out2'} }
    if(k){const q=(py*d.W+px)*4,p=k.map?k:pal[k];if(L&&G_.has(k))gl.push(q);o[q]=p[0];o[q+1]=p[1];o[q+2]=p[2];o[q+3]=255} }
  x.putImageData(im,0,0);return gl}
function buildStatic(look){
  if(G.dream)return buildPalace();
  const lk=look||lookOf(curRoom()),T=LOOK[lk];
  const d=dims(),c=mkc(d.W,d.H),x=c.getContext('2d'),dark=isDark(),{U,V}=d,{B,w:BW,dp:RD,door:du,lanes=[]}=G.plan,near=new Map,cx={U,V,du,N:dark,dw:Math.max(...B.map(b=>b.v)),lane:u=>lanes.find(l=>Math.abs(l-u)<3)||0};
  B.forEach((b,i)=>{const p=(b.dir==='u'?RD:BW)/2+.06,q=(b.dir==='u'?BW:RD)/2+.06;for(let y=Math.floor(b.u-p);y<=b.u+p;y++)for(let z=Math.floor(b.v-q);z<=b.v+q;z++){const k=y*999+z;near.has(k)?near.get(k).push(i):near.set(k,[i])}});
  const ZL=G.plan.step||16,ZONE=[['b2','b2d'],['r1','r1d'],['n1','n1d'],['o1','o1d']],multi=U-U0>ZL+4;
  const wall0=(a,z,left)=>{ const zc=left?ZONE[Math.floor(Math.max(0,a-U0)/ZL)%4]:0;const N=left?['w2','w2d','w2l',zc[0],zc[1]]:['w1','w1d','w1l','b1','b1d'];
    if(z>WH-.12) return N[2]; if(z>WH-.34) return ((a%.45)<.12&&z>WH-.26&&z<WH-.18)?'out':N[2]; if(z>WH-.40) return N[1];
    if(left){ const q=a-du; if(q>-.12&&q<3.42&&z<2.72){ if(q<0||q>3.3||z>2.6) return 'yd'; const op=2.6*G.door; if(z<op){ if(z<.35+.25*Math.sin(q*3))return dark?'b2d':'gr'; return dark?(hash(q*60|0,z*60|0)>.985?'star':'nsky'):(z>1.5?'sky':'sky2') } return ((z-op)%.32)<.05?'drd':((z-op)%.32)>.27?'cap':'dr' } }
    if(!left&&z>2.62&&z<2.74&&(a%3)>1.0&&(a%3)<2.8&&a<V-.3) return 'lamp';
    if(left&&multi&&a>U0){const q=(a-U0)%ZL-1.1,g=Math.floor((a-U0)/ZL)%26,i=Math.floor((1.32-q)/.26),j=Math.floor((2.4-z)/.26);if(i>=0&&i<3&&j>=0&&j<5&&LET[g%LET.length][j*3+i]==='1')return zc[1]}
    const m=a%1.2; if(z<.9){ if(z>.84)return N[2]; return m<.05?N[4]:((m>.10&&m<.17&&(z%.3)<.05)?N[1]:N[3]) }
    if(m<.05) return N[1]; if(m<.10) return N[2]; if(((m>.18&&m<.23)||(m>1.10&&m<1.16))&&(z%.32)<.05) return left?'w2l':'w1l'; if(z<1.0) return N[1]; return N[0] };
  const wall=!T?wall0:T.open?(a,z,l)=>T.wall(a,z,l,cx):(a,z,l)=>{const q=a-du;if(l&&q>-.12&&q<3.42&&z<2.72){if(q<0||q>3.3||z>2.6)return'yd';const op=2.6*G.door;return z<op?T.out(q,z,dark):((z-op)%.32)<.05?'drd':((z-op)%.32)>.27?'cap':'dr'}return T.wall(a,z,l,cx)};
  const floor=(u,v)=>{ const iu=Math.floor(u/K),iv=Math.floor(v/K);
    for(const i of near.get(Math.floor(u)*999+Math.floor(v))||[]){ const b=B[i],a=b.dir==='u',w0=(a?u-b.u:v-b.v)+RD/2,w=b.in?RD-w0:w0,l=(a?v-b.v:b.u-u)+BW/2; if(w<0||w>RD||l<-.055||l>BW+.055)continue; const nr=Math.min(Math.abs(l),Math.abs(BW-l));
      if(nr<.055&&w>.25&&w<RD-.5){if(T?.solid||(w%.62)<.44)return'y';if(!T)return'f'}if(w>.19&&w<.27){if(T?.solid||(((l%.62)+.62)%.62)<.44)return'y';if(!T)return'f'}
      const t=String(i+1),gx=(l-.35)/.085,gy=(b.in?w0-.55:w-RD+.98)/.085; if(gx>=0&&gy>=0&&gy<5&&gx<t.length*4){const k=Math.floor(gx/4),q=Math.floor(gx%4); if(q<3&&DG[+t[k]][Math.floor(gy)*3+q]==='1') return T?'y':'fs'} if(T?.bay&&w>.27&&w<RD-.5&&l>0&&l<BW)return T.bay(w,l,RD,BW) }
    if(T)return T.floor(u,v,cx);
    if(u>U-.62&&u<U-.38&&v>.4&&v<V-.4) return ((u+v)%.7)<.35?'y':'fd';
    if(u<.12||v<.12) return 'fd'; const h=hash(iu>>1,iv>>1); return h>.993?'fs':h<.006?'fd':((Math.floor(u/2.7)+Math.floor(v/3))%2?'f':'f2') };
  const glow=roomPixels(x,d,T?{...PAL,...T.pal(dark)}:PAL,wall,floor,T);if(T?.open)treeline(x,d);floorPaint(x,d,T);
  const rows=S.set.layout==='rows',big=!rows&&B.length>5;
  let P=[['shelf',.42,2.0],['cabinet',.45,3.7],['peg',.02,6.3],['bench',.5,6.3],['poster',.02,8.7],['drums',.55,9.0],['coffee',.45,10.6],['clock',.02,10.9],['blueprint',.02,12.6],['tires',.75,12.7],['exting',.02,13.9],['shelf',.42,15],
    ['neon',.02,17.4],['sofa',.62,17.4],['plant',.5,18.9],['vending',.5,19.9],['arcade',.5,21.1],['poster2',.02,22.2],['washer',.5,23],['trophy',.02,24.2],['mop',.5,24.4],
    ['flag',.02,26.4],['engine',.7,26.4],['window',.02,28.2],['welder',.5,28.2],['cabinet',.45,29.7],['crane',.8,31.2],['poster',.02,32.4],['changer',.55,33],['window',.02,34.6],['drums',.55,34.8],['shelf',.42,36.6],['compressor',1.2,.45,1]];
  if(rows)for(let b=U0,r=0;r<B.length/5;r++,b+=5.4)P.push(['wheels',r?b+1.5:6.7,.12],...(r?[['tires',b+3.6,.45],['drums',b+4.7,.5]]:[]));
  else if(!big)BW<3||P.push(['wheels',U-1.2,.12]); else{P.push(['wheels',4,.12]);const Q=[['changer'],['window','mop'],['wheels'],['engine'],['flag','drums'],['cabinet'],['poster2','tires'],['crane'],['window','plant'],['welder'],['wheels'],['washer'],['blueprint','shelf'],['drums'],['trophy','coffee'],['plant']];
    for(let u=du+5.2,i=0;u<U-1;u+=2.5){const z=(u-U0)%ZL;if(multi&&z<1.9&&u>ZL){u+=.4-0;P.push(['plant',u-.4+1.9-z>U?u:u-.4,.5,1]);u+=1.9-z;continue}for(const n of Q[i++%Q.length])P.push([n,u,WALLP.has(n)?.02:n==='wheels'?.12:.55,1])}}
  if(T)P=lookProps(T);else P=P.filter(([n,u,v])=>v<V-1&&u<U-.7&&!(v<.6&&u>du-1.1&&u<du+4.2&&n==='wheels'));
  if(!T)P.push(['jack',U-1.6+.3,V-.55]); G.props=P;
  P.sort((a,b)=>a[1]+a[2]-b[1]-b[2]); for(const[n,u,v,fl]of P)drawProp(x,d,n,u,v,fl)
  G.st=c; G.d=d;
  // light map for the night theme: three hard steps, multiplied over the finished scene
  G.lm=null; if(dark){ const l=mkc(d.W,d.H),lx=l.getContext('2d'),li=lx.createImageData(d.W,d.H),q=li.data,st=[[104,98,168],[158,140,176],[226,204,188],[255,244,222]],L=[]; B.forEach((b,i)=>{if(!((b.c??i)%2)||BW<3&&!(i%3))L.push([b.u-.2,b.v])}); for(const[n,u,v,fl]of G.props)if(GLOWP.has(n))L.push(fl?[u,1.1]:[1.1,v]); if(big)for(let u=du+1.6;u<U-2;u+=7)for(let v=V-4;v>8;v-=7)L.push([u,v]);
    for(let py=0;py<d.H;py++)for(let px=0;px<d.W;px++){ const X=(px-d.ox)*K/A7,Y=(py-d.oy)*K,s=(Y+.45)/A3,u=(s-X)/2,v=(s+X)/2; let g=0; for(const[a,b]of L){const e=Math.hypot(u-a,(v-b)*1.05);g=Math.max(g,e<1.5?3:e<2.35?2:e<3.3?1:0)}
      if(X>=0){const z=(A3*X-Y)/A8,m=X%3; if(z>2.55&&z<2.8&&m>1&&m<2.8)g=3; else if(z>0&&z<3.2&&u<1)g=Math.max(g,Math.abs(m-1.9)<1.0+(2.6-z)*.12&&z>1.1?2:1)}
      const i=(py*d.W+px)*4;q[i]=st[g][0];q[i+1]=st[g][1];q[i+2]=st[g][2];q[i+3]=255 } for(const i of glow){q[i]=q[i+1]=q[i+2]=255} lx.putImageData(li,0,0); G.lm=l }
  G.world=mkc(d.W,d.H); G.dirty=true }
const SHD={};
function shadow(body,dir){ if(SHD[body+dir])return SHD[body+dir]; const bk=isBike(body),e=[bk?1.0:2.25,bk?.30:.98],[L,W]=dir==='v'?e.reverse():e,[du,dv]=dir==='v'?[.12,.02]:[.02,.12],c=mkc(192,112),x=c.getContext('2d'); x.fillStyle='rgba(18,10,28,.5)';
  for(let y=0;y<112;y++)for(let q=0;q<192;q++){const X=(q-96)*K/A7,s=(y-56)*K/A3,u=(s-X)/2-du,v=(s+X)/2-dv;if((Math.abs(u)/L)**5+(Math.abs(v)/W)**5<1)x.fillRect(q,y,1,1)} return SHD[body+dir]=c }
function bayFill(x,d,s,col){const{u,v,dir}=slotUV(s),{w,dp}=G.plan,A=[-dp/2+.3,dp/2-.5],C=[-w/2+.08,w/2-.08],[a,c]=dir==='u'?[A,C]:[C,A];x.fillStyle=col;const p=[[u+a[0],v+c[0]],[u+a[0],v+c[1]],[u+a[1],v+c[1]],[u+a[1],v+c[0]]].map(q=>proj(d,...q)),y0=Math.ceil(p[0][1]),y1=Math.floor(p[2][1]);
  for(let y=y0;y<=y1;y++){let a=1e9,b=-1e9;for(let i=0;i<4;i++){const[m,n]=[p[i],p[(i+1)%4]];if((m[1]<=y)!==(n[1]<=y)){const t=m[0]+(y-m[1])/(n[1]-m[1])*(n[0]-m[0]);a=Math.min(a,t);b=Math.max(b,t)}}if(b>a)x.fillRect(Math.round(a),y,Math.round(b)-Math.round(a),1)}}
function parked(room=curRoom()){return dreaming()?dreamList().map(v=>({v,slot:v.slot||0})).sort((a,b)=>a.slot-b.slot):activeVehicles().filter(v=>roomOf(v.id)===room).map(v=>({v,slot:S.parking.get(v.id)?.slot??0})).sort((a,b)=>a.slot-b.slot)}
/* The bay decides which way a vehicle faces, so a whole row faces one way. `in` bays point their nose at the back wall (rearF) or the left wall (rear). */
const spriteOf=(p,slot=p.slot)=>{const b=slotUV(slot),v=b.dir==='v';return sprite(artOf(p.v),b.in?v?'rear':'rearF':v?'isoF':'iso',p.v.color,p.v.rim)};
const depth=p=>{const b=slotUV(p.slot);return b.u+b.v};
function drawWorld(){ const d=G.d,x=G.world.getContext('2d'); x.clearRect(0,0,d.W,d.H); x.drawImage(G.st,0,0); const list=parked().sort((a,b)=>depth(a)-depth(b)),occ=new Set(list.map(p=>p.slot));
  if(G.drag&&G.drag.slot!=null) bayFill(x,d,G.drag.slot,'rgba(236,210,63,.45)'); else { if(G.hover?.bay!=null&&!occ.has(G.hover.bay)) bayFill(x,d,G.hover.bay,'rgba(255,255,255,.14)'); const s=list.find(p=>p.v.id===ui.sel); if(s) bayFill(x,d,s.slot,'rgba(236,210,63,.38)'); else if(G.hover?.id){const h=list.find(p=>p.v.id===G.hover.id);h&&bayFill(x,d,h.slot,'rgba(255,255,255,.16)')} }
  if(dreaming()?!list.length:!S.vehicles.size){ bayFill(x,d,2,'rgba(236,210,63,.30)') }
  for(const p of list){p.up=!(G.drag?.moved&&G.drag.id===p.v.id)&&G.arrive?.id!==p.v.id&&lifted(p.v.id)?isBike(bodyOf(p.v))?14:28:0;p.jk=p.up||G.arrive?.id===p.v.id||G.drag?.moved&&G.drag.id===p.v.id?0:Math.round(G.jk?.[p.v.id]||0);p.fp=footprint(p)}
  const cat=G.props.length&&[.62,4.72];if(cat&&!G.dream&&gfx()!=='simple')drawProp(x,d,lively()&&(G.f||0)%64<14?'cat1':'cat',...cat);
  const pos=p=>{let{u,v,dir}=slotUV(p.slot);if(G.arrive?.id===p.v.id){const o=slotUV(p.slot).in?-G.arrive.off:G.arrive.off;if(dir==='u')u+=o;else v+=o}return proj(d,u,v)};
  for(const p of list){ if(G.drag?.moved&&G.drag.id===p.v.id)continue; const[a,b]=pos(p);x.drawImage(shadow(bodyOf(p.v),slotUV(p.slot).dir),Math.round(a)-96,Math.round(b)-56-(G.dream?4:0));if(!G.drag?.moved&&G.arrive?.id!==p.v.id)floorFx(x,p,d)}
  const C=(G.crew||[]).map(m=>({m,at:crewIndex(m,list)})).sort((a,b)=>a.m.u+a.m.v-b.m.u-b.m.v);x.fillStyle='rgba(18,10,28,.45)';for(const{m}of C){if(lying(m))continue;const[a,b]=proj(d,m.u,m.v).map(Math.round);x.fillRect(a-7,b-1,14,3);x.fillRect(a-5,b-2,10,5)}
  // night light falls on room and floor; vehicles get one even tint so pools never cut across them
  if(G.lm){x.globalCompositeOperation='multiply';x.drawImage(G.lm,0,0);x.globalCompositeOperation='destination-in';x.drawImage(G.st,0,0);x.globalCompositeOperation='source-over'}
  const vl=G.vl?.width===d.W&&G.vl.height===d.H?G.vl:(G.vl=mkc(d.W,d.H)),y=vl.getContext('2d'); y.globalCompositeOperation='source-over'; y.clearRect(0,0,d.W,d.H);
  const crewAt=i=>{for(const{m,at}of C)if(at===i&&!lying(m)){const[a,b]=proj(d,m.u,m.v);y.drawImage(crewSprite(crewFrame(m),m.face,m.i),Math.round(a)-24,Math.round(b)-54)}};
  list.forEach((p,i)=>{crewAt(i); if(G.drag?.moved&&G.drag.id===p.v.id)return; const[a,b]=pos(p),q=slotUV(p.slot),f=q.dir==='v',bk=isBike(bodyOf(p.v));p.px=Math.round(a)-96;p.py=Math.round(b)-94-p.up-p.jk-(G.dream?4:0);if(p.jk)drawJack(y,p,d,'f');for(const{m}of C)if(lying(m)&&m.job?.id===p.v.id){const r=rollIn(m),[a,b]=proj(d,m.u+m.job.look[0]*r,m.v+m.job.look[1]*r);y.drawImage(crewSprite(crewFrame(m),m.face,m.i),Math.round(a)-24,Math.round(b)-54)}if(p.jk)drawJack(y,p,d,'n');
    if(p.up){if(bk)drawProp(y,d,'table',q.u,q.v,f);else drawProp(y,d,'post_l',q.u-(f?1.42:0),q.v-(f?0:1.42),f)} y.drawImage(spriteOf(p),p.px,p.py); if(p.up&&!bk)drawProp(y,d,'post_r',q.u+(f?1.42:0),q.v+(f?0:1.42),f);if(G.gift===p.v.id){const s=spriteOf(p).box,c=rgb(p.v.color),b=IMG[c[0]>110&&c[0]>1.7*c[1]&&c[0]>1.4*c[2]?'prop/bowg':'prop/bow'];y.drawImage(b,p.px+s[0]+(s[2]>>1)-20+(f?-3:3),p.py+s[1]-12)}}); crewAt(list.length);
  if(G.drag?.moved){const p=list.find(q=>q.v.id===G.drag.id);if(p){p.px=Math.round(G.drag.wx)-96;p.py=Math.round(G.drag.wy)-94-8;const t=G.drag.slot??p.slot;y.drawImage(shadow(bodyOf(p.v),slotUV(t).dir),p.px,p.py+46);y.drawImage(spriteOf(p,t),p.px,p.py)}}
  if(G.lm){y.globalCompositeOperation='source-atop';y.fillStyle='rgba(34,22,84,.22)';y.fillRect(0,0,d.W,d.H)} x.drawImage(vl,0,0);
  if(G.dream)palaceFx(x,d);if(!G.drag?.moved)for(const p of list)if(G.arrive?.id!==p.v.id)airFx(x,p,d); if(!G.drag?.moved)for(const{m}of C)drawEmo(x,m,d); if(!G.drag?.moved)for(const p of list)if(G.arrive?.id!==p.v.id)drawSigns(x,p,d);
  G.list=list; G.dirty=false }
/* ---------- camera ---------- */
const cv=()=>document.getElementById('world');
const dpr=()=>window.devicePixelRatio||1;
const PHONE=()=>matchMedia('(max-width:999px)').matches, SHEET=.62; // share of the stage the phone sheet covers (same number in style.css)
const minZ=()=>PHONE()&&dpr()>=3?2/dpr():1, snapZ=z=>{const q=dpr();return PHONE()?Math.max(minZ(),Math.round(z*q))/q:Math.round(z)}; // phones stop on whole device pixels, so the art stays sharp
const stage=()=>{const r=cv().parentElement.getBoundingClientRect();if(PHONE())return{w:r.width,h:r.height,cx:r.width/2,cy:r.height*(ui.sel?(1-SHEET)/2:.5)};return{w:r.width,h:r.height,cx:(r.width-(ui.sel?388:0))/2,cy:r.height/2}};
const pxScale=()=>{const z=G.cam.z*dpr();return Number.isInteger(G.cam.z)||Math.abs(z-Math.round(z))<.01?Math.max(1,Math.round(z)):z}; // device px per art px
function toWorld(cx,cy){const s=stage(),k=pxScale()/dpr();return[(cx-s.cx)/k+G.cam.x,(cy-s.cy)/k+G.cam.y]}
function toScreen(x,y){const s=stage(),k=pxScale()/dpr();return[(x-G.cam.x)*k+s.cx,(y-G.cam.y)*k+s.cy]}
function fitZoom(){const s=stage(),d=G.d;if(PHONE()){const q=dpr();return Math.max(1,Math.floor(Math.min(s.w/(d.W-40),s.h/d.H,3)*q))/q}let z=1;for(const k of[2,3,4])if(d.W*k<=s.cx*2+60&&d.H*k<=s.h+(G.dream?150:20))z=k;if(G.dream&&z===1&&dpr()>1)for(let k=Math.ceil(dpr()+1);k<2*dpr();k++)if(d.H*k/dpr()<=s.h+110)z=k/dpr();return z}
function home(whole){const d=G.d,p=parked();if(PHONE()&&!whole&&p.length){let x=0,y=0;for(const q of p){const{u,v}=slotUV(q.slot),[a,b]=proj(d,u,v,.5);x+=a/p.length;y+=b/p.length}return{x,y,z:Math.max(minZ(),fitZoom())}}return{x:d.W/2,y:d.H/2,z:fitZoom()}}
function goTo(t,ms=360){ if(REDUCED()||!ms){G.cam={...G.cam,...t};G.anim=null;return frame()} G.anim={from:{...G.cam},to:{...G.cam,...t},t0:performance.now(),ms};frame()}
let raf=0; function frame(){if(raf)G.quiet=false;if(!raf)raf=requestAnimationFrame(tick)}
function tick(now){ raf=0; if(!G.st)return; let more=false;
  if(G.anim){const a=G.anim,t=Math.min(1,(now-a.t0)/a.ms),e=1-(1-t)**3;for(const k of['x','y','z'])G.cam[k]=a.from[k]+(a.to[k]-a.from[k])*e;if(t<1)more=true;else{G.cam={...a.to};G.anim=null}}
  if(G.arrive){const a=G.arrive,t=Math.min(1,(now-a.t0)/a.ms);a.off=6*(1-t)**3;const dl=t<.35?t/.35:t>.8?(1-t)/.2:1,q=Math.round(dl*8)/8;if(q!==G.door&&!G.dream){G.door=q;buildStatic()}G.dirty=true;if(t<1)more=true;else{G.arrive=null;if(G.door){G.door=0;buildStatic()}}}
  if(G.dirty)drawWorld();
  const c=cv(),s=stage(),r=dpr(),W=Math.round(s.w*r),H=Math.round(s.h*r); if(c.width!==W||c.height!==H){c.width=W;c.height=H}
  const x=c.getContext('2d'),k=pxScale(); x.imageSmoothingEnabled=false; x.clearRect(0,0,W,H);
  x.drawImage(G.world,Math.round(s.cx*r-G.cam.x*k),Math.round(s.cy*r-G.cam.y*k),Math.round(G.d.W*k),Math.round(G.d.H*k));
  if(!G.quiet||more)placeLabels();G.quiet=false; if(more)frame() }
function redraw(){G.dirty=true;G.quiet=false;frame()}
function rebuild(refit){ const n=parked(),need=Math.max(COLS,n.length,...n.map(p=>p.slot+1)),old=G.d,was=G.plan?.n,room=curRoom(),style=styleNow(),bike=n.length>0&&n.every(p=>isBike(bodyOf(p.v))),K_=(G.dream=dreaming())?'dream':room+'|'+style+'|'+bike,same=G.key===K_;
  WH=G.dream?5:3.2;G.plan=G.dream?dreamPlan(Math.max(0,...n.map(p=>p.slot+1))):plan(need,bike,style); G.key=K_;backdrop(); const grew=same&&!!old&&G.plan.n!==was; buildStatic();
  if(refit||!old||!same) G.cam=home(); else if(grew){G.cam.x+=G.d.ox-old.ox;G.cam.y+=G.d.oy-old.oy;if(!ui.sel)goTo(home())} syncCrew(); frame(); return grew&&G.plan.n>was }
function focusOn(id){const p=parked().find(q=>q.v.id===id);if(!p)return;const{u,v}=slotUV(p.slot),[x,y]=proj(G.d,u,v,.5);goTo({x,y,z:PHONE()?Math.max(2,snapZ(G.cam.z)):Math.max(3,Math.round(G.cam.z))})}
function zoomBy(n,at){const c0=G.anim?G.anim.to.z:G.cam.z,z=n<0&&c0<=1?fitZoom()<1?fitZoom():1:Math.max(1,Math.min(5,(c0<1?0:Math.round(c0))+n));if(z===G.cam.z)return;const s=stage(),b=G.anim?{...G.anim.to}:G.cam;let x=b.x,y=b.y;if(at){const[wx,wy]=toWorld(...at);x=wx-(at[0]-s.cx)/z;y=wy-(at[1]-s.cy)/z}goTo({x,y,z},180)}
function hit(cx,cy){if(PHONE()){const r=cv().getBoundingClientRect();for(const l of document.querySelectorAll('.lab')){const q=l.getBoundingClientRect();if(cx+r.left>=q.left&&cx+r.left<=q.right&&cy+r.top>=q.top-6&&cy+r.top<=q.bottom+6)return{id:l.dataset.id}}}
  const[x,y]=toWorld(cx,cy).map(Math.floor);for(const p of[...(G.list||[])].reverse()){const s=spriteOf(p),a=x-p.px,b=y-p.py;if(a>=0&&b>=0&&a<192&&b<144)for(let i=-2;i<3;i++)if(s.al[b*192+Math.min(191,Math.max(0,a+i))])return{id:p.v.id}}
  const b=bayAt(x,y);return b==null?null:{bay:b}}
function bayAt(x,y){const d=G.d,X=(x-d.ox)*K/A7,s=(y-d.oy)*K/A3,u=(s-X)/2,v=(s+X)/2;const i=G.plan.B.findIndex(b=>Math.abs(u-b.u)<(b.dir==='u'?G.plan.dp:G.plan.w)/2&&Math.abs(v-b.v)<(b.dir==='u'?G.plan.w:G.plan.dp)/2);return i<0?null:i}
function clampCam(){const D=G.d;G.cam.x=Math.max(0,Math.min(D.W,G.cam.x));G.cam.y=Math.max(0,Math.min(D.H,G.cam.y))}
function placeLabels(){const L=document.getElementById('labels'),z=G.cam.z;L.classList.toggle('tiny',z<1.6);L.classList.toggle('mini',z<1.05&&PHONE());for(const el of L.children){let p;if(el.dataset.ghost){const{u,v}=slotUV(2);p=proj(G.d,u,v)}else{const q=G.list.find(q=>q.v.id===el.dataset.id);if(!q){el.hidden=true;continue}p=[q.px+96,q.py+94+(q.jk||0)]; const bk=isBike(bodyOf(q.v));p=[p[0]+(bk?14:18)*(slotUV(q.slot).dir==='v'?1:-1),p[1]+(bk?27:32)]}
  const[x,y]=toScreen(...p);el.style.transform=`translate(${Math.round(x)}px,${Math.round(y)}px) translate(-50%,-50%)`}}
function bindStage(){const c=cv();let d=null,wheel=0,pinch=null;const P=new Map;
  const pt=e=>{const r=c.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  const lift=()=>{if(!d||d.moved)return;d.lift=true;navigator.vibrate?.(15);const[wx,wy]=toWorld(...d.p);d.moved=true;G.drag={id:d.h.id,moved:true,wx,wy,slot:bayAt(wx,wy)};redraw()};
  c.addEventListener('pointerdown',e=>{if(e.button)return;c.setPointerCapture(e.pointerId);const p=pt(e),h=hit(...p);P.set(e.pointerId,p);
    if(P.size===2){clearTimeout(d?.hold);d=null;if(G.drag){G.drag=null;redraw()}G.anim=null;const[a,b]=[...P.values()],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1])||1,z:G.cam.z,w:toWorld(...m)};return}if(P.size>2)return;d={p,h,cam:{...G.cam},moved:false};G.anim=null;G.cam.z=snapZ(G.cam.z);d.cam.z=G.cam.z;d.mouse=e.pointerType==='mouse';if(!d.mouse&&h?.id)d.hold=setTimeout(lift,420)});
  c.addEventListener('pointermove',e=>{const p=pt(e);if(P.has(e.pointerId))P.set(e.pointerId,p);
    if(pinch){if(P.size<2)return;const[a,b]=[...P.values()],m=[(a[0]+b[0])/2,(a[1]+b[1])/2],s=stage(),z=Math.max(fitZoom(),Math.min(5,pinch.z*Math.hypot(a[0]-b[0],a[1]-b[1])/pinch.d));G.cam={z,x:pinch.w[0]-(m[0]-s.cx)/z,y:pinch.w[1]-(m[1]-s.cy)/z};clampCam();return frame()}
    if(!d){const h=hit(...p);if(JSON.stringify(h)!==JSON.stringify(G.hover)){G.hover=h;c.style.cursor=h?'pointer':'grab';c.title=h?.bay!=null&&!parked().some(q=>q.slot===h.bay)?G.dream?'Empty place: click to add a dream car':'Empty bay '+(h.bay+1)+': click to add a vehicle':'';redraw()}return}
    const dx=p[0]-d.p[0],dy=p[1]-d.p[1];if(!d.moved&&Math.hypot(dx,dy)<6)return;d.moved=true;clearTimeout(d.hold);
    if(d.h?.id&&(d.mouse||d.lift)){const[wx,wy]=toWorld(...p);G.drag={id:d.h.id,moved:true,wx,wy,slot:bayAt(wx,wy)};c.style.cursor='grabbing';redraw()}else{const k=pxScale()/dpr();G.cam.x=d.cam.x-dx/k;G.cam.y=d.cam.y-dy/k;clampCam();c.style.cursor='grabbing';frame()}});
  const end=e=>{P.delete(e.pointerId);if(pinch){if(!P.size){pinch=null;goTo({z:snapZ(G.cam.z)},120)}return}if(!d)return;clearTimeout(d.hold);const q=d,g=G.drag;d=null;G.drag=null;c.style.cursor='grab';if(g){if(e.type==='pointerup'&&g.slot!=null)moveTo(g.id,g.slot);redraw()}else if(!q.moved&&e.type==='pointerup'){if(q.h?.id)selectVehicle(q.h.id);else if(!ui.sel&&poke(...toWorld(...q.p)));else if(q.h?.bay!=null&&!parked().some(p=>p.slot===q.h.bay)&&!ui.sel)openAdd(q.h.bay);else closePanel()}};
  c.addEventListener('pointerup',end);c.addEventListener('pointercancel',end);c.addEventListener('pointerleave',()=>{if(!d&&G.hover){G.hover=null;redraw()}});
  c.addEventListener('wheel',e=>{e.preventDefault();wheel+=e.deltaY;if(Math.abs(wheel)>=60){zoomBy(wheel<0?1:-1,pt(e));wheel=0}},{passive:false});
  c.addEventListener('keydown',e=>{const m={ArrowLeft:[-30,0],ArrowRight:[30,0],ArrowUp:[0,-30],ArrowDown:[0,30]}[e.key];if(m){e.preventDefault();G.cam.x+=m[0];G.cam.y+=m[1];frame()}else if(e.key==='+'||e.key==='=')zoomBy(1);else if(e.key==='-')zoomBy(-1);else if(e.key==='0')goTo(home())});
  new ResizeObserver(()=>{if(!G.st)return;if(!ui.sel&&!G.touched)G.cam=home();frame()}).observe(c.parentElement) }
