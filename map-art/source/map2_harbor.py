import math, random, sys
sys.path.insert(0, '.')
from ealib import *

W, H = 2400, 1600
M = Map(W, H, seed=23, grass='#7fb24e')
c = M.ctx
R = random.Random(5)

PAVE, PAVE_EDGE = '#e8d9bb', '#c8b089'
WOOD, WOOD_DARK = '#b98a57', '#8a6238'

# ---------- the waterfront paving (most of the Harbor is paved) ----------
harbor_ground = [(120, 260), (520, 180), (2120, 150), (2330, 360), (2330, 1330), (1900, 1380), (1450, 1330), (950, 1340), (300, 1330), (90, 1150)]
M.plaza(harbor_ground, col=PAVE, edge=PAVE_EDGE)
# faint paving joints
c.save(); M.smooth(harbor_ground); c.clip()
for i in range(0, W, 46):
    c.new_path(); c.move_to(i, 0); c.line_to(i-600, H); M.stroke((0.6, 0.5, 0.35, .08), 1.5)
for j in range(0, H, 46):
    c.new_path(); c.move_to(0, j); c.line_to(W, j+300); M.stroke((0.6, 0.5, 0.35, .06), 1.5)
c.restore()

# ---------- lagoon with a boardwalk all around ----------
lagoon = [(600, -60), (1980, -60), (2050, 230), (2000, 560), (1830, 800), (1500, 880), (1150, 905), (820, 880), (660, 760), (600, 560), (640, 300)]
# boardwalk = wide plank stroke under the water's edge
M.smooth(lagoon); M.stroke(WOOD_DARK, 104)
M.smooth(lagoon); M.stroke(WOOD, 96)
M.smooth(lagoon); c.set_dash([2.4, 12]); M.stroke(WOOD_DARK, 96, cap=cairo.LINE_CAP_BUTT); c.set_dash([])
M.smooth(lagoon); M.stroke(shade(WOOD, .2)[:3]+(.35,), 30)
M.water(lagoon, deep='#22709f', shallow='#5fb6cf', shore='#7a5a3a', ripples=70, rim=4)
# railing posts along the boardwalk edge

# ---------- Lighthouse Point (rocky peninsula) ----------
point = [(2005, 420), (1880, 440), (1760, 470), (1690, 540), (1720, 620), (1830, 660), (1960, 640), (2010, 560)]
M.smooth(point); M.stroke('#8f8a7f', 34)
for i in range(46):
    t = i/46; k = int(t*len(point)); a, b = point[k % len(point)], point[(k+1) % len(point)]
    f = t*len(point)-k; x, y = a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f
    c.new_path(); c.arc(x+R.uniform(-6, 6), y+R.uniform(-4, 6), R.uniform(10, 18), 0, 6.3); M.fill(R.choice(['#9b968b', '#a8a397', '#8a857a', '#b3ad9f']))
    c.new_path(); c.arc(x-3, y-4, R.uniform(4, 8), 0, 6.3); M.fill((1, 1, 1, .25))
M.smooth(point); M.fill('#86b452')
M.lawn(point, col='#97c55e', stripes=False)
M.paths([[(2010, 520), (1880, 545), (1790, 565)]], w=22, col='#eadcbd')
M.lighthouse(1790, 575, h=250)
M.building(1860, 560, 90, 60, 44, wall='#f2ece0', roof='#3f5f7a', style='gable', win_col='#476581')
for tx, ty in [(1730, 520), (1950, 615), (1700, 590), (1985, 470)]: M.tree(tx, ty, 16, 'bush', seed=tx)
M.tree(1905, 470, 22, 'pine', seed=4); M.tree(1940, 485, 18, 'pine', seed=6)

