import sys
sys.path.insert(0, "/tmp/claude-0/s/848832491506/scratchpad/report")
from charts import hbar, retention, BLUE, ORANGE

F7 = [(0, 1.0), (.05, .7453), (.10, .7264), (.15, .6981), (.20, .6604), (.25, .6604), (.30, .6321), (.35, .6226),
      (.40, .6132), (.45, .5849), (.50, .5755), (.55, .5472), (.60, .5472), (.65, .5472), (.70, .5472), (.75, .5660),
      (.80, .5189), (.85, .4906), (.90, .4623), (.95, .4434), (1.0, .4057)]
A10 = [(0, .9949), (.05, .6051), (.10, .3949), (.15, .3744), (.20, .359), (.25, .3231), (.30, .3026), (.35, .3026),
       (.40, .3026), (.45, .3128), (.50, .2923), (.55, .2769), (.60, .2923), (.65, .2769), (.70, .2718), (.75, .2462),
       (.80, .2359), (.85, .2103), (.90, .2103), (.95, .2051), (1.0, .1231)]

traffic_views = hbar([("Shorts feed", 9882), ("Subscriber feeds", 681), ("Suggested videos", 321),
                      ("YouTube search", 316), ("Other YouTube pages", 136), ("Everything else", 51)],
                     "Views by traffic source")
