"""Draws the pictures for entertainment.js: every character, parade and event, 800 x 400, flat shapes with one light from the left.
Run from the repo root:  python3 tools/ent_art.py   (writes images/ent/<id>.svg)"""
import math, os, random
OUT="images/ent"; os.makedirs(OUT,exist_ok=True); W,H=800,400
class Pic:
    def __init__(s): s.b=[]; s.d=[]; s.n=0
    def id(s,p="c"): s.n+=1; return f"{p}{s.n}"
    def add(s,x): s.b.append(x); return s
    def grad(s,*stops,x2=0,y2=1):
        i=s.id("g"); s.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'); return f"url(#{i})"
    def rad(s,*stops):
        i=s.id("r"); s.d.append(f'<radialGradient id="{i}">'+"".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+'</radialGradient>'); return f"url(#{i})"
    def rect(s,x,y,w,h,f,r=0,e=""): return s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}"'+(f' rx="{r}"' if r else "")+f' {e}/>')
    def c(s,x,y,r,f,e=""): return s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>')
    def el(s,x,y,a,b,f,e=""): return s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" {e}/>')
    def p(s,d,f,e=""): return s.add(f'<path d="{d}" fill="{f}" {e}/>')
    def ln(s,d,c,w,e=""): return s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')
    def form(s,d,f,shade="M400 0H800V400H400Z",o=.16,col="#12082a"):   # a shape with its shadow side clipped to it
        i=s.id("k"); s.d.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>'); s.p(d,f); return s.add(f'<g clip-path="url(#{i})"><path d="{shade}" fill="{col}" opacity="{o}"/></g>')
    def g(s,t): return s.add(f'<g {t}>')
    def close(s): return s.add('</g>')
    def save(s,name):
        t=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{"".join(s.d)}</defs>{"".join(s.b)}</svg>'
        open(f"{OUT}/{name}.svg","w").write(t); print(name,len(t))
def sky(P,*st): P.rect(0,0,W,H,P.grad(*st))
def glow(P,x,y,r,c,a=.8): P.c(x,y,r,P.rad((0,c,a),(1,c,0)))
def stars(P,n,seed=3,ymax=200,c="#fff"):
    R=random.Random(seed)
    for _ in range(n): P.c(R.uniform(0,W),R.uniform(0,ymax),R.uniform(.7,1.9),c,f'opacity="{R.uniform(.35,.95):.2f}"')
def pine(P,x,y,h,c,sh=None):
    w=h*.42
    for k in range(4):
        t=y-h+h*.2*k; b=t+h*(.3+.05*k); ww=w*(.38+.2*k)
        P.p(f"M{x} {t:.0f}L{x+ww:.0f} {b:.0f}Q{x} {b-8:.0f} {x-ww:.0f} {b:.0f}Z",c)
        if sh: P.p(f"M{x} {t:.0f}L{x+ww:.0f} {b:.0f}Q{x+ww*.5:.0f} {b-5:.0f} {x+ww*.1:.0f} {b-4:.0f}Z",sh)
def snow(P,n,seed=5):
    R=random.Random(seed)
    for _ in range(n): P.c(R.uniform(0,W),R.uniform(0,H),R.uniform(1.2,4),"#fff",f'opacity="{R.uniform(.5,.95):.2f}"')
def confetti(P,n,cols,seed=8,y0=0,y1=300):
    R=random.Random(seed)
    for _ in range(n):
        x,y,a=R.uniform(0,W),R.uniform(y0,y1),R.uniform(0,180); P.rect(x,y,R.uniform(4,8),R.uniform(7,14),R.choice(cols),1.5,f'transform="rotate({a:.0f} {x:.0f} {y:.0f})"')
def crowd(P,y,c,seed=2,arms=.35,s=1.0,step=34):
    R=random.Random(seed); x=-10
    while x<W+20:
        r=R.uniform(12,17)*s; yy=y+R.uniform(-9,9); P.c(x,yy,r,c); P.p(f"M{x-r*1.7:.0f} {H+4}Q{x-r*1.8:.0f} {yy+r*1.1:.0f} {x:.0f} {yy+r*.95:.0f}Q{x+r*1.8:.0f} {yy+r*1.1:.0f} {x+r*1.7:.0f} {H+4}Z",c)
        if R.random()<arms:
            d=R.choice([-1,1]); P.ln(f"M{x+d*r*1.3:.0f} {yy+r*1.7:.0f}L{x+d*r*1.9:.0f} {yy-r*1.5:.0f}",c,7*s)
        x+=step*s*R.uniform(.8,1.2)
def whitehouse(P,cx,base,s,body="#f3f1ec",sh="#c9cbd6",win="#ffd98a",roof="#e2e2e6"):
    X=lambda v:cx+v*s; Y=lambda v:base-v*s
    P.rect(X(-230),Y(96),460*s,96*s,body); P.rect(X(0),Y(96),230*s,96*s,sh,0,'opacity=".45"'); P.rect(X(-236),Y(102),472*s,9*s,roof)
    for k in range(-5,6):
        if abs(k)<2: continue
        for yy in (74,36): P.rect(X(k*42-8),Y(yy),16*s,25*s,win,2*s)
    P.rect(X(-70),Y(112),140*s,112*s,body); P.p(f"M{X(-80)} {Y(110)}L{X(0)} {Y(150)}L{X(80)} {Y(110)}Z",roof); P.p(f"M{X(-56)} {Y(114)}L{X(0)} {Y(141)}L{X(56)} {Y(114)}Z",sh)
    P.rect(X(-62),Y(104),124*s,104*s,"#5a5f7d"); P.rect(X(-13),Y(54),26*s,54*s,win,3*s)
    for k in range(6): P.rect(X(-66+k*24.6),Y(106),9*s,106*s,body); P.rect(X(-61+k*24.6),Y(106),4*s,106*s,sh)
    P.ln(f"M{X(0)} {Y(150)}V{Y(196)}","#8d90a5",3*s); P.p(f"M{X(1)} {Y(196)}q{18*s} {-5*s} {34*s} 0v{20*s}q{-17*s} {-5*s} {-34*s} 0Z","#c22f3d"); P.rect(X(1),Y(196),15*s,11*s,"#24407f")
