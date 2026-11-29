"""Project cards. Edit projects.json, not this file."""
import math, random, json, os, re
from build_core import Svg, esc, measure, INK, CARD, LINE, BONE, MUTED, OR

THEMES = {
    "light":  dict(bg=BONE, stroke=None, fg=INK,  mu="#6B6760", body="#3D3A35", accent=OR,   pill=INK,       art=INK,  grain=0.05),
    "dark":   dict(bg=CARD, stroke=LINE, fg=BONE, mu=MUTED,     body=MUTED,     accent=OR,   pill="#3A3A3E", art=BONE, grain=0.0),
    "orange": dict(bg=OR,   stroke=None, fg=INK,  mu=INK,       body="#2A1206", accent=BONE, pill=INK,       art=INK,  grain=0.07),
}

def wrap(text, fam, size, maxw, ls=0):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if measure(fam, t, size, ls) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------- art ----------
def art_leaf(s, cx, cy, k, th):
    ink = th["art"]
    for i, r in enumerate([1.28, 1.0, 0.74]):
        s.raw(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.1f}" fill="none" stroke="{ink}" stroke-opacity="{0.18+i*0.12:.2f}" stroke-dasharray="{2+i*2} {5+i*3}"><animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};{(-1)**i*360} {cx} {cy}" dur="{40-i*8}s" repeatCount="indefinite"/></circle>')
    s.raw(f'<circle cx="{cx}" cy="{cy}" r="{0.52*k:.1f}" fill="{OR if th["bg"]!=OR else INK}"/>')
    q = k/100; c2 = INK if th["bg"] != OR else OR
    s.raw(f'<path d="M{cx-22*q} {cy+18*q} C{cx-22*q} {cy-18*q} {cx+4*q} {cy-30*q} {cx+26*q} {cy-28*q} C{cx+26*q} {cy+2*q} {cx+6*q} {cy+24*q} {cx-22*q} {cy+18*q}Z M{cx-22*q} {cy+18*q} L{cx+14*q} {cy-16*q}" fill="none" stroke="{c2}" stroke-width="2.2" stroke-linecap="round"/>')
    s.raw(f'<circle r="{max(3,5*q):.1f}" fill="{ink}"><animateMotion dur="9s" repeatCount="indefinite" path="M{cx+k} {cy} a{k} {k} 0 1 1 {-2*k} 0 a{k} {k} 0 1 1 {2*k} 0"/></circle>')

def art_eye(s, cx, cy, k, th):
    ink = th["art"]
    for i, r in enumerate([0.62, 0.48, 0.34]):
        s.raw(f'<circle cx="{cx}" cy="{cy}" r="{r*k*1.6:.1f}" fill="none" stroke="{ink}" stroke-width="1.3" stroke-dasharray="{3+i*3} {4+i*2}"><animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};{(-1)**i*360} {cx} {cy}" dur="{24+i*6}s" repeatCount="indefinite"/></circle>')
    r0 = 0.18*k*1.6
    s.raw(f'<circle cx="{cx}" cy="{cy}" r="{r0:.1f}" fill="{ink}"><animate attributeName="r" values="{r0:.1f};{r0*0.6:.1f};{r0:.1f}" dur="4s" repeatCount="indefinite"/></circle><circle cx="{cx+r0*0.33:.1f}" cy="{cy-r0*0.33:.1f}" r="{r0*0.2:.1f}" fill="{th["bg"]}"/>')

def art_grid(s, cx, cy, k, th, seed=9):
    random.seed(seed); n = 16; rows = 8; cs = k*0.13; w = n*cs*1.05; h = rows*cs*1.05
    gx, gy = cx-w/2, cy-h/2; col = OR if th["bg"] != OR else INK
    for i in range(n):
        for j in range(rows):
            d = math.hypot(i-n/2+0.5, (j-rows/2+0.5)*1.6)/9; op = max(0.06, 1-d)
            a, b = random.uniform(0.05, 0.6), random.uniform(0.05, 0.6)
            s.raw(f'<rect x="{gx+i*cs*1.05:.1f}" y="{gy+j*cs*1.05:.1f}" width="{cs-1:.1f}" height="{cs-1:.1f}" rx="1.5" fill="{col}" opacity="{a:.2f}"><animate attributeName="opacity" values="{a:.2f};{op:.2f};{op:.2f};{b:.2f}" keyTimes="0;0.45;0.85;1" dur="6s" begin="{random.uniform(0,0.6):.2f}s" repeatCount="indefinite"/></rect>')

