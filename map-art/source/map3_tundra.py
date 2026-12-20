import math, random, sys
sys.path.insert(0, '.')
from ealib import *

W, H = 2400, 1600
M = Map(W, H, seed=31, grass='#6f9d4a')
c = M.ctx
R = random.Random(8)
WOOD, WOOD_DARK = '#b88b59', '#86623b'
DIRT, DIRT_EDGE = '#c9a272', '#9c7a4f'

# ---------- forest floor: darker needle-covered patches ----------
for i in range(60):
    x, y = R.uniform(0, W), R.uniform(500, H)
    M.smooth(M.blob(x, y, R.uniform(60, 140), k=9, wob=.3, seed=i)); M.fill((0.27, 0.42, 0.2, .18))

# ---------- river with a waterfall off the mountain ----------
river = [(600, 640), (560, 760), (470, 900), (380, 1060), (330, 1200), (250, 1380), (150, 1520), (90, 1640)]
def river_path(w, col):
    M.smooth(river, close=False); M.stroke(col, w)
river_path(118, '#9c8f78'); river_path(104, '#b8ab90')
river_path(86, '#2f7fa8'); river_path(56, '#3d93bb'); river_path(22, '#62b3d3')
for i in range(40):
    t = R.random(); k = int(t*(len(river)-1)); a, b = river[k], river[k+1]; f = t*(len(river)-1)-k
    x, y = a[0]+(b[0]-a[0])*f+R.uniform(-22, 22), a[1]+(b[1]-a[1])*f
    c.new_path(); c.move_to(x-10, y); c.curve_to(x-4, y-3, x+4, y-3, x+10, y); M.stroke((1, 1, 1, .55), 2)
# plunge pool
M.water(M.blob(610, 660, 80, k=10, wob=.12, seed=3), ripples=14, rim=8, shore='#9c9384', deep='#2a7aa3', shallow='#7cc9e0')

