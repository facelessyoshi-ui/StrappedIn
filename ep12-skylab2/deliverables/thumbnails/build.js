// Ep12 thumbnails, 1280x720, channel style (Inter Display, amber #FFB020).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const AMB = '#FFB020', PH = '/home/user/skylab2_video/photos';
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PH, f)).toString('base64');
const base = `*{margin:0;padding:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;background:#05070d;font-family:'Inter Display',Inter,sans-serif}
.ph{position:absolute;inset:0;background-size:cover}.sh{position:absolute;inset:0}
.tag{position:absolute;left:44px;top:36px;font:800 26px Inter;letter-spacing:5px;color:#fff;background:rgba(0,0,0,.55);padding:8px 16px;border-left:6px solid ${AMB}}
.t{position:absolute;left:44px;font-weight:900;line-height:.92;color:#fff;text-shadow:0 6px 26px rgba(0,0,0,.85),0 0 4px rgba(0,0,0,.9)}
.a{color:${AMB}}.ring{position:absolute;border:9px solid ${AMB};border-radius:50%;box-shadow:0 0 0 4px rgba(0,0,0,.45),0 0 30px rgba(0,0,0,.6)}`;
const T = {
 'A - FIX IT BY HAND (main)': `<div class="ph" style="background-image:url(${img('sl2-04-248.jpg')});background-size:118%;background-position:20% 78%"></div>
  <div class="sh" style="background:linear-gradient(90deg,rgba(3,5,10,.05) 30%,rgba(3,5,10,.75) 62%,rgba(3,5,10,.9))"></div>
  <div class="ring" style="left:430px;top:30px;width:230px;height:230px"></div>
  <div class="tag" style="left:auto;right:44px">SKYLAB 2 · 1973</div>
  <div class="t" style="left:auto;right:48px;top:250px;text-align:right;font-size:150px"><span class="a">BROKEN.</span><br><span style="font-size:92px">FIX IT BY HAND.</span></div>`,
 'B - BEACH UMBRELLA': `<div class="ph" style="background-image:url(${img('sl2-07-651.jpg')});background-size:205%;background-position:-957px -1300px"></div>
  <div class="sh" style="background:linear-gradient(90deg,rgba(3,5,10,.0) 42%,rgba(3,5,10,.7) 64%,rgba(3,5,10,.88))"></div>
  <div class="ring" style="left:200px;top:220px;width:320px;height:320px"></div>
  <div class="tag" style="left:auto;right:44px">SKYLAB 2 · 1973</div>
  <div class="t" style="left:auto;right:48px;top:200px;text-align:right;font-size:70px">SAVED BY A<br><span class="a" style="font-size:132px">BEACH<br>UMBRELLA</span></div>`,
 'C - THROWN OFF': `<div class="ph" style="background-image:url(${img('sl2-100-799.jpg')});background-size:120%;background-position:62% 40%"></div>
  <div class="sh" style="background:linear-gradient(90deg,rgba(3,5,10,.9),rgba(3,5,10,.7) 38%,rgba(3,5,10,.05) 66%)"></div>
  <div class="tag">SKYLAB 2 · 1973</div>
  <div class="t" style="top:225px;font-size:138px"><span class="a">THROWN<br>OFF</span><br><span style="font-size:58px">THE SPACE STATION</span></div>`,
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const [k, body] of Object.entries(T)) {
    await p.setContent(`<!doctype html><html><head><style>${base}</style></head><body>${body}</body></html>`); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `Ep12 Thumbnail ${k}.png` });
  }
  await b.close(); console.log('thumbnails', Object.keys(T).length);
})();
