/* 背景音樂：一進網頁就播放並循環。瀏覽器若擋住自動播放，就等使用者第一次點畫面或按鍵時開始。
   回顧區有一顆開關，在其他位置時右下角會出現同一顆 */
(()=>{const btns=[...document.querySelectorAll('.bgm')],sec=document.getElementById('recap'),hero=document.querySelector('.hero'),fl=document.querySelector('.bgm-float'),game=document.getElementById('gameBox');if(!btns.length)return;
const a=new Audio('audio/happy-new-year.m4a');a.loop=true;a.volume=.55;
/* want：使用者要不要聽；ok：瀏覽器已經讓我們出聲 */
let want=true,ok=false,inRecap=false;
const held=()=>document.hidden||!!(game&&game.open);
const paint=()=>{const on=want&&ok;btns.forEach(b=>{b.classList.toggle('on',on);b.querySelector('span').textContent=on?'暫停音樂':'播放音樂'});fl.hidden=inRecap};
/* 切到別的分頁或開小遊戲時先停，回來再接著播 */
const sync=()=>{if(!want||held())return a.pause();a.play().then(()=>{ok=true;paint()},e=>{if(e.name!=='AbortError'){ok=false;paint()}})};
btns.forEach(b=>b.addEventListener('click',()=>{want=!(want&&ok);sync();paint()}));
/* 等第一次操作；點的是音樂開關就交給開關自己處理 */
const first=e=>{if(ok||!want)return off();if(!(e.target instanceof Element&&e.target.closest('.bgm')))sync()},evs=['pointerup','click','keydown'];
const off=()=>evs.forEach(t=>removeEventListener(t,first,true));
evs.forEach(t=>addEventListener(t,first,true));
document.addEventListener('visibilitychange',sync);
if(game)new MutationObserver(sync).observe(game,{attributes:true,attributeFilter:['open']});
new IntersectionObserver(es=>{inRecap=es[es.length-1].isIntersecting;paint()},{threshold:.15}).observe(sec);
/* 第一頁的選單貼在畫面底部，按鈕要往上讓開 */
new IntersectionObserver(es=>fl.classList.toggle('up',es[es.length-1].isIntersecting),{threshold:.5}).observe(hero);
paint();sync()})();
