"""Carte des expéditions : une carte marine dessinée à la plume (DA « Carnet de terrain »)."""
import math, random, sys
import cairocffi as cairo
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "fr"
PAPER = (len(sys.argv) <= 2 or sys.argv[2] != "transparent")
OUT = sys.argv[3] if len(sys.argv) > 3 else f"carte-expeditions-{LANG}.png"
WEB = len(sys.argv) > 4 and sys.argv[4] == "web"
K = 1.45 if WEB else 1.0

W, H = 2400, 1500
def hexc(h, a=1.0):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)
PAPERC, CARD = hexc("efe5cf"), hexc("f7f0df")
INK, SEA, RUST, PENCIL = hexc("1d2b30"), hexc("1f5566"), hexc("a4461f"), hexc("6a6253")

T = {
  "fr": dict(title="Carte des expéditions", sub="relevée à Rennes, décembre 2026", port="port d'attache",
             a=("au bord du terrain", "Tableau noir"), b=("au pied du phare", "Re-identify me!"),
             c=("au laboratoire", "Synthédex"), d=("aux antipodes", "Find your earth sandwich bro"),
             scale="1 métaphore", north="N", seal="démasqué"),
  "en": dict(title="Chart of expeditions", sub="surveyed in Rennes, December 2026", port="home port",
             a=("on the touchline", "Tableau noir"), b=("below the lighthouse", "Re-identify me!"),
             c=("in the lab", "Synthédex"), d=("at the antipodes", "Find your earth sandwich bro"),
             scale="1 metaphor", north="N", seal="unmasked"),
}[LANG]

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
cx = cairo.Context(surf)
cx.set_line_cap(cairo.LINE_CAP_ROUND); cx.set_line_join(cairo.LINE_JOIN_ROUND)
rnd = random.Random(1979)

def col(c): cx.set_source_rgba(*c)
def font(face, size, slant=cairo.FONT_SLANT_NORMAL, weight=cairo.FONT_WEIGHT_NORMAL):
    cx.select_font_face(face, slant, weight); cx.set_font_size(size)
def text(s, x, y, align="left", c=INK):
    xb, yb, ew, eh, xa, ya = cx.text_extents(s); col(c)
    dx = {"left": 0, "center": -ew / 2 - xb, "right": -ew - xb}[align]; e = (xb, yb, ew, eh)
    cx.move_to(x + dx, y); cx.show_text(s); return e
def spaced(s, x, y, track, align="center", c=INK):
    widths = [cx.text_extents(ch)[4] for ch in s]; total = sum(widths) + track * (len(s) - 1)
    x0 = x - total / 2 if align == "center" else x; col(c)
    for ch, w in zip(s, widths):
        cx.move_to(x0, y); cx.show_text(ch); x0 += w + track
    return total

