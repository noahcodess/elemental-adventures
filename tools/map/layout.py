import math, random, base64, sys
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPoint
from shapely.ops import unary_union
from shapely.prepared import prep
from kit import *
X0,Y0,X1,Y1=-600,-560,2440,1800
S=Scene(); R=random.Random(11)
def ext(S,pts,h,wall,top,base=0,zz=0,rows=0,wc="#fff2c4",e=""):
    pg=Polygon(pts); up=[(a,b-h) for a,b in pts]; hull=MultiPoint(pts+up).convex_hull; y=max(b for a,b in pts)
    o=P(list(hull.exterior.coords)[:-1],wall)
    # dotted window rows follow the front edge
    xs=min(a for a,b in pts),max(a for a,b in pts)
    for r in range(rows):
        k=(r+.55)/rows*h
        for i in range(1,int((xs[1]-xs[0])/3.4)):
            x=xs[0]+i*3.4; ln=LineString([(x,-9999),(x,9999)]).intersection(pg)
            if ln.is_empty: continue
            yb=max(c[1] for c in ln.coords); o+=EL(x,yb-k,.85,.85,wc)
    o+=P(up,shade(top,.35))+P([( (a-sum(q[0] for q in up)/len(up))*.94+sum(q[0] for q in up)/len(up), (b-sum(q[1] for q in up)/len(up))*.94+sum(q[1] for q in up)/len(up)) for a,b in up],top)
    S.add(y+zz,o+e)
def arc(cx,cy,r,a0,a1,q=.8,n=18): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*q*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# ───────────── water
LAG=[(-150,-118),(-60,-140),(90,-134),(250,-150),(420,-128),(640,-140),(860,-132),(1080,-142),(1280,-136),(1450,-128),(1540,-96),(1500,-58),(1330,-44),(1100,-54),(860,-42),(620,-54),(400,-44),(180,-52),(20,-42),(-120,-56),(-170,-88)]
RIV1=[(98,-600),(168,-600),(160,-500),(170,-400),(160,-300),(170,-200),(166,-110),(92,-110),(100,-200),(94,-300),(104,-400),(94,-500)]
RIV2=[(1246,-300),(1280,-316),(1310,-292),(1302,-210),(1316,-130),(1300,-90),(1236,-90),(1250,-170),(1238,-240)]
LAKE=[(-470,880),(-380,840),(-260,850),(-190,900),(-220,970),(-340,1000),(-450,960)]
def sm(p): # polygon for the smoothed outline
    import re; return Polygon(p).buffer(6)
water=unary_union([sm(LAG),sm(RIV1),sm(RIV2),sm(LAKE)])
# ───────────── roads
ROADS=[([(-600,-515),(2440,-515)],26),([(-400,-515),(-400,245),(-385,285),(-345,300),(-10,300),(12,308),(20,330),(20,660),(40,680),(1300,680),(1325,672),(1330,650),(1330,330),(1338,308),(1360,300),(1790,300),(1812,292),(1820,270),(1820,-515)],26),
 ([(1349,300),(1349,32)],11),([(1330,569),(1238,569)],11),([(-600,610),(20,610)],30),([(328,680),(328,1096)],28),
 ([(1560,850),(1560,1000),(1548,1020),(1310,1020),(1295,1035),(1295,1420),(1310,1435),(2070,1435),(2085,1450),(2085,1800)],24),
 ([(-600,1130),(-300,1128),(0,1120),(330,1096),(620,1076),(900,1040),(1160,980),(1400,896),(1640,770),(1900,640),(2160,545),(2440,480)],46)]
rl=[(LineString(p),w) for p,w in ROADS]; roads=unary_union([l.buffer(w/2) for l,w in rl])
# ───────────── places from the sketch (x, y, w, d)
B=(-390,-149)
PL=dict(harbor=(187,-313,270,144),mariner=(187,-469,146,134),iron=(-123,-335,196,171),azure=(-293,-4,170,134),lunar=(73,-16,232,268),stad=(-512,455,200,110),espn=(-345,352,200,80),golf=(1456,-48,304,300),club=(1355,-39,158,63),omni=(1104,440,138,88),cpark=(899,-394,319,224),cg=(1242,-442,155,119),lands=(350,6,730,628),
 beta=(1990+B[0],1209+B[1],472,351),gear=(1712+B[0],1209+B[1],163,144),campus=(2487+B[0],1586+B[1],304,300))
LOTS=[(1104,543,138,51),(488,-323,386,153),(350,-469,80,134),(-28,-458,101,98),(-86,-4,118,236),(52,451,240,210),(350,699,284,241),(40,699,266,241),(1206,104,137,51),(1355,36,86,118),(1712+B[0],1380+B[1],256,180),(1882+B[0],1214+B[1],86,136)]
# ───────────── ground
S.ground(RC(X0,Y0,X1-X0,Y1-Y0,"#7dbb5c"))
for _ in range(420): x,y=R.uniform(X0,X1),R.uniform(Y0,Y1); S.ground(EL(x,y,R.uniform(18,60),R.uniform(10,34),R.choice(["#86c464","#74b255","#8dca6a"]),'opacity=".55"'))
lawn=lambda pts,c="#a3d977":S.ground(D(smooth(pts),c))
lawn([(-590,320),(-430,322),(-150,328),(0,350),(5,480),(0,590),(-300,592),(-590,590)]); lawn([(-590,632),(-300,634),(10,632),(12,700),(-200,730),(-590,716)])
for k in range(-580,20,30): S.ground(P([(k,592),(k+12,592),(k+4,560),(k-8,560)],"#b4e488",'opacity=".5"'))
lawn([(320,-6),(700,-14),(1100,-4),(1108,300),(1100,640),(700,652),(330,644),(326,300)],"#b9dd8a")
for l,w in rl:
    c=" ".join(f(v) for xy in l.coords for v in xy); d="M"+f(l.coords[0][0])+" "+f(l.coords[0][1])+"L"+" ".join(f(a)+" "+f(b) for a,b in l.coords[1:])
    S.ground(L(d,"#e4e2cf",w+7))
WTR=lambda p:S.ground(D(smooth(p),"#efdcae",'stroke="#efdcae" stroke-width="12"')+D(smooth(p),"#8edcec",'stroke="#8edcec" stroke-width="3"')+D(smooth(p),"#4db7dc",'transform="translate(0 1.5)"'))
for p in (RIV1,RIV2,LAKE,LAG): WTR(p)
S.ground(D(smooth(LAG),"#4db7dc"))
for _ in range(330):
    x,y=R.uniform(-160,1530),R.uniform(-560,980)
    if water.buffer(-12).contains(Point(x,y)): w=R.uniform(4,9); S.ground(L(f"M{f(x)} {f(y)}q{f(w/2)} -2.6 {f(w)} 0t{f(w)} 0","#b9ecf6",1.1,'opacity=".8"'))
def dr(l,w):
    d="M"+f(l.coords[0][0])+" "+f(l.coords[0][1])+"L"+" ".join(f(a)+" "+f(b) for a,b in l.coords[1:]); return d
for l,w in rl: S.ground(L(dr(l,w),"#e4e2cf",w+(4 if w>12 else 2))) if False else None
for l,w in rl: S.ground(L(dr(l,w),"#878d9b",w))
for l,w in rl:
    if w>40: S.ground(L(dr(l,w),"#a3d977",5)+L(dr(l,w),"#ffd75e",1,'')); [S.ground(L("M"+"L".join(f(a)+" "+f(b) for a,b in l.parallel_offset(o,s).coords),"#ffffff",1.2,'stroke-dasharray="9 9" opacity=".9"')) for o,s in ((12,"left"),(12,"right"))]
    elif w>12: S.ground(L(dr(l,w),"#ffffff",1.1,'stroke-dasharray="8 8" opacity=".9"'))
