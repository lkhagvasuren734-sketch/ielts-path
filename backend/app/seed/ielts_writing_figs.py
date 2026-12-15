"""Small SVG builders for IELTS Writing Task 1 (line graph, bar chart, pie charts, before/after plans, process diagram).
All figures and numbers used with them are our own."""
import math
from xml.sax.saxutils import escape

COLORS = ["#1f6f8b", "#e07a1f", "#3b8d5a", "#8e4a9e", "#c0392b"]
HEAD = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' font-family='Arial' font-size='14'><rect width='{w}' height='{h}' fill='#fff'/>"


def _title(w, text):
    return f"<text x='{w / 2}' y='28' text-anchor='middle' font-size='16' font-weight='bold'>{escape(text)}</text>"


def _legend(items, y, w):
    x = 80
    out = ""
    for i, name in enumerate(items):
        out += f"<rect x='{x}' y='{y - 11}' width='14' height='14' fill='{COLORS[i % 5]}'/><text x='{x + 20}' y='{y}'>{escape(name)}</text>"
        x += 36 + 8 * len(name)
    return out


def _axes(ymax, ystep, ylabel, left=80, right=760, top=60, bottom=370):
    out = ""
    v = 0
    while v <= ymax:
        y = bottom - (bottom - top) * v / ymax
        out += f"<line x1='{left}' y1='{y:.1f}' x2='{right}' y2='{y:.1f}' stroke='#e2e8f0'/><text x='{left - 8}' y='{y + 5:.1f}' text-anchor='end'>{v}</text>"
        v += ystep
    out += f"<line x1='{left}' y1='{top}' x2='{left}' y2='{bottom}' stroke='#334155'/><line x1='{left}' y1='{bottom}' x2='{right}' y2='{bottom}' stroke='#334155'/>"
    out += f"<text x='20' y='{(top + bottom) / 2}' transform='rotate(-90 20 {(top + bottom) / 2})' text-anchor='middle'>{escape(ylabel)}</text>"
    return out


def line_chart(title, xlabels, series, ymax, ystep, ylabel):
    w, h, left, right, top, bottom = 800, 460, 80, 760, 60, 370
    s = HEAD.format(w=w, h=h) + _title(w, title) + _axes(ymax, ystep, ylabel)
    n = len(xlabels)
    xs = [left + 30 + (right - left - 60) * i / (n - 1) for i in range(n)]
    for i, x in enumerate(xs):
        s += f"<text x='{x:.1f}' y='{bottom + 22}' text-anchor='middle'>{escape(str(xlabels[i]))}</text>"
    for k, (name, vals) in enumerate(series):
        pts = " ".join(f"{xs[i]:.1f},{bottom - (bottom - top) * v / ymax:.1f}" for i, v in enumerate(vals))
        s += f"<polyline points='{pts}' fill='none' stroke='{COLORS[k % 5]}' stroke-width='3'/>"
        for i, v in enumerate(vals):
            s += f"<circle cx='{xs[i]:.1f}' cy='{bottom - (bottom - top) * v / ymax:.1f}' r='4' fill='{COLORS[k % 5]}'/>"
    return s + _legend([n for n, _ in series], 438, w) + "</svg>"


def bar_chart(title, cats, series, ymax, ystep, ylabel):
    w, h, left, right, top, bottom = 800, 460, 80, 760, 60, 370
    s = HEAD.format(w=w, h=h) + _title(w, title) + _axes(ymax, ystep, ylabel)
    gw = (right - left) / len(cats)
    bw = gw * 0.7 / len(series)
    for c, cat in enumerate(cats):
        gx = left + gw * c + gw * 0.15
        s += f"<text x='{left + gw * c + gw / 2:.1f}' y='{bottom + 22}' text-anchor='middle'>{escape(cat)}</text>"
        for k, (name, vals) in enumerate(series):
            bh = (bottom - top) * vals[c] / ymax
            s += f"<rect x='{gx + bw * k:.1f}' y='{bottom - bh:.1f}' width='{bw - 3:.1f}' height='{bh:.1f}' fill='{COLORS[k % 5]}'/>"
    return s + _legend([n for n, _ in series], 438, w) + "</svg>"