def art_building(s, cx, cy, k, th):
    ink = th["art"]; sun = OR if th["bg"] != OR else INK; q = k/100
    s.raw(f'<circle cx="{cx+28*q:.1f}" cy="{cy-18*q:.1f}" r="{46*q:.1f}" fill="{sun}"><animate attributeName="cy" values="{cy-6*q:.1f};{cy-30*q:.1f};{cy-6*q:.1f}" dur="10s" repeatCount="indefinite"/></circle>')
    slabs = [(-110, 40, 170), (-70, 4, 190), (-130, -32, 150)]  # x offset, y, width
    for i, (dx, dy, w) in enumerate(slabs):
        x, y, ww = cx+dx*q, cy+dy*q, w*q
        s.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{ww:.1f}" height="{7*q:.1f}" fill="{th["bg"]}" stroke="{ink}" stroke-width="1.6"/>')
        for g in range(1, int(w/22)):
            gxp = x+g*22*q
            s.raw(f'<line x1="{gxp:.1f}" y1="{y+7*q:.1f}" x2="{gxp:.1f}" y2="{y+36*q:.1f}" stroke="{ink}" stroke-opacity="0.35"/>')
    s.raw(f'<line x1="{cx-150*q:.1f}" y1="{cy+80*q:.1f}" x2="{cx+150*q:.1f}" y2="{cy+80*q:.1f}" stroke="{ink}" stroke-width="1.6"/>')
    s.raw(f'<rect x="{cx-40*q:.1f}" y="{cy+82*q:.1f}" width="{140*q:.1f}" height="{4*q:.1f}" fill="{sun}" opacity="0.6"><animate attributeName="opacity" values="0.25;0.7;0.25" dur="4s" repeatCount="indefinite"/></rect>')

def art_orbit(s, cx, cy, k, th):
    ink = th["art"]; dot = OR if th["bg"] != OR else INK
    for i, r in enumerate([1.1, 0.75]):
        s.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*k:.1f}" ry="{r*k*0.42:.1f}" fill="none" stroke="{ink}" stroke-opacity="0.35" transform="rotate({-20+i*40} {cx} {cy})"/>')
    s.raw(f'<circle cx="{cx}" cy="{cy}" r="{0.32*k:.1f}" fill="{dot}"/>')
    s.raw(f'<circle r="5" fill="{ink}"><animateMotion dur="7s" repeatCount="indefinite" path="M{cx-1.1*k:.1f} {cy} a{1.1*k:.1f} {0.46*k:.1f} 0 1 0 {2.2*k:.1f} 0 a{1.1*k:.1f} {0.46*k:.1f} 0 1 0 {-2.2*k:.1f} 0"/></circle>')

ARTS = dict(leaf=art_leaf, eye=art_eye, grid=art_grid, building=art_building, orbit=art_orbit)