S.ground(RC(-596,607.4,600,5.2,"#a3d977",2.6))
for i,(x,y,w,h) in enumerate(LOTS): parking(S,x,y,w,h,i+1,.8,1 if w<200 else .95)
paved=[]
def plaza(pts,c="#ead9b4"): S.ground(D(smooth(pts),shade(c,-.12),'transform="translate(0 2)"')+D(smooth(pts),c)); paved.append(Polygon(pts))
def path(d,w=8,c="#ead9b4"): S.ground(L(d,shade(c,-.14),w+1.6)+L(d,c,w))
# ───────────── The Mariner: the bow of an ocean liner
x,y=196,-455; plaza([(190,-466),(330,-466),(334,-400),(326,-338),(194,-338),(188,-400)],"#e8d3a2")
hullp=[(x+6,y)]+[(x+122,y)]+[(x+124,y+44),(x+116,y+72),(x+98,y+94),(x+80,y+108),(x+64,y+114),(x+48,y+108),(x+30,y+94),(x+12,y+72),(x+4,y+44)]
S.ground(P([(a+13,b+4) for a,b in hullp],"#1d3b3a",'opacity=".22"'))
ext(S,hullp,24,"#1f3a63","#d9a86c",rows=2,wc="#ffe6a0")
S.add(y+114.1,L("M"+"L".join(f(a)+" "+f(b-22.4) for a,b in hullp[2:]),"#ffffff",1.6)+L("M"+"L".join(f(a)+" "+f(b-3) for a,b in hullp[2:]),"#c8323a",3.4)+L(f"M{f(x+64)} {f(y+113)}V{f(y+91)}","#e7bd55",1.2))
for i,(ins,dep,hh) in enumerate(((13,70,12),(21,56,12),(29,44,12))):
    b0=24+i*12; q=[(x+ins,y+3+i*2),(x+128-ins,y+3+i*2),(x+128-ins,y+dep-14),(x+118-ins,y+dep-2),(x+64,y+dep+6),(x+10+ins,y+dep-2),(x+ins,y+dep-14)]
    ext(S,[(a,b-b0) for a,b in q],hh,"#ffffff","#f3ead8" if i<2 else "#dfe9ee",zz=130+i*20,rows=1,wc="#3f7fa8")
def funnel(cx,cy): q=EL(cx,cy,7,5,"#b92b33")+D(f"M{f(cx-7)} {f(cy)}V{f(cy-19)}H{f(cx+7)}V{f(cy)}Z","#e0474c")+D(f"M{f(cx+2)} {f(cy+4.6)}L{f(cx+7)} {f(cy)}V{f(cy-19)}H{f(cx+2)}Z","#b92b33")+RC(cx-7,cy-19,14,5,"#22283a")+EL(cx,cy-19,7,5,"#22283a")+EL(cx,cy-19,5,3.4,"#0f1320"); S.add(-200,q)
funnel(x+48,y-34); funnel(x+80,y-34)
S.add(-199,EL(x+64,y+12-60+20,12,6.4,"#5fc4e2",'stroke="#ffffff" stroke-width="1.2"'))
S.add(y+114.5,L(f"M{f(x+64)} {f(y+84)}V{f(y+62)}","#e9e2d2",1.2)+P([(x+64,y+62),(x+74,y+65),(x+64,y+68)],"#c8323a"))
for i in range(7): use(S,"pm",192+(i%2)*2,-452+i*18,.8); use(S,"pm",331-(i%2)*2,-446+i*18,.8)
# ───────────── Elemental Harbor, drawn on its own bigger sheet (4 to 1), then dropped in
H=Scene(); W=1080
H.ground(D(smooth([(-14,-6),(300,-18),(560,-10),(820,-18),(1096,-4),(1100,280),(1092,560),(1010,640),(870,650),(850,600),(230,600),(200,650),(70,640),(-10,570),(-18,300)]),"#e3cd9c",'transform="translate(0 7)"')+D(smooth([(-14,-6),(300,-18),(560,-10),(820,-18),(1096,-4),(1100,280),(1092,560),(1010,640),(870,650),(850,600),(230,600),(200,650),(70,640),(-10,570),(-18,300)]),"#f3e3bd"))
bas=[(262,268),(400,238),(540,230),(690,238),(826,268),(852,400),(856,560),(880,800),(196,800),(224,560),(236,400)]
bw=smooth(list(Polygon(bas).buffer(40,join_style=1).simplify(6).exterior.coords)[:-1])
H.ground(f'<clipPath id="hb"><path d="{bw}"/></clipPath><g clip-path="url(#hb)">'+RC(100,150,900,500,"#cf955c")+"".join(L(f"M100 {y}H1000","#b57c47",1.6) for y in range(156,650,10))+"".join(L(f"M{x} {150+(x*7%10)}V650","#dba970",1,'opacity=".6"') for x in range(110,1000,46))+"</g>"+L(bw,"#a56c3b",5)+D(smooth(bas),"#8a5a34",'transform="translate(0 -3)"')+D(smooth(bas),"#7fd3e8",'transform="translate(0 7)"')+D(smooth(bas),"#4db7dc",'transform="translate(0 13)"'))
for _ in range(60):
    x,y=R.uniform(260,830),R.uniform(290,700)
    if not(360<x<730 and 380<y<470): H.ground(L(f"M{f(x)} {f(y)}q9 -7 18 0t18 0","#b9ecf6",3,'opacity=".75"'))
