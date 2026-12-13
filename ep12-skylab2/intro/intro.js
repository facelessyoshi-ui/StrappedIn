// Strapped In channel intro: transparent animation frames (4.8 s at 30 fps), composited over NASA film by make_intro.sh.
const { chromium } = require('playwright'); const fs = require('fs');
const AMB = '#FFB020', N = 144, FPS = 30;
const html = `<!doctype html><html><head><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;background:transparent;overflow:hidden;font-family:Inter,sans-serif}
#scrim{position:absolute;inset:0;background:radial-gradient(ellipse 1100px 520px at 50% 60%,rgba(4,7,14,.78) 0%,rgba(4,7,14,.45) 50%,rgba(4,7,14,.12) 100%)}
#g{position:absolute;inset:0;transform-origin:960px 470px}
#word{position:absolute;left:0;right:0;top:560px;text-align:center;font:900 156px/1 'Inter Display',Inter;color:#fff;text-shadow:0 6px 34px rgba(0,0,0,.75)}
#word b{color:${AMB};font-weight:900}
#tag{position:absolute;left:0;right:0;top:752px;display:flex;align-items:center;justify-content:center;gap:28px;font:700 32px Inter;letter-spacing:12px;color:${AMB};text-shadow:0 2px 14px rgba(0,0,0,.8)}
.rule{height:3px;background:${AMB}}
</style></head><body><div id="scrim"></div><div id="g">
<svg width="1920" height="1080" style="position:absolute;inset:0">
 <defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#000" flood-opacity=".6"/></filter></defs>
 <g filter="url(#sh)">
  <g id="sL"><line id="lL" x1="-120" y1="-140" x2="912" y2="430" stroke="${AMB}" stroke-width="44" stroke-linecap="butt"/>
   <line id="dL1" x1="-120" y1="-140" x2="912" y2="430" stroke="rgba(0,0,0,.35)" stroke-width="2.5" stroke-dasharray="14 10" transform="translate(-8,14)"/>
   <line id="dL2" x1="-120" y1="-140" x2="912" y2="430" stroke="rgba(0,0,0,.35)" stroke-width="2.5" stroke-dasharray="14 10" transform="translate(8,-14)"/></g>
  <g id="sR"><line id="lR" x1="2040" y1="-140" x2="1008" y2="430" stroke="${AMB}" stroke-width="44" stroke-linecap="butt"/>
   <line id="dR1" x1="2040" y1="-140" x2="1008" y2="430" stroke="rgba(0,0,0,.35)" stroke-width="2.5" stroke-dasharray="14 10" transform="translate(8,14)"/>
   <line id="dR2" x1="2040" y1="-140" x2="1008" y2="430" stroke="rgba(0,0,0,.35)" stroke-width="2.5" stroke-dasharray="14 10" transform="translate(-8,-14)"/></g>
  <g id="buckle" transform="translate(960,445)">
   <rect x="-92" y="-62" width="184" height="124" rx="22" fill="#d9dde4" stroke="#fff" stroke-width="4"/>
   <rect x="-60" y="-34" width="120" height="68" rx="12" fill="#1a2233"/>
   <rect x="-34" y="-12" width="68" height="24" rx="6" fill="${AMB}"/>
  </g>
  <circle id="ring" cx="960" cy="445" r="100" fill="none" stroke="#fff" stroke-width="6" opacity="0"/>
 </g></svg>
<div id="word">STRAPPED <b>IN</b></div>
<div id="tag"><div class="rule" id="r1"></div><span>SPACEFLIGHT HISTORY</span><div class="rule" id="r2"></div></div>
</div><script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>1-Math.pow(1-clamp(x),3), back=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const len=Math.hypot(1032,570);
window.setT=t=>{
  document.getElementById('scrim').style.opacity=0.35+0.65*ease((t-0.6)/1.0);
  const s=ease((t-0.25)/0.7);                      // straps sweep in 0.25-0.95 s
  for(const id of ['lL','dL1','dL2','lR','dR1','dR2']){const e=document.getElementById(id);e.setAttribute('stroke-dasharray',id[0]=='l'?\`\${len} \${len}\`:'14 10');
    if(id[0]=='l'){e.style.strokeDashoffset=len*(1-s);} else {e.style.opacity=s>0.98?1:0;}}
  const b=clamp((t-0.95)/0.28), bk=document.getElementById('buckle');   // buckle snaps in at 0.95 s
  bk.setAttribute('transform',\`translate(960,445) scale(\${t<0.95?0:1.25*(0.6+0.4*back(b))})\`); bk.style.opacity=t<0.95?0:1;
  const r=clamp((t-0.95)/0.45), ring=document.getElementById('ring'); ring.setAttribute('r',100+260*ease(r)); ring.setAttribute('opacity',t<0.95?0:0.9*(1-r));
  const w=ease((t-1.05)/0.75), wd=document.getElementById('word');     // wordmark 1.05-1.8 s
  wd.style.opacity=w; wd.style.letterSpacing=(34*(1-w)+4)+'px'; wd.style.filter=\`blur(\${8*(1-w)}px)\`;
  const g=ease((t-1.5)/0.6), tg=document.getElementById('tag');        // tagline 1.5-2.1 s
  tg.style.opacity=g; tg.style.transform=\`translateY(\${18*(1-g)}px)\`;
  for(const id of ['r1','r2']) document.getElementById(id).style.width=(140*g)+'px';
  document.getElementById('g').style.transform=\`scale(\${1+0.035*clamp((t-1.0)/3.8)})\`; // slow push-in
};</script></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < N; i++) { await p.evaluate(t => window.setT(t), i / FPS); await p.screenshot({ path: `frames/f${String(i).padStart(3, '0')}.png`, omitBackground: true }); }
  await b.close(); console.log('frames', N);
})();