def face(P,x,y,r,skin,brow="#3a2416",look=0,smile=1,old=0,o=.15):
    """Head with a shadow side, eyes, nose and mouth. r is half the head's width."""
    d=f"M{x-r} {y-r*.35}Q{x-r} {y-r*1.25} {x} {y-r*1.25}Q{x+r} {y-r*1.25} {x+r} {y-r*.35}Q{x+r} {y+r*.75} {x+r*.42} {y+r*1.12}Q{x} {y+r*1.36} {x-r*.42} {y+r*1.12}Q{x-r} {y+r*.75} {x-r} {y-r*.35}Z"
    P.el(x-r*1.02,y,r*.17,r*.27,skin); P.el(x+r*1.02,y,r*.17,r*.27,skin)
    P.form(d,skin,f"M{x+r*.34} {y-r*2}Q{x+r*.62} {y} {x+r*.2} {y+r*2}H{x+r*2}V{y-r*2}Z",o)
    for k in (-1,1):
        ex=x+k*r*.4+look*r*.08; P.el(ex,y-r*.06,r*.115,r*.155,"#1c1420"); P.c(ex-r*.035,y-r*.12,r*.04,"#fff")
        P.ln(f"M{ex-r*.2} {y-r*.36+(0 if k>0 else .07*r)}Q{ex} {y-r*.5} {ex+r*.2} {y-r*.36+(.07*r if k>0 else 0)}",brow,r*.1)
    P.p(f"M{x+look*r*.1-r*.02} {y+r*.02}L{x+look*r*.1+r*.16} {y+r*.4}Q{x+look*r*.1} {y+r*.47} {x+look*r*.1-r*.12} {y+r*.4}Z","#12082a",'opacity=".17"')
    if smile: P.p(f"M{x-r*.32} {y+r*.62}Q{x} {y+r*.72} {x+r*.32} {y+r*.62}Q{x+r*.2} {y+r*.95} {x} {y+r*.95}Q{x-r*.2} {y+r*.95} {x-r*.32} {y+r*.62}Z","#7a2530"); P.p(f"M{x-r*.27} {y+r*.645}Q{x} {y+r*.73} {x+r*.27} {y+r*.645}L{x+r*.22} {y+r*.72}Q{x} {y+r*.79} {x-r*.22} {y+r*.72}Z","#fff")
    P.el(x-r*.62,y+r*.34,r*.16,r*.1,"#e2574c",'opacity=".28"')
# ───────────────────────── characters
def jack():
    P=Pic(); sky(P,(0,"#123646"),(.55,"#3f8088"),(1,"#e9c48a")); glow(P,250,250,220,"#ffe0a0",.75)
    P.p("M0 230L110 130L190 200L300 96L420 210L540 120L660 214L760 140L800 170V400H0Z","#2f6470"); P.p("M300 96L330 124L308 132L322 150L284 136L262 132Z","#dfeee9"); P.p("M540 120L566 146L545 150L524 144L510 146Z","#dfeee9")
    for i,(x,h) in enumerate([(30,190),(95,230),(160,180),(225,150),(585,165),(645,205),(705,240),(770,200)]): pine(P,x,322,h,"#1c4a4c","#153c40")
    for x,h in [(-10,250),(70,190),(735,210),(815,280)]: pine(P,x,372,h,"#0f3237","#0a262b")
    P.p("M0 330Q200 306 400 326T800 318V400H0Z","#e8efe9"); P.p("M0 356Q240 336 460 356T800 346V400H0Z","#cfdfdc")
    # axe over the shoulder, behind him
    P.g('transform="rotate(24 545 150)"'); P.rect(536,58,15,260,"#8a5a2c",6); P.rect(545,58,6,260,"#6d4420",3); P.p("M552 66Q612 44 626 90Q628 130 552 124Z","#c9d3d8"); P.p("M598 60Q622 66 626 90Q627 112 604 121Q616 92 598 60Z","#f4f8f9"); P.rect(530,60,28,68,"#59656b",5); P.close()
    # body: huge fur-shouldered coat
    P.form("M236 400Q238 262 318 236L482 236Q562 262 566 400Z","#7c3b25","M430 200H620V400H452Z",.22)
    P.p("M352 236H448L438 400H362Z","#a9512f"); [P.ln(f"M356 {y}H446","#5b2817",3,'opacity=".6"') for y in (290,330,370)]; [P.ln(f"M{x} 240V400","#5b2817",3,'opacity=".6"') for x in (380,420)]
    R=random.Random(4); pts=[]
    for i in range(27):
        a=math.pi*(1.04-1.08*i/26); pts.append((400+182*math.cos(a),300-92*math.sin(a)))
    d="M"+"L".join(f"{x+R.uniform(-3,3):.0f} {y-(12 if i%2 else -6):.0f}" for i,(x,y) in enumerate(pts)); d+="L548 322L520 306L508 330L486 300L470 318L450 282H350L330 318L314 300L292 330L280 306L252 322Z"
    P.form(d,"#d9c6a5","M430 150H620V400H450Z",.2); [P.ln(f"M{x} {y}l{dx} 13","#a98f68",3) for x,y,dx in [(270,268,-5),(300,250,-4),(332,254,-3),(286,292,-4),(470,252,4),(500,254,4),(526,276,6),(510,292,5)]]
    P.p("M366 200H434V252Q400 268 366 252Z","#c98f6c")
    face(P,400,150,50,"#e8b38d","#a3461c")
    # beard with braids
    P.form("M348 148Q346 236 368 262Q380 300 400 302Q420 300 432 262Q454 236 452 148Q446 176 428 178Q414 168 400 172Q386 168 372 178Q354 176 348 148Z","#c4571f","M414 140H480V320H408Z",.2)
    P.p("M372 184Q400 172 428 184Q418 200 400 199Q382 200 372 184Z","#7a2530"); P.p("M377 185Q400 177 423 185L418 190Q400 184 382 190Z","#fff")
    P.p("M362 176Q386 156 400 172Q414 156 438 176Q420 184 400 180Q380 184 362 176Z","#db6a28")
    for x in (372,428):
        for k in range(4): P.el(x,268+k*15,10-k,10,"#c4571f" if k%2 else "#db6a28")
        P.rect(x-9,322,18,8,"#e7bd55",3); P.p(f"M{x-7} 330H{x+7}L{x} 350Z","#c4571f")
    [P.ln(f"M{x} 214Q{x+2} 240 {x} 268","#9c3f12",3,'opacity=".6"') for x in (388,412)]
    # helmet
    P.p("M346 104Q300 100 288 52Q318 80 352 78Z","#f0e6cf"); P.p("M454 104Q500 100 512 52Q482 80 448 78Z","#cdbf9f")
    P.form("M342 122Q340 44 400 40Q460 44 458 122Q400 104 342 122Z","#8f9ca3","M418 30H470V130H424Z",.25); P.p("M338 126Q400 100 462 126V110Q400 84 338 110Z","#d9a441"); P.rect(392,42,16,66,"#d9a441",4); P.p("M391 108H409L406 150H394Z","#b98427"); [P.c(x,y,3.5,"#8a5a1c") for x,y in [(352,114),(374,107),(426,107),(448,114)]]
    # arm and hand on the axe
    P.form("M512 262Q572 268 574 330L556 352L512 330Z","#7c3b25","M540 250H600V360H540Z",.3); P.form("M486 214Q500 196 524 204Q540 216 532 238Q512 252 492 240Z","#e8b38d","M514 200H550V250H514Z",.2); [P.ln(f"M{500+i*9} {206+i*2}l-4 22","#b97b58",2.5) for i in range(3)]
    # chopping block with split log
    P.form("M96 330H232V400H96Z","#7a5230","M176 320H240V400H176Z",.25); P.el(164,330,68,15,"#c99a62"); P.el(164,330,46,9,"none",'stroke="#a8763f" stroke-width="2.5"'); P.el(164,330,24,5,"none",'stroke="#a8763f" stroke-width="2.5"')
    P.form("M112 246Q140 236 156 250L150 330H104Z","#8a5a2c","M150 240H170V340H140Z",.2); P.p("M156 250L150 330H138L142 252Z","#e2b878"); P.form("M176 250Q200 238 222 254L228 324H182Z","#8a5a2c","M204 240H240V340H204Z",.25); P.p("M176 250L182 324H194L188 250Z","#e2b878")
    for x,y,a in [(140,222,20),(178,206,-30),(206,226,50),(120,232,-50)]: P.rect(x,y,13,5,"#e2b878",1,f'transform="rotate({a} {x} {y})"')
    P.save("jack")