def pills(s, x, y, tags, th, maxx):
    for tg in tags:
        tw = measure("zM", tg, 12.5)+26
        if x+tw > maxx: break
        s.use("zM", tg)
        s.raw(f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="28" rx="14" fill="none" stroke="{th["pill"]}"/><text x="{x+tw/2:.1f}" y="{y+18.5}" text-anchor="middle" font-family="zM" font-size="12.5" fill="{th["fg"]}">{esc(tg)}</text>')
        x += tw+8

def card_bg(s, th):
    s.raw(f'<rect x="0.5" y="0.5" width="{s.W-1}" height="{s.H-1}" rx="16" fill="{th["bg"]}"' + (f' stroke="{th["stroke"]}"' if th["stroke"] else "") + '/>')
    if th["grain"]: s.raw(f'<rect width="{s.W}" height="{s.H}" rx="16" filter="url(#grain)" opacity="{th["grain"]}"/>')

def link_label(s, p, th, x, y):
    lab = "VIEW PROJECT ↗" if p.get("url") else "PRIVATE · CLIENT WORK"
    s.t(x, y, lab, "zM", 11.5, th["fg"] if p.get("url") else th["mu"], "end", ls=1.5)

def wide(p, num, featured):
    th = THEMES[p.get("theme", "dark")]; W, H = 1000, 340; s = Svg(W, H); card_bg(s, th)
    cat = ("FEATURED / " if featured else "") + p.get("category", "").upper()
    s.t(36, 50, f"{num} — {cat}", "zM", 12, th["mu"], ls=1.5)
    size = 56; lines = wrap(p["title"], "zD", size, 580, -2)[:2]
    y = 120
    for l in lines: s.t(32, y, l, "zD", size, th["fg"], ls=-2); y += 58
    y -= 58
    if p.get("tagline"):
        last_w = measure("zD", lines[-1], size, -2)
        if 32+last_w+16+measure("zI", p["tagline"], 28) < 640: s.t(32+last_w+16, y, p["tagline"], "zI", 28, th["accent"])
        else: y += 40; s.t(34, y, p["tagline"], "zI", 28, th["accent"])
    y += 40
    for l in wrap(p.get("description", ""), "zR", 15.5, 560)[:3]: s.t(36, y, l, "zR", 15.5, th["body"]); y += 23
    pills(s, 36, H-56, p.get("tags", []), th, 620)
    ARTS.get(p.get("art", "orbit"), art_orbit)(s, 830, 160, 100, th)
    link_label(s, p, th, W-36, H-36)
    return s

def half(p, num):
    th = THEMES[p.get("theme", "dark")]; W, H = 490, 380; s = Svg(W, H); card_bg(s, th)
    s.t(30, 46, f"{num} — {p.get('category','').upper()}", "zM", 12, th["mu"], ls=1.5)
    ARTS.get(p.get("art", "orbit"), art_orbit)(s, W-104, 104, 58, th)
    size = 40
    while measure("zD", p["title"], size, -1.4) > W-60 and size > 26: size -= 2
    s.t(30, 204, p["title"], "zD", size, th["fg"], ls=-1.4)
    if p.get("tagline"): s.t(30, 240, p["tagline"], "zI", 25, th["accent"])
    y = 274
    for l in wrap(p.get("description", ""), "zR", 15, W-60)[:2]: s.t(30, y, l, "zR", 15, th["body"]); y += 22
    pills(s, 30, H-52, p.get("tags", []), th, W-120)
    s.t(W-30, H-33, "VIEW ↗" if p.get("url") else "PRIVATE", "zM", 11.5, th["fg"] if p.get("url") else th["mu"], "end", ls=1.5)
    return s

def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def build_cards(root, out_dir):
    projects = json.load(open(os.path.join(root, "projects.json")))["projects"]
    cdir = os.path.join(out_dir, "cards"); os.makedirs(cdir, exist_ok=True)
    for f in os.listdir(cdir):
        if f.endswith(".svg"): os.remove(os.path.join(cdir, f))
    md, pending = [], []
    def img(p, name, w):
        tag = f'<img src="./assets/cards/{name}.svg" width="{w}" alt="{esc(p["title"])}" />'
        return f'<a href="{p["url"]}">{tag}</a>' if p.get("url") else tag
    def flush():
        if len(pending) == 2:
            md.append(" ".join(img(p, n, "49%") for p, n in pending))
        elif len(pending) == 1:
            p, n, num = pending[0][0], pending[0][1], pending[0][1][:2]
            wide(p, num, False).save_to(os.path.join(cdir, n+".svg")); md.append(img(p, n, "100%"))
        pending.clear()
    for i, p in enumerate(projects, 1):
        num = f"{i:02d}"; name = f"{num}-{slug(p['title'])}"
        if p.get("featured"):
            flush(); wide(p, num, True).save_to(os.path.join(cdir, name+".svg")); md.append(img(p, name, "100%"))
        else:
            half(p, num).save_to(os.path.join(cdir, name+".svg")); pending.append((p, name))
            if len(pending) == 2: flush()
    flush()
    return "\n<br/>\n".join(md)