# ---------- the mountain range (Cave Dweller's home) ----------
peaks = [(250, 640), (330, 470), (430, 330), (560, 190), (690, 260), (780, 120), (900, 250), (1010, 200), (1120, 300), (1240, 230), (1370, 380), (1480, 520), (1560, 650)]
base_y = lambda x: 650+18*math.sin(x/90)
ROCK, ROCK_L, ROCK_D = '#8e959d', '#bcc2c7', '#5f666f'
def mountain(m):
    c = m.ctx
    sil = peaks+[(1560, base_y(1560)), (250, base_y(250))]
    m.poly(sil); m.fill(ROCK)
    # faceted faces: each peak casts a light (left) face and a dark (right) face down to the base
    for i in range(1, len(peaks)-1):
        p, l, r = peaks[i], peaks[i-1], peaks[i+1]
        lx = (p[0]+l[0])/2; rx = (p[0]+r[0])/2
        m.poly([p, l, (l[0]+30, base_y(l[0])), (p[0]-20, base_y(p[0]))]); m.fill(shade(ROCK_L, -.05))
        m.poly([p, r, (r[0]-10, base_y(r[0])), (p[0]+10, base_y(p[0]))]); m.fill(ROCK_D)
        m.poly([p, (p[0]-14, p[1]+120), (p[0]+22, base_y(p[0])-40), (p[0]+40, base_y(p[0]))]); m.fill(shade(ROCK, -.08))
    # strata and cracks
    Rr = random.Random(2)
    for i in range(70):
        x = Rr.uniform(280, 1520); y = Rr.uniform(260, 620)
        # only inside silhouette roughly
        c.new_path(); c.move_to(x, y); c.line_to(x+Rr.uniform(20, 60), y+Rr.uniform(-6, 10)); m.stroke((0.25, 0.27, 0.3, .35), 2)
    for i in range(28):
        x = Rr.uniform(300, 1500); y = Rr.uniform(300, 600)
        c.new_path(); c.move_to(x, y); c.line_to(x+Rr.uniform(-8, 8), y+Rr.uniform(20, 50)); m.stroke((0.2, 0.22, 0.25, .4), 2)
    # snow caps on the tall peaks
    for i in range(1, len(peaks)-1):
        p = peaks[i]
        if p[1] > 340: continue
        depth = 70+(340-p[1])*.35; wl, wr = depth*.75, depth*.6
        pts = [p, (p[0]+wr, p[1]+depth*.8)]
        k = 6
        for j in range(k+1):
            t = j/k; x = p[0]+wr-(wr+wl)*t; y = p[1]+depth*(.75+.25*math.sin(j*2.1))+Rr.uniform(-8, 8)
            pts.append((x, y))
        pts.append((p[0]-wl, p[1]+depth*.85))
        m.poly(pts); m.fill('#eef3f7')
        m.poly([p, (p[0]+wr, p[1]+depth*.8), (p[0]+wr*.3, p[1]+depth*.95), (p[0]+6, p[1]+depth*.4)]); m.fill('#cdd8e2')
    # outline + base rubble
    m.poly(sil); m.stroke(shade(ROCK, -.5), 3)
    for i in range(60):
        x = Rr.uniform(260, 1550); y = base_y(x)+Rr.uniform(-6, 10)
        c.new_path(); c.arc(x, y, Rr.uniform(8, 18), 0, 6.3); m.fill(Rr.choice([ROCK, ROCK_D, shade(ROCK, -.15)]))
        c.new_path(); c.arc(x-3, y-4, Rr.uniform(3, 7), 0, 6.3); m.fill(ROCK_L)
    # cave mouth where Cave Dweller roars out
    c.new_path(); c.save(); c.translate(930, 640); c.scale(1, .8); c.arc(0, 0, 58, math.pi, 2*math.pi); c.restore(); c.close_path(); m.fill('#1b1d22')
    c.new_path(); c.save(); c.translate(930, 640); c.scale(1, .8); c.arc(0, 0, 58, math.pi, 2*math.pi); c.restore(); m.stroke(ROCK_D, 6)
    # the waterfall
    g = cairo.LinearGradient(0, 380, 0, 650); g.add_color_stop_rgba(0, .75, .9, 1, .9); g.add_color_stop_rgba(1, 1, 1, 1, .95)
    c.new_path(); c.move_to(585, 380); c.curve_to(580, 480, 575, 560, 560, 650); c.line_to(660, 650); c.curve_to(645, 560, 640, 480, 635, 380); c.close_path(); c.set_source(g); c.fill()
    for i in range(14):
        x = 590+i*3.4; c.new_path(); c.move_to(x, 390); c.curve_to(x-2, 480, x-6, 560, x-10+i*.8, 648); m.stroke((0.55, 0.78, 0.92, .5), 1.4)
    for i in range(30):
        c.new_path(); c.arc(570+Rr.uniform(0, 90), 645+Rr.uniform(-12, 8), Rr.uniform(5, 13), 0, 6.3); m.fill((1, 1, 1, .7))
M.add(600, mountain)
M.add_shadow(lambda c: (c.new_path(), c.move_to(260, 650), c.line_to(1560, 650), c.line_to(1700, 760), c.line_to(400, 760), c.close_path(), c.fill()))

# ---------- the hidden laboratory and the 64-foot drop track ----------
def lab_roof(m, top):
    c = m.ctx; xs = [p[0] for p in top]; ys = [p[1] for p in top]
    for i in range(3):
        c.new_path(); c.rectangle(min(xs)+20+i*70, min(ys)+14, 50, 30); m.fill('#4b5563'); c.new_path(); c.rectangle(min(xs)+20+i*70, min(ys)+14, 50, 8); m.fill('#9ca3af')
    c.new_path(); c.arc(max(xs)-40, min(ys)+30, 18, 0, 6.3); m.fill('#9be15d')
M.prism([(1160, 560), (1420, 560), (1420, 690), (1160, 690)], 96, wall='#cfd4d8', roof='#7b858f', win_col='#7fd3ff', roof_fn=lab_roof, floors=2)
def droptower(m):
    c = m.ctx; x0, x1, yb, yt = 1430, 1480, 700, 420
    for x in (x0, x1):
        c.new_path(); c.move_to(x, yb); c.line_to(x, yt); m.stroke('#4b5563', 6)
    for k in range(9):
        y = yb-(yb-yt)*k/8; c.new_path(); c.move_to(x0, y); c.line_to(x1, y); m.stroke('#6b7280', 3)
        if k < 8:
            y2 = yb-(yb-yt)*(k+1)/8; c.new_path(); c.move_to(x0, y); c.line_to(x1, y2); m.stroke('#6b7280', 2)
    c.new_path(); c.rectangle(x0-6, yt-30, x1-x0+12, 32); m.fill('#374151'); c.new_path(); c.rectangle(x0-6, yt-30, x1-x0+12, 8); m.fill('#9be15d')
    c.new_path(); c.rectangle(x0+4, yt+120, x1-x0-8, 30); m.fill('#2563eb')   # a train held on the drop track
    c.new_path(); c.arc(x0-30, yt+40, 6, 0, 6.3); m.fill('#ef4444')
