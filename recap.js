/* 跨年回顧（首頁 #recap）。行程順序、名稱與照片順序都照「2027跨年」資料夾。sky 是背景天色，orb 是圓心的太陽或月亮；照片寫法是 [寬, 高, 說明] */
(()=>{const STOPS=[
{day:'12/31',name:'向山遊客中心',line:'身為專業的coser，跳高高輕鬆的啦～',sky:'#14508f',orb:'#f6c96b',ph:[[1108,1477,'大家圍成一圈，用手指比出一顆星'],[1477,1108,'一群人坐在湖邊欄杆前，身後是轉紅的樹林'],[960,1706,'大家在水池邊排成一列擺動作，水面映出倒影'],[960,1706,'大家在清水模牆前一起跳起來']]},
{day:'12/31',name:'水社碼頭',line:'最後的黃昏，網紅集結水社碼頭！',sky:'#70485f',orb:'#f4a878',ph:[[1706,960,'大家在碼頭用身體排出 2026 到 2027 的數字'],[1706,960,'大家在夕陽下的碼頭拉著紅布條合照']]},
{day:'12/31',name:'年終晚餐',line:'今年最後一餐，安哥有吃飽嗎？',sky:'#7d2934',orb:'#eef1f6',ph:[[1477,1108,'大家圍著圓桌吃晚餐的自拍']]},
{day:'12/31',name:'花醬慶生',line:'小聲一點，游ㄚ嬤要看摔角啦。',sky:'#794616',orb:'#eef1f6',ph:[[1108,1477,'壽星和草莓蛋糕合照'],[1800,1350,'大家圍在桌邊擺姿勢，桌上有生日禮物'],[1800,1350,'大家圍著生日蛋糕合照']]},
{day:'12/31',name:'劇本殺',line:'好人為什麼這麼難玩，到底有幾個共犯？',sky:'#343a5e',orb:'#eef1f6',ph:[[1477,1108,'大家圍坐在民宿房間裡玩劇本殺'],[1800,1350,'桌上攤開的角色劇本和線索卡'],[1800,1350,'民宿客廳，木頭沙發、茶几和擺滿收藏的電視櫃']]},
{day:'12/31',name:'跨年煙火',line:'不要在煙火底下告白，聽不到啦～',sky:'#0b1421',orb:'#eef1f6',ph:[[1800,1200,'大家抬頭看滿天的金色煙火'],[1800,1200,'兩團煙火同時在人群上方炸開'],[1800,1200,'兩顆圓形煙火並排在夜空中'],[1800,1200,'煙火像雨一樣從天上落下']]},
{day:'1/1',name:'跨年日出',line:'睡不到三個小時，不要裝睡偷抱人啦！',sky:'#514a70',orb:'#f9b98c',ph:[[1280,856,'天剛亮，大家並排看著湖面的背影'],[1280,720,'日出時大家在湖邊的自拍'],[1706,960,'太陽從山後透出光，湖面映著雲']]},
{day:'1/1',name:'舟遊湖光',line:'馬頭在碼頭跟馬頭合照。',sky:'#0c6468',orb:'#f6c96b',ph:[[1108,1477,'大家從船邊探出身子比耶'],[1477,1108,'大家在碼頭上船前的自拍'],[1477,1108,'船艙內外的人一起對鏡頭比耶'],[1108,1477,'手勢托著船頂上的金色馬像']]},
{day:'1/1',name:'玄光碼頭',line:'馬馬暈船開局震飛同行北中南東紅綠燈。',sky:'#75550d',orb:'#f6c96b',ph:[[1800,1350,'大家在玄光碼頭牌樓前拉著紅布條'],[1800,1350,'中間的人在牌樓前發功，把周圍的人震開'],[1800,1350,'大家在牌樓前一起跳起來'],[1477,1108,'大家在日月潭石碑前的自拍']]},
{day:'1/1',name:'伊達邵碼頭',line:'從白鰻棍吃到超大高麗菜包。',sky:'#2b6136',orb:'#f6c96b',ph:[[960,1706,'三串剛烤好的白鰻棍'],[960,1706,'商店街上的紅色包子招牌'],[1477,1108,'四個人拿著白鰻棍在街上自拍'],[1108,1477,'灑滿蔥花的魚酥捲']]},
{day:'1/1',name:'御風而行',line:'電輔車有氣無力，路上怪人叭叭叫。',sky:'#435669',orb:'#f6c96b',ph:[[960,1706,'牽著單車走在湖邊木棧道，伸手遮住臉'],[960,1706,'牽著白色單車走在湖邊木棧道'],[960,1706,'牽著紅色單車揮手'],[960,1706,'一邊牽車一邊拿手機拍照比耶'],[960,1706,'牽著黑色單車往前走'],[960,1706,'牽著灰色單車走在木棧道上'],[960,1706,'牽著有藤籃的單車比耶'],[1706,960,'大家在湖邊欄杆前合照']]},
{day:'1/1',name:'曲終人散',line:'兄弟情深，來日英雄再見。',sky:'#5f2539',orb:'#f6c96b',ph:[[1800,1350,'三個人提著行李，在車站大廳抱在一起笑'],[1706,960,'坐在車廂裡的人隔著車窗比愛心'],[1128,1800,'月台上的兩個人隔著車窗敬禮']]}
];
const sec=document.getElementById('recap'),box=document.getElementById('recapBox');if(!sec||!box.showModal)return;
const q=s=>sec.querySelector(s),dial=q('.rc-dial'),disk=q('.rc-disk'),hubAt=q('.rc-stops'),needle=q('.rc-needle'),show=q('.rc-show'),stage=q('.rc-stage'),cap=q('.rc-cap'),day=q('.rc-cap time'),line=q('.rc-cap p');
const N=STOPS.length,STEP=360/N,mod=n=>((n%N)+N)%N,calm=matchMedia('(prefers-reduced-motion: reduce)'),tall=()=>sec.clientWidth<=sec.clientHeight;
const src=(s,p,small)=>`images/highlights/${String(s+1).padStart(2,'0')}-${p+1}${small?'-s':''}.webp`;
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mix=(a,b,t)=>{const A=rgb(a),B=rgb(b);return`rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(' ')})`};

/* pos 是目前位置（可以無限增加或減少，除以 12 的餘數就是行程），goal 是要停的位置。捲到這一區才開始放照片 */
let pos=0,goal=0,shown=-1,raf=0,last=0,held=false,live=false,wait=0,turn=0,moved=false,grab=null;
/* 點選行程時走比較近的那個方向 */
const near=i=>{const g=Math.round(goal);let d=mod(i-g);if(d>N/2)d-=N;return g+d},used=()=>sec.classList.add('used');
const items=STOPS.map((s,i)=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=s.name;b.setAttribute('aria-label',`${s.day} ${s.name}`);b.addEventListener('click',()=>{if(!moved){used();go(near(i))}});li.append(b);hubAt.append(li);return{li,b}});

sec.querySelectorAll('.rc-step').forEach(b=>b.addEventListener('click',()=>{if(!moved){used();go(Math.round(goal)+ +b.dataset.d)}}));

function paint(){const a=Math.floor(pos),t=pos-a,A=STOPS[mod(a)],B=STOPS[mod(a+1)];
 sec.style.setProperty('--sky',mix(A.sky,B.sky,t));sec.style.setProperty('--orb',mix(A.orb,B.orb,t));disk.style.transform=`rotate(${-pos*STEP}deg)`;
 items.forEach(({li,b},i)=>{let d=mod(i-pos);if(d>N/2)d-=N;const far=Math.abs(d),o=far<1?1-.22*far:Math.max(0,.78-(far-1)*.36);
  li.style.transform=`rotate(${d*STEP}deg)`;li.style.opacity=o;li.style.visibility=o<.05?'hidden':'visible';b.style.setProperty('--k',.58+.42*Math.max(0,1-far))});
 const now=mod(Math.round(pos));if(now!==shown)pick(now)}
function tick(t){const dt=Math.min(.05,(t-last)/1000);last=t;
 if(calm.matches&&!held)pos=goal;else pos+=(goal-pos)*(1-Math.exp(-dt*(held?30:10)));
 if(Math.abs(goal-pos)<.0015)pos=goal;paint();raf=pos!==goal||held?requestAnimationFrame(tick):0}
function wake(){if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}}
function go(to){goal=to;wake()}