def queen():
    P=Pic(); sky(P,(0,"#120d38"),(.6,"#3a2a7c"),(1,"#8a5aa8")); stars(P,70,5,220); glow(P,400,150,230,"#b99cff",.5)
    P.c(612,82,40,"#f7ebc4"); P.c(596,74,36,"#1d1650")
    c1,c2="#251c58","#1a1343"
    for x,w,h in [(40,64,220),(120,90,170),(620,84,180),(716,66,240)]:
        P.rect(x,340-h,w,h+60,c1); P.rect(x+w*.55,340-h,w*.45,h+60,c2); [P.rect(x+i*w/4.0,340-h-12,w/7,14,c1) for i in range(4)]; P.p(f"M{x-7} {340-h-10}L{x+w/2} {340-h-86}L{x+w+7} {340-h-10}Z","#4a2f7a"); P.p(f"M{x+w/2} {340-h-86}L{x+w+7} {340-h-10}H{x+w*.6}Z","#37215f"); P.rect(x+w*.36,340-h+30,w*.22,30,"#ffcf6b",8)
    P.rect(0,250,800,150,"#2a1f5f"); [P.rect(i*50,238,28,16,"#2a1f5f") for i in range(17)]
    # throne arch and lanterns
    P.p("M246 400V170Q250 40 400 28Q550 40 554 170V400Z","#33246e"); P.p("M270 400V176Q274 64 400 54Q526 64 530 176V400Z","#5a3aa0"); P.ln("M258 400V172Q262 52 400 41Q538 52 542 172V400","#e3b64f",5)
    for x in (188,612):
        P.ln(f"M{x} 96V150","#d9a441",3); glow(P,x,178,62,"#ffcf6b",.8); P.p(f"M{x-16} 158H{x+16}L{x+11} 200H{x-11}Z","#ffe6a3"); P.p(f"M{x-20} 158L{x} 142L{x+20} 158Z","#d9a441"); P.rect(x-13,199,26,6,"#d9a441",2)
    # hair behind
    P.form("M322 140Q318 60 400 56Q482 60 478 140Q486 220 514 262L286 262Q314 220 322 140Z","#241a35","M414 40H540V280H420Z",.35)
    # high collar
    P.form("M400 270L290 140Q262 190 300 262Q340 300 400 306Q460 300 500 262Q538 190 510 140Z","#e9dcff","M410 120H560V320H410Z",.25); [P.ln(f"M400 284L{x} {y}","#b79be0",2.5) for x,y in [(300,166),(292,204),(312,246),(500,166),(508,204),(488,246)]]
    # gown
    P.form("M196 400Q214 296 316 262Q360 288 400 288Q440 288 484 262Q586 296 604 400Z","#6a2d92","M420 240H620V400H436Z",.28); P.p("M352 280Q400 296 448 280L432 400H368Z","#f0c75e"); P.p("M364 286Q400 298 436 286L422 400H378Z","#8740b5")
    [P.p(f"M400 {y}l9 11l-9 11l-9 -11Z","#f0c75e") for y in (308,340,372)]
    for a in range(-4,5): P.ln(f"M{400+a*30} 300Q{400+a*46} 350 {400+a*58} 400","#4b1c6d",3,'opacity=".45"')
    P.p("M374 206H426V258Q400 280 374 258Z","#8a5638"); P.form("M356 250Q400 296 444 250L436 278Q400 306 364 278Z","#f0c75e","M404 240H460V310H404Z",.2); P.c(400,284,9,"#2fc6c0")
    face(P,400,152,48,"#a96a45","#241a35"); P.p("M384 184Q400 190 416 184Q412 199 400 200Q388 199 384 184Z","#b3344f")
    P.p("M350 146Q352 92 400 90Q448 92 450 146Q438 112 400 110Q362 112 350 146Z","#241a35"); [P.c(x,170,5,"#f0c75e") for x in (350,450)]
    # crown
    P.form("M346 108L334 44L366 74L382 26L400 66L418 26L434 74L466 44L454 108Q400 88 346 108Z","#f0c75e","M404 20H480V120H404Z",.2); [P.c(x,y,6,c) for x,y,c in [(334,42,"#fff3c9"),(382,24,"#fff3c9"),(418,24,"#fff3c9"),(466,42,"#fff3c9")]]; P.c(400,82,9,"#2fc6c0"); P.c(368,90,5,"#d6456b"); P.c(432,90,5,"#d6456b")
    # staff with a lantern of light
    P.rect(566,150,9,250,"#d9a441",4); P.rect(571,150,4,250,"#a87a26",2); glow(P,570,118,70,"#9ff2ea",.9); P.p("M570 84L594 118L570 152L546 118Z","#2fc6c0"); P.p("M570 84L594 118H570Z","#c9fff9"); P.ln("M540 136Q570 172 600 136","#f0c75e",6); P.form("M540 262Q556 250 580 260Q590 276 578 290Q554 296 540 282Z","#a96a45","M566 250H600V300H566Z",.2); P.p("M520 288Q548 268 578 288L590 330Q548 330 512 356Z","#7b38a8")
    P.save("queen")