b=lambda *a,**k:box(H,*a,**k)
# back row
b(16,30,226,128,84,"#7a56c9","#4c3391",(1,6),wc="#ffd75e",units=0,door=34,trim="#ff8a3c")
H.add(160,"".join(EL(x,y,r,r*.8,c) for x,y,r,c in ((70,0,22,"#ff8a3c"),(130,16,28,"#2fc6c0"),(196,-6,20,"#ffd75e"),(170,40,13,"#ff5f8f"),(92,44,11,"#ffffff")))+"".join(L(f"M{60+i*40} 114l12 -16l12 16","#ffd75e",5) for i in range(4)))
b(258,56,136,104,62,"#2f8f9a","#fff3dc",(1,6),"gx",wc="#3a5b76",awn="#e2574c",door=20)
b(408,24,216,140,98,"#c4502f","#d9774a",(3,9),"saw",rh=22,wc="#ffe6a0",door=38)
H.add(170,RC(470,120,92,17,"#22335c",4)+"".join(RC(480+i*12.4,125,7,7,"#ffe6a0",1) for i in range(6)))
b(640,62,82,98,70,"#e7a92f","#fff3dc",(2,3),"gy",rh=24,wc="#3a5b76",awn="#e7a92f",door=16)
b(736,56,112,104,64,"#2f5f9f","#dff0f4",(1,5),"gx",wc="#3a5b76",awn="#2f5f9f",door=18)
b(862,62,84,98,76,"#e0655a","#ffe9d6",(2,3),"gy",rh=26,wc="#3a5b76",awn="#e0655a",door=16)
b(960,40,112,120,74,"#b92b33","#fff7ea",(2,6),"flat",wc="#7fbfd6",units=2,door=22,trim="#ffc93c")
# sides
b(10,212,120,82,58,"#4b8f5c","#fbeedd",(1,5),"gx",wc="#3a5b76",awn="#4b8f5c",door=16)
b(24,322,112,80,64,"#8a4a34","#e9c89a",(2,5),"hip",wc="#ffe6a0",door=18)
b(10,432,124,84,56,"#2f6f9f","#ffffff",(1,5),"gx",wc="#3a5b76",awn="#ffb03c",door=16)
b(948,214,122,84,60,"#d98a2f","#fff3dc",(1,5),"gx",wc="#3a5b76",awn="#2f8f9a",door=16)
b(956,500,116,84,62,"#6a5aa3","#f1e6ff",(2,5),"hip",wc="#ffe6a0",door=18)
# the way in from the parking lot
H.ground(RC(900,366,240,62,"#e9b98a",6)+"".join(RC(904+i*20,370,16,54,"#f3cfa4",2) for i in range(12)))
H.add(352,RC(1052,276,14,80,"#22335c",3)+RC(1050,268,18,12,"#ffd75e",3)); H.add(446,RC(1052,366,14,84,"#22335c",3)+RC(1050,356,18,12,"#ffd75e",3)+L("M1059 272Q1088 316 1059 360","#ffd75e",7)+L("M1059 272Q1088 316 1059 360","#22335c",2.5))
# clipper ship
def clip(cx,cy,s):
    X=lambda v:f(cx+v*s); Y=lambda v:f(cy+v*s); o=EL(cx+8*s,cy+18*s,186*s,20*s,"#1f7fa6",'opacity=".45"')
    o+=D(f"M{X(-168)} {Y(-34)}Q{X(-60)} {Y(-14)} {X(120)} {Y(-24)}L{X(196)} {Y(-46)}Q{X(168)} {Y(4)} {X(128)} {Y(22)}H{X(-128)}Q{X(-160)} {Y(8)} {X(-168)} {Y(-34)}Z","#24395f")+D(f"M{X(-164)} {Y(-14)}Q{X(-50)} {Y(6)} {X(120)} {Y(-4)}L{X(174)} {Y(-20)}L{X(168)} {Y(-8)}Q{X(60)} {Y(14)} {X(-60)} {Y(12)}Q{X(-130)} {Y(8)} {X(-162)} {Y(-4)}Z","#ffffff")+"".join(EL(cx+v*s,cy+(-1+abs(v)*.008)*s,3.4*s,3.4*s,"#24395f") for v in range(-130,140,22))
    o+=D(f"M{X(-168)} {Y(-34)}Q{X(-150)} {Y(-54)} {X(-60)} {Y(-50)}H{X(110)}Q{X(160)} {Y(-52)} {X(196)} {Y(-46)}L{X(120)} {Y(-24)}Q{X(-60)} {Y(-14)} {X(-168)} {Y(-34)}Z","#d9a86c")+L(f"M{X(-168)} {Y(-34)}Q{X(-60)} {Y(-14)} {X(120)} {Y(-24)}L{X(196)} {Y(-46)}","#e7bd55",4*s)+f'<rect x="{X(-128)}" y="{Y(-60)}" width="{f(70*s)}" height="{f(22*s)}" rx="4" fill="#8a4a2a"/>'+"".join(RC(cx+(-122+i*13)*s,cy-54*s,8*s,9*s,"#ffe6a0",2) for i in range(5))+L(f"M{X(190)} {Y(-46)}L{X(262)} {Y(-84)}","#6b4326",5*s)
    for m,h in ((-92,176),(4,206),(96,172)):
        o+=L(f"M{X(m)} {Y(-34)}V{Y(-h-14)}","#6b4326",6*s)
        for k in range(4):
            w=(54-k*8)*(1.06 if m==4 else .94); t=-h+(3-k)*(h-58)/4; hh=(h-58)/4-5
            o+=D(f"M{X(m-w)} {Y(t+hh)}Q{X(m)} {Y(t+hh-9)} {X(m+w)} {Y(t+hh)}L{X(m+w-7)} {Y(t)}H{X(m-w+7)}Z","#fffaf0")+D(f"M{X(m+w*.25)} {Y(t+hh-6)}L{X(m+w)} {Y(t+hh)}L{X(m+w-7)} {Y(t)}H{X(m+w*.25)}Z","#d8dfea")+L(f"M{X(m-w+5)} {Y(t)}H{X(m+w-5)}","#6b4326",2.6*s)
        o+=f'<path d="M{X(m)} {Y(-h-14)}l{f(20*s)} {f(5*s)}l{f(-20*s)} {f(6*s)}Z" fill="#c8323a"/>'
    for a,b2,c,d2 in ((96,-150,250,-78),(96,-110,214,-60),(96,-74,186,-52)): o+=D(f"M{X(a+4)} {Y(b2)}L{X(c)} {Y(d2)}Q{X((a+c)/2)} {Y(d2-2)} {X(a+22)} {Y(d2-6)}Z","#f3ecdd",'opacity=".95"')
    return o
H.add(470,clip(528,452,1.06))
H.ground(RC(330,300,26,130,"#c98d55",3)+"".join(L(f"M330 {y}h26","#a56c3b",2) for y in range(306,430,10)))
# lighthouse on its own rocks
H.ground(D(smooth([(800,600),(840,560),(900,556),(944,590),(936,640),(880,664),(820,650)]),"#8d8f98",'transform="translate(0 9)"')+D(smooth([(800,600),(840,560),(900,556),(944,590),(936,640),(880,664),(820,650)]),"#a9d977"))
H.add(632,EL(906,622,40,17,"#1d3b3a",'opacity=".2"')+D("M842 616L852 440H892L902 616A30 15 0 0 1 842 616Z","#ffffff")+"".join(D(f"M{f(842+(616-a)*.0568)} {a}A30 13 0 0 0 {f(902-(616-a)*.0568)} {a}V{a-34}A28 12 0 0 1 {f(842+(616-a+34)*.0568)} {a-34}Z","#d9343c") for a in (606,538,472+4))+D("M876 630L880 440H892L902 616Q894 628 876 630Z","#1d1b3a",'opacity=".14"')+EL(872,440,28,12,"#22335c")+RC(856,408,32,30,"#fff2b8",3)+L("M866 408V438M878 408V438","#22335c",2.5)+D("M848 410Q872 372 896 410Q872 420 848 410Z","#d9343c")+EL(872,384,4,6,"#e7bd55")+RC(864,592,16,24,"#5b3a2a",7))
b(892,598,44,30,26,"#d9343c","#ffffff",(1,2),"gx",wc="#3a5b76")
for i in range(9): x=430+i*30; hh=26+18*math.sin(i/8*math.pi); H.add(330,L(f"M{x} 330Q{x-3} {f(330-hh)} {x-9} {f(330-hh*.4)}M{x} 330Q{x+3} {f(330-hh)} {x+9} {f(330-hh*.4)}","#ffffff",3.4,'opacity=".9"')+EL(x,331,9,3.4,"#d9f6ff",'opacity=".8"'))
for x,y,c in ((168,300,"#e2574c"),(196,338,"#2f8f9a"),(166,420,"#ffb03c"),(200,470,"#e2574c"),(170,540,"#2f8f9a"),(890,300,"#ffb03c"),(916,336,"#e2574c"),(892,470,"#2f8f9a"),(924,482,"#ffb03c"),(300,206,"#ffb03c"),(352,200,"#e2574c"),(596,196,"#2f8f9a"),(672,204,"#e2574c"),(780,206,"#ffb03c"),(826,214,"#2f8f9a")): H.add(y,EL(x,y+3,11,5,"#fff7ea")); use(H,"um",x,y,2.6,c)
for x,y in ((-4,196),(150,206),(150,316),(4,316),(150,436),(2,540),(140,560),(248,196),(400,196),(632,198),(730,190),(854,196),(942,206),(938,320),(1080,330),(938,444),(1080,470),(942,592),(1084,596),(1030,628),(60,600),(110,630),(190,610),(990,630)): use(H,"pm",x,y,3.1+R.random()*.5)
for x,y in ((40,560),(90,560),(280,186),(610,190),(960,316),(1000,316),(966,610),(1010,606),(20,420),(20,310),(700,186),(1040,190)): use(H,"bu",x,y,3)
for x0,y0,n in ((236,226,1),(850,226,1)): pass
pts=[(212,236),(330,212),(450,198),(540,196),(640,198),(760,212),(872,236),(896,340),(900,460),(898,556)]
for (a,b1),(c,d1) in zip(pts,pts[1:]):
    H.add(max(b1,d1)+1,L(f"M{a} {b1-40}Q{(a+c)/2} {(b1+d1)/2-22} {c} {d1-40}","#6b4326",1.6)+"".join(EL(a+(c-a)*t,b1-40+(d1-b1)*t+4*t*(1-t)*9,3.2,3.2,"#ffe27a") for t in (.15,.32,.5,.68,.85)))
