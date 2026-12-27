// The banner, "You build it", with "it" turning into real challenges.
// Three sizes: wide (organization page), phone and share (a link's picture).
// window.setup(size) lays one out; window.draw(state) draws one moment of it.
const bn=document.querySelector('#bn'),mix=(a,b,t)=>a+(b-a)*t,ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const hex=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(mix(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),t)).toString(16).padStart(2,'0')).join('');
const SIZES={wide:[1200,580],phone:[640,610],share:[1200,630]};
const NAMES=['Git.','grep.','SQLite.','a shell.','Docker.','awk.','ping.','Redis.'];
const put=(sel,o)=>{const e=bn.querySelector(sel);for(const k in o)e.style[k]=typeof o[k]==='number'&&k!=='opacity'?o[k]+'px':o[k];return e};
let Z,W,H,fs,step,x,cy,wx,wy,middle;

function layout(){
 const p=Z==='phone',top=Z==='share'?70:0;fs=p?112:138;step=fs*(p?1.02:1.08);x=p?36:56;cy=top+(H-top)/2-(top?24:14);
 const id=Z==='share'?'<div class="id" style="left:56px;top:44px;font-size:40.32px"><img src="../avatar.png" width="56" height="56" alt="">You Build It</div>':'';
 bn.innerHTML=id+`<p class="big you" style="font-size:${fs}px">You build</p><div class="wheel"></div><p class="say">Less watching. More building.</p><i class="cur"></i>`;
 const yw=bn.querySelector('.you').getBoundingClientRect().width;
 if(p){put('.you',{left:x-5,top:36});wx=x;put('.wheel',{left:0,top:128,width:W,height:384});wy=128;middle=78;put('.say',{left:x,bottom:40,fontSize:41})}
 else{put('.you',{left:x,top:cy-fs/2});wx=x+yw+fs*.27;put('.wheel',{left:0,top:top?56:0,width:W,height:H-(top?56:0)});wy=top?56:0;middle=cy-wy;put('.say',{left:x+4,bottom:top?52:48,fontSize:38})}}

// pos: which name sits in the middle; 8 is "it."
function draw({pos=8}){
 bn.querySelector('.wheel').classList.toggle('under',Z==='phone');
 const list=[...NAMES,'it.'],n=list.length;let h='';
 for(let k=-3;k<=3;k++){const i=Math.round(pos)+k,off=i-pos,name=list[((i%n)+n)%n],d=Math.abs(off);
  const o=d<.5?1:Math.max(0,.34-(Z==='phone'?.13:.36)*(d-1));h+=`<div style="font-size:${fs}px;left:${wx}px;top:${middle-fs/2+off*step}px;color:${hex('#a5d6b9','#8fa595',Math.min(1,d))};opacity:${d<1?mix(1,.34,d):o}">${name}</div>`}
 bn.querySelector('.wheel').innerHTML=h;
 const r=bn.querySelectorAll('.wheel div')[3].getBoundingClientRect(),b=bn.getBoundingClientRect();
 put('.cur',{left:r.right-b.left+fs*.12,top:wy+middle-fs*.37,width:fs*.4,height:fs*.714,opacity:Math.abs(pos-Math.round(pos))<.01?1:0,borderRadius:4})}

window.setup=async z=>{Z=z;[W,H]=SIZES[z];bn.style.cssText=`width:${W}px;height:${H}px;border-radius:${z==='share'?0:z==='phone'?24:20}px`;
 await Promise.all(['600 90px Geist','500 40px Geist'].map(f=>document.fonts.load(f)));layout();draw({});return [W,H]};
window.draw=draw;
// [state, milliseconds] pairs: rest on "it.", roll through every name, land back on "it."
window.frames=()=>{const f=[[{pos:8},3600]];for(let i=0;i<9;i++){const from=i===0?-1:i-1;for(let j=1;j<=7;j++)f.push([{pos:from+ease(j/7)},45]);f.push([{pos:i},i===8?1:820])}f.pop();return f};