# ---------- papier ----------
if PAPER:
    col(PAPERC); cx.paint()
    g = np.random.default_rng(7).normal(0, 1, (H, W)).astype(np.float32)
    grain = np.clip(128 + g * 9, 0, 255).astype(np.uint8)
    arr = np.zeros((H, W, 4), np.uint8); a = 18
    arr[..., 0] = arr[..., 1] = arr[..., 2] = (grain.astype(np.uint16) * a // 255).astype(np.uint8)
    arr[..., 3] = a
    gbuf = bytearray(arr.tobytes()); gs = cairo.ImageSurface.create_for_data(gbuf, cairo.FORMAT_ARGB32, W, H, W*4)
    cx.save()
    cx.set_source_surface(gs); cx.paint_with_alpha(0.55); cx.restore()
    vg = cairo.RadialGradient(W/2, H*0.46, H*0.35, W/2, H*0.46, W*0.66)
    vg.add_color_stop_rgba(0, .47, .32, .13, 0); vg.add_color_stop_rgba(1, .47, .32, .13, .17)
    cx.set_source(vg); cx.paint()

# ---------- cadre de carte marine (affiche seulement) ----------
M = 64
if not WEB:
    M = 64
    cx.set_line_width(2.2); col(INK); cx.rectangle(M, M, W-2*M, H-2*M); cx.stroke()
    cx.set_line_width(0.9); cx.rectangle(M+12, M+12, W-2*M-24, H-2*M-24); cx.stroke()
    # graduations (une petite tous les 25 px, une grande tous les 100 px), entre les deux filets
    for x in range(M+12, W-M-12+1, 25):
        L = 12 if (x - M - 12) % 100 == 0 else 6
        if (x - M - 12) % 200 == 0:   # cases alternées pleines comme sur les cartes anciennes
            pass
        for y0, sgn in ((M, 1), (H-M, -1)):
            cx.move_to(x, y0); cx.line_to(x, y0 + sgn * L)
    for y in range(M+12, H-M-12+1, 25):
        L = 12 if (y - M - 12) % 100 == 0 else 6
        for x0, sgn in ((M, 1), (W-M, -1)):
            cx.move_to(x0, y); cx.line_to(x0 + sgn * L, y)
    cx.set_line_width(0.9); col(INK); cx.stroke()
    # échelle alternée noir / blanc sur le bord haut et bas
    for i, x in enumerate(range(M+12, W-M-12-99, 200)):
        col(INK)
        cx.rectangle(x, M+1.1, 100, 10.9); cx.rectangle(x+100, H-M-12, 100, 10.9)
    cx.fill()


# ---------- outils de dessin ----------
def blob(cxx, cyy, r, seed, k=7, amp=0.16, n=360):
    rr = random.Random(seed); ph = [rr.uniform(0, 2*math.pi) for _ in range(k)]
    am = [amp * rr.uniform(.4, 1) / (i + 1) ** .7 for i in range(k)]
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        rad = r * (1 + sum(am[j] * math.sin((j + 2) * t + ph[j]) for j in range(k)))
        pts.append((cxx + rad * math.cos(t), cyy + rad * 0.82 * math.sin(t)))
    return pts
def scale_pts(pts, c, s):
    return [(c[0] + (x - c[0]) * s, c[1] + (y - c[1]) * s) for x, y in pts]
def path(pts, close=True):
    cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    if close: cx.close_path()
def isobaths(pts, c, n=4):
    for i in range(1, n + 1):
        s = 1 + 0.085 * i + 0.01 * i * i
        cx.set_line_width(1.3 if i == 1 else 0.9); col(SEA[:3] + (0.6 - i * 0.11,))
        if i == 3: cx.set_dash([2, 6])
        path(scale_pts(pts, c, s)); cx.stroke(); cx.set_dash([])
def hatch(pts, angle=-35, gap=7, alpha=0.22, c=INK):
    cx.save(); path(pts); cx.clip()
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); d = max(x1-x0, y1-y0) * 1.5
    mx, my = (x0+x1)/2, (y0+y1)/2; a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    k = -d
    while k < d:
        cx.move_to(mx + nx*k - ux*d, my + ny*k - uy*d); cx.line_to(mx + nx*k + ux*d, my + ny*k + uy*d); k += gap
    cx.set_line_width(0.8); col(c[:3] + (alpha,)); cx.stroke(); cx.restore()
def coast(pts, w=2.4):
    cx.set_line_width(w); col(INK); path(pts); cx.stroke()
def fill(pts, c):
    path(pts); col(c); cx.fill()

LAND = hexc("f6eedb")
islands = {}

# ---------- A · Tableau noir : une île en forme de terrain ----------
A = (600, 470); pa = blob(*A, 250, 11, amp=.13)
isobaths(pa, A); fill(pa, LAND); hatch(pa, -32, 8, .18); coast(pa)
cx.save(); cx.translate(*A); cx.rotate(math.radians(-5))
pw, ph = 300, 190
cx.set_line_width(2.0); col(INK)
cx.rectangle(-pw/2, -ph/2, pw, ph); cx.move_to(0, -ph/2); cx.line_to(0, ph/2); cx.stroke()
cx.new_sub_path(); cx.arc(0, 0, 30, 0, 2*math.pi); cx.stroke()
for s in (-1, 1):
    cx.rectangle(s*pw/2 - (s > 0)*48, -56, 48, 112); cx.rectangle(s*pw/2 - (s > 0)*17, -26, 17, 52)
    cx.stroke(); cx.new_sub_path(); cx.arc(s*(pw/2-34), 0, 1.8, 0, 2*math.pi); cx.stroke(); cx.new_sub_path()
    cx.arc(s*(pw/2-34), 0, 30, (math.pi - 0.93) if s > 0 else -0.93, (math.pi + 0.93) if s > 0 else 0.93)
    cx.stroke()
