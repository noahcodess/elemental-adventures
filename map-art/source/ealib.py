"""Shared drawing kit for the Elemental mock theme-park maps.
Illustrated-map style: top-down oblique, painted grass, cream paths,
shaded water, clustered trees with soft shadows, buildings with lit roofs."""
import math, random
import numpy as np, cv2, cairocffi as cairo

def hexc(h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(ch*2 for ch in h)
    return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)

def mix(c1, c2, t):
    a, b = hexc(c1) if isinstance(c1,str) else c1, hexc(c2) if isinstance(c2,str) else c2
    return tuple(a[i]*(1-t)+b[i]*t for i in range(4))

def shade(c, k):
    c = hexc(c) if isinstance(c,str) else c
    if k >= 0: return tuple(c[i]+(1-c[i])*k for i in range(3))+(c[3],)
    return tuple(c[i]*(1+k) for i in range(3))+(c[3],)

def smooth_noise(h, w, cell, rng):
    small = rng.random((h//cell+3, w//cell+3)).astype(np.float32)
    big = cv2.resize(small, (w+3*cell, h+3*cell), interpolation=cv2.INTER_CUBIC)
    ox, oy = rng.integers(0, cell), rng.integers(0, cell)
    return big[oy:oy+h, ox:ox+w]

class Map:
    def __init__(self, W, H, seed=7, grass='#86b84f'):
        self.W, self.H = W, H
        self.rng = np.random.default_rng(seed); self.R = random.Random(seed)
        self.grass = grass
        self.objects = []     # (sort_y, fn) drawn back to front
        self.shadows = []     # fns drawing shadow shapes in black
        self.labels = []
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.ctx = cairo.Context(self.surf)
        self._ground()

    # ---------- ground ----------
    def _ground(self):
        W, H, rng = self.W, self.H, self.rng
        base = np.array(hexc(self.grass)[:3])[::-1] * 255  # BGR
        n1 = smooth_noise(H, W, 180, rng); n2 = smooth_noise(H, W, 46, rng); n3 = smooth_noise(H, W, 9, rng)
        m = (n1 - .5) * .16 + (n2 - .5) * .10 + (n3 - .5) * .05
        img = np.clip(base[None, None, :] * (1 + m[..., None]), 0, 255)
        # warm/cool shift in big patches like painted grass
        warm = (smooth_noise(H, W, 260, rng) - .5)
        img[..., 2] += warm * 22; img[..., 0] -= warm * 10
        # fine grass speckles
        sp = rng.random((H, W)) < .035
        img[sp] *= .88
        sp = rng.random((H, W)) < .02
        img[sp] = np.minimum(255, img[sp] * 1.10)
        img = np.clip(img, 0, 255).astype(np.uint8)
        bgra = np.dstack([img, np.full((H, W), 255, np.uint8)])
        self._blit(bgra)

    def _arr(self):
        self.surf.flush()
        return np.ndarray((self.H, self.W, 4), np.uint8, self.surf.get_data())

    def _blit(self, bgra):
        a = self._arr(); a[:] = bgra; self.surf.mark_dirty()

    # ---------- primitives ----------
    def poly(self, pts, close=True):
        c = self.ctx; c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        if close: c.close_path()

    def smooth(self, pts, close=True, t=.5):
        """Catmull-Rom style smooth closed/open curve through points."""
        c = self.ctx; c.new_path(); n = len(pts)
        P = pts + pts[:3] if close else [pts[0]] + pts + [pts[-1]]
        c.move_to(*(P[1] if close else pts[0]))
        rng = range(1, n+1) if close else range(1, len(P)-2)
        for i in rng:
            p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[(i+2) % len(P)] if close else P[min(i+2, len(P)-1)]
            c1 = (p1[0]+(p2[0]-p0[0])*t/3, p1[1]+(p2[1]-p0[1])*t/3)
            c2 = (p2[0]-(p3[0]-p1[0])*t/3, p2[1]-(p3[1]-p1[1])*t/3)
            c.curve_to(*c1, *c2, *p2)
        if close: c.close_path()

    def blob(self, cx, cy, r, k=10, wob=.18, seed=None):
        R = random.Random(seed if seed is not None else self.R.random())
        pts = []
        for i in range(k):
            a = i/k*2*math.pi; rr = r*(1+R.uniform(-wob, wob))
            pts.append((cx+math.cos(a)*rr, cy+math.sin(a)*rr*.92))
        return pts

    def fill(self, col):
        self.ctx.set_source_rgba(*(hexc(col) if isinstance(col, str) else col)); self.ctx.fill()

    def stroke(self, col, w, cap=cairo.LINE_CAP_ROUND, keep=False):
        c = self.ctx; c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col))
        c.set_line_width(w); c.set_line_cap(cap); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve() if keep else c.stroke()

    # ---------- lawns ----------
    def lawn(self, pts, col='#93c45a', stripes=True, ang=.5, edge='#6f9c3f', smooth=True):
        c = self.ctx
        (self.smooth if smooth else self.poly)(pts); path = c.copy_path()
        c.save(); c.append_path(path); c.clip()
        c.append_path(path); c.set_source_rgba(*hexc(col, .55)); c.fill()
        if stripes:
            c.save(); c.translate(self.W/2, self.H/2); c.rotate(ang)
            for i in range(-60, 60):
                if i % 2: continue
                c.rectangle(i*34, -3000, 34, 6000)
            c.restore(); c.set_source_rgba(1, 1, .9, .07); c.fill()
        c.restore()
        c.append_path(path); self.stroke(hexc(edge, .55), 3)

    # ---------- water ----------
    def water(self, pts, deep='#2f7fb8', shallow='#6ec3dc', shore='#e9dcae', smooth=True, ripples=40, rim=10):
        c = self.ctx
        (self.smooth if smooth else self.poly)(pts); path = c.copy_path()
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        # sandy / stone rim
        c.append_path(path); self.stroke(shore, rim*2+6)
        c.append_path(path); self.stroke(shade(shore, -.25), rim*2-2, keep=False)
        c.append_path(path); self.stroke(shore, rim*2-8)
        # body gradient
        g = cairo.LinearGradient(0, min(ys), 0, max(ys))
        g.add_color_stop_rgba(0, *hexc(deep)); g.add_color_stop_rgba(1, *shade(deep, .12))
        c.append_path(path); c.set_source(g); c.fill()
        c.save(); c.append_path(path); c.clip()
        # shallow band along the edge
        for w, a in ((70, .35), (44, .45), (22, .55)):
            c.append_path(path); c.set_source_rgba(*hexc(shallow, a*.6)); c.set_line_width(w); c.stroke()
        # deep centre shading
        cx, cy = sum(xs)/len(xs), sum(ys)/len(ys)
        rg = cairo.RadialGradient(cx, cy, 0, cx, cy, max(max(xs)-min(xs), max(ys)-min(ys))*.55)
        rg.add_color_stop_rgba(0, *shade(deep, -.22)[:3], .55); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(rg); c.paint()
        # ripples
        R = random.Random(len(pts)*31 + int(cx))
        for i in range(ripples):
            x = R.uniform(min(xs), max(xs)); y = R.uniform(min(ys), max(ys)); L = R.uniform(14, 34)
            c.new_path(); c.move_to(x-L/2, y); c.curve_to(x-L/4, y-4, x+L/4, y-4, x+L/2, y)
            c.set_source_rgba(1, 1, 1, R.uniform(.25, .5)); c.set_line_width(2.4); c.stroke()
        c.restore()
        return path

    # ---------- paths ----------
    def paths(self, lines, w=34, col='#efe2c2', edge='#c2a979', inner=None):
        """lines: list of point lists (smooth open curves) or ('circle',cx,cy,r)"""
        c = self.ctx
        def trace(L):
            if L[0] == 'circle': c.new_path(); c.arc(L[1], L[2], L[3], 0, 2*math.pi)
            elif L[0] == 'ellipse':
                c.new_path(); c.save(); c.translate(L[1], L[2]); c.scale(L[3], L[4]); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            else: self.smooth(L, close=False)
        for L in lines: trace(L); self.stroke(edge, w+7)
        for L in lines: trace(L); self.stroke(col, w)
        for L in lines: trace(L); self.stroke(shade(col, .35)[:3]+(.35,), w*.35)

    def plaza(self, pts_or_circle, col='#efe2c2', edge='#c2a979', smooth=True):
        c = self.ctx
        def tr():
            if pts_or_circle[0] == 'circle':
                c.new_path(); c.arc(pts_or_circle[1], pts_or_circle[2], pts_or_circle[3], 0, 2*math.pi)
            elif pts_or_circle[0] == 'ellipse':
                _, x, y, rx, ry = pts_or_circle; c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            else: (self.smooth if smooth else self.poly)(pts_or_circle)
        tr(); self.stroke(edge, 7, keep=False)
        tr(); self.fill(col)

    def paving_rings(self, cx, cy, radii, col='#d8c59b', w=3, sy=1.0):
        c = self.ctx
        for r in radii:
            c.new_path(); c.save(); c.translate(cx, cy); c.scale(1, sy); c.arc(0, 0, r, 0, 2*math.pi); c.restore()
            self.stroke(col, w)

    # ---------- planting ----------
    def hedge(self, pts, w=16, col='#3f7a32', close=False):
        c = self.ctx
        self.smooth(pts, close=close); self.stroke(shade(col, -.35), w+5)
        self.smooth(pts, close=close); self.stroke(col, w)
        c.save(); c.translate(-2, -3); self.smooth(pts, close=close); self.stroke(shade(col, .22), w*.45); c.restore()

    def flowerbed(self, pts, base='#5f8f3a', colors=('#e8527a', '#f6c445', '#ffffff', '#c86dd7'), n=140, smooth=True, seed=0):
        c = self.ctx
        (self.smooth if smooth else self.poly)(pts); path = c.copy_path()
        c.append_path(path); self.stroke('#8a6a43', 6)
        c.append_path(path); self.fill(base)
        c.save(); c.append_path(path); c.clip()
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; R = random.Random(seed)
        for i in range(n):
            x = R.uniform(min(xs), max(xs)); y = R.uniform(min(ys), max(ys)); col = R.choice(colors)
            c.new_path(); c.arc(x, y, R.uniform(2.6, 4.4), 0, 2*math.pi); self.fill(shade(col, -.25))
            c.new_path(); c.arc(x-.8, y-.9, R.uniform(1.8, 3), 0, 2*math.pi); self.fill(col)
        c.restore()

    # ---------- deferred objects ----------
    def add(self, y, fn): self.objects.append((y, fn))
    def add_shadow(self, fn): self.shadows.append(fn)

    def tree(self, x, y, r=26, kind='round', col=None, seed=None):
        R = random.Random(seed if seed is not None else (x*7919 + y*104729))
        if kind == 'round':
            col = col or R.choice(['#3e7f34', '#477f2e', '#356f30', '#4b8a37', '#2f6a35'])
            h = r*.9
            def sh(c, x=x, y=y, r=r):
                c.save(); c.translate(x+r*.55, y+r*.15); c.scale(1.15, .62); c.arc(0, 0, r, 0, 2*math.pi); c.restore(); c.fill()
            def draw(m, x=x, y=y, r=r, col=col, R=R, h=h):
                c = m.ctx; cy = y-h
                c.new_path(); c.rectangle(x-r*.09, cy+r*.3, r*.18, h-r*.2); m.fill('#6b4a2e')
                # canopy clusters
                blobs = [(R.uniform(-.45, .45)*r, R.uniform(-.35, .35)*r, R.uniform(.5, .66)*r) for _ in range(6)]
                for dx, dy, rr in blobs:
                    c.new_path(); c.arc(x+dx, cy+dy+r*.06, rr, 0, 2*math.pi); m.fill(shade(col, -.32))
                for dx, dy, rr in blobs:
                    c.new_path(); c.arc(x+dx-rr*.08, cy+dy-rr*.04, rr*.92, 0, 2*math.pi); m.fill(col)
                for dx, dy, rr in blobs:
                    if dx+dy < r*.15:
                        c.new_path(); c.arc(x+dx-rr*.28, cy+dy-rr*.3, rr*.52, 0, 2*math.pi); m.fill(shade(col, .2))
                for _ in range(3):
                    a = R.uniform(math.pi*.9, math.pi*1.6); d = R.uniform(.2, .6)*r
                    c.new_path(); c.arc(x+math.cos(a)*d, cy+math.sin(a)*d, r*R.uniform(.08, .14), 0, 2*math.pi); m.fill(shade(col, .42))
        elif kind == 'pine':
            col = col or R.choice(['#2e5e3c', '#2a5737', '#34674a', '#284f3a'])
            h = r*2.6
            def sh(c, x=x, y=y, r=r, h=h):
                c.new_path(); c.move_to(x-r*.55, y); c.line_to(x+h*.75, y+h*.22); c.line_to(x+r*.55, y+r*.15); c.close_path(); c.fill()
            def draw(m, x=x, y=y, r=r, col=col, h=h):
                c = m.ctx
                c.new_path(); c.rectangle(x-r*.08, y-r*.4, r*.16, r*.45); m.fill('#5a3e28')
                tiers = 4
                for i in range(tiers):
                    t0 = i/tiers; base_y = y-r*.25-h*t0*.78; w = r*(1-t0*.62); top = base_y-h*.42
                    c.new_path(); c.move_to(x, top); c.line_to(x+w, base_y); c.curve_to(x+w*.4, base_y+r*.18, x-w*.4, base_y+r*.18, x-w, base_y); c.close_path(); m.fill(shade(col, -.15))
                    c.new_path(); c.move_to(x, top); c.line_to(x-w, base_y); c.curve_to(x-w*.5, base_y+r*.16, x-w*.1, base_y+r*.1, x, base_y+r*.06); c.close_path(); m.fill(shade(col, .14))
                c.new_path(); c.move_to(x, y-r*.25-h*.78-h*.06); c.line_to(x+2, y-r*.25-h*.7); c.line_to(x-2, y-r*.25-h*.7); c.close_path(); m.fill(shade(col, .3))
        elif kind == 'palm':
            col = col or R.choice(['#4f9a3a', '#5aa443', '#468b35'])
            h = r*2.4; lean = R.uniform(-.25, .25)*r
            def sh(c, x=x, y=y, r=r, h=h):
                c.save(); c.translate(x+h*.6, y+h*.2); c.scale(1.1, .55); c.arc(0, 0, r*.9, 0, 2*math.pi); c.restore(); c.fill()
                c.new_path(); c.move_to(x, y); c.line_to(x+h*.6, y+h*.2); c.set_line_width(r*.14); c.stroke()
            def draw(m, x=x, y=y, r=r, col=col, h=h, lean=lean, R=R):
                c = m.ctx; tx, ty = x+lean, y-h
                c.new_path(); c.move_to(x, y); c.curve_to(x, y-h*.4, tx, ty+h*.3, tx, ty)
                m.stroke('#8b6a45', r*.17); c.new_path(); c.move_to(x-r*.03, y); c.curve_to(x-r*.03, y-h*.4, tx-r*.03, ty+h*.3, tx-r*.03, ty); m.stroke('#a9875c', r*.06)
                n = 9
                for k in range(2):
                    for i in range(n):
                        a = i/n*2*math.pi+R.uniform(-.15, .15)+k*.35; L = r*R.uniform(.95, 1.25)*(1-k*.2)
                        ex, ey = tx+math.cos(a)*L, ty+math.sin(a)*L*.6+L*.18
                        mx, my = tx+math.cos(a)*L*.5, ty+math.sin(a)*L*.3-L*.12
                        nx, ny = -math.sin(a)*r*.17, math.cos(a)*r*.1
                        c.new_path(); c.move_to(tx, ty)
                        c.curve_to(mx+nx, my+ny, mx+nx, my+ny, ex, ey); c.curve_to(mx-nx, my-ny, mx-nx, my-ny, tx, ty)
                        m.fill(shade(col, -.25 if (k == 0) else (.12 if math.sin(a) < 0 else -.05)))
                c.new_path(); c.arc(tx, ty, r*.12, 0, 2*math.pi); m.fill('#6d5233')
        elif kind == 'bush':
            col = col or R.choice(['#4c8a39', '#3f7d35', '#5a9443'])
            def sh(c, x=x, y=y, r=r):
                c.save(); c.translate(x+r*.4, y+r*.15); c.scale(1.1, .6); c.arc(0, 0, r, 0, 2*math.pi); c.restore(); c.fill()
            def draw(m, x=x, y=y, r=r, col=col, R=R):
                c = m.ctx
                for dx, dy, rr in [(-.4, 0, .6), (.35, 0, .62), (0, -.25, .7)]:
                    c.new_path(); c.arc(x+dx*r, y-r*.35+dy*r, rr*r, 0, 2*math.pi); m.fill(shade(col, -.25))
                for dx, dy, rr in [(-.45, -.05, .5), (.3, -.05, .52), (-.05, -.3, .58)]:
                    c.new_path(); c.arc(x+dx*r, y-r*.38+dy*r, rr*r, 0, 2*math.pi); m.fill(col)
                c.new_path(); c.arc(x-.25*r, y-.75*r, .25*r, 0, 2*math.pi); m.fill(shade(col, .25))
        self.add_shadow(sh); self.add(y, draw)

    def scatter_trees(self, region_pts, n, kinds=('round',), r=(20, 32), avoid=(), seed=1, minsep=None):
        """Place n trees inside polygon, away from 'avoid' callables (x,y)->bool."""
        R = random.Random(seed)
        xs = [p[0] for p in region_pts]; ys = [p[1] for p in region_pts]
        poly = np.array(region_pts, np.float32)
        placed = []; tries = 0
        while len(placed) < n and tries < n*60:
            tries += 1
            x, y = R.uniform(min(xs), max(xs)), R.uniform(min(ys), max(ys))
            if cv2.pointPolygonTest(poly, (x, y), True) < 8: continue
            if any(f(x, y) for f in avoid): continue
            rr = R.uniform(*r); sep = minsep or rr*1.25
            if any((x-a)**2+(y-b)**2 < (sep)**2 for a, b in placed): continue
            placed.append((x, y)); self.tree(x, y, rr, R.choice(kinds), seed=R.random())
        return placed

    # ---------- buildings ----------
    def building(self, x, y, w, d, h, wall='#e9dcc4', roof='#b5553c', style='hip', trim=None, windows=True, win_col='#4a6680', seed=0, rh=None, door=True):
        """Footprint top-left (x,y) size w x d (ground plane); h = wall height in px (oblique up)."""
        rh = rh if rh is not None else min(w, d)*.45
        def sh(c):
            off = h+rh*.6
            c.new_path(); c.move_to(x+w, y); c.line_to(x+w+off*.75, y+off*.32); c.line_to(x+w+off*.75, y+d+off*.32); c.line_to(x+off*.2, y+d+off*.32); c.line_to(x, y+d); c.close_path(); c.fill()
        def draw(m):
            c = m.ctx; R = random.Random(seed)
            fy = y+d  # front base line
            # front wall
            c.new_path(); c.rectangle(x, fy-h, w, h); m.fill(wall)
            g = cairo.LinearGradient(x, 0, x+w, 0); g.add_color_stop_rgba(0, 1, 1, 1, .12); g.add_color_stop_rgba(1, 0, 0, 0, .14)
            c.new_path(); c.rectangle(x, fy-h, w, h); c.set_source(g); c.fill()
            c.new_path(); c.rectangle(x, fy-4, w, 4); m.fill(shade(wall, -.35))
            if trim: c.new_path(); c.rectangle(x, fy-h, w, 5); m.fill(trim)
            if windows and h > 22:
                rows = max(1, int((h-14)//26)); cols = max(1, int(w//28))
                for i in range(cols):
                    for j in range(rows):
                        wx = x+ (i+.5)*w/cols - 5; wy = fy-h+12+j*26
                        if door and j == rows-1 and i == cols//2 and h < 90: continue
                        c.new_path(); c.rectangle(wx, wy, 10, 13); m.fill(win_col)
                        c.new_path(); c.rectangle(wx, wy, 10, 4); m.fill(shade(win_col, .35))
            if door:
                dw = min(22, w*.18); c.new_path(); c.rectangle(x+w/2-dw/2, fy-min(28, h*.7), dw, min(28, h*.7)); m.fill(shade(wall, -.55))
            # roof (footprint raised by h)
            top = y-h
            if style == 'flat':
                c.new_path(); c.rectangle(x-2, top-2, w+4, d+4); m.fill(shade(roof, -.2))
                c.new_path(); c.rectangle(x+3, top+3, w-6, d-6); m.fill(roof)
                for _ in range(max(1, int(w*d/9000))):
                    ux, uy = R.uniform(x+10, x+w-30), R.uniform(top+8, top+d-22)
                    c.new_path(); c.rectangle(ux, uy, 18, 12); m.fill(shade(roof, -.25)); c.new_path(); c.rectangle(ux, uy, 18, 5); m.fill(shade(roof, .3))
            elif style == 'hip':
                inset = min(w, d)*.42; e = 5
                X0, Y0, X1, Y1 = x-e, top-e, x+w+e, top+d+e
                rx0, rx1, ry = x+inset, x+w-inset, top+d/2-rh*.55
                if rx1 < rx0: rx0 = rx1 = x+w/2
                # back plane
                m.poly([(X0, Y0), (X1, Y0), (rx1, ry), (rx0, ry)]); m.fill(shade(roof, -.05))
                m.poly([(X1, Y0), (X1, Y1), (rx1, ry)]); m.fill(shade(roof, -.28))
                m.poly([(X0, Y0), (rx0, ry), (X0, Y1)]); m.fill(shade(roof, .22))
                m.poly([(X0, Y1), (rx0, ry), (rx1, ry), (X1, Y1)]); m.fill(roof)
                c.new_path(); c.move_to(rx0, ry); c.line_to(rx1, ry); m.stroke(shade(roof, .4), 2)
                m.poly([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]); m.stroke(shade(roof, -.45), 1.5)
            elif style == 'gable':  # ridge along x
                e = 6; X0, X1 = x-e, x+w+e; Y0, Y1 = top-e, top+d+e; ry = top+d/2-rh
                m.poly([(X0, Y0), (X1, Y0), (X1, ry), (X0, ry)]); m.fill(shade(roof, -.18))
                m.poly([(X0, ry), (X1, ry), (X1, Y1), (X0, Y1)]); m.fill(roof)
                # tiles
                for k in range(1, 6):
                    yy = ry+(Y1-ry)*k/6; c.new_path(); c.move_to(X0, yy); c.line_to(X1, yy); m.stroke(shade(roof, -.15), 1.2)
                c.new_path(); c.move_to(X0, ry); c.line_to(X1, ry); m.stroke(shade(roof, .35), 3)
                # gable ends
                m.poly([(X0, Y1), (X0, ry), (x, top+d)]); m.fill(shade(wall, -.12))
            elif style == 'glass':
                c.new_path(); c.rectangle(x-3, top-3, w+6, d+6); m.fill('#dfe9ee')
                g = cairo.LinearGradient(x, top, x+w, top+d); g.add_color_stop_rgba(0, *hexc('#bfe6f5')); g.add_color_stop_rgba(.5, *hexc('#7fb8d8')); g.add_color_stop_rgba(1, *hexc('#4f8fb6'))
                c.new_path(); c.rectangle(x+3, top+3, w-6, d-6); c.set_source(g); c.fill()
                for k in range(1, int(w//22)):
                    c.new_path(); c.move_to(x+k*w/int(w//22), top+3); c.line_to(x+k*w/int(w//22), top+d-3); m.stroke((1, 1, 1, .55), 1.4)
                for k in range(1, int(d//22)):
                    c.new_path(); c.move_to(x+3, top+k*d/int(d//22)); c.line_to(x+w-3, top+k*d/int(d//22)); m.stroke((1, 1, 1, .55), 1.4)
                c.new_path(); c.move_to(x+w*.1, top+d*.8); c.line_to(x+w*.45, top+d*.15); m.stroke((1, 1, 1, .5), 6)
        self.add_shadow(sh); self.add(y+d, draw)

    def dome(self, cx, cy, r, h, col='#d9a441', base='#efe4cf', sorty=None):
        def sh(c):
            c.save(); c.translate(cx+r*.6+h*.4, cy+h*.18); c.scale(1.2, .6); c.arc(0, 0, r, 0, 2*math.pi); c.restore(); c.fill()
        def draw(m):
            c = m.ctx
            c.new_path(); c.rectangle(cx-r, cy-h, 2*r, h); m.fill(base)
            c.new_path(); c.save(); c.translate(cx, cy); c.scale(1, .45); c.arc(0, 0, r, 0, math.pi); c.restore(); m.fill(shade(base, -.1))
            g = cairo.RadialGradient(cx-r*.35, cy-h-r*.55, r*.05, cx, cy-h-r*.2, r*1.1)
            g.add_color_stop_rgba(0, *shade(col, .5)); g.add_color_stop_rgba(.6, *hexc(col)); g.add_color_stop_rgba(1, *shade(col, -.35))
            c.new_path(); c.save(); c.translate(cx, cy-h); c.scale(1, .95); c.arc(0, 0, r, math.pi, 2*math.pi); c.restore()
            c.save(); c.translate(cx, cy-h); c.scale(1, .45); c.arc(0, 0, r, 0, math.pi); c.restore(); c.set_source(g); c.fill()
            for k in range(-2, 3):
                c.new_path(); c.save(); c.translate(cx, cy-h); c.scale(max(.05, abs(k)/2.6), .95); c.arc(0, 0, r, math.pi, 2*math.pi); c.restore(); m.stroke(shade(col, -.3)[:3]+(.5,), 1.5)
            c.new_path(); c.arc(cx, cy-h-r*.95, r*.12, 0, 2*math.pi); m.fill(shade(col, -.2))
        self.add_shadow(sh); self.add(sorty if sorty is not None else cy, draw)

    # ---------- fountains ----------
    def fountain(self, cx, cy, r, jet=60, rim='#e7dcc6', water='#4fa6d4', tiers=1, sy=.62):
        c = self.ctx
        def ell(rr):
            c.new_path(); c.save(); c.translate(cx, cy); c.scale(1, sy); c.arc(0, 0, rr, 0, 2*math.pi); c.restore()
        ell(r+10); self.fill(shade(rim, -.3)); ell(r+7); self.fill(rim)
        g = cairo.RadialGradient(cx-r*.3, cy-r*.2*sy, 2, cx, cy, r)
        g.add_color_stop_rgba(0, *shade(water, .45)); g.add_color_stop_rgba(1, *shade(water, -.15))
        ell(r-2); c.set_source(g); c.fill()
        for k in (.45, .7, .9):
            ell(r*k); self.stroke((1, 1, 1, .45), 2)
        def draw(m):
            if jet <= 0: return
            R = random.Random(int(cx*3+cy))
            for t in range(tiers):
                tr = r*(.42-t*.14); th = 14+t*12
                c.new_path(); c.save(); c.translate(cx, cy-t*th-th); c.scale(1, sy); c.arc(0, 0, tr+5, 0, 2*math.pi); c.restore(); m.fill(shade(rim, -.15))
                c.new_path(); c.rectangle(cx-tr*.35, cy-t*th-th, tr*.7, th); m.fill(shade(rim, -.05))
                c.new_path(); c.save(); c.translate(cx, cy-t*th-th-2); c.scale(1, sy); c.arc(0, 0, tr+2, 0, 2*math.pi); c.restore(); m.fill(rim)
                c.new_path(); c.save(); c.translate(cx, cy-t*th-th-2); c.scale(1, sy); c.arc(0, 0, tr-3, 0, 2*math.pi); c.restore(); m.fill(shade(water, .2))
            top = cy-tiers*26-jet
            g = cairo.LinearGradient(0, top, 0, cy-tiers*20)
            g.add_color_stop_rgba(0, 1, 1, 1, .0); g.add_color_stop_rgba(.25, 1, 1, 1, .9); g.add_color_stop_rgba(1, .85, .95, 1, .55)
            c.new_path(); c.move_to(cx-3, cy-tiers*20); c.curve_to(cx-5, top+jet*.4, cx-2, top+8, cx, top); c.curve_to(cx+2, top+8, cx+5, top+jet*.4, cx+3, cy-tiers*20); c.close_path(); c.set_source(g); c.fill()
            for i in range(26):
                a = R.uniform(0, 2*math.pi); d = R.uniform(.15, 1)*r*.6
                c.new_path(); c.arc(cx+math.cos(a)*d, top+jet*.2+R.uniform(0, jet*.9)*(d/(r*.6)), R.uniform(1.2, 2.6), 0, 2*math.pi); m.fill((1, 1, 1, R.uniform(.5, .9)))
        self.add(cy+r*sy, draw)

    def jets(self, x0, y0, x1, y1, n, h=34):
        for i in range(n):
            t = (i+.5)/n; x, y = x0+(x1-x0)*t, y0+(y1-y0)*t
            def draw(m, x=x, y=y):
                c = m.ctx; g = cairo.LinearGradient(0, y-h, 0, y)
                g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.3, 1, 1, 1, .85); g.add_color_stop_rgba(1, .9, .97, 1, .4)
                c.new_path(); c.move_to(x-2.5, y); c.curve_to(x-3, y-h*.5, x-1, y-h, x, y-h); c.curve_to(x+1, y-h, x+3, y-h*.5, x+2.5, y); c.close_path(); c.set_source(g); c.fill()
                c.new_path(); c.save(); c.translate(x, y); c.scale(1, .45); c.arc(0, 0, 7, 0, 2*math.pi); c.restore(); m.stroke((1, 1, 1, .6), 1.5)
            self.add(y, draw)

    def lamps(self, pts, every=90):
        for i, (x, y) in enumerate(pts):
            def draw(m, x=x, y=y):
                c = m.ctx; c.new_path(); c.move_to(x, y); c.line_to(x, y-34); m.stroke('#2c3446', 2.6)
                g = cairo.RadialGradient(x, y-36, 1, x, y-36, 14); g.add_color_stop_rgba(0, 1, .95, .7, .9); g.add_color_stop_rgba(1, 1, .9, .6, 0)
                c.new_path(); c.arc(x, y-36, 14, 0, 6.3); c.set_source(g); c.fill()
                c.new_path(); c.arc(x, y-36, 4, 0, 6.3); m.fill('#fff4c8')
            self.add(y, draw)

    def bench(self, x, y, ang=0):
        c = self.ctx; c.save(); c.translate(x, y); c.rotate(ang)
        c.new_path(); c.rectangle(-14, -4, 28, 8); self.fill('#7a5232'); c.new_path(); c.rectangle(-14, -4, 28, 3); self.fill('#a77a4f'); c.restore()

    # ---------- labels ----------
    def label(self, x, y, text, size=24, num=None, bg='#22304d', fg='#ffffff', pointer=True, font='Poppins'):
        self.labels.append((x, y, text, size, num, bg, fg, pointer, font))

    def title(self, x, y, text, sub=None, size=64):
        self.labels.append(('TITLE', x, y, text, sub, size))

    def _draw_labels(self):
        c = self.ctx
        for L in self.labels:
            if L[0] == 'TITLE':
                _, x, y, text, sub, size = L
                c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
                ext = c.text_extents(text); tw = ext[4]
                sw = 0
                if sub:
                    c.set_font_size(size*.36); sw = c.text_extents(sub)[4]
                    c.set_font_size(size)
                bw = max(tw, sw)+size*1.0; bh = size*(1.75 if sub else 1.35)
                m = self; self.ctx.new_path(); self._rr(x, y, bw, bh, size*.32)
                c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(4, 6); self._rr(x, y, bw, bh, size*.32); c.fill(); c.restore()
                self._rr(x, y, bw, bh, size*.32); c.set_source_rgba(*hexc('#1d2742', .94)); c.fill()
                self._rr(x+5, y+5, bw-10, bh-10, size*.26); c.set_source_rgba(*hexc('#e8c46a', .9)); c.set_line_width(2); c.stroke()
                c.set_source_rgba(1, 1, 1, 1); c.move_to(x+size*.5, y+size*1.02); c.show_text(text)
                if sub:
                    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size*.36)
                    c.set_source_rgba(*hexc('#e8c46a')); c.move_to(x+size*.52, y+size*1.5); c.show_text(sub)
                continue
            x, y, text, size, num, bg, fg, pointer, font = L
            c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
            tw = c.text_extents(text)[4]
            padx = size*.62; h = size*1.62; nw = h if num is not None else 0
            w = tw+padx*2+nw*.85
            bx, by = x-w/2, y-h-(14 if pointer else 0)
            c.save(); c.translate(3, 4); self._rr(bx, by, w, h, h/2); c.set_source_rgba(0, 0, 0, .28); c.fill(); c.restore()
            self._rr(bx, by, w, h, h/2); c.set_source_rgba(*hexc(bg, .95)); c.fill()
            if pointer:
                c.new_path(); c.move_to(x-9, by+h-1); c.line_to(x, by+h+12); c.line_to(x+9, by+h-1); c.close_path(); c.set_source_rgba(*hexc(bg, .95)); c.fill()
            tx = bx+padx
            if num is not None:
                c.new_path(); c.arc(bx+h/2, by+h/2, h/2-5, 0, 2*math.pi); c.set_source_rgba(*hexc('#e8c46a')); c.fill()
                c.set_source_rgba(*hexc(bg)); ns = str(num); e = c.text_extents(ns); c.move_to(bx+h/2-e[4]/2, by+h/2+size*.36); c.show_text(ns)
                tx = bx+nw*.85+padx*.55
            c.set_source_rgba(*hexc(fg)); c.move_to(tx, by+h/2+size*.36); c.show_text(text)

    def _rr(self, x, y, w, h, r):
        c = self.ctx; c.new_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2); c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()

    # ---------- finish ----------
    def render(self, out, label_pass=True, preview=None):
        W, H = self.W, self.H
        # shadows: draw on own surface, blur, multiply in
        ss = cairo.ImageSurface(cairo.FORMAT_A8, W, H); sc = cairo.Context(ss); sc.set_source_rgba(0, 0, 0, 1)
        for f in self.shadows: f(sc)
        ss.flush()
        stride = ss.get_stride()
        sa = np.ndarray((H, stride), np.uint8, ss.get_data())[:, :W].copy()
        sa = cv2.GaussianBlur(sa, (0, 0), 3.2)
        a = self._arr()
        k = (1 - sa.astype(np.float32)/255*.38)[..., None]
        a[..., :3] = (a[..., :3]*k).astype(np.uint8); self.surf.mark_dirty()
        for y, fn in sorted(self.objects, key=lambda t: t[0]): fn(self)
        # gentle painterly grain + vignette
        a = self._arr()
        g = (self.rng.random((H, W)).astype(np.float32)-.5)*7
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        vig = 1-.16*(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2)
        img = a[..., :3].astype(np.float32)*vig[..., None]+g[..., None]
        a[..., :3] = np.clip(img, 0, 255).astype(np.uint8); self.surf.mark_dirty()
        if label_pass: self._draw_labels()
        self.surf.write_to_png(out)
        if preview:
            im = cv2.imread(out); cv2.imwrite(preview, cv2.resize(im, (W//2, H//2), interpolation=cv2.INTER_AREA))


# ---------- extra kit: prisms, ships, lighthouses, containers, cars ----------
def _prism(self, pts, h, wall='#e9dcc4', roof='#8a5a44', windows=True, win_col='#4a6680', roof_fn=None, sorty=None, floors=None):
    """Extrude any simple polygon (ground plane) by h. Front-facing walls drawn, roof on top."""
    n = len(pts)
    area = sum(pts[i][0]*pts[(i+1) % n][1]-pts[(i+1) % n][0]*pts[i][1] for i in range(n))/2
    cw = area > 0  # screen coords: y down
    def sh(c):
        off = h*.9
        for i in range(n):
            a, b = pts[i], pts[(i+1) % n]
            c.new_path(); c.move_to(*a); c.line_to(*b); c.line_to(b[0]+off*.75, b[1]+off*.32); c.line_to(a[0]+off*.75, a[1]+off*.32); c.close_path(); c.fill()
    def draw(m):
        c = m.ctx
        edges = []
        for i in range(n):
            a, b = pts[i], pts[(i+1) % n]
            nx, ny = (b[1]-a[1], a[0]-b[0]) if cw else (a[1]-b[1], b[0]-a[0])
            if ny > 0: edges.append((a, b, nx, ny))
        edges.sort(key=lambda e: (e[0][1]+e[1][1]))
        for a, b, nx, ny in edges:
            L = math.hypot(nx, ny) or 1; lit = (-nx/L)*.5+.5
            col = shade(wall, -.28+.38*lit)
            m.poly([a, b, (b[0], b[1]-h), (a[0], a[1]-h)]); m.fill(col)
            c.new_path(); c.move_to(*a); c.line_to(*b); m.stroke(shade(wall, -.5), 3)
            if windows and h > 30:
                fl = floors or max(1, int(h//30)); seg = math.hypot(b[0]-a[0], b[1]-a[1]); k = max(1, int(seg//26))
                for i in range(k):
                    t0 = (i+.3)/k; t1 = (i+.7)/k
                    for f in range(fl):
                        yb = -h+14+f*(h-20)/fl; ht = min(14, (h-20)/fl*.55)
                        p0 = (a[0]+(b[0]-a[0])*t0, a[1]+(b[1]-a[1])*t0+yb); p1 = (a[0]+(b[0]-a[0])*t1, a[1]+(b[1]-a[1])*t1+yb)
                        m.poly([p0, p1, (p1[0], p1[1]+ht), (p0[0], p0[1]+ht)]); m.fill(shade(win_col, .1*lit))
        top = [(x, y-h) for x, y in pts]
        m.poly(top); m.fill(roof)
        m.poly(top); m.stroke(shade(roof, -.4), 2)
        if roof_fn: roof_fn(m, top)
    self.add_shadow(sh); self.add(sorty if sorty is not None else max(p[1] for p in pts), draw)
Map.prism = _prism

def _ship(self, x0, x1, wy, deck_h=46, beam=70, masts=3, hull='#2b2523', stripe='#d4a83a', sail='#f4ecd8'):
    """Square-rigged clipper lying along x, bow at x1. wy = waterline (front side)."""
    L = x1-x0
    def outline(yoff):
        # top-view deck outline (pointed bow on the right)
        return [(x0, wy-beam-yoff), (x1-L*.18, wy-beam-yoff), (x1, wy-beam/2-yoff), (x1-L*.18, wy-yoff), (x0, wy-yoff), (x0-12, wy-beam/2-yoff)]
    def sh(c):
        c.save(); c.translate((x0+x1)/2+60, wy+18); c.scale(L*.55, 28); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    def draw(m):
        c = m.ctx
        dk = outline(deck_h)
        # hull side (front)
        side = [(x0-12, wy-beam/2-deck_h), (x0, wy-deck_h), (x1-L*.18, wy-deck_h), (x1, wy-beam/2-deck_h), (x1-L*.06, wy-beam*.35), (x1-L*.2, wy), (x0+L*.04, wy)]
        m.poly(side); m.fill(hull)
        c.new_path(); c.move_to(x0, wy-deck_h+12); c.line_to(x1-L*.18, wy-deck_h+12); c.line_to(x1-6, wy-beam/2-deck_h+10); m.stroke(stripe, 5)
        for i in range(12):
            px = x0+40+i*(L*.7)/12; c.new_path(); c.arc(px, wy-deck_h+28, 4.5, 0, 6.3); m.fill('#f0d68a')
        # waterline foam
        c.new_path(); c.move_to(x0+L*.04, wy); c.line_to(x1-L*.2, wy); m.stroke((1, 1, 1, .6), 3)
        # deck
        m.poly(dk); m.fill('#b88a56')
        for i in range(1, 7):
            yy = wy-deck_h-beam*i/7; c.new_path(); c.move_to(x0+4, yy); c.line_to(x1-L*.19, yy); m.stroke('#a1764a', 1.2)
        m.poly(dk); m.stroke('#5b3a22', 4)
        # deck house (stern)
        c.new_path(); c.rectangle(x0+20, wy-deck_h-beam*.8-22, L*.16, beam*.6+22); m.fill('#7a4d2c'); c.new_path(); c.rectangle(x0+20, wy-deck_h-beam*.8-22, L*.16, beam*.6); m.fill('#c9a06a')
        # bowsprit
        c.new_path(); c.move_to(x1-8, wy-beam/2-deck_h-6); c.line_to(x1+L*.16, wy-beam/2-deck_h-60); m.stroke('#5b3a22', 6)
        # masts and sails
        tops = []
        for k in range(masts):
            mx = x0+L*(.27+k*.24); base = wy-deck_h-beam/2; mh = 330 if k == 1 else 290
            c.new_path(); c.move_to(mx, base); c.line_to(mx, base-mh); m.stroke('#5b3a22', 7); tops.append((mx, base-mh))
            for s in range(4):
                sw = (L*.2)*(1-s*.15); y1 = base-60-s*62; y0 = y1-52
                g = cairo.LinearGradient(mx-sw/2, 0, mx+sw/2, 0)
                g.add_color_stop_rgba(0, *shade(sail, -.12)); g.add_color_stop_rgba(.4, *hexc(sail)); g.add_color_stop_rgba(1, *shade(sail, -.2))
                c.new_path(); c.move_to(mx-sw/2, y0); c.line_to(mx+sw/2, y0); c.curve_to(mx+sw/2+5, y0+20, mx+sw/2+5, y1-10, mx+sw/2-3, y1)
                c.curve_to(mx+sw/6, y1+10, mx-sw/6, y1+10, mx-sw/2+3, y1); c.curve_to(mx-sw/2-5, y1-10, mx-sw/2-5, y0+20, mx-sw/2, y0); c.set_source(g); c.fill()
                c.new_path(); c.move_to(mx-sw/2-6, y0); c.line_to(mx+sw/2+6, y0); m.stroke('#5b3a22', 3.5)
            c.new_path(); c.move_to(mx, base-mh); c.line_to(mx+34, base-mh+8); c.line_to(mx, base-mh+16); c.close_path(); m.fill('#c0392b' if k != 1 else '#1f3a8a')
        # rigging
        pts = [(x0-10, wy-deck_h-beam/2)]+tops+[(x1+L*.16, wy-beam/2-deck_h-60)]
        for i in range(len(pts)-1):
            c.new_path(); c.move_to(*pts[i]); c.line_to(*pts[i+1]); m.stroke((0.2, 0.15, 0.1, .7), 1.4)
        for t in tops:
            for dx in (-L*.12, L*.12):
                c.new_path(); c.move_to(*t); c.line_to(t[0]+dx, wy-deck_h-4); m.stroke((0.2, 0.15, 0.1, .45), 1.1)
    self.add_shadow(sh); self.add(wy, draw)
Map.ship = _ship

def _lighthouse(self, x, y, h=230, r0=34, r1=22):
    def sh(c):
        c.new_path(); c.move_to(x-r0, y); c.line_to(x+h*.75, y+h*.3); c.line_to(x+h*.8, y+h*.3-14); c.line_to(x+r0, y-6); c.close_path(); c.fill()
    def draw(m):
        c = m.ctx
        c.new_path(); c.save(); c.translate(x, y); c.scale(1, .45); c.arc(0, 0, r0+14, 0, 6.3); c.restore(); m.fill('#8d8a84')
        bands = 6
        for i in range(bands):
            yb, yt = y-h*i/bands, y-h*(i+1)/bands; rb = r0+(r1-r0)*i/bands; rt = r0+(r1-r0)*(i+1)/bands
            col = '#c8382c' if i % 2 else '#f6f1e6'
            c.new_path(); c.move_to(x-rb, yb); c.line_to(x-rt, yt); c.line_to(x+rt, yt); c.line_to(x+rb, yb); c.close_path(); m.fill(col)
        g = cairo.LinearGradient(x-r0, 0, x+r0, 0); g.add_color_stop_rgba(0, 1, 1, 1, .18); g.add_color_stop_rgba(.45, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, .3)
        c.new_path(); c.move_to(x-r0, y); c.line_to(x-r1, y-h); c.line_to(x+r1, y-h); c.line_to(x+r0, y); c.close_path(); c.set_source(g); c.fill()
        c.new_path(); c.rectangle(x-6, y-26, 12, 24); m.fill('#3b3b3b')
        top = y-h
        c.new_path(); c.save(); c.translate(x, top); c.scale(1, .4); c.arc(0, 0, r1+12, 0, 6.3); c.restore(); m.fill('#2c2c2c')
        c.new_path(); c.rectangle(x-r1+4, top-38, 2*r1-8, 34); m.fill('#ffe28a')
        gl = cairo.RadialGradient(x, top-22, 2, x, top-22, 90); gl.add_color_stop_rgba(0, 1, .93, .6, .55); gl.add_color_stop_rgba(1, 1, .9, .5, 0)
        c.new_path(); c.arc(x, top-22, 90, 0, 6.3); c.set_source(gl); c.fill()
        for k in (-1, 0, 1): c.new_path(); c.move_to(x+k*(r1-8), top-38); c.line_to(x+k*(r1-8), top-4); m.stroke('#2c2c2c', 2)
        c.new_path(); c.move_to(x-r1-2, top-38); c.curve_to(x-r1, top-70, x+r1, top-70, x+r1+2, top-38); c.close_path(); m.fill('#c8382c')
        c.new_path(); c.arc(x, top-66, 5, 0, 6.3); m.fill('#2c2c2c')
    self.add_shadow(sh); self.add(y, draw)
Map.lighthouse = _lighthouse

def _container(self, x, y, w=70, d=26, h=26, col='#c0392b'):
    def sh(c):
        c.new_path(); c.move_to(x+w, y); c.line_to(x+w+h*.75, y+h*.3); c.line_to(x+w+h*.75, y+d+h*.3); c.line_to(x, y+d); c.close_path(); c.fill()
    def draw(m):
        c = m.ctx
        c.new_path(); c.rectangle(x, y+d-h, w, h); m.fill(shade(col, -.18))
        for i in range(1, int(w//6)):
            c.new_path(); c.move_to(x+i*6, y+d-h+2); c.line_to(x+i*6, y+d-2); m.stroke(shade(col, -.35), 1.2)
        c.new_path(); c.rectangle(x, y-h, w, d); m.fill(shade(col, .12))
        c.new_path(); c.rectangle(x, y-h, w, d); m.stroke(shade(col, -.4), 1.5)
    self.add_shadow(sh); self.add(y+d, draw)
Map.container = _container

def _car(self, x, y, col, ang=0):
    c = self.ctx; c.save(); c.translate(x, y); c.rotate(ang)
    self._rr(-10, -18, 20, 36, 6); c.set_source_rgba(0, 0, 0, .22); c.save(); c.translate(3, 3); self._rr(-10, -18, 20, 36, 6); c.fill(); c.restore()
    self._rr(-10, -18, 20, 36, 6); self.fill(col)
    self._rr(-7, -9, 14, 16, 3); self.fill('#2b3a4a'); self._rr(-6, -7, 12, 6, 2); self.fill('#55708c')
    c.restore()
Map.car = _car

def _boat(self, x, y, col='#ffffff', L=60, ang=0):
    c = self.ctx; c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.move_to(-L*.5-30, 0); c.curve_to(-L*.5-10, -8, -L*.5, -3, -L*.5, 0); c.curve_to(-L*.5, 3, -L*.5-10, 8, -L*.5-30, 0); self.fill((1, 1, 1, .5))
    c.new_path(); c.move_to(-L*.5, -10); c.line_to(L*.3, -10); c.curve_to(L*.5, -10, L*.55, 0, L*.55, 0); c.curve_to(L*.55, 0, L*.5, 10, L*.3, 10); c.line_to(-L*.5, 10); c.close_path()
    c.save(); c.translate(3, 4); c.set_source_rgba(0, 0, 0, .2); c.fill_preserve(); c.restore(); self.fill(col)
    c.new_path(); c.rectangle(-L*.25, -6, L*.35, 12); self.fill('#2b4a6a'); c.new_path(); c.rectangle(-L*.25, -6, L*.35, 4); self.fill('#6f93b8')
    c.restore()
Map.boat = _boat