for a,b1 in pts: H.add(b1,L(f"M{a} {b1}V{b1-42}","#22335c",3.4)+EL(a,b1-43,4.6,4.6,"#fff2b8"))
boat(H,300,580,2.1,top="#2f8f9a"); boat(H,700,620,1.9,top="#e2574c",flip=-1); boat(H,290,440,1.2,top="#ffb03c")
for _ in range(120):   # people, just dots
    x,y=R.choice([(R.uniform(150,240),R.uniform(210,560)),(R.uniform(860,945),R.uniform(210,560)),(R.uniform(230,860),R.uniform(172,232)),(R.uniform(900,1070),R.uniform(372,424))]); H.add(y,EL(x,y,2.6,2.2,"#1d3b3a",'opacity=".25"')+RC(x-2,y-8,4,8,R.choice(["#e2574c","#2f6fc9","#ffb03c","#ffffff","#3fa35a","#8740b5"]),1.6)+EL(x,y-10,2.2,2.2,R.choice(["#eebd98","#c98a63","#8a5638"])))
hx,hy,hw,hd=PL["harbor"]; S.add(hy+hd,f'<g transform="translate({hx} {hy}) scale(.25)">{H.out()}</g>')
# ───────────── Ironworks Factory Resort
x,y,w,d=PL["iron"]; plaza([(x-4,y+4),(x+w+2,y),(x+w+4,y+d),(x+60,y+d+6),(x-6,y+d)],"#d8c3a0")
box(S,x+6,y+22,124,52,38,"#8b97a3","#b2543a",(4,15),"saw",rh=9,wc="#ffe6a0"); box(S,x+138,y+34,48,104,32,"#77838f","#a34a34",(3,6),"gx",rh=10,wc="#ffe6a0"); box(S,x+6,y+96,52,58,30,"#77838f","#b2543a",(3,6),"gx",rh=9,wc="#ffe6a0",door=9)
for i in range(3): cyl(S,x+24+i*20,y+24,4.6,58,"#5b3a34","#c0694c",band=(6,"#a34a34"),zz=60); S.add(y+100,"".join(EL(x+27+i*20+k*5,y-38-k*7,4+k*2.2,3.4+k*1.8,"#ffffff",f'opacity="{.75-k*.18:.2f}"') for k in range(4)))
cyl(S,x+172,y+22,11,16,"#4f8f94","#5fa3a8",cone=9)
S.ground(D(smooth([(x+74,y+108),(x+100,y+100),(x+126,y+110),(x+122,y+140),(x+96,y+148),(x+72,y+136)]),"#e9e2d2",'stroke="#e9e2d2" stroke-width="5"')+D(smooth([(x+74,y+108),(x+100,y+100),(x+126,y+110),(x+122,y+140),(x+96,y+148),(x+72,y+136)]),"#4fc3e0"))
for a,b2,c in ((66,120,"#ff8a3c"),(66,134,"#ff8a3c"),(131,122,"#ff8a3c"),(98,154,"#ff8a3c")): use(S,"um",x+a,y+b2,.9,c)
for a,b2 in ((64,102),(130,100),(132,146),(64,152),(186,156),(4,164),(30,166)): use(S,"t0",x+a,y+b2,.75)
# ───────────── Azure Palms
x,y,w,d=PL["azure"]; plaza([(x-6,y+6),(x+60,y-10),(x+w,y-2),(x+w+4,y+d),(x+80,y+d+6),(x-4,y+d)],"#f6e6bf")
for a,b2,c,e in ((8,6,154,30),(8,44,32,80),(130,44,32,80)): box(S,x+a,y+b2+4,c,e,32,"#2aa7a0","#ffffff",(3,14 if c>40 else 4),"gx" if c>40 else "hip",rh=8,wc="#6cc7d9",door=8)
cyl(S,x+85,y+36,13,42,"#f0a93c","#ffffff",cone=14,win=(3,4),wc="#6cc7d9",zz=4)
pl=[(x+52,y+66),(x+76,y+56),(x+104,y+64),(x+118,y+88),(x+104,y+112),(x+74,y+118),(x+50,y+100)]; S.ground(D(smooth(pl),"#ffffff",'stroke="#ffffff" stroke-width="4"')+D(smooth(pl),"#38c1de")+EL(x+84,y+88,13,8,"#a3d977")); use(S,"pm",x+82,y+90,.8); use(S,"pm",x+89,y+88,.7)
for i in range(8): use(S,"um",x+R.choice([46,122])+R.uniform(-2,2),y+60+i*7.5,.8,R.choice(["#ff7f6a","#2aa7a0"]))
for a,b2 in ((2,46),(46,52),(124,50),(168,50),(2,86),(168,92),(2,128),(46,124),(124,126),(168,130),(60,128),(84,130),(106,128),(20,2),(56,-2),(110,-2),(150,2)): use(S,"pm",x+a,y+b2,.95)
# ───────────── Lunar Dunes
x,y,w,d=PL["lunar"]; pts=[(x-6,y+10),(x+90,y-8),(x+w+4,y+6),(x+w+8,y+130),(x+w,y+d+2),(x+110,y+d+8),(x-6,y+d-4),(x-10,y+130)]; plaza(pts,"#e9b888")
for _ in range(26): a,b2=x+R.uniform(6,w-6),y+R.uniform(8,d-8); r=R.uniform(3,8); S.ground(EL(a,b2,r,r*.6,"#d79f6c")+EL(a+.6,b2+.8,r*.8,r*.44,"#c78a58"))
cyl(S,x+116,y+58,38,16,"#eef3f7","#cfd8e2",dome=26,win=(1,9),wc="#ffb45e")
for dx in (-1,1): cyl(S,x+116+dx*56,y+66,17,12,"#eef3f7","#cfd8e2",dome=13,win=(1,5),wc="#ffb45e")
S.add(y+52,"".join(L(f"M{f(x+116+k*36)} {f(y+30)}Q{f(x+116+k*18)} {f(y+2)} {f(x+116)} {f(y+2)}","#b9c4d0",1.4) for k in (-1,1)))
for row,(yy,n) in enumerate(((102,3),(146,3),(190,3),(232,3))):
    for i in range(n):
        if row in(1,2) and i==1: continue
        box(S,x+12+i*74,y+yy,60,22,20,("#d9693f","#7a6ad0","#3f9fb0","#d9693f")[row],"#f4efe8",(2,9),"flat",wc="#8fb4c8",units=1)
