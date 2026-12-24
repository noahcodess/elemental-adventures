"""More pictures for entertainment.js: the everyday parade, the land events, and the BETA meeting spots. Registered from ent_art.py."""
import math, random
from ent_art import Pic, sky, glow, stars, pine, confetti, crowd, face, W, H
from ent_events import star, wheels, bunting, clouds, firework
def beam(P,x,y,x2,y2,w,c,o=.3):
    P.p(f"M{x-2} {y}L{x2-w} {y2}H{x2+w}L{x+2} {y}Z",c,f'opacity="{o}"')
def flame(P,x,y,h,w,seed=1):
    R=random.Random(seed); t=R.uniform(-.2,.2)*w
    for k,c in ((1,"#e8391c"),(.72,"#ff8a1f"),(.42,"#ffe08a")):
        a=w*k; b=h*k; P.p(f"M{x-a/2:.1f} {y:.1f}Q{x-a*.72:.1f} {y-b*.45:.1f} {x-a*.12+t*k:.1f} {y-b*.62:.1f}Q{x-a*.02+t*k:.1f} {y-b*.8:.1f} {x+t*k:.1f} {y-b:.1f}Q{x+a*.34:.1f} {y-b*.6:.1f} {x+a*.46:.1f} {y-b*.4:.1f}Q{x+a*.62:.1f} {y-b*.1:.1f} {x+a/2:.1f} {y:.1f}Z",c)
def body(P,x,y,s,coat,skin,legs="#23203a",hair="#2a1a14",arms=((-1,-.4),(1,.5)),skirt=None):
    """A small full figure. y is the ground, s the height of the head times four, arms are (side, how high)."""
    if skirt: P.form(f"M{x-s*.22} {y-s*2.1}H{x+s*.22}L{x+s*.72} {y-s*.12}Q{x} {y+s*.06} {x-s*.72} {y-s*.12}Z",skirt,f"M{x+s*.12} {y-s*3}H{x+s}V{y+s}H{x+s*.2}Z",.2)
    else: P.ln(f"M{x-s*.17} {y-s*1.7}L{x-s*.24} {y-s*.06}M{x+s*.17} {y-s*1.7}L{x+s*.26} {y-s*.06}",legs,s*.3)
    for d,h in arms: P.ln(f"M{x+d*s*.3} {y-s*2.7}L{x+d*s*.75} {y-s*(2.5+h*.6)}L{x+d*s*.95} {y-s*(2.4+h*1.35)}",coat,s*.24); P.c(x+d*s*.97,y-s*(2.45+h*1.4),s*.14,skin)
    P.form(f"M{x-s*.44} {y-s*2.75}Q{x} {y-s*3.02} {x+s*.44} {y-s*2.75}L{x+s*.34} {y-s*1.6}H{x-s*.34}Z",coat,f"M{x+s*.1} {y-s*4}H{x+s}V{y}H{x+s*.14}Z",.2)
    P.rect(x-s*.12,y-s*3.06,s*.24,s*.3,skin); P.c(x,y-s*3.36,s*.42,skin); P.p(f"M{x-s*.45} {y-s*3.36}Q{x-s*.46} {y-s*3.88} {x} {y-s*3.88}Q{x+s*.46} {y-s*3.88} {x+s*.45} {y-s*3.36}Q{x} {y-s*3.72} {x-s*.45} {y-s*3.36}Z",hair)
    for k in (-1,1): P.c(x+k*s*.15,y-s*3.36,s*.055,"#1c1420")
    P.ln(f"M{x-s*.14} {y-s*3.2}q{s*.14} {s*.1} {s*.28} 0","#7a2530",s*.06)
# ───────────────────────── Lands
def elements():
    P=Pic(); sky(P,(0,"#3a2f7d"),(.5,"#c65a7c"),(.8,"#ffa45c"),(1,"#ffdc9a")); stars(P,26,5,90); glow(P,560,236,230,"#ffe9a8",.85)
    P.p("M0 246Q120 206 260 240T540 230T800 238V400H0Z","#5a5a86"); [pine(P,x,262,h,"#3b4c6e","#30405f") for x,h in ((20,70),(58,92),(96,64),(760,84),(720,62))]
    P.rect(0,300,800,100,"#8d7fa6"); P.p("M0 322Q400 304 800 322V400H0Z","#a795b8"); [glow(P,x,342,120,c,.55) for x,c in ((146,"#b8ff9a"),(406,"#8fdcff"),(670,"#ffb05e"))]
    # Element Earth: a walking forest
    P.p("M24 366Q20 318 60 316H236Q272 318 268 366Z","#5b3b22"); P.p("M24 340"+"".join("q10 -18 20 0" for _ in range(12))+"V352H24Z","#4f9e4a"); wheels(P,(74,218),370)
    P.form("M112 318Q124 262 104 214L92 180L112 194L120 160L134 198L146 150L158 198L176 168L172 214Q160 262 182 318Z","#8a5a34","M146 120H220V330H150Z",.22); [P.el(x,y,a,b,c) for x,y,a,b,c in ((92,150,44,30,"#2f8a4a"),(190,148,42,30,"#2f8a4a"),(142,118,58,38,"#3fa35a"),(118,104,24,14,"#63c07a"))]
    for k in (-1,1): P.el(138+k*13,236,6,8,"#fff3c9"); P.c(138+k*13,237,3.4,"#2a1a10")
    P.ln("M122 260Q138 276 154 260","#3b2414",5); [P.c(x,y,5,"#ffd75e") for x,y in ((78,146),(120,96),(168,122),(204,150))]
    # Element Water: the clipper
    P.p("M296 366Q290 324 326 322H486Q520 324 516 366Z","#1d5fa8"); P.p("M296 344"+"".join("q9 -14 18 0t18 0" for _ in range(6))+"V366H296Z","#5fc0ee"); wheels(P,(340,474),370,12)
    P.form("M318 288H500L478 330H342Z","#7a4522","M420 270H520V340H424Z",.22); P.rect(314,280,192,10,"#e7bd55",3); P.ln("M368 284V120M440 284V104M500 284L540 250","#5b3620",6)
    for x,t,w in ((368,130,34),(440,114,40)):
        for k in range(3): y=t+k*50; ww=w+k*5; P.form(f"M{x-ww} {y}H{x+ww}Q{x+ww+12} {y+22} {x+ww} {y+42}H{x-ww}Q{x-ww+12} {y+22} {x-ww} {y}Z","#fffaf0",f"M{x+6} {y-4}H{x+80}V{y+50}H{x+8}Z",.12)
    P.p("M440 104q14 -7 28 0v16q-14 -6 -28 0Z","#1d8fd0"); [P.ln(f"M{530+i*4} {262-i*3}Q{556+i*12} {214-i*10} {584+i*17} {268+i*12}","#fff",3,'opacity=".8"') for i in range(4)]
    # Element Fire: the dragon
    P.p("M556 366Q550 330 588 328H752Q786 330 782 366Z","#6d1a10"); [flame(P,578+i*24,366,26+6*(i%2),20,i) for i in range(9)]; wheels(P,(604,734),370,12)
    P.form("M596 328Q592 262 652 250Q704 244 706 206Q704 184 684 180L640 190Q628 190 630 176L662 152Q700 134 728 160Q754 190 742 240Q732 276 746 328Z","#c22f1d","M700 120H790V340H706Z",.22); P.p("M640 330Q640 292 676 280Q720 266 726 214Q740 262 712 300L716 330Z","#ff9f3c")
    P.p("M660 252Q612 176 588 176Q604 196 600 212Q584 206 572 212Q592 226 594 244Q580 244 574 252Q612 262 634 274Z","#8c1f14"); P.p("M694 150L704 112L716 150ZM722 160L744 126L740 172Z","#ffe0a0"); P.c(690,164,6,"#ffe98a"); P.el(690,164,2,5,"#1c1420"); [P.c(626-i*20,170-i*7,10+i*5,"#fff",f'opacity="{.8-i*.15:.2f}"') for i in range(4)]
    bunting(P,4,["#2f8a4a","#1d8fd0","#e2574c","#ffd75e"],20,4,18); confetti(P,46,["#3fa35a","#4fb6ff","#ff8a1f","#ffd75e"],15,20,130); crowd(P,396,"#2a2450",6,.45,.85); P.save("elements")