cx.arc(0, 0, 2.2, 0, 2*math.pi); col(INK); cx.fill()
# une action : passes en pointillé jusqu'au but (la tactique)
seq = [(-110, 58), (-48, 20), (-70, -46), (30, -30), (96, 4), (136, 0)]
cx.set_line_width(1.4); col(SEA); cx.set_dash([5, 5]); path(seq, close=False); cx.stroke(); cx.set_dash([])
for p in seq[:-1]:
    cx.arc(*p, 4.2, 0, 2*math.pi); col(LAND); cx.fill_preserve(); col(SEA); cx.set_line_width(1.4); cx.stroke()
cx.restore()
islands["a"] = (A, pa)

# ---------- B · Re-identify me! : un îlot breton, son phare et sa colonie ----------
B = (1810, 455)
pb = blob(*B, 262, 29, amp=.12)
isobaths(pb, B); fill(pb, LAND); hatch(pb, 40, 8, .16); coast(pb)
# le phare, à la pointe ouest
LH = (B[0] - 172, B[1] + 62)
def lighthouse(x, y, h=120):
    wb, wt = 17, 10
    cx.move_to(x - wb - 14, y); cx.line_to(x + wb + 14, y); cx.set_line_width(2); col(INK); cx.stroke()   # rocher
    cx.move_to(x - wb, y); cx.line_to(x - wt, y - h); cx.line_to(x + wt, y - h); cx.line_to(x + wb, y); cx.close_path()
    col(CARD); cx.fill_preserve(); col(INK); cx.set_line_width(2); cx.stroke()
    for f0, f1 in ((.18, .36), (.56, .74)):                                # bandes
        a0, a1 = wb + (wt - wb)*f0, wb + (wt - wb)*f1
        cx.move_to(x - a0, y - h*f0); cx.line_to(x - a1, y - h*f1); cx.line_to(x + a1, y - h*f1); cx.line_to(x + a0, y - h*f0); cx.close_path()
        col(INK); cx.fill()
    cx.rectangle(x - wt - 5, y - h - 4, 2*wt + 10, 4); col(INK); cx.fill()   # galerie
    cx.rectangle(x - 7, y - h - 20, 14, 16); col(CARD); cx.fill_preserve(); col(INK); cx.set_line_width(1.8); cx.stroke()
    cx.move_to(x - 10, y - h - 20); cx.line_to(x, y - h - 32); cx.line_to(x + 10, y - h - 20); cx.close_path(); col(INK); cx.fill()
    cx.set_line_width(1.3); col(SEA)                                         # faisceau
    for ang in (-150, -165, 180, 165):
        a = math.radians(ang); cx.move_to(x + 16*math.cos(a), y - h - 12 + 16*math.sin(a)); cx.line_to(x + 44*math.cos(a), y - h - 12 + 44*math.sin(a))
    cx.stroke()
lighthouse(*LH)
# la colonie : des phoques rangés, tous pareils, sauf un
seals = []; rs = random.Random(9)
for row in range(-5, 6):
    for c in range(-9, 10):
        x = B[0] + c*20 + (row % 2)*10 + rs.uniform(-2, 2); y = B[1] + row*21 + rs.uniform(-2, 2)
        inside = True
        cx.new_path(); path(scale_pts(pb, B, .86)); ok = cx.in_fill(x, y); cx.new_path()
        if ok and x > LH[0] + 62: seals.append((x, y))
odd = min(seals, key=lambda p: (p[0]-(B[0]+64))**2 + (p[1]-(B[1]-40))**2)
font("Caveat", 34*K); _xb, _yb, _w, _h, _xa, _ya = cx.text_extents(T["seal"])
LBL = (odd[0] + 26 - 8, odd[1] - 22 + _yb - 8, _w + 16, _h + 16)
seals = [p for p in seals if p == odd or not (LBL[0]-6 < p[0] < LBL[0]+LBL[2]+6 and LBL[1]-6 < p[1] < LBL[1]+LBL[3]+6) and math.hypot(p[0]-odd[0], p[1]-odd[1]) > 19]
for x, y in seals:
    cx.save(); cx.translate(x, y); cx.rotate(math.radians(rs.uniform(-25, 25))); cx.scale(1, .52)
    cx.arc(0, 0, 6.2, 0, 2*math.pi); cx.restore()
    col(RUST if (x, y) == odd else INK); cx.fill()
cx.set_line_width(1.6); col(RUST); cx.arc(*odd, 17, 0, 2*math.pi); cx.stroke()
islands["b"] = (B, pb)