S.ground(D(smooth([(x+94,y+150),(x+116,y+142),(x+140,y+152),(x+144,y+186),(x+118,y+200),(x+92,y+188)]),"#ffffff",'stroke="#ffffff" stroke-width="4"')+D(smooth([(x+94,y+150),(x+116,y+142),(x+140,y+152),(x+144,y+186),(x+118,y+200),(x+92,y+188)]),"#35bfe0")); cyl(S,x+118,y+174,6,3,"#e9b888","#c78a58",cone=12)
for a,b2 in ((6,80),(226,84),(4,136),(228,140),(6,184),(228,190),(6,228),(230,232),(84,140),(150,140),(84,206),(152,206),(78,96),(154,98)): use(S,"pm",x+a,y+b2,.8)
# ───────────── ESPN Stadium and its hotel
x,y,w,d=PL["stad"]; cx,cy=x+100,y+52
plaza([(x-24,y-16),(cx,y-34),(x+w+22,y-14),(x+w+28,y+60),(x+w+10,y+d+14),(cx,y+d+22),(x-14,y+d+14),(x-32,y+60)],"#dfe2e8")
def oval(a,q,yy,c,e=""): return EL(cx,cy+yy,a,q,c,e)
o=EL(cx+22,cy+12,106,60,"#1d3b3a",'opacity=".2"')+oval(102,60,0,"#3a4356")
o+="".join(RC(cx+math.cos(t)*102-1.3,cy+math.sin(t)*60-36,2.6,37,"#d9343c") for t in [math.pi*(i+.5)/22 for i in range(22)])+"".join(RC(cx+math.cos(t)*102+1.6,cy+math.sin(t)*60-9-k*9,5,5.6,"#d7f0fa",.6) for t in [math.pi*(i+.5)/22 for i in range(21)] for k in range(3))
o+=oval(104,61,-37,"#f2f4f7")+oval(97,55.5,-36,"#c8323a")+oval(84,46.5,-32,"#e9ecf1")+oval(80,43.6,-31,"#30405f")+oval(66,34.6,-26,"#e9ecf1")+oval(62,32,-25,"#c8323a")+oval(52,26,-21,"#4fae4a")
o+="".join(P([(cx-44+i*11,cy-21-20),(cx-38.5+i*11,cy-21-20),(cx-38.5+i*11,cy-21+20),(cx-44+i*11,cy-21+20)],"#5fc058",'opacity=".8"') for i in range(8))+L(f"M{f(cx-44)} {f(cy-41)}h88v40h-88ZM{f(cx)} {f(cy-41)}v40","#ffffff",1)+oval(6,4.4,-21,"none",'stroke="#fff" stroke-width="1"')
o+=RC(cx-22,cy-108,44,15,"#1b2233",2)+RC(cx-19.5,cy-105.6,39,10,"#4fb6ff",1)+L(f"M{f(cx-16)} {f(cy-93)}v7M{f(cx+16)} {f(cy-93)}v7","#1b2233",2)
for k in (-1,1): o+=L(f"M{f(cx+k*92)} {f(cy-34)}v-34","#ffffff",3)+RC(cx+k*92-7,cy-74,14,7,"#fff7cf",1.4)
S.add(cy+60,o)
x,y,w,d=PL["espn"]; plaza([(x-6,y+16),(x+100,y+4),(x+w+6,y+16),(x+w+4,y+d+8),(x+100,y+d+16),(x-4,y+d+8)],"#dfe2e8")
q=[(x+14,y+16),(x+w-14,y+16),(x+w-8,y+36)]+[(x+100+92*math.cos(t),y+38+16*math.sin(t)) for t in [math.pi*i/12 for i in range(1,12)]]+[(x+8,y+36)]
S.add(y+40,P([(a+26,b2+7) for a,b2 in q],"#1d3b3a",'opacity=".2"')); ext(S,q,56,"#e9edf3","#b9c2cf",rows=6,wc="#7fb4d2")
S.add(y+56,"".join(L("M"+"L".join(f(a)+" "+f(b2-k) for a,b2 in q[2:]),"#e0303a",1.5) for k in (18.5,37.5,55))+"".join(RC(x+a,y+53-c,15,34,k,1.5) for a,c,k in ((38,46,"#2f6fc9"),(94,43.5,"#f0a02f"),(148,46,"#2fa35a")))+RC(x+86,y+42,28,12,"#c8323a",3))
cyl(S,x+100,y+76,7,2,"#4fb6ff","#ffffff",dome=9); 
for i,(a,c) in enumerate(((14,"#d9774a"),(60,"#3f7fc9"),(122,"#3f7fc9"),(164,"#d9774a"))): S.ground(RC(x+a,y-20,32,18,c,1)+RC(x+a+1.6,y-18.4,28.8,14.8,"none",0,'stroke="#fff" stroke-width=".9"')+L(f"M{f(x+a+16)} {f(y-18.4)}v14.8","#fff",.9))
for i in range(19): use(S,"pm",-580+i*31,612,1.15); 
for i in range(18): use(S,"pm",-566+i*31,588,.9); use(S,"pm",-566+i*31,636,.9)
for i in range(46):
    a,b2=R.uniform(-590,0),R.choice([R.uniform(330,352),R.uniform(645,705),R.uniform(440,580)])
    if not(-560<a<-280 and 410<b2<600) and not(-360<a<-130 and b2<450): use(S,R.choice(["t0","t3","bu","t1"]),a,b2,.9)
path(f"M-270 440Q-262 520 -290 560",9); path("M-240 446Q-180 520 -60 540T10 560",7); path("M-300 545Q-160 575 0 520",6); fountain(S,-150,500,20,6)
for i in range(14): a=i/14*6.283; use(S,"bu",-150+math.cos(a)*29,500+math.sin(a)*23,1.1)
# ───────────── Omni Stonegate
x,y,w,d=PL["omni"]; plaza([(x-4,y+8),(x+70,y-6),(x+w+4,y+8),(x+w+2,y+d),(x+60,y+d+4),(x-6,y+d-4)],"#e3c9a1")
box(S,x+8,y+14,122,26,42,"#c9a77c","#d9bd94",(4,15),"flat",wc="#5f93a8",units=3); box(S,x+8,y+40,28,38,26,"#b98f63","#cfae83",(2,3),"flat",wc="#5f93a8"); box(S,x+102,y+40,28,38,26,"#b98f63","#cfae83",(2,3),"flat",wc="#5f93a8")
box(S,x+52,y+38,34,14,50,"#a8683f","#c98a5a",(5,4),"flat",wc="#ffe6a0"); S.ground(D(smooth([(x+46,y+66),(x+70,y+60),(x+94,y+66),(x+90,y+80),(x+50,y+80)]),"#4fc3e0",'stroke="#fff" stroke-width="3"'))
for a,b2 in ((2,84),(40,86),(100,86),(136,82),(136,30),(2,30)): use(S,"t3",x+a,y+b2,.8)
# ───────────── Celestia Gardens Resort and Celestial Park
x,y,w,d=PL["cg"]; plaza([(x-4,y+6),(x+80,y-8),(x+w+4,y+6),(x+w+4,y+d),(x+80,y+d+6),(x-4,y+d)],"#e7dcc4")
box(S,x+8,y+18,138,26,32,"#2f3f86","#f3ecdd",(3,16),"hip",rh=9,wc="#7a8fd0"); box(S,x+8,y+50,26,58,26,"#2f3f86","#f3ecdd",(2,3),"hip",rh=8,wc="#7a8fd0"); box(S,x+120,y+50,26,58,26,"#2f3f86","#f3ecdd",(2,3),"hip",rh=8,wc="#7a8fd0"); cyl(S,x+77,y+42,15,38,"#e7bd55","#fbf6ea",dome=17,win=(2,5),wc="#7a8fd0")
fountain(S,x+77,y+82,16,1)
for k in (-1,1):
    for j in range(3): S.ground(EL(x+77+k*28,y+66+j*16,8,4.4,("#e87fa8","#ffd75e","#b18be0")[j]))
