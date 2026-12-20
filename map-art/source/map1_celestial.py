import math, random, sys
sys.path.insert(0, '.')
from ealib import *

W, H = 2400, 1600
M = Map(W, H, seed=11, grass='#7db24c')
c = M.ctx
CX, CY = 1200, 800   # Orrery plaza

# ---------- lawns (mowed, lighter) ----------
M.lawn([(1500, 560), (1820, 520), (2120, 600), (2240, 820), (2180, 1010), (1900, 1060), (1560, 980), (1460, 800)], ang=.55)   # Moonlight Lawns
M.lawn([(260, 560), (560, 520), (880, 560), (930, 760), (860, 940), (560, 960), (300, 880)], ang=-.5)                          # West lawn
M.lawn([(1450, 1150), (1760, 1130), (1880, 1300), (1760, 1470), (1480, 1480), (1400, 1320)], ang=.9)                           # Garden lawn

# ---------- water ----------
# Eclipse reflecting pool (half-moon) in front of the glass hall
pool = []
for i in range(25):
    a = math.pi*i/24
    pool.append((1200+math.cos(a)*330, 400+math.sin(a)*120))
pool = [(1530, 330), (870, 330)] + pool[::-1][1:-1] + []
M.water([(870, 330), (1530, 330), (1520, 410), (1440, 470), (1320, 505), (1200, 515), (1080, 505), (960, 470), (880, 410)], smooth=True, ripples=26, rim=7, deep='#2e86bf', shallow='#7fd0e6', shore='#ece1c6')
M.jets(930, 400, 1470, 400, 12, h=40)
# Long reflecting canals down the main axis
for x0 in (1100, 1262):
    M.water([(x0, 1000), (x0+38, 1000), (x0+38, 1390), (x0, 1390)], smooth=False, ripples=8, rim=5, deep='#2e86bf', shallow='#7fd0e6', shore='#ece1c6')
    M.jets(x0+19, 1020, x0+19, 1380, 9, h=30)
# A winding stream in the west woods

# ---------- paths ----------
P = []
P.append([(1200, 1600), (1200, 1180), (1200, 1040)])                         # main axis south
P.append([(1200, 560), (1200, 520)])
P.append([(860, 520), (1200, 540), (1540, 520)])                               # terrace in front of the pool
P.append([(960, 640), (700, 450), (470, 390)])                                 # NW to Pizza Star
P.append([(1440, 640), (1700, 450), (1930, 400)])                              # NE to courts
P.append([(960, 960), (720, 1090), (560, 1180)])                               # SW to grills
P.append([(1440, 960), (1560, 1080), (1600, 1180)])                            # SE to garden
P.append([(1120, 1500), (900, 1450), (640, 1380), (420, 1270)])               # south loop west
P.append([(1280, 1500), (1450, 1470), (1540, 1420)])
P.append([(470, 390), (300, 520), (230, 760), (300, 960), (420, 1100), (560, 1180)])   # west loop
P.append([(1930, 400), (2120, 520), (2260, 760), (2200, 1000), (1980, 1130), (1820, 1200), (1750, 1250)])  # east loop
P.append([(1540, 520), (1700, 450)])
P.append([(860, 520), (700, 450)])
M.paths(P, w=40)
M.paths([('circle', CX, CY, 330)], w=46)
# Plazas
M.plaza(('circle', CX, CY, 250))
M.paving_rings(CX, CY, [150, 200, 236], col='#d6c18f', w=3)
# constellation inlay on the plaza
R = random.Random(4)
stars = [(CX+math.cos(a)*rr, CY+math.sin(a)*rr) for a, rr in [(R.uniform(0, 6.28), R.uniform(160, 230)) for _ in range(14)]]
for i in range(0, 12, 2):
    c.new_path(); c.move_to(*stars[i]); c.line_to(*stars[i+1]); M.stroke('#c9ad6c', 2)
for s in stars:
    c.new_path()
    for k in range(10):
        a = k*math.pi/5-math.pi/2; rr = 9 if k % 2 == 0 else 4
        (c.move_to if k == 0 else c.line_to)(s[0]+math.cos(a)*rr, s[1]+math.sin(a)*rr)
    c.close_path(); M.fill('#d8a93c')