def raid():
    P=Pic(); sky(P,(0,"#12384c"),(.55,"#3d7f86"),(1,"#ffb872")); glow(P,560,226,220,"#ffd08a",.8); clouds(P,[]); P.p("M0 232Q80 180 170 214T330 236V260H0Z","#1f4f56"); P.rect(0,250,800,150,P.grad((0,"#2f8790"),(1,"#0d3a48")))
    def ship(x,y,s,hull,sail,flag,d):
        X=lambda v:x+v*s*d; Y=lambda v:y-v*s
        for m,h,w in ((-46,190,36),(16,226,46),(72,170,32)):
            P.ln(f"M{X(m):.0f} {Y(30):.0f}V{Y(h):.0f}","#3b2414",6*s)
            for k in range(3): yy=h-14-k*48; ww=w+k*6; P.form(f"M{X(m-ww):.0f} {Y(yy):.0f}H{X(m+ww):.0f}Q{X(m+ww+14):.0f} {Y(yy-20):.0f} {X(m+ww):.0f} {Y(yy-40):.0f}H{X(m-ww):.0f}Q{X(m-ww+14):.0f} {Y(yy-20):.0f} {X(m-ww):.0f} {Y(yy):.0f}Z",sail,f"M{x+m*s*d+8:.0f} 0H800V400H{x+m*s*d+8:.0f}Z",.16)
        P.p(f"M{X(16):.0f} {Y(248):.0f}h{40*s*d:.0f}l{-9*s*d:.0f} {11*s:.0f}l{9*s*d:.0f} {11*s:.0f}h{-40*s*d:.0f}Z",flag)
        P.form(f"M{X(-104):.0f} {Y(74):.0f}L{X(-70):.0f} {Y(74):.0f}L{X(-64):.0f} {Y(46):.0f}H{X(86):.0f}L{X(150):.0f} {Y(62):.0f}Q{X(116):.0f} {Y(2):.0f} {X(84):.0f} {Y(-10):.0f}H{X(-72):.0f}Q{X(-98):.0f} {Y(16):.0f} {X(-104):.0f} {Y(74):.0f}Z",hull,f"M0 {Y(18):.0f}H800V400H0Z",.24); P.ln(f"M{X(-98):.0f} {Y(38):.0f}L{X(-62):.0f} {Y(34):.0f}H{X(104):.0f}","#e7bd55",4*s)
        for k in range(5): P.rect(X(-54+k*29)-6*s,Y(26),12*s,12*s,"#1c1014",2); P.rect(X(-54+k*29)-3*s,Y(23),6*s,6*s,"#ffb93c",1)
    ship(196,306,1.12,"#5b2f1a","#2a2334","#c22f3d",1); ship(632,300,1.0,"#2f4c5c","#f1e4c6","#e7bd55",-1)
    for x,y,r in ((372,268,30),(402,254,22),(350,252,18),(470,270,20),(448,258,16)): P.c(x,y,r,"#fff",'opacity=".78"')
    P.p("M388 270l-14 -18l20 6l4 -22l12 20l20 -10l-10 20l20 10l-24 4l-2 20l-14 -16l-18 12Z","#ffb93c"); P.c(404,262,8,"#fff3c9"); P.c(436,242,7,"#1c1420"); P.ln("M426 240Q400 236 380 246","#fff",2,'opacity=".6"')
    P.ln("M222 78Q316 118 330 178","#e7d3a4",3); P.c(330,166,8,"#c98a63"); P.ln("M330 176L340 204M340 204L326 226M340 204L354 224M331 180L320 166M332 182L352 176","#7a1f2b",7); P.ln("M352 176L376 160","#dfe6ee",3.5)   # the swing across
    for i in range(7): x=420+i*20; P.ln(f"M{x} 318Q{x-14+i*4} {270-abs(3-i)*-8} {x-26+i*9} {300-(3-abs(3-i))*16}","#d9f6ff",5,'opacity=".85"')
    P.el(484,322,96,12,"#d9f6ff",'opacity=".7"'); [P.ln(f"M{x} {y}q14 -8 28 0t28 0",f"#7fcfd6",3,'opacity=".6"') for x,y in ((40,342),(230,352),(560,344),(690,356),(360,346))]
    P.rect(0,366,800,34,"#4a2c18"); [P.rect(x,366,3,34,"#2f1a0e") for x in range(20,800,58)]; [P.rect(x,330,12,44,"#5f3a20",3) for x in range(30,800,148)]; P.ln("M36 338Q110 356 184 338T332 338T480 338T628 338T776 338","#d9c08a",5); crowd(P,392,"#140d18",9,.5,.8); P.save("raid")