for a,b2 in ((44,62),(110,62),(44,108),(110,108),(4,112),(152,112),(77,114)): use(S,"t1",x+a,y+b2,.7)
x,y,w,d=PL["cpark"]; cx,cy=x+160,y+116; lawn([(x-4,y+10),(x+160,y-8),(x+w+4,y+8),(x+w+8,y+110),(x+w,y+d-4),(x+160,y+d+4),(x,y+d-4),(x-10,y+110)],"#a9df7c"); paved.append(sbox(x,y,x+w,y+d))
for k in range(8): a=k/8*6.283+.39; path(f"M{f(cx)} {f(cy)}L{f(cx+math.cos(a)*150)} {f(cy+math.sin(a)*98)}",7)
S.ground(EL(cx,cy,88,60,"none",f'stroke="#d2bf96" stroke-width="9"')+EL(cx,cy,88,60,"none",f'stroke="#ead9b4" stroke-width="7"')+EL(cx,cy,150,100,"none",f'stroke="#ead9b4" stroke-width="7"')+EL(cx,cy,42,32,"#ead9b4"))
fountain(S,cx,cy,28,6); S.add(cy+1,EL(cx,cy-20,8,8,"#e7bd55")+EL(cx-2.4,cy-22.6,2.6,2.6,"#fff3c0")+L(f"M{f(cx-15)} {f(cy-16)}Q{f(cx)} {f(cy-8)} {f(cx+15)} {f(cy-24)}","#e7bd55",1.6)+L(f"M{f(cx)} {f(cy-12)}v10","#e7bd55",2.4))
for i in range(5): a=i/5*6.283-1.2; fountain(S,cx+math.cos(a)*118,cy+math.sin(a)*78,8,1)
cyl(S,cx+4,y+36,25,20,"#8fd0e6","#cdeefa",dome=16,win=(1,8),wc="#5f93a8"); cyl(S,cx+4,y+37,13,36,"#8fd0e6","#cdeefa",dome=11,win=(1,5),wc="#5f93a8",zz=2,sh=False)
box(S,x+20,y+28,44,26,24,"#8740b5","#fff3dc",(1,5),"gx",wc="#ffcf5e",awn="#d9343c",door=7); box(S,x+w-78,y+26,58,30,20,"#2f6f5a","#fff3dc",(1,7),"gx",wc="#ffcf5e",awn="#2f6f5a",door=7); box(S,x+w-60,y+d-34,40,24,22,"#2f3f86","#fbf6ea",(1,5),"hip",wc="#ffcf5e",door=7)
for i in range(3): S.ground(RC(x+14+i*30,y+d-30,26,16,"#3a4a9a",1)+RC(x+15.4+i*30,y+d-28.6,23.2,13.2,"none",0,'stroke="#ffd75e" stroke-width=".9"')+L(f"M{f(x+27+i*30)} {f(y+d-28.6)}v13.2","#ffd75e",.9))
for _ in range(95):
    a,b2=R.uniform(x+4,x+w-4),R.uniform(y+8,y+d-4); q=((a-cx)/88)**2+((b2-cy)/60)**2; q2=((a-cx)/150)**2+((b2-cy)/100)**2
    if abs(q-1)>.3 and abs(q2-1)>.17 and q>.35 and not(b2<y+62) and not(b2>y+d-40 and (a<x+112 or a>x+w-70)): use(S,R.choice(["t0","t3","t1","pm"]),a,b2,.8)
# ───────────── Vallée Reserve golf
x,y,w,d=PL["golf"]; lawn([(x-6,y+4),(x+150,y-12),(x+w+4,y),(x+w+10,y+150),(x+w,y+d-4),(x+150,y+d+8),(x,y+d),(x-12,y+150)],"#8fce62"); paved.append(sbox(x,y,x+w,y+d))
for i,(pt,g) in enumerate((([(30,250),(24,160),(40,70),(66,40)],(66,36)),([(96,30),(150,24),(210,40),(270,30)],(274,30)),([(280,70),(286,140),(262,200)],(258,206)),([(230,262),(170,240),(110,266)],(104,266)),([(86,220),(96,150),(130,100)],(134,94)),([(170,90),(214,120),(206,190),(168,206)],(162,206)))):
    dd="M"+f(x+pt[0][0])+" "+f(y+pt[0][1]); S.ground(D(smooth([(x+a,y+b2) for a,b2 in pt],False),"none",'stroke="#b6e886" stroke-width="26" stroke-linecap="round"')+D(smooth([(x+a,y+b2) for a,b2 in pt],False),"none",'stroke="#c6f096" stroke-width="12" stroke-linecap="round"')+EL(x+g[0],y+g[1],12,8.6,"#6fd07a")+"".join(EL(x+g[0]+k*17,y+g[1]+R.uniform(-4,8),6,3.8,"#f6e6bf") for k in (-1,1)))
    S.add(y+g[1],L(f"M{f(x+g[0])} {f(y+g[1])}v-15","#ffffff",1.2)+P([(x+g[0],y+g[1]-15),(x+g[0]+8,y+g[1]-12.4),(x+g[0],y+g[1]-10)],"#d9343c"))
for a,b2,r in ((140,160,24),(236,232,15),(54,120,0)): 
    if r: S.ground(EL(x+a,y+b2,r+2.6,r*.7+2.2,"#efdcae")+EL(x+a,y+b2,r,r*.7,"#4db7dc"))
holes=[]
for _ in range(85):
    a,b2=R.uniform(4,w-4),R.uniform(10,d-4)
    lines=[LineString(p).distance(Point(a,b2)) for p in ([(30,250),(24,160),(40,70),(66,40)],[(96,30),(150,24),(210,40),(270,30)],[(280,70),(286,140),(262,200)],[(230,262),(170,240),(110,266)],[(86,220),(96,150),(130,100)],[(170,90),(214,120),(206,190),(168,206)])]
    if min(lines)>21 and math.hypot(a-140,(b2-160)*1.4)>32 and math.hypot(a-236,(b2-232)*1.4)>22: use(S,R.choice(["t0","t1","t2"]),x+a,y+b2,.85)
x,y,w,d=PL["club"]; plaza([(x-2,y+4),(x+80,y-4),(x+w,y+4),(x+w,y+d),(x-2,y+d)],"#e7dcc4"); box(S,x+8,y+18,64,30,22,"#3f4a55","#f3ecdd",(2,8),"gx",wc="#ffcf5e",door=8); box(S,x+84,y+14,62,28,26,"#2f3a44","#cfd8e2",(3,9),"flat",wc="#ffcf5e",units=1)
# ───────────── Elemental Lands: just the big shapes for now, each land gets drawn properly later
x,y,w,d=PL["lands"]
S.ground(RC(384,274,665,322,"#9fd873",60)+RC(384,8,420,244,"#a7dcc0",56)+RC(826,8,223,244,"#d8b9a4",48)); paved.append(sbox(344,0,1090,650))
path("M716 660V520M716 520Q560 540 470 470T440 330Q520 300 640 330M716 520Q880 540 960 470T990 330Q900 300 790 330M640 330Q716 300 790 330M640 330Q620 280 600 236M800 330Q880 280 930 236",15)
S.ground(EL(716,520,64,42,"#ead9b4")+EL(716,455,56,26,"#b6e886")); fountain(S,716,520,34,7)
box(S,560,612,120,22,24,"#c8523a","#fbeedd",(1,9),"gx",wc="#5f93a8"); box(S,752,612,120,22,24,"#c8523a","#fbeedd",(1,9),"gx",wc="#5f93a8"); S.add(636,"".join(RC(a,590,10,46,"#fbeedd",2)+P([(a-3,590),(a+5,576),(a+13,590)],"#2f8f9a") for a in (686,736))+RC(684,588,64,12,"#2f6f9f",4))
box(S,654,392,124,30,30,"#e9edf3","#ffffff",(2,13),"flat",wc="#8fa9c4"); box(S,690,404,52,28,34,"#dfe5ec","#ffffff",None,"gy",rh=11,wc="#ffffff"); S.add(433,"".join(RC(692.5+i*8.6,401,3.4,31,"#e4e9f0") for i in range(6))+RC(688,430,56,3,"#dfe5ec")+L("M716 388v-26","#8d96a5",1.4)+P([(716,362),(732,365),(716,372)],"#c8323a"))
def mtn(cx,cy,w,h,c,snow=None):
    o=EL(cx+h*.3,cy,w*.62,w*.2,"#1d3b3a",'opacity=".18"')+P([(cx-w/2,cy),(cx-w*.3,cy-h*.5),(cx-w*.12,cy-h*.72),(cx,cy-h),(cx+w*.16,cy-h*.66),(cx+w*.34,cy-h*.42),(cx+w/2,cy),(cx,cy+w*.09)],c)+P([(cx,cy-h),(cx+w*.16,cy-h*.66),(cx+w*.34,cy-h*.42),(cx+w/2,cy),(cx,cy+w*.09),(cx+w*.05,cy-h*.4)],shade(c,-.2))
    if snow: o+=P([(cx,cy-h),(cx+w*.1,cy-h*.79),(cx+w*.03,cy-h*.7),(cx-w*.03,cy-h*.78),(cx-w*.1,cy-h*.72),(cx-w*.08,cy-h*.8)],snow)
    S.add(cy,o)