M.add(702, droptower)
M.add_shadow(lambda c: (c.new_path(), c.move_to(1430, 700), c.line_to(1640, 790), c.line_to(1690, 790), c.line_to(1480, 700), c.close_path(), c.fill()))

# ---------- Cave Dweller coaster ----------
def cr(pts, n=10):
    out = []
    P = [pts[0]]+pts+[pts[-1]]
    for i in range(1, len(P)-2):
        for k in range(n):
            t = k/n; p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
            out.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in range(3)))
    out.append(pts[-1]); return out
leg1 = cr([(930, 640, 14), (960, 720, 10), (1060, 780, 10), (1170, 800, 30), (1250, 805, 48), (1330, 800, 30), (1420, 790, 16)], 12)       # launch run out of the cave
loop = []
cx, cy, rr = 1560, 800, 105
for k in range(49):
    t = k/48*2*math.pi; loop.append((cx+math.sin(t)*rr*.85+k*1.4, cy+k*.5, 14+rr-math.cos(t)*rr))
leg2 = cr([(loop[-1][0], loop[-1][1], loop[-1][2]), (1760, 830, 40), (1960, 720, 150), (2140, 620, 170), (2260, 720, 120), (2200, 900, 40), (2020, 980, 70)], 12)
# corkscrew
cork = []
for k in range(41):
    t = k/40; a = t*2*math.pi
    cork.append((2020-t*260, 985+math.sin(a)*26, 70+38-math.cos(a)*38))
leg3 = cr([cork[-1], (1660, 1000, 60), (1560, 930, 120), (1500, 860, 60), (1450, 760, 30), (1420, 700, 20)], 12)
track = leg1+loop[1:]+leg2[1:]+cork[1:]+leg3[1:]
def proj(p): return (p[0], p[1]-p[2])
# supports + shadows
for i in range(0, len(track), 3):
    x, y, z = track[i]
    if z > 22:
        def sup(m, x=x, y=y, z=z):
            cc = m.ctx; cc.new_path(); cc.move_to(x, y); cc.line_to(x, y-z+6); m.stroke('#56606b', 4)
            cc.new_path(); cc.move_to(x-1.5, y); cc.line_to(x-1.5, y-z+6); m.stroke('#8a96a3', 1.3)
            cc.new_path(); cc.save(); cc.translate(x, y); cc.scale(1, .45); cc.arc(0, 0, 6, 0, 6.3); cc.restore(); m.fill('#9aa1a8')
        M.add(y, sup)
def track_shadow(cc):
    cc.new_path()
    for i, (x, y, z) in enumerate(track):
        sx, sy = x+z*.55, y+z*.22
        (cc.move_to if i == 0 else cc.line_to)(sx, sy)
    cc.set_line_width(9); cc.stroke()
M.add_shadow(track_shadow)
for i in range(len(track)-1):
    a, b = track[i], track[i+1]
    def seg(m, a=a, b=b):
        cc = m.ctx; pa, pb = proj(a), proj(b)
        cc.new_path(); cc.move_to(*pa); cc.line_to(*pb); m.stroke('#2b3038', 13, cap=cairo.LINE_CAP_ROUND)
        cc.new_path(); cc.move_to(pa[0], pa[1]-3); cc.line_to(pb[0], pb[1]-3); m.stroke('#9be15d', 4, cap=cairo.LINE_CAP_ROUND)
        cc.new_path(); cc.move_to(pa[0], pa[1]+3); cc.line_to(pb[0], pb[1]+3); m.stroke('#c7f59a', 2, cap=cairo.LINE_CAP_ROUND)
    M.add(max(a[1], b[1])+(4 if a[2] > 60 else 0), seg)