# ---------- C · Synthédex : un nuage de spécimens et leurs chimères ----------
C = (1810, 1065); pc = blob(*C, 245, 23, amp=.15)
isobaths(pc, C); fill(pc, LAND); hatch(pc, 28, 9, .14); coast(pc)
rc = np.random.default_rng(151)
centers = [(-95, -40), (60, -70), (-20, 55), (110, 40), (-130, 60)]
real = []
for i in range(151):
    k = centers[i % len(centers)]
    real.append((C[0] + k[0] + rc.normal(0, 26), C[1] + k[1]*.9 + rc.normal(0, 19)))
cx.save(); path(scale_pts(pc, C, .9)); cx.clip()
for x, y in real:
    cx.arc(x, y, 3.3, 0, 2*math.pi); col(INK); cx.fill()
for x, y in real:
    cx.new_sub_path(); cx.arc(x + rc.normal(0, 9), y + rc.normal(0, 8), 4.4, 0, 2*math.pi)
cx.set_line_width(1.2); col(SEA); cx.stroke()
cx.restore()
islands["c"] = (C, pc)

# ---------- D · Find your earth sandwich bro : un globe et ses antipodes ----------
D = (600, 1065); R = 205
pd = [(D[0] + (R+8)*math.cos(2*math.pi*i/360), D[1] + (R+8)*math.sin(2*math.pi*i/360)) for i in range(360)]
isobaths(pd, D, 4); fill(pd, LAND)
cx.set_line_width(1.0); col(INK[:3]+(.55,))
for k in range(-3, 4):  # méridiens
    rx = R * abs(math.cos(math.radians(k*25)))
    cx.save(); cx.translate(*D); cx.scale(max(rx, .1)/R, 1); cx.arc(0, 0, R, 0, 2*math.pi); cx.restore(); cx.stroke()
for k in range(-3, 4):  # parallèles
    yy = D[1] + R*math.sin(math.radians(k*25)); hw = R*math.cos(math.radians(k*25))
    cx.move_to(D[0]-hw, yy); cx.line_to(D[0]+hw, yy); cx.stroke()
cx.set_line_width(2.4); col(INK); cx.arc(*D, R, 0, 2*math.pi); cx.stroke()
ang = math.radians(-128); P1 = (D[0] + R*.72*math.cos(ang), D[1] + R*.72*math.sin(ang))
P2 = (2*D[0]-P1[0], 2*D[1]-P1[1])
cx.set_line_width(1.6); col(RUST); cx.set_dash([7, 6]); cx.move_to(*P1); cx.line_to(*P2); cx.stroke(); cx.set_dash([])
for P, rot in ((P1, -12), (P2, 168)):   # deux tranches de pain, face contre terre
    cx.save(); cx.translate(*P); cx.rotate(math.radians(rot))
    cx.move_to(-15, 11); cx.line_to(-15, -4); cx.curve_to(-15, -18, -6, -16, 0, -11)
    cx.curve_to(6, -16, 15, -18, 15, -4); cx.line_to(15, 11); cx.close_path()
    col(CARD); cx.fill_preserve(); col(RUST); cx.set_line_width(2); cx.stroke(); cx.restore()
cx.arc(*D, 3, 0, 2*math.pi); col(RUST); cx.fill()
islands["d"] = (D, pd)

# ---------- port d'attache et routes ----------
PORT = (1205, 760)
def edge_point(c, pts, target):
    ang = math.atan2(target[1]-c[1], target[0]-c[0])
    best = min(pts, key=lambda p: abs(math.atan2(p[1]-c[1], p[0]-c[0]) - ang))
    s = 1.12; return (c[0] + (best[0]-c[0])*s, c[1] + (best[1]-c[1])*s)
cx.set_line_width(1.6); col(SEA)
for key, bend in (("a", 70), ("b", -70), ("c", 70), ("d", -70)):
    c, pts = islands[key]; end = edge_point(c, pts, PORT)
    mx, my = (PORT[0]+end[0])/2, (PORT[1]+end[1])/2
    dx, dy = end[0]-PORT[0], end[1]-PORT[1]; L = math.hypot(dx, dy)
    ctrl = (mx - dy/L*bend, my + dx/L*bend)
    start = (PORT[0] + dx/L*34, PORT[1] + dy/L*34)
    cx.set_dash([10, 8]); cx.move_to(*start); cx.curve_to(ctrl[0], ctrl[1], ctrl[0], ctrl[1], *end); cx.stroke(); cx.set_dash([])
    # croix d'arrivée
    cx.move_to(end[0]-7, end[1]-7); cx.line_to(end[0]+7, end[1]+7); cx.move_to(end[0]+7, end[1]-7); cx.line_to(end[0]-7, end[1]+7)
    cx.set_line_width(2); cx.stroke(); cx.set_line_width(1.6)
