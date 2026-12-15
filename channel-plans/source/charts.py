"""Inline SVG charts for the strategy report (static, light mode, print)."""

BLUE = "#257de0"   # categorical slot 1
ORANGE = "#f47230" # categorical slot 2
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"


def hbar(rows, title_unit, width=330, bar_h=16, gap=8, label_w=118, fmt=lambda v: f"{v:,}"):
    """Horizontal bar chart, one series. rows = [(label, value)]."""
    vmax = max(v for _, v in rows)
    plot_w = width - label_w - 46
    h = len(rows) * (bar_h + gap) + 8
    out = [f'<svg viewBox="0 0 {width} {h}" width="{width}" height="{h}" role="img" '
           f'aria-label="{title_unit}" font-family="Inter" font-size="9.5">']
    for i, (lab, v) in enumerate(rows):
        y = 4 + i * (bar_h + gap)
        w = max(2, plot_w * v / vmax)
        out.append(f'<text x="{label_w-8}" y="{y+bar_h*0.7}" text-anchor="end" fill="{INK}">{lab}</text>')
        # bar with 4px rounded data-end anchored at the baseline
        out.append(f'<path d="M{label_w},{y} h{w-4} a4,4 0 0 1 4,4 v{bar_h-8} a4,4 0 0 1 -4,4 h-{w-4} z" fill="{BLUE}"/>')
        out.append(f'<text x="{label_w+w+5}" y="{y+bar_h*0.7}" fill="{INK2}">{fmt(v)}</text>')
    out.append(f'<line x1="{label_w}" y1="0" x2="{label_w}" y2="{h}" stroke="{INK2}" stroke-width="1"/>')
    out.append('</svg>')
    return "".join(out)


def retention(series, width=680, height=230):
    """Line chart: % of viewers still watching vs % of video elapsed."""
    ml, mr, mt, mb = 42, 150, 12, 34
    pw, ph = width - ml - mr, height - mt - mb
    X = lambda x: ml + pw * x
    Y = lambda y: mt + ph * (1 - y)
    out = [f'<svg viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" '
           f'aria-label="Audience retention curves" font-family="Inter" font-size="9.5">']
    for t in (0, .25, .5, .75, 1):
        out.append(f'<line x1="{ml}" x2="{ml+pw}" y1="{Y(t)}" y2="{Y(t)}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{ml-6}" y="{Y(t)+3}" text-anchor="end" fill="{INK2}">{int(t*100)}%</text>')
    for t in (0, .25, .5, .75, 1):
        out.append(f'<text x="{X(t)}" y="{mt+ph+14}" text-anchor="middle" fill="{INK2}">{int(t*100)}%</text>')
    out.append(f'<text x="{ml+pw/2}" y="{height-4}" text-anchor="middle" fill="{INK2}">Share of the video elapsed</text>')
    for name, color, pts in series:
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(x):.1f},{Y(min(y,1)):.1f}" for i, (x, y) in enumerate(pts))
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
        lx, ly = pts[-1]
        out.append(f'<circle cx="{X(lx)}" cy="{Y(ly)}" r="3.5" fill="{color}" stroke="#fff" stroke-width="2"/>')
        out.append(f'<text x="{X(lx)+8}" y="{Y(ly)+3}" fill="{INK}">{name}</text>')
    out.append('</svg>')
    return "".join(out)
