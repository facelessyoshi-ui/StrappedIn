// Ep12 overlays and cards: one transparent overlay PNG per shot (labels, chapter cards, bubbles) and full-frame card PNGs.
const { chromium } = require('playwright'); const fs = require('fs');
const E = JSON.parse(fs.readFileSync('edl.json')); const OUT = 'ov'; fs.mkdirSync(OUT, { recursive: true });
const AMB = '#FFB020';
const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;font-family:Inter,sans-serif;color:#fff;overflow:hidden}
.tag{position:absolute;left:56px;top:44px;font:600 19px Inter;letter-spacing:2.5px;color:rgba(255,255,255,.78);text-shadow:0 1px 6px rgba(0,0,0,.8)}
.fx{position:absolute;right:56px;top:44px;font:700 17px Inter;letter-spacing:2.5px;color:${AMB};border:1.5px solid ${AMB};padding:6px 12px;border-radius:4px;background:rgba(0,0,0,.35)}
.grad{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(transparent,rgba(0,0,0,.62))}
.lab{position:absolute;left:56px;bottom:70px;max-width:1500px;border-left:8px solid ${AMB};padding:6px 0 6px 26px;font:800 50px/1.12 'Inter Display',Inter;letter-spacing:.5px;text-shadow:0 2px 12px rgba(0,0,0,.7)}
.dim{position:absolute;inset:0;background:rgba(4,7,14,.62)}
.center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.kick{font:700 24px Inter;letter-spacing:6px;color:${AMB};margin-bottom:10px}
.num{font:900 230px/1 'Inter Display',Inter;color:${AMB};text-shadow:0 6px 30px rgba(0,0,0,.6)}
.ctitle{font:800 66px/1.12 'Inter Display',Inter;max-width:1760px;margin-top:18px;text-shadow:0 3px 18px rgba(0,0,0,.7)}
.bubble{position:absolute;right:80px;bottom:90px;background:#fff;color:#0b0f19;border-radius:28px;padding:30px 40px;max-width:820px;box-shadow:0 10px 40px rgba(0,0,0,.45)}
.bubble b{display:block;font:800 46px/1.15 'Inter Display',Inter}.bubble span{display:block;margin-top:10px;font:700 22px Inter;letter-spacing:3px;color:#c47a00}
.bubble:after{content:'';position:absolute;right:70px;bottom:-26px;border:14px solid transparent;border-top:16px solid #fff;border-left:16px solid #fff}
.quote{font:700 italic 60px/1.2 'Inter Display',Inter;max-width:1400px;text-shadow:0 3px 18px rgba(0,0,0,.7)}.qm{font:900 140px/0.6 Inter;color:${AMB}}
.attr{margin-top:28px;font:700 26px Inter;letter-spacing:4px;color:${AMB}}
.btns{display:flex;gap:26px;margin-top:40px}.btn{font:800 34px Inter;padding:20px 36px;border-radius:14px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.5)}.btn.sub{background:#e62117;border-color:#e62117}
.card{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#16213a 0%,#0a0e19 70%)}
.big{font:900 96px/1.05 'Inter Display',Inter;max-width:1600px}.small{margin-top:22px;font:700 28px/1.35 Inter;letter-spacing:3px;color:${AMB};max-width:1500px}
.note{position:absolute;right:56px;bottom:40px;font:600 17px Inter;letter-spacing:2.5px;color:rgba(255,255,255,.55)}
svg{display:block;margin-bottom:34px}`;
const W = 'stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"', A = `stroke="${AMB}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"`;
const stars = Array.from({ length: 90 }, (_, i) => `<circle cx="${(i * 373) % 1920}" cy="${(i * 541) % 1080}" r="${i % 7 == 0 ? 1.8 : 1.1}" fill="#fff" opacity="${0.15 + (i % 5) * 0.08}"/>`).join('');
function art(k) {
  const sv = (w, h, b) => `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${b}</svg>`;
  const station = (x, y, sc = 1, oneWing = true) => `<g transform="translate(${x},${y}) scale(${sc})"><rect x="-150" y="-38" width="300" height="76" rx="10" ${W}/><rect x="150" y="-22" width="90" height="44" rx="6" ${W}/>${oneWing ? `<rect x="-120" y="38" width="90" height="70" ${A} stroke-dasharray="10 10"/>` : ''}<line x1="240" y1="0" x2="300" y2="0" ${W}/><rect x="300" y="-30" width="60" height="60" ${W}/><path d="M330 -30 L330 -110 M330 30 L330 110 M300 0 L220 0" ${W}/><rect x="300" y="-180" width="60" height="70" ${W}/><rect x="300" y="110" width="60" height="70" ${W}/></g>`;
  const cm = (x, y) => `<g transform="translate(${x},${y})"><rect x="-260" y="-80" width="170" height="160" ${W}/><path d="M-90 -80 L120 -22 L120 22 L-90 80 Z" ${W}/><path d="M-20 -60 L40 -43" stroke="${AMB}" stroke-width="9"/></g>`;
  const land = (o = '') => `<path d="M260 160 C330 120 440 140 470 230 C500 330 470 460 430 560 C400 640 330 690 300 650 C260 590 290 520 250 450 C210 380 190 260 260 160 Z" fill="#1d2a44" stroke="#3a4f78" stroke-width="3"/><path d="M1380 300 C1470 250 1620 260 1700 330 C1770 400 1760 520 1680 570 C1600 620 1480 600 1420 560 C1360 520 1330 430 1340 380 C1350 340 1360 315 1380 300 Z" fill="#1d2a44" stroke="#3a4f78" stroke-width="3"/><circle cx="330" cy="632" r="10" fill="#fff"/><text x="350" y="640" fill="#fff" font-size="26" font-weight="700" font-family="Inter">CAPE TOWN</text><circle cx="1400" cy="520" r="10" fill="#fff"/><text x="1240" y="565" fill="#fff" font-size="26" font-weight="700" font-family="Inter">PERTH</text><text x="230" y="120" fill="#8aa0c8" font-size="24" font-family="Inter" letter-spacing="4">AFRICA</text><text x="1450" y="250" fill="#8aa0c8" font-size="24" font-family="Inter" letter-spacing="4">AUSTRALIA</text>${o}`;
  const tgt = `<g transform="translate(620,820)"><circle r="34" ${A}/><path d="M-50 0 H50 M0 -50 V50" ${A}/></g><text x="670" y="890" fill="${AMB}" font-size="24" font-weight="700" font-family="Inter">AIM POINT</text>`;
  switch (k) {
    case 'satellite': return sv(1200, 420, station(420, 300, 0.8) + `<g transform="translate(900,90)"><rect x="-40" y="-26" width="120" height="52" rx="8" ${W}/><path d="M-40 0 h-80 M80 0 h80" ${W}/><rect x="-200" y="-30" width="80" height="60" ${A}/><rect x="160" y="-30" width="80" height="60" ${A}/><path d="M0 26 L-12 70" ${W}/></g><path d="M880 170 L560 250" stroke="#fff" stroke-width="3" stroke-dasharray="12 12"/>`);
    case 'ep1': return sv(400, 400, `<circle cx="200" cy="190" r="150" ${W}/><path d="M80 260 Q200 330 320 260" ${A}/><text x="200" y="215" text-anchor="middle" fill="${AMB}" font-size="96" font-weight="900" font-family="Inter Display">EP1</text>`);
    case 'pole': case 'pole2': return sv(1300, 460, cm(330, 300) + `<path d="M340 250 L330 170 M332 200 L380 165" ${W}/><circle cx="328" cy="150" r="20" ${W}/><path d="M380 165 L1000 60" stroke="${AMB}" stroke-width="8"/><path d="M1000 60 q30 -5 30 25 q0 25 -25 25" ${A}/><rect x="1000" y="120" width="240" height="70" ${W}/><path d="M1000 190 L1240 120" ${W}/>` + (k == 'pole2' ? `<circle cx="338" cy="262" r="44" ${A}/>` : ''));
    case 'probe': return sv(1300, 420, `<path d="M80 120 L320 80 L320 340 L80 300 Z" ${W}/><line x1="320" y1="210" x2="620" y2="210" stroke="#fff" stroke-width="10"/><path d="M1100 60 L700 160 L700 260 L1100 360 Z" ${W}/><circle cx="700" cy="210" r="22" ${A}/>` + [0, 1, 2].map(i => `<g transform="translate(${600 + i * 0},${170 + i * 40})"><path d="M-14 -14 L14 14 M14 -14 L-14 14" stroke="${AMB}" stroke-width="6"/></g>`).join(''));
    case 'memorial': return sv(600, 300, `<path d="M300 40 C380 60 420 140 400 220 L200 220 C180 140 220 60 300 40 Z" ${W}/><line x1="120" y1="260" x2="480" y2="260" ${A}/>`);
    case 'spray': return sv(400, 480, `<rect x="110" y="140" width="180" height="300" rx="24" ${W}/><rect x="160" y="90" width="80" height="50" ${W}/><rect x="185" y="60" width="30" height="30" ${A}/><path d="M215 72 h60 M235 60 l40 -20 M235 84 l40 20" ${A}/><text x="200" y="300" text-anchor="middle" fill="${AMB}" font-size="34" font-weight="900" font-family="Inter Display">SKYLAB</text><text x="200" y="340" text-anchor="middle" fill="#fff" font-size="24" font-weight="700" font-family="Inter">REPELLENT</text>`);
    case 'prize': return sv(700, 320, `<rect x="40" y="40" width="620" height="240" rx="18" ${W}/><rect x="70" y="70" width="560" height="180" rx="10" ${A}/><text x="350" y="185" text-anchor="middle" fill="#fff" font-size="92" font-weight="900" font-family="Inter Display">$10,000</text>`);
    case 'map0': return sv(1920, 1000, land(tgt));
    case 'map1': return sv(1920, 1000, land(tgt + `<path d="M650 800 C900 760 1150 640 1440 545" stroke="${AMB}" stroke-width="6" fill="none" stroke-dasharray="18 14"/><g transform="translate(1460,540)"><path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="#ff4d3d" stroke-width="9"/></g><text x="1490" y="530" fill="#ff8a7a" font-size="26" font-weight="800" font-family="Inter">ESPERANCE</text>`));
    case 'map2': return sv(1200, 520, `<line x1="80" y1="470" x2="1120" y2="470" ${W}/><line x1="200" y1="470" x2="200" y2="40" stroke="#3a4f78" stroke-width="3"/><path d="M1100 60 C800 120 500 260 260 400" stroke="${AMB}" stroke-width="6" fill="none" stroke-dasharray="18 12"/><circle cx="420" cy="320" r="16" fill="${AMB}"/><line x1="200" y1="320" x2="420" y2="320" stroke="#fff" stroke-dasharray="8 8" stroke-width="3"/><text x="215" y="305" fill="#fff" font-size="30" font-weight="800" font-family="Inter">10 MILES</text><text x="90" y="505" fill="#8aa0c8" font-size="22" font-family="Inter" letter-spacing="3">GROUND</text>`);
    case 'map3': return sv(1920, 1000, land(`<g transform="translate(1520,600)"><circle r="46" stroke="#4ade80" stroke-width="8" fill="none"/><path d="M-20 2 L-4 18 L24 -16" stroke="#4ade80" stroke-width="9" fill="none"/></g>`));
    case 'fine': case 'paid': return sv(700, 560, `<rect x="120" y="20" width="460" height="430" rx="8" fill="#f3efe4"/><text x="350" y="100" text-anchor="middle" fill="#1b1b1b" font-size="34" font-weight="900" font-family="Inter Display" letter-spacing="4">NOTICE</text><line x1="170" y1="130" x2="530" y2="130" stroke="#1b1b1b" stroke-width="3"/><text x="350" y="200" text-anchor="middle" fill="#1b1b1b" font-size="30" font-weight="700" font-family="Inter">LITTERING</text><text x="350" y="290" text-anchor="middle" fill="#1b1b1b" font-size="72" font-weight="900" font-family="Inter Display">A$400</text>` + [330, 360, 390].map(y => `<line x1="190" y1="${y}" x2="510" y2="${y}" stroke="#bbb" stroke-width="4"/>`).join('') + (k == 'paid' ? `<g transform="translate(470,470) rotate(-14) scale(.7)"><rect x="-200" y="-70" width="400" height="140" rx="14" stroke="#d81e1e" stroke-width="10" fill="rgba(216,30,30,.08)"/><text x="0" y="32" text-anchor="middle" fill="#d81e1e" font-size="96" font-weight="900" font-family="Inter Display">PAID</text></g>` : ''));
    case 'reentry': return sv(1300, 380, [0, 1, 2, 3, 4].map(i => `<path d="M${120 + i * 40} ${60 + i * 55} L${900 + i * 60} ${150 + i * 45}" stroke="${i % 2 ? AMB : '#fff'}" stroke-width="${8 - i}" stroke-linecap="round" opacity="${1 - i * 0.12}"/><circle cx="${900 + i * 60}" cy="${150 + i * 45}" r="${12 - i * 1.5}" fill="${AMB}"/>`).join('') + `<line x1="60" y1="360" x2="1240" y2="360" stroke="#3a4f78" stroke-width="4"/>`);
    case 'pending': return sv(800, 300, `<rect x="20" y="20" width="760" height="260" rx="20" stroke="#fff" stroke-width="4" fill="none" stroke-dasharray="20 16"/>`);
    case 'intro': return sv(10, 10, '');
  }
  return '';
}
const SCHEM = new Set(['satellite', 'pole', 'pole2', 'probe', 'map0', 'map1', 'map2', 'map3']);
function cardHTML(c, tag) {
  const [k, big, small] = c; const isMap = k.startsWith('map') && k != 'map2';
  const body = isMap ? `<div style="position:absolute;left:0;top:90px">${art(k)}</div><div style="position:absolute;left:0;right:0;top:80px;text-align:center"><div class="big" style="font-size:76px;margin:0 auto">${big}</div><div class="small" style="margin:12px auto 0">${small}</div></div>`
    : `<div class="center">${art(k)}<div class="big">${big}</div>${small ? `<div class="small">${small}</div>` : ''}</div>`;
  return `<div class="card"><svg width="1920" height="1080" style="position:absolute;inset:0;margin:0">${stars}</svg></div>${body}${tag ? `<div class="tag">${tag}</div>` : ''}${SCHEM.has(k) ? '<div class="note">SCHEMATIC · NOT TO SCALE</div>' : ''}`;
}
function ovHTML(s, ons, tag) {
  let h = tag ? `<div class="tag">${tag}</div>` : '';
  if (!ons || ons == '—' || ons == 'Recap list') return h;
  let m;
  if ((m = ons.match(/^#(\d) (.*)$/))) return `<div class="dim"></div><div class="center"><div class="kick">STRAPPED IN · SKYLAB 2</div><div class="num">${m[1]}</div><div class="ctitle">${m[2]}</div></div>` + h;
  if (ons.startsWith('Title:')) return `<div class="dim" style="background:rgba(4,7,14,.45)"></div><div class="center"><div class="kick" style="font-size:34px;letter-spacing:10px;color:#fff">WHAT IT WAS LIKE INSIDE</div><div class="num" style="font-size:190px">SKYLAB 2</div></div>` + h;
  if (ons.startsWith('Comment bubble:')) return `<div class="bubble"><b>${ons.replace('Comment bubble: ', '')}</b><span>TELL ME IN THE COMMENTS</span></div>` + h;
  if (ons.startsWith('Quote card:')) { const q = ons.match(/"(.*)" — (.*)/); return `<div class="dim" style="background:rgba(4,7,14,.55)"></div><div class="center"><div class="qm">“</div><div class="quote">It took a fair amount longer to use than you might expect, but you come out smelling good.</div><div class="attr">— ${q[2]} · SKYLAB 2, 1973</div></div>` + h; }
  if (ons.startsWith('LIKE ·')) return `<div class="dim" style="background:rgba(4,7,14,.5)"></div><div class="center"><div class="kick" style="font-size:30px">STRAPPED IN</div><div class="ctitle" style="font-size:72px">ENJOYING THE MISSION?</div><div class="btns"><div class="btn">👍 LIKE</div><div class="btn">💬 COMMENT</div><div class="btn">↗ SHARE</div><div class="btn sub">🔔 SUBSCRIBE</div></div></div>` + h;
  if (ons == 'End screen') return `<div class="dim" style="background:rgba(4,7,14,.55)"></div><div style="position:absolute;left:150px;top:300px;width:900px;height:506px;border:4px dashed rgba(255,255,255,.55);border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="kick">NEXT MISSION</div><div class="ctitle" style="font-size:64px;margin:0">GEMINI 8 · MARCH 1966</div></div><div style="position:absolute;left:1260px;top:400px;width:330px;height:330px;border-radius:50%;border:4px dashed rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center;font:800 34px Inter">SUBSCRIBE</div><div style="position:absolute;left:0;right:0;top:130px;text-align:center;font:800 54px 'Inter Display'">SEE YOU ON THE NEXT MISSION</div>` + h;
  let fx = '';
  if (ons.startsWith('EFFECT ADDED · ')) { fx = '<div class="fx">EFFECT ADDED</div>'; ons = ons.replace('EFFECT ADDED · ', ''); }
  if (ons.startsWith('ILLUSTRATION')) return h;
  const up = [22, 25, 29, 77, 117].includes(s.n) ? ' style="bottom:330px"' : '';
  return `<div class="grad"></div><div class="lab"${up}>${ons}</div>${fx}` + h;
}
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const shot = async (html, f, transparent) => { await p.setContent(`<html><head><style>${css}</style></head><body style="background:${transparent ? 'transparent' : '#0a0e19'}">${html}</body></html>`); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: `${OUT}/${f}`, omitBackground: transparent }); };
  for (const s of E.segs) {
    if (s.kind == 'card') await shot(cardHTML(s.card, s.tag), `card_${s.n}.png`, false);
    if (s.kind == 'recap') {
      for (const [i, r] of s.parts.entries()) {
        if (r.k == 'card') await shot(cardHTML(r.card, 'OUR GRAPHIC · SCHEMATIC'), `card_${s.n}_${i}.png`, false);
        const tg = r.k == 'photo' ? 'NASA PHOTO · ' + r.id.toUpperCase() : (r.k == 'film' ? r.tag : '');
        await shot(`<div class="dim" style="background:rgba(4,7,14,.35)"></div><div class="center"><div class="ctitle" style="font-size:96px;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.85)">${r.txt}</div></div>` + (tg ? `<div class="tag">${tg}</div>` : ''), `ov_${s.n}_${i}.png`, true);
      }
      continue;
    }
    const tag = s.kind == 'card' ? '' : s.tag; const ons = s.kind == 'card' ? '' : s.ons;
    if (s.kind != 'card') await shot(ovHTML(s, ons, tag), `ov_${s.n}.png`, true);
  }
  await b.close(); console.log('done');
})();