# ---------- piers ----------
def pier(x0, y0, x1, y1, w=34):
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); M.stroke(WOOD_DARK, w+6, cap=cairo.LINE_CAP_BUTT)
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); M.stroke(WOOD, w, cap=cairo.LINE_CAP_BUTT)
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); c.set_dash([2, 9]); M.stroke(WOOD_DARK, w, cap=cairo.LINE_CAP_BUTT); c.set_dash([])
    L = math.hypot(x1-x0, y1-y0); nx, ny = -(y1-y0)/L, (x1-x0)/L
    for i in range(int(L//36)+1):
        t = i*36/L; px, py = x0+(x1-x0)*t, y0+(y1-y0)*t
        for s in (-1, 1):
            c.new_path(); c.arc(px+nx*s*(w/2+3), py+ny*s*(w/2+3), 4, 0, 6.3); M.fill('#5b3e24')
pier(1180, 880, 1180, 640, 46)          # ship pier
pier(1040, 640, 1440, 640, 40)          # T-head where the ship ties up
pier(760, 820, 880, 720, 30)            # water taxi dock
pier(1580, 860, 1560, 760, 28)

# ---------- the clipper ship: The Captain's Table ----------
M.ship(930, 1500, 600, deck_h=48, beam=78)
def moor(m):
    c = m.ctx
    for sx, px in [(1000, 1060), (1150, 1120), (1330, 1300), (1460, 1420)]:
        c.new_path(); c.move_to(sx, 560); c.curve_to(sx, 600, px, 610, px, 632); m.stroke('#3b2a1a', 2)
M.add(641, moor)
# moored water taxis
M.boat(860, 700, '#ffffff', 64, -.7); M.boat(905, 742, '#f4d35e', 58, -.7)
M.boat(1450, 330, '#ffffff', 70, .25); M.boat(760, 380, '#e8f1f7', 60, -.3); M.boat(1700, 220, '#ffffff', 56, 2.9)

# ---------- Kraken's Cove: wrecked ship gripped by a giant kraken ----------
def kraken(m):
    c = m.ctx; x, y = 1660, 830
    # head rising out of the water beside the wreck
    hx, hy = x+10, y-20
    g = cairo.RadialGradient(hx-20, hy-70, 6, hx, hy-40, 90); g.add_color_stop_rgba(0, *hexc('#b06ad0')); g.add_color_stop_rgba(1, *hexc('#4a1d5c'))
    c.new_path(); c.move_to(hx-80, hy); c.curve_to(hx-90, hy-105, hx-40, hy-160, hx, hy-160); c.curve_to(hx+40, hy-160, hx+90, hy-105, hx+80, hy); c.close_path(); c.set_source(g); c.fill()
    for ex in (-24, 24):
        c.new_path(); c.save(); c.translate(hx+ex, hy-72); c.scale(1, .8); c.arc(0, 0, 15, 0, 6.3); c.restore(); m.fill('#fff2a8')
        c.new_path(); c.rectangle(hx+ex-2.5, hy-83, 5, 22); m.fill('#1b1b1b')
    for s in range(6):
        c.new_path(); c.arc(hx-40+s*16, hy-125+abs(s-2.5)*8, 4, 0, 6.3); m.fill('#d39be8')
    c.new_path(); c.save(); c.translate(hx, hy); c.scale(1, .28); c.arc(0, 0, 80, 0, math.pi); c.restore(); m.stroke((1, 1, 1, .55), 3)
    hull = [(x-110, y-20), (x+70, y-60), (x+120, y-40), (x+90, y+10), (x-80, y+30)]
    m.poly(hull); m.fill('#4a3424')
    m.poly([(x-110, y-20), (x+70, y-60), (x+90, y-80), (x-100, y-44)]); m.fill('#6b4a30')
    c.new_path(); c.move_to(x-10, y-50); c.line_to(x+30, y-200); m.stroke('#4a3424', 7)
    c.new_path(); c.move_to(x+30, y-200); c.line_to(x+5, y-160); c.line_to(x+70, y-150); c.close_path(); m.fill('#d9cfb4')
    for k, (sx, sy, ex, ey, cx1, cy1) in enumerate([(x-140, y+10, x-40, y-110, x-190, y-140), (x+150, y, x+60, y-130, x+200, y-170),
                                                    (x-60, y+40, x+20, y-60, x-30, y-20), (x+100, y+30, x+140, y-90, x+170, y-10), (x-150, y-40, x-120, y-150, x-210, y-60)]):
        for wdt, col in ((26, '#5e2a6e'), (18, '#8e44ad'), (6, '#c39bd3')):
            c.new_path(); c.move_to(sx, sy); c.curve_to(cx1, cy1, cx1+(ex-cx1)*.4, ey-30, ex, ey); m.stroke(col, wdt*(1-k*.08))
        for s in range(5):
            t = .25+s*.15; px = (1-t)**3*sx+3*(1-t)**2*t*cx1+3*(1-t)*t*t*(cx1+(ex-cx1)*.4)+t**3*ex
            py = (1-t)**3*sy+3*(1-t)**2*t*cy1+3*(1-t)*t*t*(ey-30)+t**3*ey
            c.new_path(); c.arc(px, py+4, 3, 0, 6.3); m.fill('#f5d0f0')
    c.new_path(); c.save(); c.translate(x, y+30); c.scale(1, .3); c.arc(0, 0, 200, 0, math.pi); c.restore(); m.stroke((1, 1, 1, .5), 3)
M.add(870, kraken)
M.add_shadow(lambda c: (c.save(), c.translate(1720, 860), c.scale(2.2, .5), c.arc(0, 0, 90, 0, 6.3), c.restore(), c.fill()))

# ---------- The Mariner (bow-shaped hotel on the lagoon) ----------
bow = [(260, 420), (560, 400), (720, 520), (560, 640), (260, 630)]
def mariner_roof(m, top):
    c = m.ctx
    inner = [(x*.86+430*.14, y*.86+(520-210)*.14) for x, y in top]
    m.poly(inner); m.fill('#c8b48c')
    c.new_path(); c.rectangle(330, 270, 110, 40); m.fill('#3d6e8f')   # rooftop pool
    c.new_path(); c.rectangle(330, 270, 110, 12); m.fill('#7fc7e0')
    for i in range(5): c.new_path(); c.arc(470+i*30, 330, 8, 0, 6.3); m.fill('#e8527a' if i % 2 else '#f6c445')
    c.new_path(); c.move_to(*top[2]); c.line_to(top[2][0]+20, top[2][1]-10); m.stroke('#b8892c', 4)
M.prism(bow, 210, wall='#f1eadb', roof='#d8c59c', win_col='#3e5f7e', roof_fn=mariner_roof, floors=6)
def mariner_trim(m):
    c = m.ctx
    for f in range(7):
        y = 630-20-f*28
        c.new_path(); c.move_to(260, y); c.line_to(560, y+10); c.line_to(720, 520-20-f*28-(f*0)); m.stroke((.72, .55, .25, .55), 2)
M.add(641, mariner_trim)

# ---------- The Cargo Hold + The Docks ----------
def cargo_roof(m, top):
    c = m.ctx; xs = [p[0] for p in top]; ys = [p[1] for p in top]
    for i in range(int(min(xs)), int(max(xs)), 12):
        c.new_path(); c.move_to(i, min(ys)+2); c.line_to(i, max(ys)-2); m.stroke((0, 0, 0, .12), 2)
    c.new_path(); c.rectangle(min(xs)+20, min(ys)+20, max(xs)-min(xs)-40, 22); m.fill('#2f6f8f')
M.prism([(140, 930), (560, 930), (560, 1110), (140, 1110)], 120, wall='#b8664a', roof='#8a9aa3', win_col='#2c3e50', roof_fn=cargo_roof, floors=3)
cols = ['#c0392b', '#2471a3', '#17a589', '#e67e22', '#7d3c98', '#d4ac0d']
for i, (x, y) in enumerate([(600, 960), (680, 960), (600, 1000), (680, 1000), (600, 1040), (760, 1000)]):
    M.container(x, y, 76, 32, 30, cols[i % 6])
    if i < 3: M.container(x+4, y-30, 72, 30, 28, cols[(i+3) % 6])
def crane(m):
    c = m.ctx
    for x in (590, 840):
        c.new_path(); c.move_to(x, 1080); c.line_to(x, 800); m.stroke('#d35400', 10); c.new_path(); c.move_to(x-3, 1080); c.line_to(x-3, 800); m.stroke('#f39c12', 3)
    c.new_path(); c.move_to(560, 800); c.line_to(900, 800); m.stroke('#d35400', 14); c.new_path(); c.move_to(560, 796); c.line_to(900, 796); m.stroke('#f39c12', 4)
    c.new_path(); c.move_to(700, 800); c.line_to(700, 880); m.stroke('#333', 2); c.new_path(); c.rectangle(680, 880, 40, 14); m.fill('#555')
    for x in range(600, 840, 30):
        c.new_path(); c.move_to(x, 806); c.line_to(x+30, 822); m.stroke('#a04000', 2)
M.add(1081, crane)

# ---------- Harbor Market (striped stalls) ----------
for i in range(4):
    for j in range(2):
        x, y = 880+i*74, 1000+j*86; col = ['#c0392b', '#1f6f8b', '#27ae60', '#d4ac0d'][(i+j) % 4]
        def stall(m, x=x, y=y, col=col):
            c = m.ctx
            c.new_path(); c.rectangle(x, y+8, 58, 26); m.fill('#8b6a45'); c.new_path(); c.rectangle(x+4, y+12, 50, 10); m.fill('#f0c27b')
            for k in range(6):
                c.new_path(); c.move_to(x-4+k*11, y-26); c.line_to(x+7+k*11, y-26); c.line_to(x+8+k*11, y+10); c.line_to(x-3+k*11, y+10); c.close_path(); m.fill(col if k % 2 == 0 else '#fbf3e4')
            c.new_path(); c.move_to(x-4, y-26); c.line_to(x+62, y-26); m.stroke(shade(col, -.3), 3)
        M.add(y+34, stall); M.add_shadow(lambda c, x=x, y=y: (c.rectangle(x+14, y+4, 60, 34), c.fill()))

# ---------- The Promenade (restaurants and shops along the south shore) ----------
row = [(1210, '#d98a6a', '#a33f2a', 'hip', 72), (1330, '#f0e6d2', '#2f5d7c', 'gable', 64), (1440, '#e3c77f', '#7a3b2e', 'hip', 84),
       (1560, '#f3efe6', '#1f6f5c', 'gable', 70), (1680, '#cf7458', '#3b3b4f', 'flat', 96)]
for x, wall, roof, st, h in row:
    M.building(x, 1010, 108, 92, h, wall=wall, roof=roof, style=st, win_col='#f3d48a' if st != 'flat' else '#3c5a78', seed=x)
    def awning(m, x=x, roof=roof):
        c = m.ctx
        for k in range(9):
            c.new_path(); c.move_to(x+4+k*11.5, 1078); c.line_to(x+15.5+k*11.5, 1078); c.line_to(x+17+k*11.5, 1094); c.line_to(x+5.5+k*11.5, 1094); c.close_path(); m.fill(roof if k % 2 else '#fbf6ea')
    M.add(1103, awning)
# café tables between the promenade and the boardwalk
for i in range(18):
    x, y = 1200+i*36+R.uniform(-6, 6), 965+R.uniform(-8, 8)
    def table(m, x=x, y=y, col=R.choice(['#c0392b', '#1f6f8b', '#f4f1e8'])):
        c = m.ctx; c.new_path(); c.move_to(x, y); c.line_to(x, y-24); m.stroke('#555', 2)
        c.new_path(); c.save(); c.translate(x, y-26); c.scale(1, .45); c.arc(0, 0, 17, 0, 6.3); c.restore(); m.fill(col)
        c.new_path(); c.move_to(x-17, y-26); c.line_to(x, y-32); c.line_to(x+17, y-26); m.stroke(shade(col, -.3), 1.5)
    M.add(y, table)

# ---------- Elemental Launch Zone ----------
def lz_roof(m, top):
    c = m.ctx; xs = [p[0] for p in top]; ys = [p[1] for p in top]; x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    for k, col in enumerate(['#ff4d6d', '#ffb703', '#3a86ff', '#06d6a0']):
        c.new_path(); c.rectangle(x0+18+k*(x1-x0-36)/4, y0+18, (x1-x0-36)/4-8, y1-y0-36); m.fill(col)
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    t = 'LAUNCH ZONE'; e = c.text_extents(t); c.move_to((x0+x1)/2-e[4]/2, (y0+y1)/2+12); c.set_source_rgba(1, 1, 1, .95); c.show_text(t)
M.prism([(1880, 900), (2270, 880), (2290, 1110), (1890, 1130)], 96, wall='#2d3a5a', roof='#e9eef3', win_col='#5fd3ff', roof_fn=lz_roof, floors=2)
# tube slide spiraling down the side
def slide(m):
    c = m.ctx; cx, top = 2290, 790
    c.new_path()
    for i in range(80):
        t = i/79; a = t*math.pi*4.2; x = cx+math.cos(a)*40; y = top+t*230+math.sin(a)*14
        (c.move_to if i == 0 else c.line_to)(x, y)
    m.stroke('#c1121f', 16)
    c.new_path()
    for i in range(80):
        t = i/79; a = t*math.pi*4.2; x = cx+math.cos(a)*40; y = top+t*230+math.sin(a)*14-3
        (c.move_to if i == 0 else c.line_to)(x, y)
    m.stroke('#ff6b6b', 5)
M.add(1131, slide)

# ---------- Harbor Gate (south entrance) + parking ----------
M.plaza([(1050, 1200), (1360, 1200), (1420, 1330), (1000, 1330)], smooth=False, col='#efe2c6')
def gate(m):
    c = m.ctx
    for x in (1080, 1310):
        c.new_path(); c.rectangle(x, 1170, 28, 140); m.fill('#1f3a5a'); c.new_path(); c.rectangle(x, 1170, 9, 140); m.fill('#2f5680')
        c.new_path(); c.arc(x+14, 1164, 16, 0, 6.3); m.fill('#d4a83a')
    c.new_path(); c.rectangle(1085, 1150, 255, 46); m.fill('#1f3a5a'); c.new_path(); c.rectangle(1085, 1150, 255, 6); m.fill('#d4a83a')
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(24)
    t = 'ELEMENTAL HARBOR'; e = c.text_extents(t); c.move_to(1212-e[4]/2, 1182); c.set_source_rgba(*hexc('#f3d88a')); c.show_text(t)
    # anchor
    c.new_path(); c.arc(1212, 1110, 10, 0, 6.3); m.stroke('#d4a83a', 4); c.new_path(); c.move_to(1212, 1120); c.line_to(1212, 1148); m.stroke('#d4a83a', 5)
M.add(1310, gate)
# big two-story counter restaurant at the gate
M.building(1470, 1170, 170, 100, 80, wall='#d8573f', roof='#f2c14e', style='flat', win_col='#fbe3a0', seed=3)
# Mainsail nightclub + The Brass Anchor on the east side
def neon(m, top):
    c = m.ctx; xs = [p[0] for p in top]; ys = [p[1] for p in top]
    c.new_path(); c.rectangle(min(xs)+14, min(ys)+14, max(xs)-min(xs)-28, max(ys)-min(ys)-28); m.stroke('#ff4fd8', 4)
    c.new_path(); c.rectangle(min(xs)+24, min(ys)+24, max(xs)-min(xs)-48, max(ys)-min(ys)-48); m.stroke('#4fd8ff', 3)
M.prism([(2110, 400), (2300, 400), (2300, 560), (2110, 560)], 88, wall='#262a40', roof='#3a3f5c', win_col='#ff7ad9', roof_fn=neon, floors=2)
M.building(2120, 640, 170, 110, 70, wall='#7a2e2e', roof='#2f2f2f', style='gable', win_col='#ffd27a', seed=8)
# Message in a Bottle + garden fountain on the west side
M.building(170, 700, 150, 100, 60, wall='#e9f1f2', roof='#2a7f8f', style='hip', win_col='#3f6e8a', seed=9)
M.fountain(440, 790, 70, jet=60, tiers=2, sy=.65)
for k in range(8):
    a = k/8*6.283; M.tree(440+math.cos(a)*130, 790+math.sin(a)*90, 18, 'palm', seed=k*7)
M.building(800, 1180, 160, 100, 70, wall='#2f4858', roof='#6b8f9e', style='hip', win_col='#f3d48a', seed=4)
# parking lot along the bottom
c.new_path(); c.rectangle(0, 1380, W, 220); M.fill('#6b6f73')
c.new_path(); c.rectangle(0, 1380, W, 8); M.fill('#d9d2c2')
for row_y in (1410, 1520):
    for x in range(20, W, 34):
        if 980 < x < 1440: continue
        c.new_path(); c.move_to(x, row_y); c.line_to(x, row_y+58); M.stroke('#f1f1f1', 2)
        if R.random() < .78: M.car(x+17, row_y+30, R.choice(['#c0392b', '#ecf0f1', '#2c3e50', '#7f8c8d', '#2980b9', '#f1c40f', '#ecf0f1', '#34495e']))
c.new_path(); c.rectangle(980, 1380, 460, 220); M.fill('#e6d7b8')
M.paths([[(1210, 1600), (1210, 1330)]], w=120, col='#efe2c6')

# ---------- planting ----------
for x in range(700, 1900, 110):
    if 1100 < x < 1260: continue
    M.tree(x, 925+R.uniform(-6, 6), 21, 'palm', seed=x)
for x, y in [(160, 1180), (300, 1200), (460, 1200), (620, 1180), (1000, 1250), (1420, 1290), (1880, 1190), (2300, 860)]:
    M.tree(x, y, 26, 'round', seed=x+y)
for x, y in [(130, 400), (180, 520), (140, 880), (2160, 300), (2070, 620), (2330, 610)]:
    M.tree(x, y, 24, R.choice(['round', 'palm']), seed=x*y)
M.scatter_trees([(0, 0), (560, 0), (480, 190), (110, 260), (0, 420)], 22, kinds=('round', 'pine'), r=(22, 32), seed=12)
M.scatter_trees([(2000, 0), (2400, 0), (2400, 360), (2330, 360), (2120, 150), (2060, 120)], 16, kinds=('round', 'pine'), r=(22, 32), seed=13)
M.scatter_trees([(0, 1150), (90, 1150), (300, 1330), (0, 1370)], 6, r=(20, 28), seed=14)
M.scatter_trees([(2330, 360), (2400, 360), (2400, 1210), (2330, 1210)], 7, r=(20, 28), seed=15)
for x in range(240, 2200, 160):
    if 950 < x < 1460: continue
    M.flowerbed(M.blob(x+40, 1345, 26, k=8, wob=.1, seed=x), n=40, seed=x)
# lagoon light-show buoys
for i in range(9):
    a = math.pi*(.15+i*.09); x, y = 1560+math.cos(a)*230, 150+math.sin(a)*190
    def buoy(m, x=x, y=y):
        c = m.ctx; g = cairo.RadialGradient(x, y-8, 1, x, y-8, 22); g.add_color_stop_rgba(0, 1, 1, 1, .7); g.add_color_stop_rgba(1, .5, .8, 1, 0)
        c.new_path(); c.arc(x, y-8, 22, 0, 6.3); c.set_source(g); c.fill(); c.new_path(); c.arc(x, y, 6, 0, 6.3); m.fill('#e8f4fa')
    M.add(y, buoy)
M.lamps([(700+i*96, 858+math.sin(i*.7)*4) for i in range(14) if not 1100 < 700+i*96 < 1260])

# ---------- labels ----------
M.title(1715, 1218, 'Elemental Harbor', 'Elemental Jacksonville Resort · map test', size=62)
M.label(1215, 160, "The Captain's Table", num=1)
M.label(1790, 270, 'Lighthouse Point', num=2)
M.label(470, 228, 'The Mariner', num=3)
M.label(350, 905, 'The Cargo Hold', num=4)
M.label(1000, 935, 'Harbor Market', num=5)
M.label(1450, 900, 'The Promenade', num=6)
M.label(1640, 690, "Kraken's Cove", num=7)
M.label(2085, 775, 'Elemental Launch Zone', num=8)
M.label(2205, 330, 'Mainsail', num=9)
M.label(2205, 610, 'The Brass Anchor', num=10, size=22)
M.label(1520, 96, 'Light show after sunset', size=20, bg='#1f5f86', pointer=False)

M.render(sys.argv[1] if len(sys.argv) > 1 else 'm2.png', preview='m2_prev.png')