def lumberjack():
    P=Pic(); sky(P,(0,"#5aa7d6"),(.6,"#cfe9ef"),(1,"#ffe9c2")); P.p("M0 220L90 130L170 200L280 100L400 214L520 116L640 206L740 140L800 190V400H0Z","#7fa9b8"); P.p("M280 100L312 130L290 136L300 154L262 138L248 132Z","#fff")
    for i,(x,h) in enumerate(((26,170),(84,210),(150,150),(214,190),(590,150),(646,200),(712,170),(776,216))): pine(P,x,300,h,"#2f6b4c","#255a40")
    P.rect(0,292,800,108,"#c79a62"); P.p("M0 306Q400 290 800 306V330H0Z","#d8b07a")
    # two climbing poles
    for x,y,c,sk in ((96,150,"#2f6fc9","#c98a63"),(706,196,"#2f9a5c","#eebd98")):
        P.rect(x-9,20,18,300,"#9a6a3c"); P.rect(x+2,20,7,300,"#12082a",0,'opacity=".2"'); P.c(x,20,13,"#ffd75e"); [P.rect(x-9,yy,18,4,"#7a4f2a") for yy in range(50,310,38)]
        d=1; P.ln(f"M{x+d*30} {y+18}L{x+d*6} {y-4}M{x+d*30} {y+24}L{x+d*4} {y+34}",c,10); P.rect(x+d*32-14,y+10,28,44,c,9); P.c(x+d*30,y-4,13,sk); P.p(f"M{x+d*30-14} {y-6}q14 -20 28 0Z","#c22f3d"); P.ln(f"M{x+d*28} {y+54}L{x+d*8} {y+66}M{x+d*36} {y+54}L{x+d*12} {y+92}","#2f3f63",11)
    # axe target
    P.ln("M584 330L560 214M640 330L664 214","#7a4f2a",9); [P.c(612,212,r,c) for r,c in ((58,"#7a4f2a"),(52,"#f3dcb0"),(40,"#c22f3d"),(27,"#f3dcb0"),(13,"#c22f3d"))]; P.ln("M612 210L562 172","#8a5a34",7); P.p("M600 186L626 204L612 224Q592 218 588 202Z","#cfd8e2")
    # log rolling pool
    P.p("M196 392Q176 344 236 336H532Q592 344 572 392Z","#8a5a34"); P.el(384,350,176,26,"#2f94b8"); P.el(384,346,170,20,"#5fc0dc"); P.rect(248,322,272,40,"#a8713c",20); P.el(502,342,17,20,"#e7c08a"); P.el(502,342,9,11,"none",'stroke="#a8713c" stroke-width="3"'); [P.ln(f"M{x} {y}h{l}","#7a4f2a",3) for x,y,l in ((272,334,50),(350,340,64),(300,350,40),(430,332,38))]
    [P.ln(f"M{x} 366q-8 -22 {d} -30","#e6fbff",5) for x,d in ((262,-22),(286,-10),(476,14),(506,24))]
    body(P,322,324,29,"#c22f3d","#eebd98","#2f3f63","#7a3f1c",((-1,.55),(1,.15))); P.p("M308 234Q308 256 322 258Q336 256 336 234Q322 242 308 234Z","#7a3f1c"); P.rect(309,212,27,9,"#1f5a3a",4); P.ln("M312 240V276M332 240V276","#2f3f63",5)
    body(P,444,324,28,"#e0a02a","#9c6443","#3a2a44","#1c1014",((-1,.1),(1,.7))); P.ln("M434 244V278M454 244V278","#3a2a44",5)
    bunting(P,6,["#c22f3d","#fff3dc","#1f5a3a"],26,4,20); crowd(P,398,"#33203a",11,.5,.78); P.save("lumberjack")