# gate plaza + terrace
M.plaza([(980, 1480), (1420, 1480), (1460, 1600), (940, 1600)], smooth=False)
M.plaza([(1140, 520), (1260, 520), (1260, 600), (1140, 600)], smooth=False)
# grills plaza and garden circle
M.plaza([(470, 1150), (720, 1120), (800, 1250), (700, 1360), (470, 1360), (400, 1250)])
M.plaza(('circle', 1620, 1300, 150), col='#eadbb6')
M.plaza([(1820, 300), (2180, 300), (2210, 470), (1800, 470)], smooth=False, col='#d9cfbd')   # court apron

# ---------- Orrery fountain (centrepiece) ----------
M.fountain(CX, CY+10, 150, jet=0, sy=.75)
def orrery(m):
    c = m.ctx; base = CY+10
    # pedestal
    c.new_path(); c.save(); c.translate(CX, base); c.scale(1, .42); c.arc(0, 0, 52, 0, 2*math.pi); c.restore(); m.fill('#cdbf9f')
    c.new_path(); c.rectangle(CX-52, base-26, 104, 26); m.fill('#d9ccb0'); c.new_path(); c.rectangle(CX+20, base-26, 32, 26); m.fill('#bfae8c')
    c.new_path(); c.save(); c.translate(CX, base-26); c.scale(1, .42); c.arc(0, 0, 52, 0, 2*math.pi); c.restore(); m.fill('#ebe1cb')
    g = cairo.LinearGradient(CX-16, 0, CX+16, 0); g.add_color_stop_rgba(0, *hexc('#f3d37a')); g.add_color_stop_rgba(.5, *hexc('#d6a23a')); g.add_color_stop_rgba(1, *hexc('#94601c'))
    c.new_path(); c.move_to(CX-18, base-30); c.line_to(CX-8, base-170); c.line_to(CX+8, base-170); c.line_to(CX+18, base-30); c.close_path(); c.set_source(g); c.fill()
    for yy in (base-60, base-110): c.new_path(); c.rectangle(CX-16, yy, 32, 6); m.fill('#3a4a73')
    oy = base-210
    # rings (back halves first)
    rings = [(175, .30, -.25, '#d9a53a'), (135, .55, .5, '#e8c46a'), (98, .85, -.9, '#c98f2a')]
    for rr, sy, rot, col in rings:
        c.save(); c.translate(CX, oy); c.rotate(rot); c.scale(1, sy)
        c.new_path(); c.arc(0, 0, rr, math.pi, 2*math.pi); c.restore(); m.stroke(shade(col, -.35), 10)
    # sun
    g = cairo.RadialGradient(CX-14, oy-16, 4, CX, oy, 52)
    g.add_color_stop_rgba(0, *hexc('#fff3b8')); g.add_color_stop_rgba(.5, *hexc('#f2b632')); g.add_color_stop_rgba(1, *hexc('#c7761c'))
    c.new_path(); c.arc(CX, oy, 50, 0, 2*math.pi); c.set_source(g); c.fill()
    g = cairo.RadialGradient(CX, oy, 40, CX, oy, 110); g.add_color_stop_rgba(0, 1, .85, .4, .35); g.add_color_stop_rgba(1, 1, .85, .4, 0)
    c.new_path(); c.arc(CX, oy, 110, 0, 2*math.pi); c.set_source(g); c.fill()
    # rings front halves + planets
    planets = [('#5b8fd6', 14, 2.2), ('#d9693a', 11, .7), ('#9fd0b8', 9, 4.0)]
    for (rr, sy, rot, col), (pc, pr, pa) in zip(rings, planets):
        c.save(); c.translate(CX, oy); c.rotate(rot); c.scale(1, sy)
        c.new_path(); c.arc(0, 0, rr, 0, math.pi); c.restore(); m.stroke(shade(col, -.25), 11)
        c.save(); c.translate(CX, oy); c.rotate(rot); c.scale(1, sy); c.new_path(); c.arc(0, 0, rr, 0, math.pi); c.restore(); m.stroke(shade(col, .35), 2.5)
        px = CX+math.cos(pa)*rr*math.cos(rot)-math.sin(pa)*rr*sy*math.sin(rot); py = oy+math.cos(pa)*rr*math.sin(rot)+math.sin(pa)*rr*sy*math.cos(rot)
        g = cairo.RadialGradient(px-pr*.4, py-pr*.4, 1, px, py, pr)
        g.add_color_stop_rgba(0, *shade(pc, .5)); g.add_color_stop_rgba(1, *shade(pc, -.3))
        c.new_path(); c.arc(px, py, pr, 0, 2*math.pi); c.set_source(g); c.fill()
    # water arcs
    R = random.Random(9)
    for i in range(14):
        a = i/14*2*math.pi; ex, ey = CX+math.cos(a)*120, base+math.sin(a)*90*.75
        c.new_path(); c.move_to(CX+math.cos(a)*30, base-40); c.curve_to(CX+math.cos(a)*70, base-150, ex, ey-80, ex, ey-6)
        m.stroke((1, 1, 1, .55), 3)
    for i in range(60):
        a = R.uniform(0, 6.28); d = R.uniform(40, 130)
        c.new_path(); c.arc(CX+math.cos(a)*d, base+math.sin(a)*d*.75-R.uniform(0, 30), R.uniform(1.2, 2.4), 0, 6.3); m.fill((1, 1, 1, .7))