def leonardo():
    P=Pic(); P.rect(0,0,800,400,P.grad((0,"#6d1f2d"),(1,"#8f3440")))
    [P.rect(i*40,0,18,400,"#61192a",0,'opacity=".45"') for i in range(21)]
    P.rect(0,300,800,100,"#4a2a1c"); P.rect(0,292,800,12,"#d9a441"); [P.rect(30+i*150,318,120,70,"none",4,'stroke="#6b4129" stroke-width="5"') for i in range(6)]
    # window with the tower
    P.rect(300,-10,200,240,"#d9a441",100); P.rect(312,2,176,216,P.grad((0,"#2b3a78"),(.6,"#c96b7a"),(1,"#ffc98a")),88)
    P.ln("M400 2V218M312 110H488","#d9a441",4)
    # frames and a flying machine sketch
    for x,y,w,h,c in [(48,40,120,90,"#efe0bd"),(632,40,120,90,"#efe0bd"),(196,60,74,92,"#2e5a52")] : P.rect(x-9,y-9,w+18,h+18,"#d9a441",4); P.rect(x-4,y-4,w+8,h+8,"#a87a26",2); P.rect(x,y,w,h,c)
    P.ln("M108 62V112M108 70Q70 62 58 92M108 70Q146 62 158 92M84 68L74 96M132 68L142 96M94 112H122","#7a5230",3); P.c(692,86,32,"none",'stroke="#7a5230" stroke-width="2.5"'); P.rect(666,60,52,52,"none",0,'stroke="#7a5230" stroke-width="2.5"'); P.ln("M692 62V96M668 74L716 74M692 96L676 112M692 96L708 112","#7a5230",3); P.c(692,64,6,"#7a5230")
    P.p("M196 152V116Q214 96 233 116T270 108V152Z","#1f4038"); P.c(250,84,9,"#f3d690");
    P.rect(516,18,96,150,"#d9a441",48); P.rect(524,26,80,134,P.grad((0,"#2b3a78"),(.6,"#c96b7a"),(1,"#ffc98a")),40); P.p("M564 40L568 76L575 104L588 144H576Q564 122 552 144H540L553 104L560 76Z","#2a1c3c"); P.rect(551,102,26,4,"#2a1c3c"); P.rect(557,76,14,3,"#2a1c3c"); [P.c(x,y,1.5,"#ffe6a3") for x,y in [(564,54),(564,88),(560,112),(568,112),(549,138),(579,138)]]; P.rect(524,144,80,16,"#2a1c3c",0,'opacity=".85"'); P.ln("M564 26V160M524 96H604","#d9a441",2.5)
    glow(P,400,40,300,"#ffdf9f",.35)
    # Mozart (left)
    P.form("M112 400Q116 300 180 282H258Q318 300 322 400Z","#b3202c","M232 270H330V400H240Z",.25); P.p("M196 284H242L236 400H202Z","#f4ead2"); P.p("M200 280Q219 300 238 280L246 318L228 306L236 340L219 322L202 340L210 306L192 318Z","#fff"); [P.c(188,y,4.5,"#e7bd55") for y in (324,348,372)]; [P.c(250,y,4.5,"#e7bd55") for y in (324,348,372)]
    P.rect(203,248,32,34,"#d99f7c"); face(P,219,212,34,"#f0c3a0","#8d8377"); P.form("M181 208Q172 150 219 148Q266 150 257 208Q250 178 219 180Q188 178 181 208Z","#f2efe9","M226 140H270V220H230Z",.12); [P.rect(k,y,17,12,"#f2efe9",6) for k in (171,250) for y in (204,217,230)]; [P.rect(k,y+8,17,3,"#cfc9bf",2) for k in (171,250) for y in (204,217,230)]
    # Shakespeare (right)
    P.form("M478 400Q482 300 544 282H620Q684 300 688 400Z","#2b2f45","M594 270H700V400H602Z",.35); [P.ln(f"M{x} 296V400","#4a5070",3) for x in (548,565,599,616)]; [P.c(582,y,4,"#d9a441") for y in (324,346,368)]
    P.form("M536 206Q524 176 546 164H618Q640 176 628 206L636 250H528Z","#4a2d1c","M596 150H650V260H596Z",.25); P.rect(566,248,32,30,"#d99f7c"); face(P,582,210,34,"#eebd98","#4a2d1c"); P.p("M560 236Q582 226 604 236Q594 232 582 233Q570 232 560 236Z","#4a2d1c"); P.p("M574 252H590L582 268Z","#4a2d1c")
    P.p("M546 200Q548 176 562 172Q552 186 552 206Z","#4a2d1c"); P.p("M618 200Q616 176 602 172Q612 186 612 206Z","#4a2d1c")
    [P.el(582+math.cos(a*math.pi/9)*42,278+math.sin(a*math.pi/9)*14,11,9,"#fff" if a%2 else "#e3e6f0") for a in range(18)]; P.el(582,274,30,8,"#dfe2ee")
    # Leonardo (centre)
    P.form("M252 400Q256 272 346 250H454Q544 272 548 400Z","#6b3d6e","M424 240H560V400H436Z",.28); P.p("M366 250H434L446 400H354Z","#8d5a90"); P.form("M288 292Q330 250 352 246L366 400H262Z","#c0883e","M330 240H370V400H336Z",.18); P.form("M512 292Q470 250 448 246L434 400H538Z","#c0883e","M430 240H560V400H430Z",.3)
    P.rect(376,214,48,40,"#cf9a77"); face(P,400,164,46,"#eec09b","#e6e1d8")
    P.form("M352 160Q348 250 372 300Q388 336 400 338Q412 336 428 300Q452 250 448 160Q444 188 426 194Q400 182 374 194Q356 188 352 160Z","#f1ede4","M412 150H460V350H406Z",.16); P.p("M374 200Q400 188 426 200Q416 214 400 213Q384 214 374 200Z","#7a2530"); P.p("M364 194Q388 176 400 190Q412 176 436 194Q418 202 400 197Q382 202 364 194Z","#fff"); [P.ln(f"M{x} 226Q{x+d} 262 {x+d*.4} 300","#c9c2b4",2.5) for x,d in [(376,4),(390,3),(410,-3),(424,-4)]]
    P.form("M336 150Q318 92 400 82Q482 92 464 150Q470 200 484 226Q456 220 452 150Q400 128 348 150Q344 220 316 226Q330 200 336 150Z","#e6e1d8","M414 80H500V240H420Z",.15)
    P.form("M322 124Q312 66 392 58Q490 58 482 122Q440 100 400 102Q354 102 322 124Z","#9b2f3f","M416 40H500V140H424Z",.25); P.p("M318 128Q400 94 486 126L482 112Q400 80 322 112Z","#74202e")
    # sketch board and quill
    P.g('transform="rotate(-8 300 330)"'); P.rect(228,290,132,96,"#6b4129",4); P.rect(236,297,116,82,"#f4e7c7"); P.ln("M294 306V362M294 316Q258 306 248 338M294 316Q330 306 340 338M272 312L262 346M316 312L326 346M280 362H308","#8a5a2c",3); P.close()
    P.form("M340 318Q360 308 372 324Q370 342 350 344Q334 338 340 318Z","#eec09b","M356 300H380V350H356Z",.15); P.ln("M462 346L500 268","#6b4129",3.5); P.p("M500 268Q520 220 552 208Q546 246 506 272Z","#fff"); P.ln("M502 268Q524 236 548 212","#c9c2b4",2.5); P.form("M444 338Q458 324 476 334Q482 350 466 360Q446 358 444 338Z","#eec09b","M462 320H490V370H462Z",.2)
    P.save("leonardo")
