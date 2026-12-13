// Ep12 Shorts covers, 1080x1920. Text kept in the upper-middle (Shorts UI covers the bottom and right edge).
const { chromium } = require('playwright'); const fs = require('fs');
const AMB = '#FFB020', PH = '/home/user/skylab2_video/photos';
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(`${PH}/${f}`).toString('base64');
const base = `*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#05070d;font-family:'Inter Display',Inter,sans-serif}
.ph{position:absolute;inset:0;background-repeat:no-repeat}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,5,10,.92) 0%,rgba(3,5,10,.55) 30%,rgba(3,5,10,0) 48%,rgba(3,5,10,0) 72%,rgba(3,5,10,.6) 100%)}
.tag{position:absolute;left:0;right:0;top:170px;text-align:center;font:800 34px Inter;letter-spacing:8px;color:${AMB}}
.t{position:absolute;left:50px;right:50px;top:240px;text-align:center;font-weight:900;line-height:.98;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.9),0 0 4px rgba(0,0,0,.9)}
.a{color:${AMB}}.ring{position:absolute;border:12px solid ${AMB};border-radius:50%;box-shadow:0 0 0 5px rgba(0,0,0,.45),0 0 40px rgba(0,0,0,.6)}`;
const C = {
 1: `<div class="ph" style="background-image:url(${img('sl2-04-248.jpg')});background-size:auto 2050px;background-position:38% 100%"></div><div class="sh"></div>
     <div class="ring" style="left:520px;top:1030px;width:300px;height:300px"></div>
     <div class="tag">SKYLAB 2 · 1973</div><div class="t" style="font-size:104px">THEIR STATION<br>BROKE.<br><span class="a" style="font-size:132px">THE FIX:<br>A POLE</span></div>`,
 2: `<div class="ph" style="background-image:url(${img('sl2-07-651.jpg')});background-size:auto 4300px;background-position:49% 63%"></div><div class="sh"></div>
     <div class="ring" style="left:255px;top:955px;width:360px;height:360px"></div>
     <div class="tag">SKYLAB 2 · 1973</div><div class="t" style="font-size:100px">SAVED BY A<br><span class="a" style="font-size:150px">BEACH<br>UMBRELLA</span></div>`,
 3: `<div class="ph" style="background-image:url(${img('sl2-100-799.jpg')});background-size:auto 1920px;background-position:62% 50%"></div><div class="sh"></div>
     <div class="tag">SKYLAB 2 · 1973</div><div class="t" style="font-size:96px">THE REPAIR<br>WORKED.<br><span class="a" style="font-size:136px">IT THREW<br>THEM OFF</span></div>`,
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, body] of Object.entries(C)) {
    await p.setContent(`<!doctype html><html><head><style>${base}</style></head><body>${body}</body></html>`); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `Ep12 Short ${k} cover.png` });
  }
  await b.close(); console.log('covers 3');
})();