def _pie(cx, cy, r, parts):
    total = sum(v for _, v in parts)
    a = -math.pi / 2
    out = ""
    for i, (name, v) in enumerate(parts):
        b = a + 2 * math.pi * v / total
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        out += f"<path d='M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {1 if b - a > math.pi else 0} 1 {x2:.1f},{y2:.1f} Z' fill='{COLORS[i % 5]}' stroke='#fff' stroke-width='2'/>"
        m = (a + b) / 2
        out += f"<text x='{cx + r * 0.62 * math.cos(m):.1f}' y='{cy + r * 0.62 * math.sin(m) + 5:.1f}' text-anchor='middle' fill='#fff' font-weight='bold'>{v}%</text>"
        a = b
    return out


def pie_pair(title, left_title, right_title, left, right):
    w, h = 800, 440
    s = HEAD.format(w=w, h=h) + _title(w, title)
    s += _pie(210, 200, 120, left) + _pie(590, 200, 120, right)
    s += f"<text x='210' y='345' text-anchor='middle' font-weight='bold'>{escape(left_title)}</text><text x='590' y='345' text-anchor='middle' font-weight='bold'>{escape(right_title)}</text>"
    return s + _legend([n for n, _ in left], 410, w) + "</svg>"


def plan_pair(title, before_title, after_title, before, after):
    """before/after: list of (x, y, w, h, label, fill) in a 330 x 300 box."""
    w, h = 800, 400
    s = HEAD.format(w=w, h=h) + _title(w, title)
    for ox, name, items in ((40, before_title, before), (430, after_title, after)):
        s += f"<text x='{ox + 165}' y='62' text-anchor='middle' font-weight='bold'>{escape(name)}</text><rect x='{ox}' y='72' width='330' height='300' fill='#fafafa' stroke='#334155' stroke-width='2'/>"
        for x, y, bw, bh, label, fill in items:
            s += f"<rect x='{ox + x}' y='{72 + y}' width='{bw}' height='{bh}' fill='{fill}' stroke='#334155'/>"
            if label:
                s += f"<text x='{ox + x + bw / 2}' y='{72 + y + bh / 2 + 5}' text-anchor='middle' font-size='13'>{escape(label)}</text>"
    return s + "</svg>"


def process(title, steps):
    """Boxes joined by arrows, four to a row."""
    per = 4
    rows = math.ceil(len(steps) / per)
    w, h = 800, 90 + rows * 130
    s = HEAD.format(w=w, h=h) + _title(w, title)
    s += "<defs><marker id='a' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto'><path d='M0,0 L0,6 L9,3 z' fill='#334155'/></marker></defs>"
    pos = []
    for i, text in enumerate(steps):
        r, c = divmod(i, per)
        c = c if r % 2 == 0 else per - 1 - c
        x, y = 40 + c * 190, 60 + r * 130
        pos.append((x, y))
        s += f"<rect x='{x}' y='{y}' width='150' height='80' rx='8' fill='#eef6fa' stroke='#1f6f8b' stroke-width='2'/>"
        words, lines, cur = text.split(), [], ""
        for wd in words:
            if len(cur) + len(wd) > 17:
                lines.append(cur)
                cur = wd
            else:
                cur = f"{cur} {wd}".strip()
        lines.append(cur)
        for j, ln in enumerate(lines[:4]):
            s += f"<text x='{x + 75}' y='{y + 40 - (len(lines) - 1) * 8 + j * 16}' text-anchor='middle' font-size='13'>{escape(ln)}</text>"
    for i in range(len(steps) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            a, b = (x1 + 150, x2) if x2 > x1 else (x1, x2 + 150)
            s += f"<line x1='{a}' y1='{y1 + 40}' x2='{b}' y2='{y2 + 40}' stroke='#334155' stroke-width='2' marker-end='url(#a)'/>"
        else:
            s += f"<line x1='{x1 + 75}' y1='{y1 + 80}' x2='{x2 + 75}' y2='{y2}' stroke='#334155' stroke-width='2' marker-end='url(#a)'/>"
    return s + "</svg>"