/* 換站：舊照片收回指針，新照片再從指針跑出來 */
function pick(i){shown=i;const s=STOPS[i];day.textContent=s.day;line.className=s.line.length>=18?'long':'';
 line.replaceChildren(...s.line.split(/(?<=，)/).map(t=>{const e=document.createElement('span');e.textContent=t;return e}));
 items.forEach(({b},k)=>{b.tabIndex=k===i?0:-1;k===i?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current')});
 turn++;clear();clearTimeout(wait);if(live)wait=setTimeout(()=>deal(i,turn),190)}
function origin(){const r=stage.getBoundingClientRect(),c=needle.getBoundingClientRect();return[c.left+c.width/2-r.left,c.top+c.height/2-r.top]}
const away=(r,o,k)=>`translate(${o[0]-r.x-r.w/2}px,${o[1]-r.y-r.h/2}px) rotate(${k}deg) scale(.08)`;
function clear(){const o=origin();stage.querySelectorAll('.rc-ph:not(.out)').forEach(e=>{e.classList.add('out');e.inert=true;const from=getComputedStyle(e).transform;e.getAnimations().forEach(a=>a.cancel());
 e.animate(calm.matches?[{opacity:1},{opacity:0}]:[{transform:from,opacity:1},{transform:away(e.rect,o,0),opacity:0}],{duration:calm.matches?120:210,easing:'cubic-bezier(.5,0,.9,.5)',fill:'forwards'}).onfinish=()=>e.remove();setTimeout(()=>e.remove(),400)})}
async function deal(i,my){const s=STOPS[i],rects=fit(s.ph),els=s.ph.map((p,k)=>{const b=document.createElement('button'),m=new Image;b.type='button';b.className='rc-ph';b.setAttribute('aria-label','放大照片：'+p[2]);m.alt='';m.draggable=false;b.append(m);
  m.srcset=`${src(i,k,1)} ${Math.round(Math.min(1,840/Math.max(p[0],p[1]))*p[0])}w, ${src(i,k)} ${p[0]}w`;place(b,rects[k]);m.src=src(i,k,1);b.addEventListener('click',()=>{if(!moved)zoom(i,k)});return b});
 await Promise.race([Promise.all(els.map(e=>e.firstChild.decode().catch(()=>{}))),new Promise(r=>setTimeout(r,900))]);if(my!==turn)return;
 const o=origin();stage.append(...els);
 els.forEach((e,k)=>{const lean=(k%2?1:-1)*(10+k*3);e.animate(calm.matches?[{opacity:0},{opacity:1}]:[{transform:away(e.rect,o,lean),opacity:0},{opacity:1,offset:.25},{transform:'none',opacity:1}],{duration:calm.matches?160:640,delay:calm.matches?0:k*55,easing:'cubic-bezier(.16,.9,.24,1)',fill:'backwards'})});
 if(sec.classList.contains('used'))q('.rc-sr').textContent=`${s.day} ${s.name}，${s.ph.length} 張照片。${s.line}`;
 [i+1,i-1].forEach(j=>STOPS[mod(j)].ph.forEach((_,k)=>{new Image().src=src(mod(j),k,1)}))}
function place(e,r){e.rect=r;Object.assign(e.style,{left:r.x+'px',top:r.y+'px',width:r.w+'px',height:r.h+'px'});e.firstChild.sizes=Math.ceil(r.w)+'px'}

/* 排版：照片不裁切、順序不變，試過所有分排與分欄方式，選看起來最大的一種 */
/* 兩種排法差不多大時，讓第一張照片比較大 */
function fit(ph){const W=stage.clientWidth,H=stage.clientHeight,g=tall()?6:10,n=ph.length,q=ph.map(p=>p[0]/p[1]);let best=null,top=-1;
 for(const rows of[true,false])for(let m=0;m<1<<(n-1);m++){const gs=[[0]];for(let k=1;k<n;k++)m>>(k-1)&1?gs.push([k]):gs.at(-1).push(k);
  const L=rows?W:H,C=rows?H:W,sum=gs.map(a=>a.reduce((t,k)=>t+(rows?q[k]:1/q[k]),0));
  const inv=sum.reduce((t,v)=>t+1/v,0),pad=gs.reduce((t,a,j)=>t+g*(a.length-1)/sum[j],0);
  const len=Math.min(L,(C-g*(gs.length-1)+pad)/inv),th=gs.map((a,j)=>(len-g*(a.length-1))/sum[j]);if(th.some(v=>v<=0))continue;
  const score=gs.reduce((t,a,j)=>t+a.reduce((u,k)=>u+Math.sqrt(rows?q[k]:1/q[k])*th[j],0),0)+.03*Math.sqrt(rows?q[0]:1/q[0])*th[0];if(score<=top*(rows?1:1.01))continue;top=score;
  const deep=th.reduce((t,v)=>t+v,0)+g*(gs.length-1);let c=(C-deep)/2;best=[];
  gs.forEach((a,j)=>{let l=(L-len)/2;a.forEach(k=>{const s=th[j]*(rows?q[k]:1/q[k]);best[k]=rows?{x:l,y:c,w:s,h:th[j]}:{x:c,y:l,w:th[j],h:s};l+=s+g});c+=th[j]+g})}
 cap.style.paddingLeft=tall()?'':Math.min(...best.map(r=>r.x))+'px';
 return best}
new ResizeObserver(()=>{const e=[...stage.querySelectorAll('.rc-ph:not(.out)')];if(!e.length)return;const r=fit(STOPS[shown].ph);e.forEach((x,k)=>place(x,r[k]))}).observe(stage);

/* 滾輪：只有在轉盤上才換站，滾一格至少換一站，停手後對齊；在照片上滾動是捲動網頁。
   從網頁別處一路捲過來的時候，要先停一下才會輪到轉盤，才不會把網頁的捲動攔下來 */
let idle=0,start=null,page=-1e4;
addEventListener('wheel',e=>{if(!dial.contains(e.target))page=e.timeStamp},{passive:true,capture:true});
dial.addEventListener('wheel',e=>{if(e.ctrlKey)return;
 if(start===null&&(e.timeStamp-page<220||Math.abs(sec.getBoundingClientRect().top-47)>innerHeight*.3||!e.cancelable)){page=e.timeStamp;return}
 e.preventDefault();used();if(start===null)start=Math.round(goal);
 const d=Math.abs(e.deltaY)>=Math.abs(e.deltaX)?e.deltaY:e.deltaX,px=d*(e.deltaMode===1?32:e.deltaMode===2?400:1);
 goal+=Math.max(-.6,Math.min(.6,px/340));wake();clearTimeout(idle);
 idle=setTimeout(()=>{const s=goal-start;let to=Math.round(goal);if(to===start&&Math.abs(s)>.04)to=start+Math.sign(s);start=null;go(to)},130)},{passive:false});

/* 拖曳：轉盤跟著手指的角度走，手機上放大 1.6 倍，滑一小段就能換站；手機在照片上左右滑也能換站 */
const angle=e=>{const c=hubAt.getBoundingClientRect();return Math.atan2(e.clientY-c.top,e.clientX-c.left)*180/Math.PI};
function down(e,spin){if(e.button||grab)return;moved=false;grab={id:e.pointerId,spin,a:angle(e),x:e.clientX,sx:e.clientX,sy:e.clientY,from:Math.round(goal),v:0,t:e.timeStamp}}
dial.addEventListener('pointerdown',e=>down(e,true));show.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')down(e,false)});
addEventListener('pointermove',e=>{if(!grab||e.pointerId!==grab.id)return;
 if(!moved){if(Math.hypot(e.clientX-grab.sx,e.clientY-grab.sy)<7)return;moved=held=true;used();dial.classList.toggle('drag',grab.spin);grab.a=angle(e);grab.x=e.clientX;goal=pos;wake();return}
 let d;if(grab.spin){const a=angle(e);d=a-grab.a;if(d>180)d-=360;if(d<-180)d+=360;d=-d/STEP*(tall()?1.6:1);grab.a=a}else{d=(grab.x-e.clientX)/110;grab.x=e.clientX}
 const dt=Math.max(1,e.timeStamp-grab.t);grab.v=.7*(d/dt)+.3*grab.v;grab.t=e.timeStamp;goal+=d});
const up=e=>{if(!grab||e.pointerId!==grab.id)return;const g=grab;grab=null;dial.classList.remove('drag');if(!moved)return;held=false;
 const fling=e.type==='pointerup'&&e.timeStamp-g.t<80?Math.max(-3,Math.min(3,g.v*170)):0;let to=Math.round(goal+fling);if(to===g.from&&Math.abs(goal-g.from)>.12)to=g.from+Math.sign(goal-g.from);go(to);setTimeout(()=>moved=false,0)};
addEventListener('pointerup',up);addEventListener('pointercancel',up);

/* 鍵盤：焦點在轉盤上時四個方向鍵都能換站，在照片上只用左右鍵 */
sec.addEventListener('keydown',e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;const on=dial.contains(e.target),d={ArrowRight:1,ArrowLeft:-1,...(on?{ArrowDown:1,ArrowUp:-1}:{})}[e.key];if(!d)return;
 e.preventDefault();used();go(Math.round(goal)+d);const b=items[mod(goal)];if(on){b.li.style.visibility='visible';b.b.focus({preventScroll:true})}});

/* 放大 */
const big=box.querySelector('img');let zs=0,zk=0,tx=null;
function zoom(s,k){zs=s;zk=k;const p=STOPS[s].ph;big.src=src(s,k);big.alt=p[k][2];box.querySelector('.rc-ct').textContent=`${k+1} / ${p.length}`;box.classList.toggle('one',p.length<2);if(!box.open)box.showModal()}
const flip=d=>{const n=STOPS[zs].ph.length;zoom(zs,(zk+d+n)%n)};
box.querySelector('.rc-x').addEventListener('click',()=>box.close());box.querySelector('.rc-pv').addEventListener('click',()=>flip(-1));box.querySelector('.rc-nx').addEventListener('click',()=>flip(1));
box.addEventListener('click',e=>{if(e.target===box)box.close()});box.addEventListener('close',()=>big.removeAttribute('src'));
box.addEventListener('keydown',e=>{if(e.key==='ArrowRight')flip(1);if(e.key==='ArrowLeft')flip(-1)});
box.addEventListener('touchstart',e=>{tx=e.touches.length===1?e.touches[0].clientX:null},{passive:true});
box.addEventListener('touchend',e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;tx=null;if(Math.abs(d)>50&&(!window.visualViewport||visualViewport.scale<1.05))flip(d<0?1:-1)});

paint();
new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting)return;o.disconnect();live=true;deal(shown,turn)},{threshold:.3}).observe(sec);
})();