# a train racing through the high turn
def train(m):
    cc = m.ctx; i0 = len(leg1)+len(loop)+18
    for k in range(5):
        x, y, z = track[i0+k*2]; px, py = proj(track[i0+k*2]); qx, qy = proj(track[i0+k*2+1])
        ang = math.atan2(qy-py, qx-px)
        cc.save(); cc.translate(px, py-9); cc.rotate(ang); M._rr(-13, -9, 26, 16, 5); m.fill('#2563eb'); cc.new_path(); cc.rectangle(-10, -9, 20, 5); m.fill('#93c5fd'); cc.restore()
M.add(760, train)
# creature eyes glowing in the cave
def eyes(m):
    cc = m.ctx
    for ex in (912, 948):
        g = cairo.RadialGradient(ex, 612, 1, ex, 612, 16); g.add_color_stop_rgba(0, .85, 1, .3, .95); g.add_color_stop_rgba(1, .6, 1, .2, 0)
        cc.new_path(); cc.arc(ex, 612, 16, 0, 6.3); cc.set_source(g); cc.fill(); cc.new_path(); cc.arc(ex, 612, 4, 0, 6.3); m.fill('#f6ffb0')
M.add(601, eyes)

# ---------- wooden walkways ----------
walk = [[(1280, 1650), (1280, 1420), (1240, 1260), (1180, 1120), (1180, 960), (1240, 830), (1290, 700)],
        [(1180, 1120), (1060, 1110), (960, 1080)],
        [(1240, 1260), (1420, 1280), (1560, 1290)],
        [(1180, 960), (1060, 900), (960, 870)]]
for L in walk: M.smooth(L, close=False); M.stroke(WOOD_DARK, 62)
for L in walk: M.smooth(L, close=False); M.stroke(WOOD, 54)
for L in walk: M.smooth(L, close=False); c.set_dash([2.4, 11]); M.stroke(WOOD_DARK, 54, cap=cairo.LINE_CAP_BUTT); c.set_dash([])
for L in walk: M.smooth(L, close=False); M.stroke(shade(WOOD, .25)[:3]+(.35,), 16)
# rail posts
for L in walk:
    pts = cr([(p[0], p[1], 0) for p in L], 8)
    for i in range(0, len(pts)-1, 2):
        (x, y, _), (x2, y2, _) = pts[i], pts[i+1]; d = math.hypot(x2-x, y2-y) or 1; nx, ny = -(y2-y)/d, (x2-x)/d
        for s in (-1, 1):
            cc = c; cc.new_path(); cc.arc(x+nx*s*30, y+ny*s*30, 3.2, 0, 6.3); M.fill('#5b3e24')

# ---------- Mountain Ranger Rescue trail (trackless, dirt) ----------
trail = [(960, 1050), (820, 880), (640, 780), (470, 690), (330, 730), (250, 900), (330, 1120), (420, 1300), (640, 1420), (880, 1340), (1000, 1200)]
M.smooth(trail); M.stroke(DIRT_EDGE, 58)
M.smooth(trail); M.stroke(DIRT, 50)
M.smooth(trail); c.set_dash([1, 26]); M.stroke((0.55, 0.42, 0.28, .5), 34, cap=cairo.LINE_CAP_ROUND); c.set_dash([])
for i in range(90):
    t = R.random(); k = int(t*len(trail)); a, b = trail[k % len(trail)], trail[(k+1) % len(trail)]; f = t*len(trail)-k
    x, y = a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f
    c.new_path(); c.arc(x+R.uniform(-18, 18), y+R.uniform(-12, 12), R.uniform(1.5, 3.5), 0, 6.3); M.fill((0.45, 0.33, 0.2, .5))
# river ford splash where the trail crosses
for i in range(20):
    c.new_path(); c.arc(355+R.uniform(-40, 40), 1150+R.uniform(-30, 30), R.uniform(3, 8), 0, 6.3); M.fill((1, 1, 1, .6))
# second cave the trail drives into
def mrr_cave(m):
    cc = m.ctx; cc.new_path(); cc.save(); cc.translate(400, 662); cc.scale(1, .7); cc.arc(0, 0, 46, math.pi, 2*math.pi); cc.restore(); cc.close_path(); m.fill('#20232a')
    cc.new_path(); cc.save(); cc.translate(400, 662); cc.scale(1, .7); cc.arc(0, 0, 46, math.pi, 2*math.pi); cc.restore(); m.stroke(ROCK_D, 6)