mtn(466,384,110,92,"#7f8b98","#ffffff"); mtn(430,404,70,54,"#8d99a6","#ffffff")
S.add(420,L("M936 418L950 346M964 418L950 346M941 392H959M944 372H956","#8a6a4a",4)+L("M950 350V318","#8a6a4a",3)+EL(957,420,18,6,"#1d3b3a",'opacity=".18"'))
for a,b2,h,c in ((872,372,40,"#2f6b8f"),(898,364,54,"#2f6b8f"),(886,384,30,"#3f7f9f")): cyl(S,a,b2,8,h,c,"#d9cfe6",cone=18,win=(2,2),wc="#ffe6a0")
for i,(a,c) in enumerate(((560,"#e87fa8"),(588,"#ffd75e"),(616,"#7ac6e8"))): cyl(S,a,476,10,14,c,"#ffffff",cone=14,band=(4,c))
for a,b2,rf,wl in ((800,470,"#c8523a","#fbe3c2"),(836,474,"#3f8f5c","#ffe9d6"),(872,482,"#d98a2f","#fff3dc"),(908,470,"#2f6f9f","#fbe3c2"),(520,500,"#8a4a34","#e9c89a"),(480,520,"#2f6b4c","#e9c89a")): box(S,a,b2,28,20,18,rf,wl,(1,4),"gx",wc="#5f93a8")
for _ in range(150):
    a,b2=R.uniform(392,1044),R.uniform(290,592); 
    if math.hypot((a-716)/110,(b2-500)/90)>1 and not(640<a<800 and b2<440): use(S,"t2" if a<560 and b2<470 else R.choice(["t0","t1","t3","t2" if a<520 else "t0"]),a,b2,.85) if min(LineString(l).distance(Point(a,b2)) for l in ([(716,660),(716,520),(560,528),(470,470),(440,390),(440,330),(520,312),(640,330),(790,330),(990,330),(1000,400),(960,470),(880,525),(716,520)],[(800,460),(940,480)],[(470,520),(550,510)]))>17 else None
# water
lg=[(480,120),(540,88),(620,84),(700,100),(740,140),(700,186),(600,196),(510,176)]; S.ground(D(smooth(lg),"#ead9b4",'stroke="#ead9b4" stroke-width="26"')+D(smooth(lg),"#4db7dc")); S.add(160,f'<g transform="translate(560 150) scale(.26)">{clip(0,0,1)}</g>'.replace("#24395f","#3b2418").replace("#fffaf0","#2f2a3a").replace("#d8dfea","#1f1b28"))
for a,b2 in ((720,70),(752,78),(690,60)): cyl(S,a,b2,9,46,"#c8763f","#a85a34",dome=8,win=(3,3),wc="#ffcf5e")
box(S,640,44,56,30,34,"#8f5a3c","#a8683f",(2,6),"saw",rh=7,wc="#ffcf5e"); mtn(430,118,84,64,"#d9773f"); mtn(462,136,60,40,"#c8652f"); mtn(424,196,70,46,"#e08a4f")
cyl(S,756,206,20,12,"#5fc4d6","#2f6f8f",dome=15,win=(1,6),wc="#aef0ff"); cyl(S,726,222,11,8,"#5fc4d6","#2f6f8f",dome=8)
for _ in range(70):
    a,b2=R.uniform(396,796),R.uniform(24,246)
    if not Polygon(lg).buffer(24).contains(Point(a,b2)) and not(630<a<790 and (b2<92 or b2>186)) and not(400<a<486 and 80<b2<206): use(S,R.choice(["pm","t0","pm","t1"]),a,b2,.85)
# fire
for a,b2,ww,h in ((842,44,40,30),(888,38,34,38),(930,44,42,28),(980,50,44,34),(842,110,34,26),(990,120,40,28),(850,170,40,24),(976,186,46,26)): box(S,a,b2,ww,24,h,"#8f2f22","#efe6dc",(2,5),"hip",rh=7,wc="#ffb03c")
box(S,900,104,66,34,58,"#4a2a2a","#e9dccd",(5,8),"hip",rh=12,wc="#ff9f3c"); 
for a,b2 in ((880,150),(986,160),(934,210)): S.add(b2,EL(a,b2,7,4,"#4a2a2a")+D(f"M{a-5} {b2}Q{a-7} {b2-9} {a} {b2-20}Q{a+7} {b2-9} {a+5} {b2}Z","#ff7a1f")+D(f"M{a-2.6} {b2}Q{a-3} {b2-5} {a} {b2-12}Q{a+3} {b2-5} {a+2.6} {b2}Z","#ffe08a"))
for a,b2 in ((836,96),(836,156),(1040,60),(1040,110),(1040,170),(840,232),(900,240),(960,240),(1020,236)): use(S,"t1",a,b2,.8)
path("M812 -30V20",10,"#d9a86c"); S.ground(L("M812 -160V-30","#8a5a34",15)+L("M812 -160V-30","#dba970",11)+"".join(L(f"M806.5 {yy}h11","#b57c47",.9) for yy in range(-158,-30,6))); path("M812 -160Q820 -168 860 -176T905 -200",9)
# ───────────── Elemental BETA: rough shapes for now
x,y,w,d=PL["beta"]; cx,cy=x+w/2,y+d/2; pts=[]
for i in range(8):
    for t,r in ((-.5,.86),(-.28,1),(.28,1),(.5,.86)): a=(i+t)/8*6.283; pts.append((cx+math.cos(a)*w/2*r*1.0,cy+math.sin(a)*d/2*r*1.0))
S.ground(P(pts,"#b9b28f",'transform="translate(0 4)"')+P(pts,"#cfd6c0")); paved.append(Polygon(pts).buffer(8))
for a0,c in ((200,"#e9a56c"),(272,"#7fd693"),(344,"#e6a3c4"),(56,"#3f5670"),(128,"#c98a6a")):
    q=[(cx,cy)]+arc(cx,cy,w*.41,a0-30,a0+30,.74); S.ground(P(q,c))
S.ground(EL(cx,cy,56,42,"#ead9b4")); path(f"M{f(cx)} {f(cy)}m-120 0a120 86 0 1 0 240 0a120 86 0 1 0 -240 0",13); path(f"M{f(x-10)} {f(cy)}H{f(cx)}",13)
cyl(S,cx,cy+4,26,8,"#f4f7fa","#cfd8e2",dome=36)
for a,b2,ww,h,c in ((-168,-54,84,66,"#c8562f"),(-134,-30,62,44,"#d9693f"),(-190,-16,50,34,"#c8562f")): mtn(cx+a,cy+b2,ww,h,c)
for a,b2,h in ((-22,-118,34),(22,-118,34),(0,-112,64)): cyl(S,cx+a,cy+b2+20,11,h,"#1f8f52","#8fe0a4",cone=24,win=(3,3),wc="#fff2b8")
for a,b2,c in ((44,-96,"#2fa35a"),(-52,-92,"#2fa35a")): box(S,cx+a-14,cy+b2-10,28,20,18,c,"#d9f6df",(1,4),"hip",wc="#fff2b8")
for i,(a,b2,c) in enumerate(((134,-62,"#e2574c"),(164,-40,"#ffb03c"),(130,-20,"#4fa8e0"),(172,-6,"#a36ad0"))): box(S,cx+a-13,cy+b2-9,26,19,18,c,"#fff3dc",(1,3),"gy",rh=9,wc="#3a5b76")
box(S,cx+54,cy+70,72,40,26,"#0f1c2b","#14283c",(1,8),"flat",wc="#38d6ff"); S.add(cy+112,L(f"M{f(cx+58)} {f(cy+48)}h64v32h-64Z","#38d6ff",1.6)); cyl(S,cx+146,cy+70,15,10,"#16324a","#0f1c2b",dome=8,band=(3,"#38d6ff"))
for a,b2 in ((-120,66),(-84,82),(-50,96),(-110,104)): box(S,cx+a-14,cy+b2-8,30,18,20,"#7a4a3a","#b5633f",(2,5),"flat",wc="#ffe6a0")
for _ in range(110):
    t,r=R.uniform(0,6.283),R.uniform(.3,.93); a,b2=cx+math.cos(t)*w/2*r,cy+math.sin(t)*d/2*r; q=((a-cx)/120)**2+((b2-cy)/86)**2
    if abs(q-1)>.32 and abs(b2-cy)>12 and not(cx+40<a<cx+170 and cy+40<b2<cy+120) and not(b2<cy-60 and abs(a-cx)<70): use(S,R.choice(["t0","t1","t3"]) if a>cx-90 or b2>cy+30 else "bu",a,b2,.72)