traffic_mpv = hbar([("Suggested videos", 5.9), ("Direct / unknown", 4.0), ("Channel page", 3.2),
                    ("Subscriber feeds", 0.77), ("YouTube search", 0.36), ("Shorts feed", 0.18)],
                   "Minutes watched per view", fmt=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
age = hbar([("65+", 36.1), ("55–64", 20.8), ("45–54", 16.2), ("35–44", 15.9), ("25–34", 10.0), ("13–17", 0.9)],
           "Viewer age", width=300, label_w=60, fmt=lambda v: f"{v:.1f}%")
device = hbar([("TV", 2.79), ("Desktop", 0.50), ("Tablet", 0.39), ("Mobile", 0.23)],
              "Minutes per view by device", width=300, label_w=60, fmt=lambda v: f"{v:.2f} min")
ret = retention([("Friendship 7 · 136 views", BLUE, F7), ("Apollo 10 · 619 views", ORANGE, A10)])

O = '<span class="tag obs">Observed</span>'
I = '<span class="tag int">Interpretation</span>'
H = '<span class="tag hyp">Hypothesis</span>'
R = '<span class="tag rec">Recommendation</span>'

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Strapped In — Channel Strategy and 90-Day Plan</title>
<style>
@page {{ size: Letter; margin: 0.62in 0.66in 0.7in 0.66in; }}
:root {{ --ink:#191919; --ink2:#555; --ink3:#777; --rule:#e2e2e2; --amber:#c77700; --amber-soft:#fff4e0;
        --blue-soft:#eaf2fc; --green-soft:#e8f5ea; --violet-soft:#efebfc; --panel:#f7f7f5; }}
* {{ box-sizing:border-box; }}
html {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
body {{ font-family: Inter, "Liberation Sans", sans-serif; color:var(--ink); font-size:9.25pt; line-height:1.42; margin:0; background:#fff; }}
h1 {{ font-family:"Inter Display", Inter, sans-serif; font-weight:800; font-size:30pt; line-height:1.05; margin:0 0 10pt; letter-spacing:-0.01em; }}
h2 {{ font-family:"Inter Display", Inter, sans-serif; font-weight:700; font-size:16pt; margin:0 0 8pt; padding-top:2pt; break-after:avoid; }}
h2 .num {{ color:var(--amber); margin-right:6pt; }}
h3 {{ font-size:10.8pt; font-weight:700; margin:12pt 0 4pt; break-after:avoid; }}
p {{ margin:0 0 6pt; }}
ul, ol {{ margin:0 0 6pt; padding-left:15pt; }}
li {{ margin-bottom:2.5pt; }}
.section {{ break-before:page; }}
.flow {{ margin-top:16pt; }}
.lede {{ font-size:11pt; color:var(--ink2); }}
.small {{ font-size:8.4pt; color:var(--ink2); }}
.tag {{ display:inline-block; font-size:6.8pt; font-weight:700; letter-spacing:.04em; text-transform:uppercase;
        padding:1pt 4pt; border-radius:3pt; margin-right:4pt; vertical-align:1pt; }}
.obs {{ background:var(--blue-soft); color:#1d5fae; }}
.int {{ background:var(--panel); color:#555; border:0.6pt solid #d6d6d6; }}
.hyp {{ background:var(--violet-soft); color:#4f37b8; }}
.rec {{ background:var(--amber-soft); color:#8a5300; }}
table {{ width:100%; border-collapse:collapse; margin:4pt 0 8pt; font-size:8.5pt; break-inside:auto; }}
th {{ text-align:left; font-weight:700; border-bottom:1.2pt solid var(--ink); padding:4pt 5pt; vertical-align:bottom; }}
td {{ border-bottom:0.6pt solid var(--rule); padding:3.6pt 5pt; vertical-align:top; }}
tr {{ break-inside:avoid; }}
td.n, th.n {{ text-align:right; font-variant-numeric: tabular-nums; white-space:nowrap; }}
tr.us td {{ background:var(--amber-soft); font-weight:600; }}
.callout {{ background:var(--amber-soft); border-left:3pt solid var(--amber); padding:8pt 10pt; margin:8pt 0; break-inside:avoid; }}
.callout p:last-child {{ margin-bottom:0; }}
.panel {{ background:var(--panel); padding:8pt 10pt; border-radius:4pt; margin:6pt 0; break-inside:avoid; }}
.kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:6pt; margin:8pt 0 10pt; }}
.kpi {{ border:0.8pt solid var(--rule); border-radius:4pt; padding:7pt 8pt; }}
.kpi .v {{ font-family:"Inter Display"; font-weight:700; font-size:17pt; line-height:1.1; }}
.kpi .l {{ font-size:7.8pt; color:var(--ink2); }}
.two {{ display:grid; grid-template-columns:1fr 1fr; gap:14pt; }}
.fig {{ break-inside:avoid; margin:6pt 0 8pt; }}
.fig .cap {{ font-size:8pt; font-weight:700; margin-bottom:3pt; }}
.fig .src {{ font-size:7.4pt; color:var(--ink3); margin-top:2pt; }}
.cover {{ height:9.4in; display:flex; flex-direction:column; justify-content:space-between; }}
.cover .band {{ height:5pt; background:var(--amber); width:90pt; margin-bottom:18pt; }}
.cover .meta td {{ border:none; padding:2pt 10pt 2pt 0; font-size:9pt; }}
.cover .meta td:first-child {{ color:var(--ink2); width:120pt; }}
.legend-tags span {{ margin-right:10pt; }}
.concept {{ border:0.8pt solid var(--rule); border-radius:4pt; padding:7pt 9pt; margin-bottom:6pt; break-inside:avoid; }}
.concept .t {{ font-weight:700; font-size:10pt; }}
.concept .m {{ font-size:7.8pt; color:var(--amber); font-weight:700; text-transform:uppercase; letter-spacing:.04em; margin-bottom:2pt; }}
.phase {{ break-inside:avoid; margin-bottom:8pt; }}
.phase h3 {{ margin-top:6pt; }}
.exec h3 {{ margin-top:9pt; }} .exec td {{ padding:2.8pt 5pt; }} .exec .kpis {{ margin:6pt 0 6pt; }} .exec .callout {{ margin:6pt 0; padding:6pt 9pt; }}
</style></head><body>

<!-- COVER -->
<div class="cover">
  <div>
    <div class="band"></div>
    <div class="small" style="text-transform:uppercase;letter-spacing:.08em;font-weight:700;color:var(--amber)">Channel strategy report</div>
    <h1>Strapped In:<br>standing out in a crowded<br>spaceflight-history niche</h1>
    <p class="lede">An evidence-based audit, competitor comparison and 90-day plan for
    @StrappedInSpaceflightHistory, built from NexLev MCP data.</p>
  </div>
  <div>
    <table class="meta">
      <tr><td>Prepared</td><td>December 15, 2026</td></tr>
      <tr><td>Version</td><td>v4, revised December 15, 2026: v2 added corrections and a new §10 plan to compete and reach broader audiences; v3 and v4 are proofreading passes (changes listed in Appendix A)</td></tr>
      <tr><td>Channel</td><td>StrappedIn-SpaceflightHistory (UCWul8Shh8QFy985TeYsBwWw)</td></tr>
      <tr><td>Own-channel data period</td><td>Nov 13 – Dec 14, 2026 (YouTube Analytics via NexLev; daily rows end Dec 12)</td></tr>
      <tr><td>Competitor data</td><td>Public snapshots and NexLev estimates retrieved Dec 15, 2026</td></tr>
      <tr><td>Sources</td><td>NexLev MCP: channel overview, analytics, traffic, demographics, devices, retention,
      top videos, niche overview, similar channels (66), batch channel metrics, channel video lists</td></tr>
    </table>
    <div class="panel legend-tags small" style="margin-top:14pt">
      <b>How to read this report.</b> Every claim is labeled:
      {O} a number taken from NexLev data &nbsp; {I} what the numbers suggest
      &nbsp; {H} an untested bet to be measured &nbsp; {R} what to do.
      Nothing here is a forecast or a guarantee of performance.
    </div>
  </div>
</div>

<!-- 1 EXEC SUMMARY -->
<div class="section exec" style="font-size:8.7pt">
<h2><span class="num">1</span>Executive summary</h2>

<div class="kpis">
  <div class="kpi"><div class="v">10</div><div class="l">subscribers (+14 / −4 in period)</div></div>
  <div class="kpi"><div class="v">11,387</div><div class="l">views, Nov 13 – Dec 12</div></div>
  <div class="kpi"><div class="v">87%</div><div class="l">of views from the Shorts feed</div></div>
  <div class="kpi"><div class="v">60%</div><div class="l">of watch time from long videos (≈10% of views)</div></div>
</div>

<h3>Where the channel stands</h3>
<p>{O} Strapped In is about 4½ weeks old, with 12 long videos (the twelfth premiered Dec 14) and 26 Shorts. Shorts bring most
views but almost none of the value: long videos earned about 2,660 of 4,437 watch minutes and converted viewers to
subscribers at roughly 4.6 per 1,000 views, against about 0.8 per 1,000 for Shorts. The 11 live long videos have 4–619
views each (median 36).</p>
<p>{O} The niche is crowded and very new. NexLev's similar-channel search found 66 related channels; 42 were created
after Sep 1, 2026. Several post the <i>same stories</i> we do within days: the Apollo 10 lunar module spin appears on at
least five channels, and Gemini 8 (our planned episode 13) on at least five.</p>
<p>{I} The videos themselves are not the main problem: Friendship 7 keeps 41% of viewers to the very end. The problems are
reach (YouTube appears to show the long videos to few people; impressions data from Studio is needed to confirm) and sameness (our topics and titles look like everyone else's).</p>

<h3>The biggest opportunity</h3>
<div class="callout">
<p>{H} <b>Own the "real audio, real time" lane for an older, lean-back audience.</b> Our viewers skew older
(57% are 55+, 92% male); TV viewers average 2.8 minutes per view against 0.23 on mobile (likely partly because Shorts are
watched on phones). Retro Space HD's cockpit- and cabin-audio uploads (about four years old; 833K–951K views; top estimated RPM in the set,
$8.60) suggest lasting demand for the crews' real voices. Rivals lean on AI renders, 3D or "where is it now"; none we
sampled tells famous missions minute by minute in the crew's own voices, with real NASA film and humor.</p>
</div>

<h3>The single most important recommendation</h3>
<p>{R} Reposition Strapped In from "another near-disaster story channel" to <b>the mission, as the crew heard it</b>:
famous flights told on the mission clock and built around real air-to-ground and onboard audio. Pair it with a two-week
packaging reset of the 11 live videos and an anthology every 2–3 weeks; Shorts become trailers. §10 sets out the step-by-step plan.</p>

<h3>Top five actions (ranked by likely impact ÷ effort)</h3>
<table>
<tr><th>#</th><th>Action</th><th>Evidence it rests on</th><th>Impact</th><th>Effort</th></tr>
<tr><td>1</td><td>Packaging reset: new titles, thumbnails and search-first descriptions on all 11 live videos</td><td>Same-story video from a channel as new as ours: 96K (Orbit Files, Apollo 10; a single outlier) vs 619 for ours</td><td>High</td><td>Low</td></tr>
<tr><td>2</td><td>Adopt the "mission clock + real audio" format and brand marker on every new long video</td><td>Older/TV audience; audio-led archive channel's top uploads; competitors' formats differ</td><td>High</td><td>Medium</td></tr>
<tr><td>3</td><td>Re-angle episode 13 (Gemini 8) or swap it for a less-crowded famous mission</td><td>≥5 Gemini 8 videos since mid-November, none above 1.2K views</td><td>Med–High</td><td>Low</td></tr>
<tr><td>4</td><td>Anthology long-form every 2–3 weeks (25–35 min) from existing footage</td><td>Orbit Archive's anthology uploads get 52K and 63K views against a 7.8K channel average</td><td>Med–High</td><td>Medium</td></tr>
<tr><td>5</td><td>Cut Shorts to 1–2 trailers per episode, each linked to its long video</td><td>87% of views but ≈0.8 subs per 1,000 views; 0.18 min per view</td><td>Medium</td><td>Low</td></tr>
</table>
</div>

<!-- 2 NICHE -->
<div class="flow">
<h2><span class="num">2</span>What niche the channel is actually in</h2>
<p>The niche was determined from the channel's content and audience signals rather than assumed.</p>
<table>
<tr><th style="width:26%">Signal</th><th>What NexLev shows</th></tr>
<tr><td>Content</td><td>{O} All 12 long videos tell one crewed spaceflight or test-flight story (1959–1984):
Voskhod 1 & 2, Soyuz T-10, X-15, MMU, Apollo–Soyuz, Apollo 10–13, Friendship 7, Skylab 2. Each runs about 10½–13 minutes, narrated over NASA archive film; most
center on danger, a near-miss or an odd human detail.</td></tr>
<tr><td>Classification</td><td>{O} NexLev batch metrics: category "space & exploration", format "documentary", faceless,
US top country. Channel keywords: space history, Apollo, Gemini, Mercury, "what it was like", "inside a spacecraft".</td></tr>
<tr><td>Audience</td><td>{O} 92.3% male; 65+ is the largest age band (36.1%), 55–64 next (20.8%); 64% of views from the
US, then UK, India, Canada and Germany.</td></tr>
<tr><td>Peer set</td><td>{O} NexLev's closest matches (similarity 69–92) are all faceless, archive-footage space-history
channels created in Oct–Nov 2026: Space Story Archive, Flight Record, Orbit Files, Eyecatch, Nebulorium, Mission Saved,
Fault Report, Orbit Archive and Space Mission.</td></tr>
</table>
<div class="callout"><p>{I} <b>Niche:</b> faceless, archive-footage documentaries about crewed spaceflight history
(mainly the 1960s–80s), told through danger and the human experience inside the spacecraft. It is a sub-niche of the
broad space-documentary category (Dark Space, The Space Race), with a distinctly older, male, US-centered audience.</p></div>
<p class="small">Caveat: the demographic data covers all views in the period, and 87% of those were Shorts. The
long-video audience may differ; YouTube Analytics in Studio can filter demographics by content type.</p>
</div>

<!-- 3 AUDIT -->
<div class="section">
<h2><span class="num">3</span>Channel audit</h2>

<h3>Performance at a glance (Nov 13 – Dec 14, 2026)</h3>
<table>
<tr><th>Metric</th><th class="n">Value</th><th>Note</th></tr>
<tr><td>Views / engaged views</td><td class="n">11,387 / 5,195</td><td>{O} Daily rows to Dec 12</td></tr>
<tr><td>Watch time</td><td class="n">4,437 min (74 h)</td><td>{O} ≈2,660 min from long videos</td></tr>
<tr><td>Average view duration (all)</td><td class="n">1:55</td><td>{O} Dominated by Shorts</td></tr>
<tr><td>Subscribers gained / lost</td><td class="n">14 / 4</td><td>{O} 10 at Dec 15</td></tr>
<tr><td>Likes / comments / shares</td><td class="n">151 / 5 / 13</td><td>{O}</td></tr>
<tr><td>Shorts vs long views (lifetime)</td><td class="n">91.9% / 8.1%</td><td>{O} 10,419 vs 914</td></tr>
<tr><td>Long videos: views each</td><td class="n">4 – 619</td><td>{O} Median 36</td></tr>
<tr><td>Monetization</td><td class="n">Not yet</td><td>{O} Partner Program needs 1,000 subscribers plus 4,000 public long-form watch hours in the past 12 months (or 10M Shorts views in 90 days); verify current thresholds</td></tr>
</table>

<div class="two">
  <div class="fig"><div class="cap">Views by traffic source</div>{traffic_views}
  <div class="src">NexLev get_my_traffic_sources, Nov 13 – Dec 14, 2026</div></div>
  <div class="fig"><div class="cap">Minutes watched per view, by source</div>{traffic_mpv}
  <div class="src">Same data: watch minutes ÷ views</div></div>
</div>
<p>{I} Suggested-video traffic is small (321 views) but is the most valuable source: 5.9 minutes per view, more than 30× the
Shorts feed. Growing suggested and home-page traffic for long videos is the core job of the plan.</p>

<div class="fig"><div class="cap">Audience retention: Friendship 7 vs Apollo 10 (the two curves pulled)</div>{ret}
<div class="src">NexLev get_my_audience_retention (lifetime). Small samples: 136 and 619 views.</div></div>
<p>{O} Friendship 7 keeps 73% at the 10% mark and 41% at the end; NexLev's relative-retention score puts it around the
middle of similar-length YouTube videos (0.38–0.66). Apollo 10 loses 60% of viewers in its first 10% (≈75 s) and sits
mostly below the median (0.21–0.59). {I} Openings vary a lot; the Friendship 7 cold open is the model to copy.</p>

<div class="two">
  <div class="fig"><div class="cap">Viewer age (share of views)</div>{age}
  <div class="src">NexLev get_my_audience_demographics, Nov 13 – Dec 14</div></div>
  <div class="fig"><div class="cap">Minutes per view, by device</div>{device}
  <div class="src">NexLev get_my_device_report: TV 566 views, 1,577 min</div></div>
</div>

<h3>Strengths</h3>
<ul>
<li>{O} <b>Content holds attention when people start it.</b> Long-video average view durations: Friendship 7 6:50
(58%), X-15 5:23, Apollo 13 5:21, Apollo 12 5:13.</li>
<li>{O} <b>Long videos convert.</b> About 5 of the 13 attributable new subscribers came from ~1,100 long-video views.</li>
<li>{O} <b>Shorts can reach people.</b> Five Shorts passed 800 views (B-52 drop 1,548; X-15 explosions 1,380).</li>
<li>{I} <b>Craft assets competitors lack:</b> real mission audio already in use (seven NASA clips in the Friendship 7 episode;
1973 crew radio in a Skylab 2 Short), fact-checked scripts, humor, a consistent narration voice (AI-generated), and a footage library (Skylab, Apollo, Mercury, X-15) that can be reused.</li>
</ul>
<h3>Weaknesses</h3>
<ul>
<li>{O} <b>Little recommendation reach for long videos:</b> suggested 321 views; no browse/home traffic appears in the
source list for the period.</li>
<li>{O} <b>Uneven openings:</b> Apollo 10 keeps only 39% of viewers by the 10% mark.</li>
<li>{O} <b>Shorts don't feed the long videos:</b> 9,882 Shorts-feed views, ~8 subscribers, and long videos still
average a few dozen views.</li>
<li>{O} <b>Inconsistent packaging:</b> five Shorts still have all-caps titles (2–164 views); Analytics still lists an
old, truncated Friendship 7 title ("…(Friendship 7"), but the public page showed the new title on Dec 14, so this looks
like an Analytics display lag rather than an error.</li>
<li>{O} <b>Skylab 2 shows no views yet:</b> it premiered Dec 14, but on Dec 15 NexLev returned 0 views and no analytics
rows. Episode 8 showed the same pattern earlier, so check its visibility and processing in Studio.</li>
</ul>
<h3>Gaps</h3>
<ul>
<li>{O} <b>Topic overlap:</b> most recent episodes cover stories that two or more new channels also published (see §4).</li>
<li>{I} <b>No format that only Strapped In does.</b> Competitors who break out own a repeatable format (§4).</li>
<li>{O} <b>Length:</b> our long videos average 11.7 min; most monetized peers in the set average 18–22 min
(NexLev estimates; MERIDIAN, at 11.4, is the exception).</li>
</ul>
</div>

<!-- 4 COMPETITORS -->
<div class="section">
<h2><span class="num">4</span>Competitor comparison</h2>
<p>Competitors were chosen from NexLev's niche overview and similar-channel search (66 channels), keeping the closest
format matches plus the faceless channels that are clearly winning. Figures are NexLev estimates retrieved Dec 15, 2026.</p>
<table>
<tr><th>Channel</th><th>Created</th><th class="n">Subs</th><th class="n">Avg views/video</th><th class="n">Avg length</th><th>Monetized (est.)</th><th>Signature format</th></tr>
<tr><td>Forgotten Orbit</td><td>Jul 2026</td><td class="n">5,480</td><td class="n">109,277</td><td class="n">18.0 min</td><td>Yes · $5.35 RPM</td><td>"Where Is [famous craft] Now"</td></tr>
<tr><td>MERIDIAN</td><td>Oct 2026</td><td class="n">5,930</td><td class="n">137,793</td><td class="n">11.4 min</td><td>Yes · $2.15</td><td>3D reconstructions of disasters (cross-topic)</td></tr>
<tr><td>Space Mission</td><td>Oct 2026</td><td class="n">2,480</td><td class="n">21,437</td><td class="n">18.2 min</td><td>Yes · $6.04</td><td>"What It Was Like to [X] Inside [craft]"; explainers; comparisons</td></tr>
<tr><td>Charlotte M. Quin</td><td>Oct 2026</td><td class="n">1,150</td><td class="n">15,386</td><td class="n">15.5 min</td><td>No · $3.37</td><td>"Spend N Days Inside [craft]"</td></tr>
<tr><td>Orbit Archive</td><td>Oct 2026</td><td class="n">733</td><td class="n">7,785</td><td class="n">16.0 min</td><td>No · $3.77</td><td>"What Went Wrong on Every [program]" anthologies, "Real NASA Footage"</td></tr>
<tr><td>Orbit Files</td><td>Nov 2026</td><td class="n">113</td><td class="n">10,811</td><td class="n">11.0 min</td><td>No · $2.26</td><td>Mission near-misses (one 96K outlier)</td></tr>
<tr><td>Retro Space HD</td><td>2017</td><td class="n">38,700</td><td class="n">16,275</td><td class="n">21.9 min</td><td>Yes · $8.60</td><td>Restored film with cockpit/onboard audio; full missions</td></tr>
<tr class="us"><td>Strapped In</td><td>Nov 2026</td><td class="n">10</td><td class="n">291</td><td class="n">11.7 min</td><td>No · $2.86</td><td>Near-disaster mission stories with humor</td></tr>
</table>
<p class="small">RPM and monetization are NexLev model estimates (confidence 0.97–0.99), not confirmed earnings. "Avg
views/video" is NexLev's figure; for small channels one outlier can dominate it. Our 291 includes Shorts; our long videos' median is 36.</p>

<h3>What the winning videos have in common</h3>
<table>
<tr><th style="width:30%">Pattern</th><th>Evidence (views, NexLev public snapshot Dec 15)</th></tr>
<tr><td>{O} A <b>repeatable format</b>, not just a topic</td><td>Forgotten Orbit: "Where Is Tereshkova's Vostok 6 Capsule Now" 549K, "Where Is Apollo 11 Now" 371K, 20+ entries in one format. MERIDIAN: "Challenger: After the Breakup (3D Reconstruction)" 994K.</td></tr>
<tr><td>{O} <b>Famous craft</b> in the title</td><td>Space Mission: Lunar Module sleep 157K, Mercury 140K, Space Shuttle 115K, Vostok 1 104K, Saturn V 92K.</td></tr>
<tr><td>{O} <b>Anthologies</b> across a whole program</td><td>Orbit Archive: "What Happened to Every Man Who Walked on the Moon" 63K (30 min), "What Went Wrong on Every Apollo Mission" 52K (37 min). Forgotten Orbit: "All Eleven Apollo Capsules" 219K.</td></tr>
<tr><td>{O} <b>Authentic audio</b> as the draw</td><td>Retro Space HD: "STS-88 Launch – Cabin Audio" 951K; "STS-65 Landing – Cockpit Camera Audio" 833K; full-mission films 68K–392K. All are 1–4 years old, so these are lifetime totals.</td></tr>
<tr><td>{O} <b>No Shorts</b></td><td>NexLev batch metrics report no Shorts for any of the seven competitors above (its similar-channel endpoint disagrees for Orbit Archive).</td></tr>
<tr><td>{I} Returns from the plain formula have <b>dropped</b></td><td>{O} Space Mission's newer "What It Was Like" uploads draw 416–6.0K (ISS 416, Apollo 12 launch 541, Apollo 10 LM 6.0K), against 92K–157K for its early hits; its newer comparison videos range from 396 to 36K.</td></tr>
</table>

<h3>Same story, very different results</h3>
<table>
<tr><th>Story</th><th class="n">Strapped In</th><th>Other versions (views)</th></tr>
<tr><td>Apollo 10 lunar module spin</td><td class="n">619</td><td>Orbit Files 96K (8:50, "8 Seconds Out of Control Above the Moon"); Space Mission 6.0K; Mission Saved 1.7K; Space Story Archive 769</td></tr>
<tr><td>Gemini 8 spin (our planned ep. 13)</td><td class="n">—</td><td>Orbit Files 1.2K; Eyecatch 312; Flight Record 305; Mission Saved 167; Space Story Archive 120</td></tr>
<tr><td>Friendship 7 heat shield</td><td class="n">136</td><td>Space Story Archive 221; Edge of Tolerance 3</td></tr>
<tr><td>Apollo 12 lightning</td><td class="n">49</td><td>Space Mission 541; Fault Report 131; Orbit Archive (second channel of that name) 85</td></tr>
<tr><td>Apollo–Soyuz toxic gas</td><td class="n">23</td><td>Orbit Archive 3.2K</td></tr>
<tr><td>Voskhod 2 spacewalk</td><td class="n">11</td><td>Space Mission 2.2K; Orbit Files 369</td></tr>
<tr><td>Skylab</td><td class="n">0 so far</td><td>Forgotten Orbit "Where Is Skylab Now" 122K; Orbit Archive "Skylab Mutiny" 1.2K; Mission Saved 489</td></tr>
</table>
<p>{I} The same story can get 96K or 619 views. Topic alone does not decide performance; format, packaging and
factors we cannot see (timing, thumbnails, early distribution) matter more. Gemini 8 is crowded with retellings that all stalled, so a plain retelling is the weakest option for episode 13.</p>

<h3>Unmet audience needs</h3>
<ul>
<li>{H} <b>"Let me hear it as it happened."</b> Older viewers who remember these missions want the real voices and a
real-time feel. Retro Space HD serves raw footage but no story; the new channels serve story but rely on AI visuals,
3D or narration alone.</li>
<li>{H} <b>Long, calm viewing on a TV.</b> Our TV viewers average 2.8 min per view (TV views are probably mostly long videos, so treat this as a hint); competitors winning on
anthologies run 25–37 minutes.</li>
<li>{H} <b>Trust.</b> Several competitors mix AI imagery with archive film. "Real NASA film, the real crew's voices, and any
AI shot labeled on screen" is a promise we can keep and say out loud, provided our few AI dramatizations stay rare and labeled.</li>
</ul>
</div>

<!-- 5 STRATEGY -->
<div class="section">
<h2><span class="num">5</span>Positioning and content strategy</h2>
<div class="callout"><p><b>Positioning:</b> <i>Strapped In puts you in the seat for history's famous spaceflights,
minute by minute, in the crew's own voices. Real NASA film and real cockpit audio (any rare AI shot labeled on screen),
plus the human details (and jokes) the crews told themselves.</i></p>
<p class="small" style="margin-top:4pt">Note: the narration itself is an AI voice. The promise is about the footage
and the crew audio, so it stays true. Follow YouTube's altered or synthetic content disclosure rules wherever they apply.</p></div>

<h3>Why this is differentiated, not copied</h3>
<table>
<tr><th>Competitor lane</th><th>What they own</th><th>Where Strapped In stands apart</th></tr>
<tr><td>Space Mission</td><td>Experience listicles mixing AI renders with archive film (per NexLev's analysis of one top video)</td><td>Archive film and real audio first; a timeline, not a list</td></tr>
<tr><td>Forgotten Orbit</td><td>Where the craft is now</td><td>What happened inside it, as it happened</td></tr>
<tr><td>MERIDIAN</td><td>3D reconstruction of disasters</td><td>The crew's own voices; survival stories, not crashes</td></tr>
<tr><td>Orbit Archive</td><td>Program-wide "what went wrong" anthologies</td><td>Anthologies told through the crews' own words, with humor</td></tr>
<tr><td>Retro Space HD</td><td>Raw restored footage and audio</td><td>A told story with context, stakes and a guide</td></tr>
</table>

<h3>Three content pillars</h3>
<table>
<tr><th style="width:19%">Pillar</th><th>What it is</th><th style="width:15%">Share / cadence</th><th>Basis</th></tr>
<tr><td><b>A. Mission Clock</b> (flagship)</td><td>One famous flight told in real time, built around the real
air-to-ground and onboard audio, with an on-screen mission clock. Famous craft only (Apollo, Mercury, Saturn V, Shuttle,
Vostok; for Soviet flights, check usable audio exists). Test 14–17 min.</td><td>1–2 per week</td><td>{H} Older/TV audience; audio-led archive successes; famous-craft titles win</td></tr>
<tr><td><b>B. Anthology</b></td><td>25–35 min, program-wide, chaptered and lean-back: one moment per mission in the
crews' words. Built mostly from footage and research already gathered.</td><td>1 every 2–3 weeks</td><td>{O} Orbit Archive and Forgotten Orbit anthology results</td></tr>
<tr><td><b>C. Trailers</b> (Shorts)</td><td>1–2 per long video: the single best real audio moment, ending on a
question, with Related video set to the long video.</td><td>2–3 per week</td><td>{O} Shorts reach but don't convert</td></tr>
</table>
<p class="small">Length note: the channel's own standard is 10–13 minutes. Pillar A tests 14–17 minutes and pillar B
runs 25–35, both deliberate departures. Keep them only if retention holds (§8).</p>

<h3>Packaging approach</h3>
<ul>
<li>{R} <b>Titles:</b> famous craft or person + a concrete sensory or time detail + a real-audio cue. Patterns to test:
"[Mission]: The [N] Minutes After [event], As the Crew Heard It"; "What [famous crew] Said When [moment] (Real Audio)".
Aim for under ~70 characters with the key words first; drop all-caps.</li>
<li>{R} <b>Thumbnails:</b> one real archive frame (a face or the cramped interior), one number or clock time, and a
small, consistent "REAL AUDIO" badge as the channel's visual signature. Use YouTube's Test & Compare with up to 3
thumbnail variants per video (check that the feature is available in your Studio).</li>
<li>{R} <b>Descriptions:</b> two search-phrase lines first (mission, crew names, what happened), then chapters, then
sources and credits. Tags as phrases ("apollo 11 landing audio"), not hashtags; YouTube says tags play a minor role in discovery, so spend more effort on the title and first lines.</li>
<li>{R} <b>Openings:</b> start on the most striking real audio line within 5 seconds, then the stakes; keep the
4.8-second intro after the hook. Model: Friendship 7 (73% still watching at the 10% mark).</li>
<li>{R} <b>Playlists and end screens:</b> group videos by program (Mercury, Gemini, Apollo, Shuttle, Soviet) and point end
screens to the next mission, to win suggested traffic, our highest-value source.</li>
</ul>

<h3>What not to do</h3>
<ul>
<li>Don't copy Space Mission's exact "What It Was Like to…" wording; its newer uploads in that format drew 416–6.0K views, against 92K–157K for its early ones.</li>
<li>Don't add more AI recreations to match their pacing; keep the few we use rare and labeled. Being real is the point of difference.</li>
<li>Don't chase the disaster-death lane (Challenger, Columbia, Soyuz 11) sensationally. MERIDIAN owns it with 3D, and it
carries advertiser risk.</li>
</ul>
</div>

<!-- 6 PLAN -->
<div class="flow">
<h2><span class="num">6</span>90-day action plan (Dec 15, 2026 – Mar 15, 2027)</h2>
<p><b>Cadence:</b> two long videos a week, the pace the channel has already kept (12 long videos in ~4½ weeks), plus 2–3
Shorts as trailers. Over 13 weeks that is up to 26 slots; plan ~22–24 to allow for the holidays: ~15 Mission Clock, ~5 anthologies, the rest flexible. If two a
week proves unsustainable, drop to one Mission Clock a week plus one anthology a fortnight rather than lowering quality.</p>

<div class="phase"><h3>Phase 1 · Weeks 1–2 (Dec 15 – Dec 28): reset and foundation</h3>
<table><tr><th>Action</th><th>Detail</th><th>Done when</th></tr>
<tr><td>Packaging reset</td><td>New title, thumbnail and description on all 11 live long videos and the 5 all-caps Shorts, staggered in 3–4 batches with dates logged so before/after can be compared; confirm the Skylab 2 page is live</td><td>16 videos updated; old vs new CTR noted</td></tr>
<tr><td>Funnel links</td><td>Related video on every Short; playlists by program; end screens; pinned comments</td><td>Every Short points to a long video</td></tr>
<tr><td>Episode 13 decision</td><td>Re-angle Gemini 8 as a real-time Mission Clock ("the 30 minutes after it started spinning"), or swap in a less-crowded famous flight</td><td>Script locked with a distinct angle</td></tr>
<tr><td>Audio index</td><td>List the real audio clips already cleared and used (Friendship 7, Skylab 2, etc.) by mission and timestamp</td><td>One reusable sheet</td></tr>
<tr><td>Optional seasonal</td><td>Apollo 8 Christmas Eve 1968 Mission Clock, only if it can be fact-checked in time</td><td>Published by Dec 23 or deferred to next year</td></tr>
</table></div>

<div class="phase"><h3>Phase 2 · Weeks 3–6 (Dec 29 – Jan 25): launch the format tests</h3>
<table><tr><th>Action</th><th>Detail</th><th>Milestone</th></tr>
<tr><td>Mission Clock ×6</td><td>Famous flights only (e.g. Apollo 11 landing, Apollo 13, Saturn V launch, Mercury). Test 14–17 min. With the anthology and one flexible slot, this fills the 8 slots.</td><td>6 published with the REAL AUDIO badge</td></tr>
<tr><td>First anthology</td><td>"Every Apollo crew's closest call, in their own words" (25–35 min, chaptered)</td><td>Published by Jan 18</td></tr>
<tr><td>Shorts as trailers</td><td>2–3 a week, each cut from a new long video</td><td>Related video set on 100%</td></tr>
<tr><td>Thumbnail tests</td><td>Test & Compare on every new long video</td><td>A winner logged for each</td></tr>
</table></div>

<div class="phase"><h3>Phase 3 · Weeks 7–10 (Jan 26 – Feb 22): double down</h3>
<table><tr><th>Action</th><th>Detail</th><th>Milestone</th></tr>
<tr><td>Shift the mix toward the winner</td><td>Compare the pillars on 7-day views, CTR and retention; move a slot to the stronger one</td><td>Day-60 review written (§8)</td></tr>
<tr><td>Second and third anthology</td><td>Mercury, then Gemini, in the crews' own words</td><td>2 published</td></tr>
<tr><td>Repackage laggards</td><td>Any long video under the channel median after 14 days gets a second title/thumbnail</td><td>Rolling</td></tr>
</table></div>

<div class="phase"><h3>Phase 4 · Weeks 11–13 (Feb 23 – Mar 15): consolidate</h3>
<table><tr><th>Action</th><th>Detail</th><th>Milestone</th></tr>
<tr><td>Series branding</td><td>Name the winning format as a playlist and series ("Mission Clock")</td><td>Series page live</td></tr>
<tr><td>Partner Program path</td><td>Track long-form public watch hours toward the 4,000-hour threshold</td><td>Day-90 review and next-quarter plan</td></tr>
</table></div>

<h3>Review thresholds (planning benchmarks, not forecasts)</h3>
<table>
<tr><th>Checkpoint</th><th>On track if…</th><th>If not…</th></tr>
<tr><td>Day 30 (Jan 14)</td><td>Median first-7-day views of new long videos ≥ 110 (3× today's lifetime median of 36); suggested + browse share of long-form views is rising</td><td>Retest titles and thumbnails before changing topics</td></tr>
<tr><td>Day 60 (Feb 13)</td><td>At least one long video ≥ 2,000 views; one pillar clearly ahead on 7-day views</td><td>Narrow to the stronger pillar; revisit the audio-led bet</td></tr>
<tr><td>Day 90 (Mar 15)</td><td>Long-form gives the majority of new subscribers; subscribers per 1,000 long views holds at or above today's ~4.6 while long-form views grow</td><td>Rerun this analysis with fresh NexLev data</td></tr>
</table>
</div>

<!-- 7 CONCEPTS -->
<div class="section">
<h2><span class="num">7</span>Example video concepts</h2>
<p>Working titles to develop and test. Each fits the strategy; none is guaranteed to perform, and each needs a
fact-check and an audio-availability check before scripting.</p>

<div class="concept"><div class="m">Mission Clock · flagship</div><div class="t">Apollo 11's Last 13 Minutes to the Moon, in the Crew's Own Voices</div>
The 1202 alarms, the fuel callouts and the boulder field, told on a running clock with the real air-to-ground audio.
<i>Why:</i> the most famous flight; Space Mission's Apollo 11 LM landing has 51K views. Our edge is the live-audio timeline.</div>

<div class="concept"><div class="m">Mission Clock · flagship</div><div class="t">"Houston, We've Had a Problem": The First Hour, As Apollo 13 Heard It</div>
Minute by minute from the bang to the lifeboat decision. <i>Why:</i> a famous story whose real audio is
iconic. MERIDIAN's 3D version (44K) shows demand; ours would be the only audio-first telling we found. Reuses the episode 9 research.</div>

<div class="concept"><div class="m">Mission Clock · flagship</div><div class="t">11 Minutes on Top of a Saturn V: Every Sound the Crew Heard</div>
Launch to orbit, stage by stage, with onboard and air-to-ground audio. <i>Why:</i> Space Mission's Saturn V launch has 92K;
Retro Space HD's launch-audio uploads are among its biggest. Combines both proven draws. <i>Check first:</i> which
missions have onboard launch recordings.</div>

<div class="concept"><div class="m">Anthology · 25–35 min</div><div class="t">Every Apollo Crew's Closest Call, in Their Own Words</div>
Apollo 7 to 17, one real-audio moment each, chaptered. <i>Why:</i> Orbit Archive's "What Went Wrong on Every Apollo
Mission" has 52K against a 7.8K channel average; ours differs by using the crews' voices and humor. Mostly reuses
existing research and footage.</div>

<div class="concept"><div class="m">Anthology · 25–35 min</div><div class="t">The Six Mercury Flights, As the Astronauts Heard Them</div>
Shepard to Cooper in real audio, Glenn's heat-shield scare included. <i>Why:</i> famous program; Space Mission's Mercury capsule
video has 140K. Draws on the Friendship 7 episode, our best-retaining video.</div>

<div class="concept"><div class="m">Mission Clock · re-angle</div><div class="t">Gemini 8: The 30 Minutes After It Started Spinning</div>
Episode 13 re-angled: real time, Armstrong's and Scott's voices, the one-a-second spin. <i>Why:</i> five recent
retellings stalled at 120–1.2K views; a real-time audio cut is the only angle they don't have. If audio is too thin, swap
the slot.</div>

<div class="concept"><div class="m">Mission Clock · flagship</div><div class="t">STS-1: Two Men Rode a Spaceship That Had Never Flown</div>
Young and Crippen's 1981 flight, the first time NASA flew a new spacecraft with a crew aboard on its maiden flight, told through cockpit audio. <i>Why:</i> Retro Space HD's STS-1 full
mission has 392K and Space Mission's 1981 Columbia video 12K; famous craft, not a disaster-death story.</div>

<div class="concept"><div class="m">Lean-back · seasonal</div><div class="t">Christmas Eve, 240,000 Miles Away: Apollo 8 As It Happened</div>
The first lunar orbit and the Genesis reading, told in real time. <i>Why:</i> a seasonal hook for an audience that
remembers it; Retro Space HD's Apollo 8 full mission has 68K. Only if it can be fact-checked in time; otherwise hold
for Dec 2027.</div>

<div class="concept"><div class="m">Trailer · Short</div><div class="t">"Tranquility Base Here": The 6 Seconds After Apollo 11 Landed</div>
One real-audio moment, ending on "the full landing, minute by minute, is on the channel." <i>Why:</i> Shorts reach
people but don't convert; a trailer with a link turns reach into long-form views.</div>
</div>

<!-- 8 METRICS -->
<div class="flow">
<h2><span class="num">8</span>Metrics to monitor and how to adjust</h2>
<table>
<tr><th>Metric</th><th>Where</th><th>Why it matters here</th><th>Review trigger</th></tr>
<tr><td>Impressions and click-through rate per long video</td><td>YouTube Studio (not available via NexLev)</td><td>Tests whether reach or packaging is the bottleneck</td><td>CTR well below the channel average after ~1,000 impressions → swap title/thumbnail</td></tr>
<tr><td>First-7-day views, long videos</td><td>Studio / NexLev top videos</td><td>Comparable across pillars</td><td>Pillar median under channel median after 4 uploads → modify</td></tr>
<tr><td>Retention at 30 s and at 10%</td><td>NexLev retention / Studio</td><td>Opening quality; the intro test</td><td>Under 70% at 10% → rework the cold open</td></tr>
<tr><td>Relative retention</td><td>NexLev (relativeRetentionPerformance)</td><td>Benchmarks against similar-length videos</td><td>Mostly under 0.5 → tighten the middle section</td></tr>
<tr><td>Traffic mix for long videos</td><td>Studio (per video); NexLev (channel-wide)</td><td>Suggested/browse growth signals recommendation reach</td><td>Flat for 4 weeks → more playlists and end screens; longer formats</td></tr>
<tr><td>Subscribers per 1,000 views (long vs Shorts)</td><td>NexLev top videos</td><td>Is reach turning into an audience?</td><td>Shorts still ≫ long views with few subs → cut Shorts further</td></tr>
<tr><td>TV share of watch time</td><td>NexLev device report</td><td>Validates the lean-back hypothesis</td><td>Falls with longer videos → revisit length</td></tr>
<tr><td>Competitor same-topic uploads</td><td>NexLev niche overview</td><td>Avoids saturated stories</td><td>≥3 recent versions with none breaking out → re-angle or skip</td></tr>
</table>
<h3>Review rhythm</h3>
<ul>
<li><b>Weekly (30 min):</b> 7-day views, CTR and 30-second retention for the last two uploads; repackage any laggard.</li>
<li><b>Day 30 / 60 / 90:</b> compare pillars against the thresholds in §6; keep, change or drop each one; rerun the NexLev competitor check.</li>
<li><b>Change one thing at a time</b> where possible (title or thumbnail or length), so results can be attributed.</li>
</ul>
</div>

<!-- 9 LIMITS -->
<div class="flow">
<h2><span class="num">9</span>Assumptions, data limitations and next information</h2>
<h3>Assumptions</h3>
<ul>
<li>One creator producing faceless videos with archive footage and a consistent AI narration voice, at roughly two long videos a week (the observed pace).</li>
<li>The NASA film and audio used are public domain and sourced as in existing episodes; each new concept still needs a rights check.</li>
<li>The goal is long-term long-form growth and Partner Program eligibility, not Shorts views.</li>
</ul>
<h3>Data limitations</h3>
<ul>
<li><b>Young channel, small samples.</b> About 1,100 long-video views; retention curves rest on 136 and 619 views. Treat patterns as directional.</li>
<li><b>Demographics and devices cover all views</b>, 87% of them Shorts; the long-video audience may differ.</li>
<li><b>Not available through NexLev:</b> impressions, click-through rate, subscribed vs unsubscribed viewers (the subscriber-status report returned no rows), returning vs new viewers, and home-feed impressions. The reach diagnosis should be confirmed in Studio.</li>
<li><b>Analytics lag:</b> daily rows end Dec 12; the Dec 14 premiere is not included.</li>
<li><b>Stale NexLev profile:</b> NexLev's cached "about" record for our channel (3 subscribers, 21 videos) is out of date; own-channel figures come from YouTube Analytics via NexLev instead.</li>
<li><b>Competitor figures are snapshots and estimates.</b> View counts are public counts on Dec 15; publish dates are approximate (relative dates); RPM, monetization and average views are NexLev model estimates. Video lists cover up to 30 videos per channel. NexLev's endpoints disagree on Shorts for some channels.</li>
<li><b>Excluded:</b> one channel (New Discovery) whose NexLev average views figure was inconsistent with its totals.</li>
<li><b>Single-video basis:</b> the note that Space Mission mixes AI renders with archive film comes from NexLev's analysis of one of its top videos (Dec 14).</li>
<li><b>Not reviewed:</b> thumbnails (ours or competitors'), because the image host could not be reached.</li>
</ul>
<h3>What would sharpen these recommendations</h3>
<ul>
<li>Impressions and CTR per video from YouTube Studio, and the long-form-only audience breakdown.</li>
<li>Weekly production hours available, and whether longer formats (14–35 min) are acceptable against the 10–13 minute standard.</li>
<li>An inventory of the real mission audio on hand, by mission, to rank Mission Clock candidates.</li>
<li>Results from the first four Mission Clock videos and the first anthology, the real test of the hypotheses.</li>
</ul>
<div class="panel small" style="margin-top:12pt">
<b>Source and data note.</b> This analysis used data retrieved through the NexLev MCP on December 15, 2026: the channel's
own YouTube Analytics (channel overview, daily analytics, top videos, traffic sources, demographics, geography, devices,
audience retention, Shorts vs long-form views) for Nov 13 – Dec 14, 2026, and NexLev's niche overview, similar-channel
search (66 channels), batch channel metrics and public channel video lists for competitors. Revenue, RPM and
monetization figures are NexLev estimates. Recommendations labeled as hypotheses are untested and should be judged by
the metrics in §8. Nothing in this report guarantees that Strapped In will outperform any competitor.
</div>
</div>

<!-- 10 NEW PLAN -->
<div class="section">
<h2><span class="num">10</span>Plan to compete and reach broader audiences</h2>
<p class="lede">Added in v2. This section turns §1–9 into a working plan for making better videos than the channels
around us and for reaching viewers who are not yet space fans. Competitor facts come from NexLev data retrieved
Dec 15, 2026; no other web research was used, and competitors' retention, click-through rates and traffic are not
visible to us.</p>

<h3>10.1 Starting point</h3>
<table>
<tr><th style="width:20%">Topic</th><th>What we know, and how sure we are</th></tr>
<tr><td>Niche</td><td>{I} Faceless, archive-footage documentaries about crewed spaceflight history (1959–1984 so far),
told through danger and life inside the spacecraft (§2). Fairly certain: it rests on all 12 long videos and NexLev's classification.</td></tr>
<tr><td>Core audience</td><td>{O} Older, male and US-centered: 57% aged 55+, 92% male, 64% of views from the US.
<b>Uncertain:</b> these figures cover all views, 87% of them Shorts. <b>Assumption to verify in Studio</b> (filter by
long videos): the long-video audience is at least as old.</td></tr>
<tr><td>Audience to grow into</td><td>{H} General history and documentary viewers who are not space fans, and younger
space fans arriving from present-day news. Basis: The Space Race (968K subscribers, mostly space news) also draws
large audiences for history, e.g. "The Evolution of NASA Rockets" 301K in 9 days and "Apollo 11 Wasn't Alone on the
Moon…" 1M.</td></tr>
<tr><td>Strengths</td><td>{O} Viewers who start our better long videos tend to stay (42–58% average view percentage on the top four), and long
videos win subscribers at about 6× the Shorts rate per view. {I} Fact-checked scripts, humor, real crew audio already
in use, and a reusable footage library.</td></tr>
<tr><td>Constraints</td><td>{I} One creator, an AI narration voice, and the channel's own production rules (10–13 min
episodes, mostly NASA archive footage, AI shots used sparingly). The plan keeps these rules for standard episodes; the longer
Mission Clock and anthology formats are deliberate departures, judged by the review thresholds in §6.</td></tr>
</table>

<h3>10.2 What current channels do well, and what they leave open</h3>
<table>
<tr><th style="width:15%">Channel</th><th style="width:25%">What works for them</th><th style="width:28%">Formats and topics (views, Dec 15)</th><th>What they leave open</th></tr>
<tr><td>The Space Race (968K)</td><td>Curiosity-question titles; 25–31 min deep dives</td><td>"The Evolution of NASA Rockets" 301K (31 min); "Apollo 11 Wasn't Alone on the Moon…" 1M (25 min)</td><td>History is occasional and told as an overview, not from inside the cabin</td></tr>
<tr><td>Forgotten Orbit</td><td>One repeatable question asked of famous objects</td><td>"Where Is … Now": 549K, 371K, 336K (14–25 min)</td><td>Nothing about the flight itself; their story ends where ours begins</td></tr>
<tr><td>MERIDIAN</td><td>Visual novelty (3D) on famous disasters</td><td>Challenger 994K, Columbia 337K, Apollo 13 lifeboat 44K (7–15 min)</td><td>Disaster focus, no crew voices; spans topics beyond spaceflight</td></tr>
<tr><td>Space Mission</td><td>Famous craft + an everyday experience in the title; high volume</td><td>Early hits 92K–157K; newer formula uploads 416–6.0K; comparisons 396–36K</td><td>Relies partly on AI visuals; formula returns have dropped</td></tr>
<tr><td>Orbit Archive</td><td>Program-wide anthologies; a "Real NASA Footage" label</td><td>52K and 63K (30–37 min) against a 7.8K average</td><td>Narrated summaries; no real-time telling in the crews' words</td></tr>
<tr><td>Retro Space HD</td><td>Restored film with the original cockpit and cabin audio</td><td>68K–951K lifetime views, uploaded 2017–2025</td><td>Little or no storytelling, context or guide</td></tr>
<tr><td>Orbit Files</td><td>A short, punchy title on a famous near-miss</td><td>Apollo 10 96K (8:50); other uploads 184–1.2K</td><td>One outlier so far; no consistent format</td></tr>
</table>
<p class="small">"What works" is inferred from public view counts only. Treat it as a pattern to test, not a proven cause.</p>

<h3>10.3 The distinctive angle: Mission Clock</h3>
<div class="callout"><p><b>Famous flights told in real time through the crew's own voices, made easy for anyone to
follow:</b> restored crew audio, on-screen transcripts of every radio call, a running mission clock, and one-line,
plain-English explanations so viewers who are not space fans can keep up. Built on what Strapped In already does well:
real archive film, fact-checked scripts and humor.</p></div>
<ul>
<li>{I} <b>Not a copy:</b> none of the sampled channels combines real-time structure, the crew's own audio and a told story (§4).</li>
<li>{H} <b>Fits the audience:</b> transcripts help older viewers, people watching on a TV across a room, and viewers whose
first language isn't English (India and Germany are among our top five countries).</li>
<li>{H} <b>Widens the audience:</b> the stakes are human (air, time, a broken part), so a viewer doesn't need to know
the hardware to care.</li>
<li>{R} <b>Guardrails:</b> confirm usable audio before scripting; keep AI shots rare and labeled; tell disasters
respectfully; check every transcript line against the official mission transcript.</li>
</ul>

<h3>10.4 How to make each video better than the competition</h3>
<table>
<tr><th style="width:15%">Area</th><th>What to do</th><th style="width:28%">Why</th></tr>
<tr><td>Topic selection</td><td>Score each idea 1–3 on five things: how famous it is, audio available, competition
(3 = little or none; ≥3 recent versions with none above ~2K = crowded), usable footage, research already done. Make ideas scoring 11+ of 15 first.</td><td>{O} The same story got 96K and 619 (§4); Gemini 8 is crowded.</td></tr>
<tr><td>Titles</td><td>Famous name or craft + the human stake + a number or time. Write five, keep two for testing.
Example: "Their Lunar Module Spun Out 9 Miles Above the Moon (Apollo 10)" → "Apollo 10's Lunar Module Spun Out of Control. Hear the Crew."</td><td>{O} Famous craft lead the top titles (§4).</td></tr>
<tr><td>Thumbnails</td><td>One face or interior, one clock time, the REAL AUDIO badge; readable on a phone and on a TV;
no invented visuals. Test 3 variants.</td><td>{I} Distinct look; honest about content.</td></tr>
<tr><td>Hook (0–30 s)</td><td>Open on the real radio line with its transcript, state the stakes in one sentence, promise the
ride ("we'll take it minute by minute"), then the 4.8-second intro.</td><td>{O} Apollo 10 lost 60% in ~75 s; Friendship 7 kept 73% at the same point.</td></tr>
<tr><td>Pacing</td><td>Change the picture every few seconds with archive cutaways, diagrams and the clock; at the peak,
stop narrating and let the real audio play; add chapters every 2–3 minutes.</td><td>{H} A calmer rhythm than AI-heavy rivals may suit an older, TV audience. Test it.</td></tr>
<tr><td>Storytelling</td><td>Setup (who, what could go wrong) → rising trouble → peak in real audio → resolution → what
happened after. Plant a question early and answer it late. Keep a joke per segment. End by previewing the next mission.</td><td>{I} Modeled on our best-retaining episode; confirm against its retention curve.</td></tr>
<tr><td>Production quality</td><td>Clean up crew audio (noise reduction, EQ); style transcripts consistently; keep −14 LUFS loudness;
reusable clock and altitude overlay; simple interior diagrams; an accurate subtitle file on every upload.</td><td>{I} Raises perceived quality cheaply and supports the angle.</td></tr>
<tr><td>Retention</td><td>Seven days after each upload, find the steepest drop in the first minute and the largest mid-video
dip; write down the cause; fix that pattern in the next script.</td><td>{O} Openings vary widely between episodes (§3).</td></tr>
<tr><td>Broader reach</td><td>Titles a non-fan understands ("the first American in orbit", not "MA-6"); explain jargon in one
line; link to the present only where accurate (verify current mission status before scripting); start each playlist
with the most accessible episode.</td><td>{H} Based on The Space Race's history results.</td></tr>
</table>
</div>

<div class="flow">
<h3>10.5 Prioritized plan</h3>
<table>
<tr><th style="width:6%">Pri.</th><th style="width:20%">Action</th><th style="width:25%">Next step</th><th style="width:24%">Test</th><th>How to judge</th></tr>
<tr><td>1</td><td>Confirm Skylab 2 is live</td><td>Studio: visibility, checks, premiere status</td><td>—</td><td>Views appear within 24 h of the fix</td></tr>
<tr><td>1</td><td>Staggered packaging reset</td><td>Week 1: Apollo 10, Apollo 13, X-15, Friendship 7; week 2: the rest</td><td>Before vs after, per video</td><td>7-day impressions CTR and views, against the 7 days before the change</td></tr>
<tr><td>1</td><td>Transcript overlays on crew audio</td><td>Build one reusable caption style; use it in episode 13</td><td>Next 4 uploads vs the last 4</td><td>Share still watching at 30 s and at 10% (directional)</td></tr>
<tr><td>2</td><td>Episode 13 as the first Mission Clock</td><td>Audio inventory for Gemini 8; swap the mission if the audio is thin</td><td>4 Mission Clock vs 4 standard episodes</td><td>Median 7-day views, average % viewed, subscribers per 1,000 views</td></tr>
<tr><td>2</td><td>Hook placement</td><td>Intro at 0:00 vs after a 20–30 s cold open; run only after the first four Mission Clock videos</td><td>2 + 2 videos</td><td>30-second retention</td></tr>
<tr><td>2</td><td>Thumbnail tests</td><td>3 variants on every new long video</td><td>Test & Compare</td><td>The variant YouTube reports as winning; log the pattern</td></tr>
<tr><td>3</td><td>First anthology</td><td>"Every Apollo crew's closest call, in their own words"</td><td>vs standard episodes</td><td>Views, watch time, share from suggested videos</td></tr>
<tr><td>3</td><td>Length test</td><td>One 15-minute Mission Clock</td><td>vs 11–13 min episodes</td><td>Keep the longer length only if % viewed stays within ~5 points and minutes per view rise</td></tr>
<tr><td>3</td><td>Shorts as trailers</td><td>1–2 per episode, Related video set</td><td>Trailer vs stand-alone Short</td><td>Long-video views coming from Shorts (Studio traffic report)</td></tr>
<tr><td>4</td><td>Broader-audience bridge video</td><td>e.g. an Apollo-era flight compared with a current Moon mission, after verifying that mission's status</td><td>One video</td><td>Share of viewers who are new; browse and suggested share</td></tr>
</table>

<p class="small">Transcripts are part of the Mission Clock format, so test them together as one package rather than
as separate changes on the same uploads.</p>
<h3>10.6 Testing and review rules</h3>
<ul>
<li><b>One change per video at a time,</b> logged with the date, the change and the before/after numbers.</li>
<li><b>Wait 7 days or about 1,000 impressions, whichever comes later, before judging.</b> With small numbers, a single result is only a hint;
repeat a test before changing direction.</li>
<li><b>Compare like with like:</b> same format, same video age, similar topic fame.</li>
<li><b>Rhythm:</b> a weekly 30-minute review (§8) and the day-30/60/90 decisions (§6).</li>
<li><b>No guarantees.</b> YouTube decides what to recommend from how viewers respond and many factors outside our
control. The plan improves what we control: topic choice, packaging, and how well each video holds people.</li>
</ul>

<h3>10.7 A sustainable weekly workflow (two long videos)</h3>
<table>
<tr><th style="width:16%">Day</th><th>Work</th></tr>
<tr><td>Monday</td><td>Score and pick two topics; check NexLev for same-topic uploads; list the audio available</td></tr>
<tr><td>Tuesday</td><td>Script A and fact-check; write five titles and sketch three thumbnails</td></tr>
<tr><td>Wednesday</td><td>Voice and edit A; script and fact-check B</td></tr>
<tr><td>Thursday</td><td>Publish A with the thumbnail test; voice and edit B</td></tr>
<tr><td>Friday</td><td>Publish B; cut 1–2 trailer Shorts</td></tr>
<tr><td>Following Monday</td><td>30-minute review of last week's uploads; log lessons; update the script template</td></tr>
</table>
<p class="small">If a week slips, publish one strong long video rather than two rushed ones.</p>
</div>

<!-- APPENDIX A -->
<div class="section appx">
<h2><span class="num">A</span>Revision notes (v2–v4) and items to verify</h2>
<style>.appx table, .appx li {{ font-size:7.9pt; }} .appx td {{ padding:2.6pt 5pt; }}</style>
<h3>Corrections made to v1 (v2)</h3>
<table>
<tr><th style="width:12%">Where</th><th style="width:38%">v1 said</th><th>v2 says, and why</th></tr>
<tr><td>§1, §4</td><td>TV viewers average 2.8 min per view vs 0.23 on mobile, as evidence of a lean-back audience</td><td>Same figures, with a caveat: mobile includes most Shorts views, so the gap partly reflects content type.</td></tr>
<tr><td>§1</td><td>Retro Space HD's uploads "show this audience seeks out" real voices; "None tells…"</td><td>"Suggest lasting demand"; the uploads are about four years old. "None of the channels we sampled" (only up to 30 videos per channel were checked).</td></tr>
<tr><td>§1</td><td>"YouTube is barely recommending the long videos"</td><td>Stated as how it appears; it needs impressions data from Studio to confirm.</td></tr>
<tr><td>§2</td><td>Stories from 1961–1984; ~11–13 min</td><td>1959–1984 (the X-15 program began flying in 1959); about 10½–13 min (the MMU episode runs 10:30).</td></tr>
<tr><td>§3</td><td>"10 of 1,000 subscribers needed"</td><td>Lists the watch-hour and Shorts-view paths too; flagged to verify current Partner Program rules.</td></tr>
<tr><td>§3</td><td>Retention chart titled "strongest vs weakest"</td><td>Only two retention curves were pulled, so it is titled by video name.</td></tr>
<tr><td>§3</td><td>"Human-voiced" narration; real audio "in several episodes"</td><td>The narration is an AI voice; real audio is named where confirmed (Friendship 7 episode, a Skylab 2 Short).</td></tr>
<tr><td>§3</td><td>Check whether the Friendship 7 title saved</td><td>The public title was confirmed on Dec 14; the old title in Analytics looks like a display lag.</td></tr>
<tr><td>§3, §4</td><td>Skylab 2 "premiering"</td><td>Premiered Dec 14 with 0 views recorded on Dec 15; flagged to check visibility.</td></tr>
<tr><td>§4</td><td>Retro Space HD full missions 77K–392K</td><td>68K–392K (Apollo 8 has 68K); marked as lifetime totals.</td></tr>
<tr><td>§4, §5</td><td>Space Mission's comparisons "2.9K–36K"; formula uploads "416–541"</td><td>396–36K and 416–6.0K: v1 had picked out a subset.</td></tr>
<tr><td>§4</td><td>"Format and packaging" decide performance</td><td>They matter more than topic, alongside factors we cannot see.</td></tr>
<tr><td>§4, §5</td><td>"Every frame is real NASA film… no AI recreations"</td><td>The channel uses a few labeled AI shots and an AI narrator, so the promise is "real film and crew audio, any AI shot labeled."</td></tr>
<tr><td>§5</td><td>Titles under ~60 characters</td><td>Under ~70, key words first (several example titles ran 65–70).</td></tr>
<tr><td>§5, §6</td><td>Pillar A "~1 per week"; ~24 videos; 4 Mission Clocks in phase 2</td><td>1–2 per week; up to 26 slots, ~22–24 planned; 6 in phase 2, so the numbers match the two-a-week cadence.</td></tr>
<tr><td>§6</td><td>Day-90 bar: ≥4 subscribers per 1,000 long views</td><td>Today's rate is already ~4.6, so the bar is now "holds at or above ~4.6 while views grow."</td></tr>
<tr><td>§7</td><td>STS-1 "the first time a crew launched on a vehicle's maiden flight"</td><td>"The first time NASA flew a new spacecraft with a crew aboard on its maiden flight"; shorter title.</td></tr>
<tr><td>Throughout</td><td>Mixed UK/US spelling (humour, labelled, centred)</td><td>US spelling throughout (humor, labeled, centered).</td></tr>
</table>
<h3>Proofreading pass (v3)</h3>
<p>Consistency: the §10.1 constraints now match the longer formats planned in §5–6; overlapping tests in §10.5 are
sequenced; the §3 topic-overlap claim matches the §4 table. Accuracy: the subscriber-status report is described
correctly (§9); the Partner Program watch hours carry their 12-month window; Retro Space HD dates are given as
approximate; competitor video lengths corrected; The Space Race's "present-day hook" removed as unsupported; two
device inferences hedged; the long-video retention claim now covers the top four videos, not one. Clarity, grammar
and punctuation: seven small fixes, including periods inside quotation marks.</p>
<h3>Style pass (v4)</h3>
<p>Six optional style edits: the playlists bullet now follows the "Label: instruction" pattern; "check that the feature";
the Saturn V concept's check moved to the end; the hook comparison states "at the same point"; the storytelling note
is framed as a model to confirm; and "more than 30×" replaces the rounded-down "30×".</p>
<h3>Items to verify before acting</h3>
<ul>
<li>Skylab 2 visibility and processing in Studio (0 views recorded on Dec 15).</li>
<li>The upload count: the API reports 39 uploads, while this report counts 12 long videos + 26 Shorts = 38. Check for a private, unlisted or deleted upload.</li>
<li>The current YouTube Partner Program thresholds, and whether Test & Compare is available on the channel.</li>
<li>Audio availability for each Mission Clock candidate, especially Gemini 8 and Soviet flights.</li>
<li>The STS-1 "first crewed maiden flight" wording and every concept's facts, during the normal fact-check.</li>
<li>The long-video-only audience (age, device) in Studio, which tests the lean-back hypothesis directly.</li>
<li>The status of any present-day mission before a "then and now" video.</li>
</ul>
</div>

</body></html>"""

open("/tmp/claude-0/s/848832491506/scratchpad/report/report.html", "w").write(html)
print("written", len(html))