M.add(605, mrr_cave)
# ranger vehicles along the trail
def jeep(x, y, ang):
    def draw(m):
        cc = m.ctx; cc.save(); cc.translate(x, y-12); cc.rotate(ang)
        M._rr(-22, -12, 44, 26, 5); m.fill('#2f5d3a'); M._rr(-22, -12, 44, 8, 4); m.fill('#4f8a5c')
        cc.new_path(); cc.rectangle(-14, -20, 28, 10); m.fill('#e9ecef'); cc.new_path(); cc.rectangle(-12, -18, 24, 5); m.fill('#7aa7c7')
        for wx in (-15, 15): cc.new_path(); cc.rectangle(wx-5, 10, 10, 5); m.fill('#1f1f1f')
        cc.new_path(); cc.arc(20, 0, 3, 0, 6.3); m.fill('#ffe066')
        cc.restore()
    M.add(y, draw); M.add_shadow(lambda cc: (cc.save(), cc.translate(x+10, y+4), cc.scale(1.6, .6), cc.arc(0, 0, 18, 0, 6.3), cc.restore(), cc.fill()))
for x, y, a in [(720, 830, .55), (300, 820, 1.7), (520, 1370, -.4), (920, 1290, -1.1), (380, 1220, 1.2)]: jeep(x, y, a)
# research camp tents
for x, y, col in [(640, 1160, '#d9a441'), (720, 1200, '#c9c3b0'), (600, 1240, '#d9a441'), (760, 1120, '#b5523b')]:
    def tent(m, x=x, y=y, col=col):
        cc = m.ctx
        m.poly([(x-30, y), (x, y-40), (x+30, y)]); m.fill(col); m.poly([(x, y-40), (x+30, y), (x+40, y-8), (x+10, y-46)]); m.fill(shade(col, -.25))
        m.poly([(x-8, y), (x, y-18), (x+8, y)]); m.fill('#3b2f25')
    M.add(y, tent); M.add_shadow(lambda cc, x=x, y=y: (cc.new_path(), cc.move_to(x-30, y), cc.line_to(x+30, y), cc.line_to(x+70, y+18), cc.line_to(x+20, y+20), cc.close_path(), cc.fill()))
def campfire(m):
    cc = m.ctx
    cc.new_path(); cc.save(); cc.translate(690, 1240); cc.scale(1, .5); cc.arc(0, 0, 18, 0, 6.3); cc.restore(); m.fill('#6b6b6b')
    g = cairo.RadialGradient(690, 1228, 2, 690, 1228, 26); g.add_color_stop_rgba(0, 1, .85, .3, .95); g.add_color_stop_rgba(1, 1, .4, .1, 0)
    cc.new_path(); cc.arc(690, 1228, 26, 0, 6.3); cc.set_source(g); cc.fill()
M.add(1241, campfire)
# ranger station (queue + load) for Mountain Ranger Rescue
M.building(880, 1020, 190, 100, 70, wall='#7a5636', roof='#3d5a3a', style='gable', win_col='#f3d48a', seed=2)
def flag(m):
    cc = m.ctx; cc.new_path(); cc.move_to(1080, 1120); cc.line_to(1080, 1010); m.stroke('#555', 3)
    cc.new_path(); cc.rectangle(1080, 1010, 30, 18); m.fill('#2f5d3a'); cc.new_path(); cc.arc(1095, 1019, 5, 0, 6.3); m.fill('#f3d48a')
M.add(1121, flag)

# ---------- Timberline Grill (timber lodge) + Ranger Outpost Provisions ----------
M.building(1500, 1180, 330, 150, 84, wall='#8a5a35', roof='#3f3a36', style='gable', win_col='#ffcf7a', seed=5)
def lodge_detail(m):
    cc = m.ctx
    for y in range(1252, 1328, 10):
        cc.new_path(); cc.move_to(1500, y); cc.line_to(1830, y); m.stroke((0.35, 0.22, 0.12, .45), 2)
    for x in (1560, 1760):
        cc.new_path(); cc.rectangle(x, 1040, 26, 60); m.fill('#6b6b6b'); cc.new_path(); cc.rectangle(x, 1040, 26, 8); m.fill('#8d8d8d')
        for k in range(4): cc.new_path(); cc.arc(x+13+k*6, 1020-k*20, 10+k*4, 0, 6.3); m.fill((1, 1, 1, .42-k*.09))
    cc.new_path(); cc.rectangle(1625, 1290, 80, 40); m.fill('#2c1d12')
    # deck with tables
    cc.new_path(); cc.rectangle(1500, 1336, 330, 46); m.fill(WOOD); cc.new_path(); cc.rectangle(1500, 1336, 330, 46); m.stroke(WOOD_DARK, 3)
    for k in range(7): cc.new_path(); cc.save(); cc.translate(1530+k*45, 1360); cc.scale(1, .5); cc.arc(0, 0, 13, 0, 6.3); cc.restore(); m.fill('#5b3e24')