M.add(CY+120, orrery)
M.add_shadow(lambda c: (c.save(), c.translate(CX+90, CY+70), c.scale(1.4, .5), c.arc(0, 0, 70, 0, 6.3), c.restore(), c.fill()))

# small fountains at path joints
for fx, fy in [(700, 450), (1700, 450), (720, 1090), (1560, 1080), (1200, 1440)]:
    M.fountain(fx, fy, 46, jet=48, sy=.7, tiers=2 if fy < 1400 else 1)

# ---------- buildings ----------
# Eclipse: two-level glass hall on the pool
M.building(990, 200, 420, 110, 60, wall='#dfe8ee', roof='#7fb8d8', style='glass', windows=False, door=False)
M.building(1090, 150, 220, 60, 118, wall='#dfe8ee', roof='#7fb8d8', style='glass', windows=False, door=False)
def eclipse_front(m):
    c = m.ctx
    for x in range(1000, 1410, 24):
        c.new_path(); c.rectangle(x, 252, 20, 54); m.fill('#9fcfe4'); c.new_path(); c.rectangle(x, 252, 20, 12); m.fill('#d6eef7')
    for x in range(1096, 1310, 24):
        c.new_path(); c.rectangle(x, 98, 20, 106); m.fill('#8ec4dd')
    c.new_path(); c.arc(1200, 128, 26, 0, 2*math.pi); m.fill('#1f2a48'); c.new_path(); c.arc(1210, 122, 24, 0, 2*math.pi); m.fill('#e8c46a')
    c.new_path(); c.arc(1200, 128, 26, 0, 2*math.pi); m.stroke('#e8c46a', 3)
M.add(311, eclipse_front)
# Pizza Star: Victorian theater, brick with a gold dome
M.building(370, 250, 230, 120, 86, wall='#b5523b', roof='#7c2f2a', style='hip', trim='#e8c46a', win_col='#ffd98a')
M.dome(485, 300, 46, 70, col='#d9a441', base='#b5523b', sorty=372)
def marquee(m):
    c = m.ctx; c.new_path(); c.rectangle(430, 340, 110, 22); m.fill('#1f2a48')
    for i in range(12): c.new_path(); c.arc(436+i*9, 344, 2.2, 0, 6.3); m.fill('#ffe49a')
M.add(371, marquee)
# Starfield Grill Market: long market hall with striped awnings
M.building(250, 1030, 300, 110, 62, wall='#efe1c4', roof='#5c7f3d', style='gable', win_col='#6d4a2c')
def awnings(m):
    c = m.ctx
    for i in range(6):
        x = 262+i*48
        for k in range(4):
            c.new_path(); c.move_to(x+k*10, 1092); c.line_to(x+k*10+10, 1092); c.line_to(x+k*10+12, 1110); c.line_to(x+k*10+2, 1110); c.close_path(); m.fill('#2f6b45' if k % 2 else '#f3ead8')
M.add(1141, awnings)
# Comet Coffee & Creamery: little round kiosk with umbrellas
M.dome(1560, 760, 40, 46, col='#3f5ea8', base='#f1e6d0')
for ux, uy, col in [(1490, 800, '#e8527a'), (1620, 820, '#f6c445'), (1500, 700, '#5b8fd6'), (1630, 700, '#e8527a')]:
    def umb(m, ux=ux, uy=uy, col=col):
        c = m.ctx; c.new_path(); c.move_to(ux, uy); c.line_to(ux, uy-30); m.stroke('#555', 2)
        for k in range(8):
            a0, a1 = k*math.pi/4, (k+1)*math.pi/4
            c.new_path(); c.move_to(ux, uy-34)
            c.line_to(ux+math.cos(a0)*22, uy-30+math.sin(a0)*10); c.line_to(ux+math.cos(a1)*22, uy-30+math.sin(a1)*10); c.close_path()
            m.fill(col if k % 2 else '#fbf6ea')
    M.add(uy, umb); M.add_shadow(lambda c, ux=ux, uy=uy: (c.save(), c.translate(ux+18, uy+6), c.scale(1.4, .6), c.arc(0, 0, 18, 0, 6.3), c.restore(), c.fill()))