def america():
    P=Pic(); sky(P,(0,"#2c7fd0"),(.7,"#a9dcf5"),(1,"#f4f1dc")); [P.el(x,y,a,b,"#fff",'opacity=".85"') for x,y,a,b in [(110,70,60,15),(150,58,44,17),(660,92,66,15),(620,80,40,16),(720,46,40,10)]]
    whitehouse(P,400,318,1.42)
    P.rect(0,316,800,84,"#4f9e4a"); P.p("M300 400L372 318H428L500 400Z","#e7ddc6"); [P.c(x,322,r,"#2f7a3c") for x,r in [(20,24),(56,18),(110,22),(160,16),(640,16),(690,22),(742,18),(784,26)]]
    for x in (90,710): P.rect(x-3,150,6,180,"#e9e9ee"); P.c(x,148,6,"#f0c75e"); P.p(f"M{x+3} 156q22 -9 42 0t42 0v50q-22 9 -42 0t-42 0Z","#fff"); [P.p(f"M{x+3} {156+k*14.4}q22 -9 42 0t42 0v7.2q-22 9 -42 0t-42 0Z","#c22f3d") for k in range(4)]; P.p(f"M{x+3} 156q18 -7 36 -1v26q-18 -5 -36 0Z","#24407f")
    # coat
    P.form("M224 400Q236 286 326 262H474Q564 286 576 400Z","#22408c","M428 240H600V400H444Z",.3); P.p("M352 262H448L430 400H370Z","#fff"); [P.p(f"M{352+i*16+max(0,i-3)*0} 262h8L{370+i*10+5} 400H{370+i*10}Z","#d23645") for i in range(6)]
    P.form("M326 262H366L388 400H300Q296 320 326 262Z","#2f55b5","M360 250H400V400H372Z",.15); P.form("M474 262H434L412 400H500Q504 320 474 262Z","#2f55b5","M400 250H520V400H400Z",.3)
    def star(x,y,r,c="#fff"): P.p("M"+"L".join(f"{x+math.sin(k*math.pi/5)*(r if k%2==0 else r*.42):.1f} {y-math.cos(k*math.pi/5)*(r if k%2==0 else r*.42):.1f}" for k in range(10))+"Z",c)
    [star(x,y,9) for x,y in [(270,322),(262,366),(292,350),(530,322),(538,366),(508,350)]]
    [P.rect(x,y,46,9,"#e7bd55",4,f'transform="rotate({a} {x+23} {y+4})"') for x,y,a in [(284,270,-16),(470,270,16)]]; [P.ln(f"M{x+k*6} {y+k*s}v16","#e7bd55",3) for x,y,s in [(286,286,-1.6),(474,276,1.6)] for k in range(7)]
    P.rect(374,226,52,42,"#d49a74"); P.p("M360 262L400 286L440 262L448 246L400 262L352 246Z","#fff"); P.p("M400 270L372 254V290Z","#d23645"); P.p("M400 270L428 254V290Z","#b32634"); P.c(400,271,8,"#d23645")
    face(P,400,172,50,"#f0bd97","#5c3a22"); P.p("M349 150Q346 196 362 210L366 168Z","#5c3a22"); P.p("M451 150Q454 196 438 210L434 168Z","#4a2d1a"); P.p("M366 208Q400 220 434 208Q428 238 400 240Q372 238 366 208Z","#7a2530"); P.p("M371 211Q400 221 429 211L424 220Q400 228 376 220Z","#fff")
    # very tall hat
    P.form("M346 138L336 6Q400 -10 464 6L454 138Z","#fff","M416 -10H480V150H422Z",.16); [P.p(f"M{338+i*36.5} {4-3*math.sin((i+.5)/3.5*3.1)}h18l{-(i-1.5)*2.5:.1f} 134h-17Z","#d23645") for i in range(4)]; P.form("M344 108H456L454 140H346Z","#22408c","M418 100H470V146H420Z",.25); [star(x,124,9) for x in (366,400,434)]; P.form("M300 146Q400 112 500 146Q478 162 400 144Q322 162 300 146Z","#22408c","M410 110H510V170H410Z",.25)
    # wave
    P.form("M532 300Q590 270 606 196L640 204Q640 316 566 356Z","#22408c","M590 180H650V360H580Z",.25); P.rect(600,184,44,16,"#fff",5,'transform="rotate(8 622 192)"'); P.form("M604 184Q596 150 606 124L616 124L618 146L620 114L631 114L632 146L639 118L649 121L645 152L656 138L664 145Q654 176 642 188Z","#fff","M632 100H670V200H632Z",.12)
    P.save("mr-america")