M.add(1335, lodge_detail)
M.building(1060, 920, 90, 60, 46, wall='#9a6a3f', roof='#2f5d3a', style='gable', win_col='#ffcf7a', seed=6)

# ---------- land entrance arch ----------
def arch(m):
    cc = m.ctx
    for x in (1225, 1335):
        cc.new_path(); cc.rectangle(x-10, 1470, 20, 110); m.fill('#6b4a2e'); cc.new_path(); cc.rectangle(x-10, 1470, 7, 110); m.fill('#8d6440')
    cc.new_path(); cc.rectangle(1200, 1452, 160, 38); m.fill('#5a3e26'); cc.new_path(); cc.rectangle(1200, 1452, 160, 6); m.fill('#8d6440')
    cc.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cc.set_font_size(18)
    t = 'TUNDRA FOREST'; e = cc.text_extents(t); cc.move_to(1280-e[4]/2, 1478); cc.set_source_rgba(*hexc('#f3e3c0')); cc.show_text(t)
    m.poly([(1250, 1452), (1280, 1420), (1310, 1452)]); m.fill('#2f5d3a')
M.add(1580, arch)

# ---------- trees: a dense northern pine forest ----------
def dseg(px, py, ax, ay, bx, by):
    dx, dy = bx-ax, by-ay; t = max(0, min(1, ((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy+1e-9)))
    return math.hypot(px-ax-t*dx, py-ay-t*dy)
segs = []
for L in walk:
    for i in range(len(L)-1): segs.append((*L[i], *L[i+1], 60))
for i in range(len(trail)):
    segs.append((*trail[i], *trail[(i+1) % len(trail)], 54))
for i in range(len(river)-1): segs.append((*river[i], *river[i+1], 70))
for i in range(0, len(track)-3, 3):
    segs.append((track[i][0], track[i][1], track[i+3][0], track[i+3][1], 40))
boxes = [(860, 990, 1090, 1130), (1480, 1010, 1850, 1400), (1150, 540, 1500, 720), (560, 1100, 800, 1270), (1040, 880, 1160, 990), (1180, 1420, 1380, 1600), (40, 1300, 760, 1600)]
avoid = [lambda x, y: any(dseg(x, y, *s[:4]) < s[4] for s in segs),
         lambda x, y: any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in boxes),
         lambda x, y: y < base_y(x)+30 and 230 < x < 1580]
M.scatter_trees([(0, 560), (2400, 560), (2400, 1600), (0, 1600)], 460, kinds=('pine', 'pine', 'pine', 'round'), r=(19, 30), avoid=avoid, seed=17, minsep=30)
# trees along the ridge behind the mountain + snowy pines on the slopes
M.scatter_trees([(0, 0), (2400, 0), (2400, 560), (1600, 640), (0, 560)], 150, kinds=('pine', 'pine', 'round'), r=(18, 28), avoid=avoid[:2], seed=18, minsep=34)
for x in range(240, 1600, 16):
    if R.random() < .55:
        y = base_y(x)+R.uniform(14, 40)
        if not any(f(x, y) for f in avoid[:2]): M.tree(x, y, R.uniform(14, 20), 'pine', seed=x)

# ---------- labels ----------
M.title(1720, 1420, 'Tundra Forest', 'Elemental Lands · map test', size=62)
M.label(1060, 250, 'Cave Dweller', num=1)
M.label(560, 1480, 'Mountain Ranger Rescue', num=2)
M.label(1665, 1000, 'Timberline Grill', num=3)
M.label(1105, 845, 'Ranger Outpost Provisions', num=4, size=20)
M.label(1290, 430, 'The Lab', size=20, bg='#30475e')
M.label(610, 330, 'Waterfall', size=20, bg='#1f5f86')

M.render(sys.argv[1] if len(sys.argv) > 1 else 'm3.png', preview='m3_prev.png')