# le port : une rose des vents compacte
cx.set_line_width(1.2); col(INK)
for r in (26, 20): cx.arc(*PORT, r, 0, 2*math.pi); cx.stroke()
for i in range(8):
    t = math.pi/4*i - math.pi/2; L = 52 if i % 2 == 0 else 34; w = 6 if i % 2 == 0 else 4
    tip = (PORT[0]+L*math.cos(t), PORT[1]+L*math.sin(t))
    l1 = (PORT[0]+w*math.cos(t+math.pi/2), PORT[1]+w*math.sin(t+math.pi/2))
    l2 = (PORT[0]+w*math.cos(t-math.pi/2), PORT[1]+w*math.sin(t-math.pi/2))
    cx.move_to(*l1); cx.line_to(*tip); cx.line_to(*PORT); cx.close_path(); col(INK); cx.fill()
    cx.move_to(*l2); cx.line_to(*tip); cx.line_to(*PORT); cx.close_path()
    col(PAPERC if PAPER else CARD); cx.fill_preserve(); col(INK); cx.set_line_width(1); cx.stroke()
font("IM FELL English", 26); text(T["north"], PORT[0], PORT[1]-62, "center")
font("Alegreya SC", 25*K); spaced("RENNES", PORT[0], PORT[1]+84+10*(K-1)*2, 3.2*K)
font("Alegreya SC", 19*K); text("48°06′ N · 1°41′ " + ("O" if LANG == "fr" else "W"), PORT[0], PORT[1]+110+30*(K-1)*2, "center", PENCIL)

# ---------- sondes ----------
font("Alegreya", 19*K, cairo.FONT_SLANT_ITALIC)
placed = []
def free(x, y):
    if math.hypot(x-PORT[0], y-PORT[1]) < 170: return False
    for c, pts in islands.values():
        if math.hypot(x-c[0], y-c[1]) < 420: return False
    if 900 < x < 1500 and y > 1180: return False   # cartouche
    if 980 < x < 1420 and y < 300: return False
    return all(math.hypot(x-px, y-py) > 95 for px, py in placed)
rr = random.Random(3); tries = 0
while len(placed) < 46 and tries < 20000:
    tries += 1; x, y = rr.uniform(M+60, W-M-60), rr.uniform(M+60, H-M-60)
    if free(x, y):
        placed.append((x, y)); depth = int(8 + 60 * (min(math.hypot(x-c[0], y-c[1]) for c, _ in islands.values()) - 400) / 700)
        text(str(max(depth, 6)), x, y, "center", SEA[:3]+(.55,))

# ---------- étiquettes des îles ----------
def label(key, pos, align="center"):
    hand, name = T[key]; x, y = pos
    font("Caveat", 44*K); e = text(hand, x, y, align, SEA)
    font("Alegreya SC", 30*K); spaced(name.upper(), x, y + 46*K, 2.4*K, "center", INK)
up = 330
label("a", (A[0], A[1] - up)); label("b", (B[0], B[1] - up))
label("c", (C[0], C[1] + 290)); label("d", (D[0], D[1] + 290))
font("Caveat", 34*K); text(T["seal"], odd[0] + 26, odd[1] - 22, "left", RUST)

# ---------- cartouche ----------
cxp, cyp = W/2, (1262 if not WEB else 1170)
if not WEB:
    font("IM FELL English", 70); text(T["title"], cxp, cyp, "center", INK)
    font("Caveat", 40); text(T["sub"], cxp, cyp + 52, "center", SEA)
# échelle graduée qui ne mesure pas des milles
sx, sy, sw = cxp - 180, cyp + 92, 360
cx.set_line_width(1.3); col(INK); cx.rectangle(sx, sy, sw, 9); cx.stroke()
for i in range(4):
    if i % 2 == 0: cx.rectangle(sx + i*sw/4, sy, sw/4, 9); cx.fill()
font("Alegreya SC", 20*K); text("0", sx, sy + 34*K, "center", PENCIL); text(T["scale"], sx + sw, sy + 34*K, "center", PENCIL)

surf.write_to_png(OUT); print(OUT)