def washington():
    P=Pic(); P.rect(0,0,800,400,P.grad((0,"#16352f"),(1,"#225047"))); [P.p(f"M{x} {y}l12 16l-12 16l-12 -16Z","#1b4038") for y in range(-10,400,54) for x in range((y//54%2)*30,830,60)]
    for x in (250,550): P.p(f"M{x} -10L{x-120} 330H{x+120}Z",P.grad((0,"#ffe9b0"),(1,"#ffe9b0")),'opacity=".10"')
    P.rect(0,344,800,56,"#4a2a1c"); P.rect(0,338,800,9,"#8a5a2c")
    P.rect(166,18,468,316,"#8a5f1d",8); P.rect(172,22,456,306,"#e3b64f",6); P.rect(186,36,428,278,"#a87a26",3); P.rect(196,46,408,258,P.grad((0,"#4a5a73"),(.6,"#a08a78"),(1,"#6d5a45")))
    for x,y in [(172,22),(628,22),(172,328),(628,328)]: P.c(x,y,20,"#e3b64f"); P.c(x,y,11,"#a87a26"); P.c(x,y,5,"#fff0c2")
    [P.c(x,y,5,"#f6d98a") for x in range(214,600,31) for y in (29,321)]; [P.c(x,y,5,"#f6d98a") for x in (179,621) for y in range(62,300,30)]
    i=P.id("w"); P.d.append(f'<clipPath id="{i}"><rect x="196" y="46" width="408" height="258"/></clipPath>'); P.g(f'clip-path="url(#{i})"')
    [P.el(x,y,a,b,"#c9b7a3",'opacity=".5"') for x,y,a,b in [(250,90,80,20),(540,76,90,22),(470,110,60,14)]]; P.p("M196 236Q300 200 400 226T604 212V304H196Z","#4d4a35")
    for x,sk,h,c in [(278,"#9c6443","#2b1d18","#2b3f6b"),(524,"#edbf9b","#7a4a26","#2b3f6b")]:
        P.form(f"M{x-64} 310Q{x-60} 236 {x-30} 224H{x+30}Q{x+60} 236 {x+64} 310Z",c,f"M{x+12} 200H{x+90}V320H{x+16}Z",.3); P.p(f"M{x-14} 224H{x+14}L{x+8} 310H{x-8}Z","#efe3c8"); P.rect(x-12,196,24,32,sk); face(P,x,166,28,sk,h)
        P.p(f"M{x-31} 164Q{x-34} 128 {x} 126Q{x+34} 128 {x+31} 164Q{x+22} 142 {x} 142Q{x-22} 142 {x-31} 164Z",h); P.form(f"M{x-52} 142Q{x-30} 98 {x} 104Q{x+30} 98 {x+52} 142Q{x} 122 {x-52} 142Z","#1d2233",f"M{x+6} 90H{x+60}V150H{x+6}Z",.4); P.ln(f"M{x-50} 141Q{x} 121 {x+50} 141","#e3b64f",3)
    x=400; P.form("M276 330Q282 230 350 212H450Q518 230 524 330Z","#22356b","M422 200H530V330H430Z",.3); P.form("M352 212L336 330H378L392 222Z","#e8c98a","M366 200H400V330H372Z",.12); P.form("M448 212L464 330H422L408 222Z","#e8c98a","M400 200H480V330H400Z",.25); P.rect(388,216,24,110,"#f7f0dc"); P.p("M378 206H422L416 246L400 262L384 246Z","#fff"); [P.c(k,y,4,"#e3b64f") for k in (352,448) for y in (250,274,298)]; [P.p(f"M{a} 214q-20 6 -26 26l30 -6Z","#e3b64f") for a in (330,)]; P.p("M470 214q20 6 26 26l-30 -6Z","#e3b64f")
    P.rect(380,182,40,32,"#d99f7c"); face(P,400,140,42,"#f2c5a3","#b9b4aa"); P.form("M356 146Q344 84 400 80Q456 84 444 146Q438 108 400 106Q362 108 356 146Z","#f2efe9","M410 70H460V160H414Z",.12); [P.form(f"M{k} 126Q{k-8} 150 {k} 176Q{k+14} 182 {k+16} 160V126Z","#f2efe9",f"M{k+8} 120H{k+30}V190H{k+8}Z",.12) for k in (344,440)]
    P.close()
    # his hand reaches out past the frame
    P.form("M500 268Q556 262 596 300L580 330Q540 306 492 326Z","#22356b","M540 260H620V340H540Z",.25); P.p("M584 292L606 312L590 338L568 322Z","#fff"); P.form("M598 306Q626 292 652 300L672 312L650 314L668 326L646 326L658 340L634 336Q612 346 592 330Z","#f2c5a3","M628 316H690V350H610Z",.2)
    # a family looking up
    for x,y,s,c in [(96,300,1.15,"#0c1f1b"),(150,328,.72,"#0c1f1b"),(710,304,1.1,"#0c1f1b"),(660,336,.66,"#0c1f1b")]:
        P.c(x,y,20*s,c); P.p(f"M{x-34*s} 404Q{x-34*s} {y+24*s} {x} {y+22*s}Q{x+34*s} {y+24*s} {x+34*s} 404Z",c)
    P.ln("M682 372L664 344","#0c1f1b",9); P.save("washington")
def captain():
    P=Pic(); sky(P,(0,"#1b3a5c"),(.45,"#d9674f"),(.75,"#ffc26b"),(1,"#ffe3a0")); P.c(250,214,52,"#fff1c4"); glow(P,250,214,190,"#ffe3a0",.7)
    P.rect(0,262,800,140,P.grad((0,"#2b7f8c"),(1,"#0f3f50"))); [P.rect(x,y,w,3,"#ffd98f",2,'opacity=".75"') for x,y,w in [(200,272,100),(222,284,64),(190,298,120),(236,312,40),(30,290,60),(690,280,70),(640,300,50)]]
    # ship
    P.form("M548 262H760Q748 312 712 318H594Q560 306 548 262Z","#4a2a1c","M660 250H780V330H670Z",.3); P.rect(552,262,206,8,"#d9a441"); [P.rect(x,282,12,12,"#1d0f0a",2) for x in (590,620,650,680,710)]
    for x,h in [(606,196),(664,226),(716,170)]: P.rect(x-3,264-h,6,h,"#3a2014"); P.form(f"M{x-34} {264-h*.9}Q{x+14} {264-h*.72} {x-30} {264-h*.5}H{x+32}Q{x+50} {264-h*.72} {x+32} {264-h*.9}Z","#f1e1c0",f"M{x+12} 0H{x+70}V270H{x+12}Z",.15); P.form(f"M{x-38} {264-h*.46}Q{x+14} {264-h*.28} {x-34} {264-h*.1}H{x+36}Q{x+54} {264-h*.28} {x+36} {264-h*.46}Z","#f1e1c0",f"M{x+12} 0H{x+70}V270H{x+12}Z",.15)
    P.p("M664 38l36 -8l-8 12l8 12Z","#8c1f2b")
    [P.p(f"M{x} {y}q10 -11 20 0q10 -11 20 0q-10 -4 -20 6q-10 -10 -20 -6Z","#1b2a3c") for x,y in [(90,90),(140,66),(60,130)]]
    P.rect(0,356,800,44,"#6b4129"); [P.rect(i*66,356,3,44,"#4a2a1c") for i in range(13)]; P.rect(0,354,800,5,"#8a5a34"); [(P.form(f"M{x} 300H{x+34}V400H{x}Z","#5b3620",f"M{x+20} 290H{x+40}V400H{x+20}Z",.3),P.el(x+17,300,17,6,"#8a5a34"),[P.rect(x-3,y,40,7,"#d8bd8a",3) for y in (322,332)]) for x in (60,742)]
    # crewmate
    P.form("M146 400Q148 312 196 298H262Q312 312 316 400Z","#e8dcc2","M240 290H330V400H246Z",.22); [P.rect(150,y,164,9,"#24407f",0,'opacity=".8"') for y in (326,350,374)]; P.rect(214,268,30,34,"#7c4a30"); face(P,229,234,32,"#9c6443","#1d120c"); P.form("M195 226Q194 186 229 184Q264 186 263 226Q229 208 195 226Z","#c22f3d","M236 180H270V230H238Z",.25); P.p("M262 214q22 2 28 18q-18 -2 -26 -4q8 10 8 20q-14 -10 -16 -28Z","#a32632"); [P.c(x,y,2.5,"#fff") for x,y in [(212,200),(228,194),(246,202)]]; P.c(196,248,5,"none",'stroke="#e7bd55" stroke-width="3"')
    # captain
    P.form("M252 400Q254 280 334 254H466Q546 280 548 400Z","#17505c","M430 240H560V400H440Z",.32); P.p("M362 254H438L428 400H372Z","#efe3c8"); P.form("M334 254H372L386 400H314Q306 310 334 254Z","#1f6b78","M366 250H400V400H372Z",.15); P.form("M466 254H428L414 400H486Q494 310 466 254Z","#1f6b78","M400 250H520V400H400Z",.3); [P.c(x,y,5.5,"#e7bd55") for x in (330,470) for y in (300,330,360)]; P.ln("M334 256Q322 300 316 400M466 256Q478 300 484 400","#e7bd55",4); P.form("M296 332H504V356H296Z","#6b3a1e","M420 320H520V360H420Z",.3); P.rect(384,326,34,36,"#e7bd55",4); P.rect(392,334,18,20,"#6b3a1e",2)
    P.ln("M352 262L470 400","#6b3a1e",14); P.rect(374,212,52,46,"#c48a65"); face(P,400,158,48,"#e0a57e","#1d1512")
    P.form("M350 150Q340 214 356 236Q352 262 374 262Q384 290 400 282Q416 290 426 262Q448 262 444 236Q460 214 450 150Q446 180 428 184Q400 170 372 184Q354 180 350 150Z","#231814","M410 140H470V300H410Z",.35); P.p("M374 192Q400 180 426 192Q418 212 400 212Q382 212 374 192Z","#7a2530"); P.p("M379 194Q400 185 421 194L416 201Q400 194 384 201Z","#fff"); P.rect(407,192,8,8,"#e7bd55",2); P.p("M360 184Q386 164 400 180Q414 164 440 184Q420 194 400 187Q380 194 360 184Z","#3a2a22"); P.ln("M364 214q8 14 2 28M436 214q-8 14 -2 28M386 232q4 14 0 30M414 232q-4 14 0 30","#4a372c",3); P.c(346,176,6,"none",'stroke="#e7bd55" stroke-width="3.5"')
    P.p("M440 126L452 166L470 122Z","#1d1512",'opacity="0"')
    P.form("M296 128Q330 116 344 60Q372 34 400 40Q428 34 456 60Q470 116 504 128Q476 144 400 112Q324 144 296 128Z","#1a2230","M414 20H520V150H420Z",.35); P.ln("M298 128Q330 120 346 74Q400 106 454 74Q470 120 502 128","#e7bd55",5); P.c(400,76,11,"#e7bd55"); P.p("M400 67l3.4 6 6.6 1.4-4.6 5 .8 6.8-6.2-2.9-6.2 2.9.8-6.8-4.6-5 6.6-1.4Z","#1a2230"); P.p("M452 66Q500 20 540 34Q520 40 526 52Q500 50 504 64Q480 62 460 84Z","#d9493a"); P.ln("M456 74Q494 40 532 36","#a32a22",2.5)
    # spyglass
    P.form("M516 296Q560 292 584 256L608 276Q592 338 532 348Z","#17505c","M560 240H620V350H560Z",.3); P.p("M578 252L594 236L618 262L602 280Z","#efe3c8"); P.g('transform="rotate(-28 604 236)"'); P.rect(560,222,62,24,"#8a5a1c",4); P.rect(616,219,34,30,"#e7bd55",4); P.rect(646,215,18,38,"#b98427",4); P.rect(560,236,104,8,"#000",0,'opacity=".18"'); P.close(); P.form("M586 226Q604 216 620 230Q624 250 606 258Q586 254 586 226Z","#e0a57e","M606 210H640V270H606Z",.2)
    P.save("captain")
def fathom():
    P=Pic(); P.rect(0,0,800,400,P.grad((0,"#0b2233"),(1,"#12384a")))
    # porthole to the deep
    P.c(400,170,196,"#1c4a5c"); P.c(400,170,180,"#0c2f3f"); P.c(400,170,168,P.rad((0,"#1fa3b8",1),(.6,"#0c5a78",1),(1,"#062a44",1)))
    i=P.id("w"); P.d.append(f'<clipPath id="{i}"><circle cx="400" cy="170" r="168"/></clipPath>'); P.g(f'clip-path="url(#{i})"'); [P.p(f"M{x} -10L{x-70} 360H{x+10}Z","#bff6ff",'opacity=".08"') for x in (330,410,500)]; P.p("M230 340Q290 280 340 312T460 300T570 340Z","#07304a")
    for x,y,s in [(272,120,1),(536,96,.8),(520,210,.6)]:
        glow(P,x,y,46*s,"#8ff5ff",.6); P.p(f"M{x-22*s} {y}Q{x-22*s} {y-28*s} {x} {y-28*s}Q{x+22*s} {y-28*s} {x+22*s} {y}Q{x} {y+9*s} {x-22*s} {y}Z","#c4fbff",'opacity=".9"'); [P.ln(f"M{x+k*s} {y+2}q{6*s} {14*s} 0 {28*s}t0 {24*s}","#9df0f7",2*s,'opacity=".8"') for k in (-12,-4,4,12)]
    R=random.Random(6); [P.c(R.uniform(240,560),R.uniform(10,320),R.uniform(1.5,4),"#d6fbff",'opacity=".6"') for _ in range(26)]; P.close()
    [P.c(400+math.cos(k*math.pi/8)*188,170+math.sin(k*math.pi/8)*188,5.5,"#4f8b9c") for k in range(16)]
    # console and pipes
    [P.rect(x,0,22,400,"#17465a") or P.rect(x+12,0,10,400,"#0f3445") for x in (30,64,716,750)]; [P.rect(x-4,y,30,12,"#2b6a80",3) for x in (30,64,716,750) for y in (60,220)]
    P.form("M0 336H800V400H0Z","#1c4e62","M400 330H800V400H400Z",.2); P.rect(0,332,800,7,"#3a8399"); [P.rect(30+k*34,354,18,8,c,3) for k,c in enumerate(["#ffb14a","#5de0c8","#5de0c8","#e2574c"])]; [P.rect(640+k*34,354,18,8,c,3) for k,c in enumerate(["#5de0c8","#ffb14a","#5de0c8","#5de0c8"])]
    # engineer
    P.form("M96 400Q98 306 152 290H216Q268 306 272 400Z","#e07a28","M196 280H290V400H204Z",.25); P.p("M168 290H200L194 330H174Z","#1d3040"); P.rect(110,344,34,20,"#fff",3); P.ln("M116 354H138","#e07a28",4); P.rect(170,262,28,32,"#c98a63"); face(P,184,228,32,"#e3aa82","#3a2416"); P.form("M150 224Q146 178 184 176Q222 178 218 224Q210 200 184 200Q158 200 150 224Z","#4b2c1b","M190 170H230V230H194Z",.25); P.c(218,190,14,"#4b2c1b"); P.ln("M152 220q32 -10 64 0","#1d3040",3); [P.c(k,226,11,"none",'stroke="#1d3040" stroke-width="3.5"') for k in (171,197)]
    P.g('transform="rotate(-10 244 350)"'); P.rect(212,322,76,54,"#0b1c28",6); P.rect(218,328,64,42,"#2fc6c0",3); P.ln("M224 356l12 -14l10 8l14 -16l14 12","#eaffff",3); P.close(); P.form("M206 352Q222 342 236 354Q236 370 220 372Q204 368 206 352Z","#e3aa82","M222 340H240V380H222Z",.15)
    # robot body
    wh,sh,dk,te="#f0f5f6","#b9ccd3","#24404e","#2fc6c0"
    P.rect(372,226,56,44,dk,8); [P.rect(376,y,48,5,"#3f6273",2) for y in (236,248,260)]
    P.form("M300 400L292 312Q296 262 352 258H448Q504 262 508 312L500 400Z",wh,"M426 240H530V400H440Z",.18); P.p("M344 280H456L440 330H360Z",dk); P.c(400,305,17,"#0b1c28"); glow(P,400,305,40,"#5df0e4",.9); P.c(400,305,10,"#d6fffb"); P.rect(330,344,140,6,sh,3); P.rect(346,362,108,6,sh,3); P.p("M300 384H500V400H299Z",te)
    # shoulders and left arm down
    P.c(288,304,31,dk); P.form("M258 302A30 30 0 0 1 318 302L310 326H266Z",wh,"M296 270H330V330H296Z",.15); P.form("M264 330H308L302 400H262Z",wh,"M288 320H320V400H288Z",.18); P.rect(262,346,44,8,te,3)
    # raised arm, open hand
    P.c(512,304,31,dk); P.form("M482 302A30 30 0 0 1 542 302L534 330H490Z",wh,"M514 270H550V340H514Z",.2)
    P.g('transform="rotate(-42 530 316)"'); P.form("M508 316H550V396H508Z",wh,"M532 300H560V400H532Z",.2); P.close(); P.c(586,362,18,dk); P.c(586,362,9,te)
    P.g('transform="rotate(14 596 350)"'); P.form("M574 262H612L608 348H580Z",wh,"M596 250H620V350H596Z",.2); P.rect(576,316,34,8,te,3); P.rect(580,246,28,18,dk,5); P.rect(572,204,42,44,wh,10); P.rect(594,204,20,44,sh,8,'opacity=".6"')
    for k,(x,l) in enumerate([(572,30),(583,40),(594,42),(605,34)]): P.rect(x,206-l,9,l+4,wh if k<2 else sh,4); P.rect(x,206-l*.5,9,3,dk)
    P.g('transform="rotate(-52 574 236)"'); P.rect(566,206,10,34,wh,5); P.rect(566,222,10,3,dk); P.close(); P.close()
    # head
    P.rect(322,142,20,46,dk,8); P.rect(458,142,20,46,dk,8); P.rect(326,150,9,30,te,4); P.rect(465,150,9,30,te,4)
    P.form("M334 150Q334 74 400 72Q466 74 466 150V182Q464 232 400 236Q336 232 334 182Z",wh,"M424 60H480V250H432Z",.18); P.form("M346 146Q348 108 400 106Q452 108 454 146V176Q450 208 400 210Q350 208 346 176Z","#0a1a26","M400 100L470 100V220L430 220Z",.4,"#1a4a60")
    for x in (374,426): glow(P,x,154,30,"#5df0e4",.9); P.rect(x-9,140,18,28,"#b8fff8",9)
    P.ln("M380 186Q400 198 420 186","#5df0e4",5); P.p("M356 128Q372 114 396 112Q372 124 364 142Z","#fff",'opacity=".35"'); P.rect(394,52,12,24,dk,4); glow(P,400,48,24,"#ffb14a",.9); P.c(400,48,7,"#ffd98f")
    P.save("fathom")
if __name__=="__main__":
    import sys, ent_events, ent_more
    A={f.__name__:f for f in (jack,queen,leonardo,america,washington,captain,fathom)}; A.update(ent_events.ALL); A.update(ent_more.ALL)
    [A[k]() for k in (sys.argv[1:] or A)]