# Celestial Gifts: oversized shop at the gate
M.building(700, 1430, 330, 120, 74, wall='#f0e4cd', roof='#2c3e6b', style='hip', trim='#d8a93c', win_col='#f6d58a')
M.dome(865, 1490, 38, 60, col='#d9a441', base='#f0e4cd', sorty=1552)
# Gate arch
def gate(m):
    c = m.ctx
    for x in (1105, 1275):
        c.new_path(); c.rectangle(x, 1490, 22, 100); m.fill('#2c3e6b'); c.new_path(); c.rectangle(x, 1490, 7, 100); m.fill('#40568f')
        c.new_path(); c.arc(x+11, 1484, 15, 0, 6.3); m.fill('#d8a93c')
    c.new_path(); c.arc(1200, 1500, 95, math.pi, 2*math.pi); m.stroke('#2c3e6b', 16)
    c.new_path(); c.arc(1200, 1500, 95, math.pi, 2*math.pi); m.stroke('#d8a93c', 3)
    c.new_path()
    for k in range(10):
        a = k*math.pi/5-math.pi/2; rr = 26 if k % 2 == 0 else 11
        (c.move_to if k == 0 else c.line_to)(1200+math.cos(a)*rr, 1392+math.sin(a)*rr)
    c.close_path(); m.fill('#f2c24e')
M.add(1590, gate)
# Starlight Courts: two basketball courts
for i, x in enumerate((1840, 2020)):
    c.new_path(); c.rectangle(x, 320, 160, 130); M.fill('#3d64a8')
    c.new_path(); c.rectangle(x+10, 330, 140, 110); M.stroke('#ffffff', 2.5)
    c.new_path(); c.move_to(x+80, 330); c.line_to(x+80, 440); M.stroke('#ffffff', 2.5)
    c.new_path(); c.arc(x+80, 385, 16, 0, 6.3); M.stroke('#ffffff', 2.5)
    for kx, s in ((x+10, 1), (x+150, -1)):
        c.new_path(); c.rectangle(kx if s == 1 else kx-30, 365, 30, 40); M.fill('#e07a2f'); c.new_path(); c.rectangle(kx if s == 1 else kx-30, 365, 30, 40); M.stroke('#fff', 2)
        def hoop(m, kx=kx, s=s):
            cc = m.ctx; cc.new_path(); cc.move_to(kx-s*4, 385); cc.line_to(kx-s*4, 340); m.stroke('#444', 3)
            cc.new_path(); cc.rectangle(kx-s*4-9, 330, 18, 12); m.fill('#f5f5f5'); cc.new_path(); cc.arc(kx+s*6, 344, 5, 0, 6.3); m.stroke('#e65a1c', 2)
        M.add(385, hoop)
def fence(m):
    c = m.ctx; c.new_path(); c.rectangle(1828, 308, 364, 154); m.stroke((0.2, 0.25, 0.3, .55), 2)
M.add(462, fence)

# Starfield Grills: picnic pads with grills and smoke
R = random.Random(3)
for gx, gy in [(500, 1200), (580, 1190), (660, 1200), (520, 1280), (600, 1290), (680, 1280), (450, 1250)]:
    c.new_path(); c.rectangle(gx-22, gy-10, 44, 20); M.fill('#d2c2a0')
    c.new_path(); c.rectangle(gx-18, gy+12, 36, 9); M.fill('#8a5a35'); c.new_path(); c.rectangle(gx-18, gy-21, 36, 9); M.fill('#8a5a35')
    def grill(m, gx=gx, gy=gy):
        cc = m.ctx; cc.new_path(); cc.rectangle(gx+24, gy-14, 16, 14); m.fill('#3b3b3b'); cc.new_path(); cc.rectangle(gx+24, gy-14, 16, 4); m.fill('#e05a2a')
        for k in range(3):
            cc.new_path(); cc.arc(gx+32+k*5, gy-26-k*13, 6+k*2, 0, 6.3); m.fill((1, 1, 1, .45-k*.12))
    M.add(gy, grill)

