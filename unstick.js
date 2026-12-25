/* 從 LINE 等 App 轉到瀏覽器時，iPhone 有時會用橫式的寬度排版，再放大顯示在直式畫面上。
   發現不是玩家自己放大的，就暫時鎖定縮放，讓瀏覽器重新排版。index.html 和 game.html 共用 */
(() => {
  const meta = document.querySelector('meta[name=viewport]'), vv = window.visualViewport;
  if (!meta || !vv || window !== top || !matchMedia('(pointer: coarse)').matches) return;
  const normal = meta.content, taps = document.currentScript.dataset.taps !== 'play'; /* 遊戲會一直連點，不能當成點兩下放大 */
  let byHand = false, tries = 0, busy = false, lastTap = 0;

  const upright = () => screen.orientation ? screen.orientation.type.startsWith('portrait') : window.orientation === 0;
  const short = () => Math.min(screen.width, screen.height);
  /* 被放大，或手機直拿時版面卻比螢幕寬很多 */
  const stuck = () => vv.scale > 1.05 || upright() && document.documentElement.clientWidth > short() * 1.15;

  function check() {
    if (busy || byHand || document.hidden || tries >= 3 || !stuck()) return;
    busy = true; tries++;
    const width = upright() ? short() : 'device-width';
    meta.content = `width=${width}, initial-scale=1, minimum-scale=1, maximum-scale=1`;
    setTimeout(() => { meta.content = normal; busy = false; setTimeout(check, 400); }, 300);
  }
  const arrive = () => { tries = 0; for (const ms of [100, 600, 1500, 3000]) setTimeout(check, ms); };

  /* 兩指縮放或點兩下放大是玩家自己要的，不干涉；轉動手機後重新判斷 */
  addEventListener('touchstart', e => { if (e.touches.length > 1) byHand = true; }, { passive: true, capture: true });
  addEventListener('touchend', () => { const now = Date.now(); if (taps && now - lastTap < 350) byHand = true; lastTap = now; }, { passive: true, capture: true });
  addEventListener('orientationchange', () => { byHand = false; arrive(); });
  addEventListener('pageshow', arrive);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) arrive(); });
  arrive();
})();