# Gearline Hotel: a glass gear
x,y,w,d=PL["gear"]; cx,cy=x+w/2,y+d*.56; plaza([(x,y+10),(x+w/2,y),(x+w,y+10),(x+w,y+d),(x,y+d)],"#dfe2e8"); g=[]
for i in range(10):
    for t,r in ((-.46,50),(-.26,62),(.26,62),(.46,50)): a=(i+t+.5)/10*6.283; g.append((cx+math.cos(a)*r,cy+math.sin(a)*r*.78))
o=P([(a+16,b2+5) for a,b2 in g],"#1d3b3a",'opacity=".2"')
for k in range(0,37,3): o+=P([(a,b2-k) for a,b2 in g],"#7fc4de" if (k//3)%2 else "#4f97bb")
S.add(cy+48,o+P([(a,b2-38) for a,b2 in g],"#dfe9ee")+P([(cx+(a-cx)*.93,cy-38+(b2-cy)*.93) for a,b2 in g],"#a9b6c2")+EL(cx,cy-38,25,19,"#e9eef3")+EL(cx,cy-36,22,16.6,"#5c8f4f")+EL(cx,cy-35,10,7,"#4db7dc"))
# Elemental Campus: brick buildings on real streets
x,y,w,d=PL["campus"]; lawn([(x-4,y),(x+w/2,y-8),(x+w+4,y),(x+w+6,y+d/2),(x+w,y+d+6),(x+w/2,y+d+10),(x-4,y+d+6),(x-10,y+d/2)],"#a3d977"); paved.append(sbox(x-4,y,x+w,y+d))
for i in range(4): S.ground(L(f"M{f(x+6)} {f(y+20+i*88)}H{f(x+w-6)}M{f(x+14+i*92)} {f(y+14)}V{f(y+d-10)}","#e4e2cf",15))
for i in range(4): S.ground(L(f"M{f(x+6)} {f(y+20+i*88)}H{f(x+w-6)}M{f(x+14+i*92)} {f(y+14)}V{f(y+d-10)}","#979ca8",11))
for i in range(3):
    for j in range(3):
        a,b2=x+26+i*92,y+34+j*88
        if (i,j)==(1,1): fountain(S,a+34,b2+32,16,1); [use(S,"t0",a+c,b2+e,.8) for c,e in ((6,14),(62,14),(6,60),(62,60),(34,66))]; continue
        c=R.choice(["#b5533a","#a8472f","#c06a48"]); k=R.choice([0,1]); box(S,a+2,b2+18,66,28,R.choice([26,32,38]),R.choice(["#6d7682","#5b636f","#7f5a48"]),c,(3,9),R.choice(["flat","hip","gx"]),rh=8,wc="#ffe6a0",units=1); [use(S,R.choice(["t0","t3"]),a+4+e*15,b2+62,.7) for e in range(5)]
# boats
for a,b2,s,c,fl in ((-20,-88,.62,"#2aa7a0",1),(360,-92,.62,"#e2574c",1),(620,-98,.55,"#ffb03c",-1),(1000,-90,.62,"#2aa7a0",-1),(1300,-96,.55,"#e2574c",1),(132,-330,.5,"#ffb03c",1)): boat(S,a,b2,s,top=c,flip=fl)
# ───────────── the woods: fill everything that's left
keep=unary_union([roads.buffer(9),water.buffer(10)]+[sbox(a-7,b2-6,a+c+7,b2+e+12) for a,b2,c,e in LOTS]+[q.buffer(9) for q in paved]+[sbox(-595,322,16,735),sbox(PL["harbor"][0]-10,-322,472,-140),sbox(-600,-600,-600,-600)])
kp=prep(keep); n=0; yy=Y0-10
lots_front=[(a,b2,c,e) for a,b2,c,e in LOTS]
while yy<Y1+26:
    xx=X0-10+R.uniform(0,16)
    while xx<X1+12:
        a,b2=xx+R.uniform(-5,5),yy+R.uniform(-4.5,4.5)
        if not kp.contains(Point(a,b2)) and not kp.contains(Point(a,b2-14)):
            v=math.sin(a*.008+1)*math.cos(b2*.011)+R.uniform(-.7,.7); use(S,"t2" if v>.75 else "t1" if v>.1 else "t0" if v>-.7 else "t3",a,b2,R.uniform(.92,1.3)); n+=1
        xx+=17.5
    yy+=13.5
print("trees",n)
LABELS=[("Elemental Lands",716,-22,1.5),("Element Earth",716,560,1),("Element Water",596,226,1),("Element Fire",938,226,1),("Elemental Harbor",322,-150,1),("The Mariner",260,-328,.8),("Ironworks Factory Resort",-25,-156,.8),("Azure Palms Resort",-208,140,.8),("Lunar Dunes Resort",189,262,.8),("ESPN Stadium",-412,592,.9),("Elemental ESPN Sports Resort",-245,452,.8),("Omni Stonegate Resort",1173,534,.8),("Celestial Park",1059,-162,1),("Celestia Gardens Resort",1320,-316,.8),("Vallée Reserve",1608,262,.9),("Elemental BETA",1836,1424,1.4),("Gearline Hotel",1404,1214,.8),("Elemental Campus",2249,1752,.9)]
def label(t,x,y,s):
    fs=17*s; w=len(t)*fs*.56+fs*1.5; h=fs*1.75; return RC(x-w/2,y-h/2+1.6,w,h,"#1d2b45",h/2,'opacity=".28"')+RC(x-w/2,y-h/2,w,h,"#ffffff",h/2)+f'<text x="{f(x)}" y="{f(y+fs*.35)}" font-size="{f(fs)}" text-anchor="middle" fill="#1d3557">{t}</text>'
def title(): 
    x,y=-560,1480; return RC(x,y+7,800,220,"#1d2b45",40,'opacity=".3"')+RC(x,y,800,220,"#fff8e6",40)+RC(x+12,y+12,776,196,"none",30,'stroke="#e7bd55" stroke-width="5"')+f'<text x="{x+400}" y="{y+100}" font-size="64" font-weight="700" text-anchor="middle" fill="#1d3557">Elemental Jacksonville</text><text x="{x+400}" y="{y+164}" font-size="40" text-anchor="middle" fill="#1f7a5c">Resort Map</text>'
font=base64.b64encode(open("node_modules/@fontsource/fredoka/files/fredoka-latin-600-normal.woff2","rb").read()).decode()
def svg(vb,w,labels): 
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,vb))}" width="{w}" height="{round(w*vb[3]/vb[2])}" style="display:block"><style>@font-face{{font-family:Fr;src:url(data:font/woff2;base64,{font})}}text{{font-family:Fr;font-weight:600}}</style><defs>{DEFS}</defs>{S.out()}{"".join(label(*l) for l in LABELS)+title() if labels else ""}</svg>'
open("all.svg","w").write(svg((X0,Y0,X1-X0,Y1-Y0),3040,True)); open("harbor.svg","w").write(svg((150,-500,440,400),2200,False)); print(len(S.out())//1000,"kB")