def crescent(x0, y0, r0, x1, y1, r1, n=40):
    # outer circle minus inner circle, as a polygon
    d = math.hypot(x1-x0, y1-y0); a = (r0*r0-r1*r1+d*d)/(2*d); h = math.sqrt(max(0, r0*r0-a*a))
    ux, uy = (x1-x0)/d, (y1-y0)/d; mx, my = x0+ux*a, y0+uy*a
    p1 = (mx-uy*h, my+ux*h); p2 = (mx+uy*h, my-ux*h)
    a1 = math.atan2(p1[1]-y0, p1[0]-x0); a2 = math.atan2(p2[1]-y0, p2[0]-x0)
    b1 = math.atan2(p1[1]-y1, p1[0]-x1); b2 = math.atan2(p2[1]-y1, p2[0]-x1)
    if a2 < a1: a2 += 2*math.pi
    outer = [(x0+math.cos(a1+(a2-a1)*i/n)*r0, y0+math.sin(a1+(a2-a1)*i/n)*r0) for i in range(n+1)]
    # inner arc from p2 back to p1, the part inside the outer circle
    while b1 < b2: b1 += 2*math.pi
    inner = [(x1+math.cos(b2+(b1-b2)*i/n)*r1, y1+math.sin(b2+(b1-b2)*i/n)*r1) for i in range(n+1)]
    pts = outer+inner
    if all(math.hypot(px-x0, py-y0) > r0+1 for px, py in inner[n//2:n//2+1]):
        while b2 < b1: b2 += 2*math.pi
        inner = [(x1+math.cos(b2-(b2-b1)*i/n)*r1, y1+math.sin(b2-(b2-b1)*i/n)*r1) for i in range(n+1)]
        pts = outer+inner
    return pts
# The Eclipse Garden: crescent flowerbeds around a sundial
for i in range(6):
    a = i/6*2*math.pi; bx, by = 1620+math.cos(a)*95, 1300+math.sin(a)*95
    pts = crescent(bx, by, 46, bx+math.cos(a)*20, by+math.sin(a)*20, 38)
    M.flowerbed(pts, smooth=False, seed=i, n=90, colors=[('#e8527a', '#ffffff'), ('#f6c445', '#ffffff'), ('#c86dd7', '#f3b0d8')][i % 3])
M.fountain(1620, 1300, 36, jet=30, sy=.7)

# Flowerbeds framing the orrery plaza
for a in (math.pi*.25, math.pi*.75, math.pi*1.25, math.pi*1.75):
    bx, by = CX+math.cos(a)*395, CY+math.sin(a)*395
    M.flowerbed(M.blob(bx, by, 44, k=9, wob=.12, seed=int(a*10)), n=80, seed=int(a*5))
M.hedge([(1060, 1040), (1060, 1400)], w=14); M.hedge([(1340, 1040), (1340, 1400)], w=14)

# ---------- trees ----------
def near_path(x, y, d=40):
    import numpy as np
    return False
avoid = []
def dist_seg(px, py, ax, ay, bx, by):
    dx, dy = bx-ax, by-ay; t = max(0, min(1, ((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy+1e-9)))
    return math.hypot(px-ax-t*dx, py-ay-t*dy)
segs = []
for L in P:
    for i in range(len(L)-1): segs.append((*L[i], *L[i+1]))
keep_out = [(CX, CY, 400), (1200, 400, 340), (1200, 1200, 230), (1620, 1300, 175), (2010, 385, 210), (485, 300, 170), (400, 1090, 190), (590, 1250, 160), (865, 1490, 200), (1560, 760, 110)]
avoid.append(lambda x, y: any(dist_seg(x, y, *s) < 42 for s in segs))
avoid.append(lambda x, y: any(math.hypot(x-a, y-b) < r for a, b, r in keep_out))
avoid.append(lambda x, y: abs(math.hypot(x-CX, y-CY)-330) < 45)
avoid.append(lambda x, y: 980 < x < 1420 and 1460 < y)
# edge woods
M.scatter_trees([(0, 0), (2400, 0), (2400, 210), (1600, 170), (800, 170), (0, 260)], 70, kinds=('round', 'round', 'pine'), r=(24, 36), avoid=avoid, seed=2)
M.scatter_trees([(0, 200), (240, 260), (200, 600), (150, 1000), (0, 1100)], 30, kinds=('round', 'pine'), r=(24, 34), avoid=avoid, seed=3)
M.scatter_trees([(2260, 200), (2400, 200), (2400, 1600), (2150, 1600), (2290, 1100), (2320, 700)], 34, kinds=('round', 'pine'), r=(24, 34), avoid=avoid, seed=4)
M.scatter_trees([(0, 1150), (560, 1420), (980, 1480), (900, 1600), (0, 1600)], 36, kinds=('round',), r=(22, 32), avoid=avoid, seed=5)
M.scatter_trees([(1450, 1500), (2150, 1150), (2200, 1600), (1450, 1600)], 30, kinds=('round', 'round', 'palm'), r=(22, 32), avoid=avoid, seed=6)
# specimen trees on the lawns
M.scatter_trees([(1500, 560), (1820, 520), (2120, 600), (2240, 820), (2180, 1010), (1900, 1060), (1560, 980), (1460, 800)], 9, r=(30, 40), avoid=avoid, seed=7, minsep=150)
M.scatter_trees([(260, 560), (560, 520), (880, 560), (930, 760), (860, 940), (560, 960), (300, 880)], 9, r=(30, 40), avoid=avoid, seed=8, minsep=150)
M.scatter_trees([(600, 560), (980, 560), (980, 1000), (600, 1000)], 10, kinds=('round', 'palm'), r=(22, 30), avoid=avoid, seed=9)
M.scatter_trees([(1420, 560), (1800, 560), (1800, 1000), (1420, 1000)], 8, kinds=('round', 'palm'), r=(22, 30), avoid=avoid, seed=10)
# palm allée along the canals
for y in range(1030, 1400, 70):
    for x in (1075, 1325): M.tree(x, y, 22, 'palm', seed=y+x)
# palms around the orrery ring
for k in range(12):
    a = k/12*2*math.pi+.26
    M.tree(CX+math.cos(a)*285, CY+math.sin(a)*285, 20, 'palm', seed=k)
# bushes along the terrace
for x in range(880, 1530, 46):
    if abs(x-1200) > 80: M.tree(x, 580, 13, 'bush', seed=x)

# lamps around the ring and the main axis, benches on the ring
M.lamps([(CX+math.cos(k/16*6.283+.1)*(330+30*(1 if k%2 else -1)), CY+math.sin(k/16*6.283+.1)*(330+30*(1 if k%2 else -1))) for k in range(16) if not (1.2 < (k/16*6.283+.1) % 6.283 < 1.95) and not (4.3 < (k/16*6.283+.1) % 6.283 < 5.1)])
M.lamps([(1172, y) for y in range(1060, 1400, 110)] + [(1228, y) for y in range(1060, 1400, 110)])
for k in range(10):
    a = k/10*6.283+.31; M.bench(CX+math.cos(a)*262, CY+math.sin(a)*262, a+math.pi/2)

# picnic blankets on the Moonlight Lawns (locals' spot)
R2 = random.Random(21)
for i in range(16):
    bx, by = R2.uniform(1560, 2140), R2.uniform(620, 980)
    if any(math.hypot(bx-tx, by-ty) < 60 for tx, ty in []): continue
    c.save(); c.translate(bx, by); c.rotate(R2.uniform(-.5, .5))
    col = R2.choice(['#e8527a', '#5b8fd6', '#f6c445', '#e07a2f', '#ffffff', '#c86dd7'])
    c.new_path(); c.rectangle(-16, -11, 32, 22); M.fill(shade(col, -.2)); c.new_path(); c.rectangle(-15, -10, 30, 20); M.fill(col)
    if col != '#ffffff':
        for k in (-8, 0, 8): c.new_path(); c.rectangle(k-1.5, -10, 3, 20); M.fill((1, 1, 1, .45))
    c.restore()

# ---------- labels ----------
M.title(40, 1440, 'Celestial Park', 'Elemental Jacksonville Resort · map test', size=62)
M.label(CX, CY-250, 'The Orrery Fountain', num=1)
M.label(1200, 75, 'Eclipse', num=2)
M.label(485, 175, 'Pizza Star', num=3)
M.label(400, 945, 'Starfield Grill Market', num=4)
M.label(590, 1175, 'Starfield Grills', num=5, size=22)
M.label(1560, 650, 'Comet Coffee & Creamery', num=6, size=22)
M.label(2010, 300, 'Starlight Courts', num=7)
M.label(1620, 1180, 'The Eclipse Garden', num=8)
M.label(1880, 800, 'Moonlight Lawns', num=9)
M.label(865, 1380, 'Celestial Gifts', num=10)
M.label(1200, 1360, 'Main Gate', size=20, bg='#7a2f2a')

M.render(sys.argv[1] if len(sys.argv) > 1 else 'm1.png', preview='m1_prev.png')