def firewalk():
    P=Pic(); sky(P,(0,"#12060c"),(.6,"#4a120c"),(1,"#a3330f")); glow(P,400,250,330,"#ff6a1f",.55); R=random.Random(4)
    for side in (0,1):   # leaning, burned-out street
        for x,w,h in ((0,96,300),(86,78,238),(158,64,186),(216,52,146)):
            X=lambda v:800-v if side else v
            t=318-h; P.p(f"M{X(x)} 340V{t}L{X(x+w*.3)} {t-16}L{X(x+w*.46)} {t+4}L{X(x+w*.7)} {t-10}L{X(x+w)} {t+12}V340Z",["#1d0b10","#28100f"][(x//10)%2])
            for k in range(2):
                for yy in range(int(t)+34,300,44): a=R.random(); P.rect(min(X(x+w*(.2+.42*k)),X(x+w*(.2+.42*k)+w*.2)),yy,w*.2,22,"#ff8a1f" if a>.55 else "#3a1614",2)
    P.p("M330 150H470V330H330Z","#1a090d"); P.p("M352 150V84H384V150M416 150V60H452V150","#1a090d"); [P.c(434+i*10,50-i*14,14+i*7,"#5a2a24",f'opacity="{.7-i*.14:.2f}"') for i in range(4)]; P.p("M352 330V250Q352 204 400 204Q448 204 448 250V330Z","#ff8a1f"); P.p("M366 330V256Q366 220 400 220Q434 220 434 256V330Z","#ffe08a"); [P.rect(x,206,5,124,"#1a090d") for x in (372,424)]
    P.p("M320 330H480L700 400H100Z","#3a1a18"); P.p("M352 330H448L560 400H240Z","#5a2418"); [flame(P,x,y,h,w,i) for i,(x,y,h,w) in enumerate(((302,344,46,24),(498,344,46,24),(250,362,60,32),(550,362,60,32),(180,386,82,44),(620,386,82,44)))]
    # the dancer with wings of fire
    for d in (-1,1):
        for k in range(7): a=.28+k*.24; L=172-k*13; x1,y1=400+d*22,248; x2,y2=x1+d*math.sin(a+.35)*L,y1-math.cos(a+.35)*L; P.p(f"M{x1} {y1}Q{(x1+x2)/2-d*6:.0f} {(y1+y2)/2-26:.0f} {x2:.0f} {y2:.0f}Q{(x1+x2)/2+d*4:.0f} {(y1+y2)/2+18:.0f} {x1} {y1+16}Z",["#e8391c","#ff7a1f","#ffb93c"][k%3]); P.c(x2,y2,7,"#ffe08a")
    body(P,400,372,37,"#2a0f14","#b87850","#1a0a10","#1c0d0a",((-1,.2),(1,.2)),"#8c1f14"); P.p("M374 366Q400 340 426 366L430 372H370Z","#ff8a1f")
    for x,d,c in ((268,-1,"#8c1f14"),(532,1,"#8c1f14")):
        body(P,x,384,29,c,"#e3aa82" if d<0 else "#8a5638","#1a0a10","#1c0d0a",((-d,-.3),(d,.75))); hx,hy=x+d*28,384-29*3.5; P.ln(f"M{hx-52} {hy+16}L{hx+52} {hy-16}","#3b2414",5); [flame(P,hx+k*56,hy-k*17+10,44,26,int(x)+k) for k in (-1,1)]
    [P.c(R.uniform(60,740),R.uniform(20,300),R.uniform(1.2,3),"#ffcf6a",f'opacity="{R.uniform(.5,1):.2f}"') for _ in range(80)]; crowd(P,398,"#0d0408",12,.4,.85); P.save("firewalk")
def lanterns():
    P=Pic(); sky(P,(0,"#0f0f3a"),(.55,"#3b2a80"),(1,"#d9727a")); stars(P,70,6,200); glow(P,400,300,360,"#ffb86a",.5)
    P.p("M0 270Q160 214 330 252T800 236V400H0Z","#241a55")
    # the castle
    for x,w,t in ((258,40,150),(312,46,108),(442,46,96),(502,40,146)): P.form(f"M{x} 320V{t}H{x+w}V320Z","#5a4a8f",f"M{x+w*.55} 0H{x+w}V400H{x+w*.55}Z",.25); P.form(f"M{x-7} {t+2}L{x+w/2} {t-58}L{x+w+7} {t+2}Z","#2f6b8f",f"M{x+w/2} 0H{x+w+20}V400H{x+w/2}Z",.25); P.ln(f"M{x+w/2} {t-58}v-16","#e7bd55",2.5); P.p(f"M{x+w/2} {t-74}h18l-5 5l5 5h-18Z","#ffd75e"); P.p(f"M{x+w/2-6} {t+48}v-18q6 -9 12 0v18Z","#ffd98a")
    P.form("M296 320V176H504V320Z","#6a5aa3","M400 100H520V330H404Z",.18); [P.rect(296+i*26,164,16,16,"#6a5aa3") for i in range(8)]; P.p("M368 320V268Q368 232 400 232Q432 232 432 268V320Z","#2a1c5a"); P.p("M376 320V270Q376 242 400 242Q424 242 424 270V320Z","#ffb86a"); P.rect(364,210,72,7,"#e7bd55"); [P.rect(366+i*11,216,4,14,"#e7bd55") for i in range(7)]
    P.c(400,186,7,"#eebd98"); P.p("M388 210Q390 194 400 194Q410 194 412 210Z","#8740b5"); P.p("M393 181l1 -8l4 4l2 -5l2 5l4 -4l1 8Z","#ffd75e")
    for x,w,h,c in ((-10,90,96,"#8a5a7a"),(84,82,116,"#7a4a6f"),(172,80,88,"#95647f"),(560,84,96,"#7a4a6f"),(648,80,118,"#8a5a7a"),(730,90,90,"#95647f")):   # timber cottages
        t=336-h; P.rect(x,t+34,w,h,"#e9d3b8"); P.rect(x+w*.55,t+34,w*.45,h,"#12082a",0,'opacity=".2"'); P.p(f"M{x-9} {t+38}L{x+w/2} {t-14}L{x+w+9} {t+38}Z",c); P.ln(f"M{x+4} {t+36}V340M{x+w-4} {t+36}V340M{x+4} {t+66}H{x+w-4}M{x+4} {t+66}L{x+w*.3} {t+36}","#5b3a3a",4); [P.rect(x+w*f-8,t+74,16,20,"#ffd98a",3) for f in (.3,.7)]
    P.rect(0,334,800,66,"#2f2150"); P.p("M0 346Q400 326 800 346V360H0Z","#43306b")
    R=random.Random(21); L=[(R.uniform(20,780),R.uniform(10,250),R.uniform(7,13)) for _ in range(44)]+[(90,96,22),(214,40,18),(600,54,20),(716,120,24),(150,196,17),(660,206,17)]
    for x,y,r in sorted(L,key=lambda v:v[2]):
        if r>11: glow(P,x,y,r*3,"#ffb86a",.55)
        P.p(f"M{x-r:.1f} {y-r*.9:.1f}Q{x:.1f} {y-r*1.7:.1f} {x+r:.1f} {y-r*.9:.1f}L{x+r*.72:.1f} {y+r*1.1:.1f}H{x-r*.72:.1f}Z","#ffa94d"); P.p(f"M{x-r*.6:.1f} {y+r*1.1:.1f}Q{x:.1f} {y-r*.7:.1f} {x+r*.6:.1f} {y+r*1.1:.1f}Z","#fff0b8")
    crowd(P,384,"#160f33",7,.62,.95); [(glow(P,x,350,26,"#ffb86a",.7),P.p(f"M{x-9} 342q9 -9 18 0l-3 18h-12Z","#ffb04f")) for x in (112,300,486,690)]; P.save("lanterns")
def carnaval():
    P=Pic(); sky(P,(0,"#12083a"),(.55,"#5a1566"),(1,"#e2456b")); stars(P,30,3,110)
    for x,w,h,c in ((0,120,196,"#a3480c"),(120,96,160,"#0c6f58"),(216,80,206,"#8f1a40"),(504,86,200,"#265aa3"),(590,96,162,"#a86a14"),(686,114,204,"#82205a")):
        P.rect(x,330-h,w,h,c); P.rect(x+w*.6,330-h,w*.4,h,"#12082a",0,'opacity=".22"'); P.rect(x-4,322-h,w+8,11,"#ffd75e",2); [P.p(f"M{x+w*f-12:.0f} {330-h+80}V{330-h+48}q12 -15 24 0v32Z","#ffe3a0") for f in (.28,.72)]; P.rect(x+8,330-h+84,w-16,5,"#2a0f2f"); [P.c(x+10+k*(w-20)/5,322-h,4,"#fff3c9") for k in range(6)]
    for x,y,x2,c in ((40,134,210,"#2ff0e0"),(76,134,-30,"#ff5fd0"),(168,170,330,"#ffe75e"),(256,124,120,"#8f7bff"),(256,124,392,"#2ff0e0"),(546,130,420,"#ff5fd0"),(546,130,690,"#ffe75e"),(638,168,480,"#8f7bff"),(740,126,610,"#2ff0e0"),(748,126,840,"#ff5fd0")): beam(P,x,y,x2,-10,34,c,.3); P.c(x,y,6,"#fff")
    [P.ln(f"M{a} {b}L{c} {d}",e,2.2,'opacity=".9"') for a,b,c,d,e in ((60,132,744,40,"#5fffb0"),(744,124,60,34,"#5fffb0"),(168,168,640,30,"#ff4f7f"),(638,166,160,26,"#ff4f7f"))]
    P.rect(0,328,800,72,"#2a0d38"); glow(P,400,214,230,"#ffcf5e",.7)
    P.p("M196 376Q190 318 236 316H564Q610 318 604 376Z","#0f8a6d"); P.p("M236 318L262 286H538L564 318Z","#b3204f"); [P.c(222+i*32.4,346,7,"#ffe75e") for i in range(12)]; [P.c(274+i*28,302,5,"#2ff0e0") for i in range(10)]
    for k in range(-8,9):
        a=k*.185; L=196-abs(k)*7; x1,y1=400+math.sin(a)*40,178-math.cos(a)*28; x2,y2=400+math.sin(a)*L,196-math.cos(a)*L; nx,ny=math.cos(a)*18,math.sin(a)*18
        P.p(f"M{x1:.0f} {y1:.0f}Q{(x1+x2)/2-nx:.0f} {(y1+y2)/2-ny:.0f} {x2:.0f} {y2:.0f}Q{(x1+x2)/2+nx:.0f} {(y1+y2)/2+ny:.0f} {x1:.0f} {y1:.0f}Z",("#ff3f7f","#2fc6c0","#a855f7","#ff9f3c")[abs(k)%4]); P.ln(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}","#fff",1.6,'opacity=".5"'); P.c(x2,y2+4,5,"#ffe75e")
    P.ln("M360 262Q310 240 288 194M440 262Q490 240 512 194","#a96a45",18); [P.c(x,188,11,"#a96a45") for x in (287,513)]; [P.rect(x-13,208,26,10,"#ffd75e",4,f'transform="rotate({a} {x} 212)"') for x,a in ((295,-26),(505,26))]
    P.form("M338 330Q342 290 364 252H436Q458 290 462 330Z","#d6256b","M410 240H480V340H414Z",.22); [P.c(400+k*17,290-abs(k)*4,5,"#ffd75e") for k in range(-3,4)]
    P.p("M364 254Q400 292 436 254L428 244H372Z","#a96a45"); P.rect(387,224,26,30,"#8a5638"); face(P,400,192,33,"#b87850","#1d120c"); P.p("M365 184Q365 147 400 145Q435 147 435 184Q400 163 365 184Z","#ffd75e"); P.c(400,161,8,"#2fc6c0"); [P.c(x,208,5,"#ffd75e") for x in (366,434)]
    for i,(x,c,c2,sk) in enumerate(((60,"#2fc6c0","#ffe75e","#c98a63"),(150,"#ff9f3c","#ff3f7f","#8a5638"),(650,"#a855f7","#2ff0e0","#c98a63"),(740,"#ff3f7f","#ffe75e","#eebd98"))):   # the line of dancers
        y=392
        for k in range(-4,5): a=k*.27; P.p(f"M{x} {y-92}Q{x+math.sin(a-.12)*50:.0f} {y-92-math.cos(a-.12)*50:.0f} {x+math.sin(a)*76:.0f} {y-92-math.cos(a)*76:.0f}Q{x+math.sin(a+.12)*50:.0f} {y-92-math.cos(a+.12)*50:.0f} {x} {y-92}Z",(c,c2)[k%2])
        body(P,x,y,27,c,sk,"#3a1530","#1d120c",((-1,.7),(1,.7)),c2)
    for x in (224,576): P.form(f"M{x-24} 352H{x+24}L{x+18} 398H{x-18}Z","#b3204f",f"M{x+4} 340H{x+40}V400H{x+4}Z",.22); body(P,x,356,22,"#fff",("#9c6443" if x<400 else "#c98a63"),"#fff","#1d120c",((-1,.3),(1,.6))); P.el(x,352,25,7,"#fff3dc")
    confetti(P,90,["#ffd75e","#ff6b9e","#3fd0b0","#fff"],5,0,300); P.save("carnaval")
# ───────────────────────── BETA
def bike(P,x,y,s,c,d):
    """A generic high-tech motorcycle with lit hubless wheels. d is the way it points."""
    X=lambda v:x+v*s*d; Y=lambda v:y-v*s
    for cx in (-46,46): P.c(X(cx),Y(26),26*s,"#0a1420"); P.c(X(cx),Y(26),21*s,"none",f'stroke="{c}" stroke-width="{5*s:.1f}"'); P.c(X(cx),Y(26),12*s,"#152838")
    P.p(f"M{X(-70):.0f} {Y(48):.0f}Q{X(-30):.0f} {Y(66):.0f} {X(6):.0f} {Y(56):.0f}Q{X(44):.0f} {Y(74):.0f} {X(74):.0f} {Y(42):.0f}L{X(52):.0f} {Y(38):.0f}Q{X(30):.0f} {Y(22):.0f} {X(16):.0f} {Y(12):.0f}H{X(-18):.0f}Q{X(-26):.0f} {Y(34):.0f} {X(-70):.0f} {Y(48):.0f}Z","#14202e"); P.ln(f"M{X(-64):.0f} {Y(50):.0f}Q{X(-28):.0f} {Y(62):.0f} {X(6):.0f} {Y(52):.0f}Q{X(42):.0f} {Y(68):.0f} {X(68):.0f} {Y(44):.0f}",c,3.6*s)
    P.p(f"M{X(-30):.0f} {Y(56):.0f}Q{X(-24):.0f} {Y(98):.0f} {X(20):.0f} {Y(92):.0f}L{X(30):.0f} {Y(76):.0f}L{X(2):.0f} {Y(74):.0f}L{X(-6):.0f} {Y(54):.0f}Z","#0e1826"); P.ln(f"M{X(12):.0f} {Y(86):.0f}L{X(36):.0f} {Y(66):.0f}","#0e1826",10*s); P.ln(f"M{X(-24):.0f} {Y(62):.0f}Q{X(-16):.0f} {Y(90):.0f} {X(16):.0f} {Y(86):.0f}",c,2.6*s); P.c(X(28),Y(102),14*s,"#0e1826"); P.ln(f"M{X(26):.0f} {Y(106):.0f}Q{X(38):.0f} {Y(106):.0f} {X(41):.0f} {Y(98):.0f}",c,4.5*s)
def cycles():
    P=Pic(); sky(P,(0,"#02060f"),(.6,"#062238"),(1,"#0c4a6a")); glow(P,400,240,320,"#1fb6ff",.4)
    for x,w,h in ((0,70,210),(76,52,150),(134,60,250),(200,44,176),(556,44,176),(606,60,250),(672,52,160),(730,70,220)): P.rect(x,256-h,w,h,"#07141f"); c="#38d6ff" if x<400 else "#ff8a2a"; P.ln(f"M{x+6} 256V{262-h}H{x+w-6}V256",c,2.4,'opacity=".85"'); [P.rect(x+14,y,w-28,3,c,1,'opacity=".5"') for y in range(280-h,246,22)]
    P.p("M300 256V120L330 92H470L500 120V256Z","#081a28"); P.ln("M306 256V122L333 98H467L494 122V256","#d9f6ff",4); P.p("M330 256V150H470V256Z","#1fb6ff",'opacity=".5"'); P.p("M352 256V170H448V256Z","#d9f6ff",'opacity=".8"')
    P.rect(0,256,800,144,"#050d16")
    for k in range(-9,10): P.ln(f"M{400+k*22} 256L{400+k*92} 400","#1c6f96",1.5,'opacity=".6"')
    for y in (266,280,300,328,364): P.ln(f"M0 {y}H800","#1c6f96",1.5,'opacity=".6"')
    def ribbon(d,c,c2): P.p(d,c,'opacity=".55"'); P.ln(d.split("L")[0],c2,4)
    ribbon("M388 256Q330 268 250 262Q120 254 120 300Q120 330 190 336L190 366Q84 356 84 304Q84 238 250 246Q330 252 388 244Z","#1fb6ff","#d9f6ff"); ribbon("M412 256Q470 268 550 262Q680 254 680 300Q680 330 610 336L610 366Q716 356 716 304Q716 238 550 246Q470 252 412 244Z","#ff7a1f","#fff0d9")
    bike(P,330,300,.62,"#38d6ff",1); bike(P,470,300,.62,"#ff8a2a",-1); glow(P,250,372,120,"#1fb6ff",.45); glow(P,550,372,120,"#ff7a1f",.45); bike(P,254,388,1.16,"#38d6ff",1); bike(P,546,388,1.16,"#ff8a2a",-1)
    P.save("light-cycles")
def valley(P,dusk=True):   # red-rock country at sunset
    sky(P,(0,"#2f2466"),(.45,"#b3406a"),(.75,"#ff8a4a"),(1,"#ffd58a")); glow(P,610,236,170,"#fff0b0",.85); P.c(610,240,40,"#fff3c9")
    P.p("M0 262V176H46L58 150H128L140 176H176L196 262Z","#8c3426"); P.p("M128 150L140 176H176L196 262H150L132 180Z","#6d2420"); P.p("M660 262L680 190H700L708 166H764L772 190H800V262Z","#7a2c24"); P.p("M300 262L314 214H330L336 200H376L382 214H400L414 262Z","#a3483a"); P.p("M0 262Q200 246 400 258T800 254V300H0Z","#c2623e")
def sign(P,x,y,w,h,c,parts,pole=None):
    if pole: P.rect(x+w/2-4,y+h,8,pole-(y+h),"#2a1a2f")
    glow(P,x+w/2,y+h/2,w*.95,c,.55); P.rect(x,y,w,h,"#241430",9); P.rect(x+5,y+5,w-10,h-10,"none",7,f'stroke="{c}" stroke-width="4"'); [P.ln(d,k,5) for d,k in parts]
def rod(P,x,y,s,c,d=1,roof=True):
    """A plain vintage car seen from the side: no face, no badge, no number."""
    X=lambda v:x+v*s*d; Y=lambda v:y-v*s
    if roof: P.p(f"M{X(-42):.0f} {Y(48):.0f}Q{X(-32):.0f} {Y(82):.0f} {X(-6):.0f} {Y(82):.0f}H{X(16):.0f}Q{X(34):.0f} {Y(80):.0f} {X(44):.0f} {Y(48):.0f}Z",c); P.p(f"M{X(-32):.0f} {Y(50):.0f}Q{X(-24):.0f} {Y(74):.0f} {X(-4):.0f} {Y(74):.0f}V{Y(50):.0f}ZM{X(2):.0f} {Y(50):.0f}V{Y(74):.0f}H{X(14):.0f}Q{X(26):.0f} {Y(72):.0f} {X(33):.0f} {Y(50):.0f}Z","#ffe0a0")
    else: P.p(f"M{X(14):.0f} {Y(50):.0f}L{X(4):.0f} {Y(74):.0f}h{5*s*d:.0f}L{X(24):.0f} {Y(50):.0f}Z","#bfe6f2"); P.p(f"M{X(-34):.0f} {Y(50):.0f}q{4*s*d:.0f} {-16*s:.0f} {20*s*d:.0f} {-14*s:.0f}v{14*s:.0f}Z","#f3e3c9")
    P.form(f"M{X(-96):.0f} {Y(20):.0f}Q{X(-100):.0f} {Y(50):.0f} {X(-70):.0f} {Y(50):.0f}H{X(56):.0f}Q{X(92):.0f} {Y(48):.0f} {X(98):.0f} {Y(20):.0f}Z",c,f"M0 {Y(34):.0f}H800V400H0Z",.2); P.ln(f"M{X(-90):.0f} {Y(33):.0f}H{X(90):.0f}","#fff",3*s,'opacity=".75"'); P.c(X(90),Y(38),6*s,"#fff3c9")
    for k in (-56,58): P.c(X(k),Y(16),18*s,"#1c1420"); P.c(X(k),Y(16),11*s,"#e9e9f2"); P.c(X(k),Y(16),5*s,"#8d90a5")
def neon():
    P=Pic(); valley(P); P.rect(0,290,800,110,"#4a2a44"); P.p("M340 290H460L800 400H0Z","#3a2140"); [P.p(f"M{400-w} {y}H{400+w}L{400+w*1.5} {y+h}H{400-w*1.5}Z","#ffd75e") for w,y,h in ((2,296,8),(4,316,14),(7,346,24))]
    for x,w,h,c in ((0,130,110,"#2f6f7a"),(136,96,86,"#a34a5a"),(566,100,88,"#c2803a"),(672,128,112,"#3f5f8f")):
        P.rect(x,296-h,w,h,c); P.rect(x+w*.6,296-h,w*.4,h,"#12082a",0,'opacity=".2"'); P.rect(x-4,290-h,w+8,10,"#fff3dc",2); [P.rect(x+w*f-14,296-h+34,28,34,"#ffe3a0",3) for f in (.26,.72)]; P.ln(f"M{x} {288-h}H{x+w}",("#2ff0e0","#ff5fd0","#ffe75e","#5fffb0")[int(x)%4],4)
    sign(P,64,74,92,60,"#ff5f7e",(("M84 104H128M112 90L128 104L112 118","#ffe75e"),),186); sign(P,214,104,64,50,"#2ff0e0",(("M232 142V122Q246 104 260 122V142M232 130H260","#ff5fd0"),),290); sign(P,544,92,66,58,"#ffe75e",(("M562 134Q562 108 577 108Q592 108 592 134ZM577 108V100","#ff5f7e"),),290); sign(P,654,66,96,62,"#5fffb0",(("M676 112L690 82L704 112L718 82L732 112","#ff9f3c"),),184)
    P.ln("M0 60Q400 130 800 60","#2a1a2f",2.5); [P.c(x,60+70*2*(x/800)*(1-x/800),5,("#ffe75e","#ff5f7e","#2ff0e0")[(x//50)%3]) for x in range(25,800,50)]
    rod(P,312,322,.6,"#2fc6c0",1); rod(P,492,322,.6,"#ffb93c",-1); rod(P,166,372,1.08,"#c22f3d",1,False); rod(P,634,372,1.08,"#7a4fc0",-1); [P.p(f"M{x} {y}L{x+d*120} {y+14}V{y-12}Z","#fff3c9",'opacity=".28"') for x,y,d in ((268,330,1),(532,330,-1))]; crowd(P,404,"#1c0f26",14,.25,.6); P.save("neon-nights")
def garage():   # where McQueen meets: the place only
    P=Pic(); valley(P); P.rect(0,300,800,100,"#8a4a34"); P.p("M250 300H550L700 400H100Z","#5a4a5a"); [P.p(f"M{400-w} {y}H{400+w}L{400+w*1.4} {y+h}H{400-w*1.4}Z","#fff3dc") for w,y,h in ((5,306,12),(9,332,20),(14,366,30))]
    P.form("M170 304V150Q400 70 630 150V304Z","#c9ccd8","M430 60H640V310H440Z",.18); P.p("M154 156Q400 62 646 156V140Q400 44 154 140Z","#a3321f"); [P.ln(f"M{x} {150-(1-((x-400)/230)**2)*38:.0f}V300","#aeb2c2",2) for x in range(190,630,22)]
    P.rect(248,176,304,128,"#1d1828"); P.p("M262 304V190H538V304Z",P.grad((0,"#4a3550"),(1,"#ffb86a"))); glow(P,400,250,130,"#ffe0a0",.7)
    for x in (276,472): P.rect(x,206,54,8,"#c2623e",2); P.rect(x,236,54,8,"#c2623e",2); [P.p(f"M{x+6+k*17} 206v-12h4v-5h4v5h4v12Z","#ffd75e") for k in range(3)]; [P.c(x+10+k*18,229,7,"#dfe3ee") for k in range(3)]
    for x in (290,310,300,486,506,496): y=292 if x not in (300,496) else 274; P.el(x,y,14,10,"#14101c"); P.el(x,y,6,4,"#6a6478")
    P.rect(340,196,120,54,"#fff3dc",4); [P.rect(340+i*12,196+j*9,12,9,"#1d1828") for i in range(10) for j in range(6) if (i+j)%2==0]
    for x,d in ((214,1),(586,-1)):
        P.rect(x-3,86,6,216,"#5b4a5a"); [P.rect(x+(0 if d>0 else -72)+i*12,90+j*11,12,11,"#fff" if (i+j)%2 else "#1d1828") for i in range(6) for j in range(4)]
    for x,w in ((60,96),(646,96)): P.rect(x,248,w,56,"#7a2c1f",4); P.rect(x+8,256,w-16,22,"#ffe0a0",2); [P.c(x+14+i*17,312,13,"#1c1420") for i in range(5)]; [P.c(x+14+i*17,312,5,"#c22f3d" if i%2 else "#fff") for i in range(5)]
    P.ln("M120 356Q180 372 236 356M564 356Q620 372 680 356","#c22f3d",7); [(P.rect(x-4,346,8,40,"#e7bd55",3),P.c(x,344,7,"#e7bd55")) for x in (120,236,564,680)]; bunting(P,4,["#c22f3d","#ffd75e","#fff"],20,4,18); P.save("mcqueen")
def motel():   # where Sally meets: the place only
    P=Pic(); valley(P); P.rect(0,302,800,98,"#a35a40"); P.p("M0 330Q400 300 800 330V400H0Z","#5f5266"); P.ln("M0 362Q400 334 800 362","#ffd75e",5,'stroke-dasharray="34 26"')
    P.rect(150,196,430,108,"#e9f2ee"); P.rect(150,196,430,14,"#2f8f9a"); P.p("M138 198L162 168H568L592 198Z","#2f6f9f"); P.rect(138,196,454,7,"#7fe0e6")
    for i in range(5): x=170+i*82; P.rect(x,232,30,72,("#e2574c","#2f8f9a")[i%2],3); P.c(x+24,270,2.6,"#ffd75e"); P.rect(x+38,236,32,34,"#ffe3a0",3); P.ln(f"M{x+54} 236V270","#c2803a",2); P.c(x+15,220,5,"#fff3c9"); glow(P,x+15,222,22,"#ffe3a0",.8)
    P.form("M56 304V232Q104 172 152 232V304Z","#f3f7f2","M104 170H160V310H108Z",.14); P.p("M50 236Q104 160 158 236L150 238Q104 178 58 238Z","#2f6f9f"); P.p("M84 304V256Q104 236 124 256V304Z","#ffe3a0")
    sign(P,612,70,128,92,"#2ff0e0",(("M632 116H690M674 98L692 116L674 134","#ff5fd0"),("M712 100V132M698 108L726 124M726 108L698 124","#ffe75e")),304); sign(P,636,176,80,30,"#ff9f3c",(("M654 191H698","#ffe75e"),)); P.p("M600 60Q676 20 752 60L744 68Q676 34 608 68Z","#ffe75e")
    for x,h in ((28,66),(776,80)): P.ln(f"M{x} 316V{316-h}M{x} {316-h*.5}h-16v-18M{x} {316-h*.35}h16v-22","#2f7a5a",10)
    for x in (212,304,396,488): P.rect(x,300,46,16,"#7a3f2c",3); [P.c(x+8+k*10,298,6,("#ff5f7e","#ffd75e","#fff")[k%3]) for k in range(4)]
    P.p("M300 344H500L524 372H276Z","#fff3dc",'opacity=".9"'); star(P,400,358,11,"#2f6f9f"); [(P.rect(x-4,330,8,46,"#e7bd55",3),P.c(x,328,7,"#e7bd55")) for x in (226,286,514,574)]; P.ln("M226 340Q256 356 286 340M514 340Q544 356 574 340","#2f6f9f",6); P.save("sally")
def hall():   # where Dr. Dillamond holds office hours: the room only
    P=Pic(); P.rect(0,0,800,400,P.grad((0,"#0c3a2a"),(1,"#14573c"))); glow(P,400,130,330,"#d9ff9a",.4)
    for x in (30,150,570,690): P.p(f"M{x} 290V120Q{x} 50 {x+40} 34Q{x+80} 50 {x+80} 120V290Z","#e7bd55"); P.p(f"M{x+6} 284V122Q{x+6} 58 {x+40} 44Q{x+74} 58 {x+74} 122V284Z",P.grad((0,"#7fffb8"),(1,"#e6ffb0"))); P.ln(f"M{x+40} 44V284M{x+6} 126H{x+74}M{x+6} 204H{x+74}M{x+6} 122Q{x+40} 92 {x+74} 122","#1d6b45",4)
    P.rect(0,290,800,110,"#4a2f1c"); [P.rect(0,y,800,3,"#38220f") for y in (312,340,372)]
    P.rect(254,50,292,176,"#8a5a2a",8); P.rect(266,62,268,152,"#17382c",4); P.ln("M286 92H398M286 112H372M286 132H410M286 152H356","#dff5e2",4,'opacity=".8"'); P.c(468,122,36,"none",'stroke="#dff5e2" stroke-width="4" opacity=".8"'); P.ln("M432 122H504M468 86V158M443 96L493 148","#dff5e2",3,'opacity=".7"'); star(P,468,122,9,"#ffe75e"); P.ln("M286 186H512","#ffe98a",4,'opacity=".6"'); P.rect(262,212,276,9,"#a87038",3); [P.rect(x,206,20,6,"#fff",2) for x in (310,350,452)]
    P.form("M236 252H564L584 356H216Z","#7a4522","M420 240H600V360H440Z",.2); P.rect(222,240,356,16,"#a3683a",5); P.rect(296,280,208,56,"#8f5530",4); P.p("M400 288l9 14h16l-9 14l9 14h-16l-9 0l-9 0h-16l9 -14l-9 -14h16Z","#e7bd55")
    for x,y,w,c in ((248,226,64,"#8740b5"),(254,214,54,"#c22f3d"),(246,202,60,"#e7bd55"),(500,226,58,"#2f6fc9"),(506,214,50,"#2fa35a")): P.rect(x,y,w,12,c,2); P.rect(x+5,y,5,12,"#fff",0,'opacity=".5"')
    P.p("M352 240Q376 224 400 236Q424 224 448 240Z","#fff8e2"); P.ln("M400 236V241","#c9b98a",2); P.c(326,226,12,"none",'stroke="#e7bd55" stroke-width="3.5"'); P.c(470,228,11,"#7fffb8"); P.rect(466,214,8,8,"#e7bd55"); P.ln("M524 200Q540 170 560 172","#e7bd55",5); P.p("M546 162L578 178L558 198Z","#2fa35a"); glow(P,556,204,40,"#e6ffb0",.8)
    for r,(y,s) in enumerate(((372,1),(398,1.15))):
        for x in range(40+r*50,800,104):
            if 210<x<590 and r==0: continue
            P.rect(x-40*s,y-22*s,80*s,12*s,"#8f5a30",4); P.rect(x-32*s,y-10*s,8*s,30*s,"#5f3a1c"); P.rect(x+24*s,y-10*s,8*s,30*s,"#5f3a1c"); P.p(f"M{x-14*s} {y-22*s}l4 {-9*s}h{20*s}l4 {9*s}Z","#e6ffb0")
    P.ln("M400 0V14M340 14H460","#e7bd55",4); [(glow(P,x,26,26,"#fff0b0",.9),P.c(x,24,8,"#fff3c9")) for x in (340,380,420,460)]; P.save("dillamond")
ALL={f.__name__:f for f in (elements,raid,lumberjack,firewalk,lanterns,carnaval,cycles,neon,garage,motel,hall)}
