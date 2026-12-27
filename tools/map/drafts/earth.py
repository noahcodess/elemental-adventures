"""Element Earth layout drafts. python3 earth.py A|B|C [px per meter] [labels 0|1]
A = Noah's board, straight. B = winding trails, mountain on the far left. C = mountain and waterfall at the back of the forest."""
import sys,cv2
from kit2d import *
V=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 3; LAB=int(sys.argv[3]) if len(sys.argv)>3 else 1
m=Map(362,172,1108,694,S); m.trees(); R=random.Random(11); LS=LineString; U=unary_union
buf=lambda P,w,cap=1:LS([tuple(p) for p in smooth(P,10)]).buffer(w/2,cap_style=cap)
def ell(x,y,a,b,rot=0,n=60): return affinity.rotate(affinity.scale(Point(x,y).buffer(1,n//4),a,b),rot)
def blob(x,y,a,b,seed=1,k=.16,n=11):
    q=random.Random(seed); return Polygon(smooth([(x+a*(1+q.uniform(-k,k))*math.cos(i*2*math.pi/n),y+b*(1+q.uniform(-k,k))*math.sin(i*2*math.pi/n)) for i in range(n)],8,True)).buffer(0)
CX,FX,FY=735,735,512; PARK=Polygon(smooth([(378,205),(470,190),(735,186),(1000,190),(1088,212),(1090,400),(1086,590),(1060,640),(900,652),(735,664),(560,652),(400,650),(376,600),(376,400)],8,True)).buffer(0)
# ═════ land colors
P=dict(granite="#e6dcc8",brickp="#c98d6b",cobble="#b5a58c",terra="#d99a63",slate="#a9a59b",dirt="#b08e63",moss="#8d8a7c",wood="#a97c50",sand="#d9b777",mud="#a9774a")
GREEN=("#3f7f34","#4f9540","#66a94a","#2f6b33"); PINEG=("#4a6a3c","#5b7a44","#6f6b45","#3c5c39"); DRY=("#c4a45c","#b9b05e","#d2b873","#a59a4c"); JUN=("#23683a","#2f8444","#3f9a4a","#1b5633"); GLO=("#3b5240","#4a604a","#55624c","#2f4438"); CAN=("#55843f","#6b9447","#8a8b45","#47743d"); FUN=("#4f9b3f","#6fb84a","#8bcb55","#3f8a3d")
# ═════ ground
m.geom(box(362,172,1108,694),"#3d7a35"); m.ground(box(362,172,1108,694),GREEN,1,.10,(2,6))
Z=dict(tundra=Polygon([(370,448),(520,444),(664,452),(664,640),(560,656),(370,656)]),elder=Polygon([(370,285),(480,290),(500,345),(520,360),(578,384),(584,446),(520,446),(370,450)]),paris=Polygon([(478,284),(600,290),(654,300),(660,446),(580,446),(575,380),(500,350),(478,330)]),north=Polygon([(370,195),(700,195),(700,300),(656,304),(600,290),(480,285),(370,285)]),liberty=Polygon([(664,195),(800,195),(808,300),(806,450),(664,450),(660,300)]),fiesta=Polygon([(790,195),(1090,195),(1090,300),(815,302),(790,285)]),wonder=Polygon([(815,300),(1090,298),(1090,458),(812,456)]),africa=Polygon(smooth([(812,462),(850,452),(890,463),(930,454),(975,462),(1020,452),(1062,461),(1088,456),(1086,520),(1090,560),(1084,600),(1066,630),(1030,640),(980,646),(930,640),(880,648),(846,640),(836,620),(826,600),(812,590),(818,560),(818,500)],8,True)).buffer(0))
for k,c,sd in(("tundra",PINEG,3),("elder",GLO,4),("paris",GREEN,5),("north",CAN,6),("liberty",GREEN,7),("fiesta",GREEN,8),("wonder",FUN,9)): m.ground(Z[k],c,sd,.22)
# ═════ main road, sidewalk and tram along the front
m.pave(box(362,672,1108,686),"#6f7378","none",edge="#d9d6cc",ew=1.6); m.seg([(362,679),(1108,679)],"#f3efe0",.35,1,dash=[4,3])
TR=[(1110,541),(1100,562),(1096,600),(1080,640),(1040,658),(960,663),(880,661),(800,661)]
m.pave(buf(TR,6),"#8b8a86","none",edge="#c9c3b4",ew=.8); q=smooth(TR,10); m.seg(q+[0,-1.1],"#4d4b48",.35); m.seg(q+[0,1.1],"#4d4b48",.35)
[m.poly([(700+i*2.4,672.6),(701.3+i*2.4,672.6),(701.3+i*2.4,685.4),(700+i*2.4,685.4)],'#f4f1e6') for i in range(29)]
# ═════ the main walkways, the same ones he drew
ring=Point(FX,FY).buffer(79,48).difference(Point(FX,FY).buffer(66,48))
WW=[(662,470),(659,440),(656,405),(655,362),(654,325),(646,304),(622,297),(600,286),(588,268),(591,251),(606,241),(626,241)]
EW=[(808,470),(812,440),(814,400),(814,360),(815,326),(825,303),(846,284),(864,266),(862,251),(850,241),(836,241)]
west=buf(WW,12); east=buf(EW,12); street=box(604,234.5,858,247.5); ave=box(726,244,744,306); wgate=buf([(606,241),(580,226),(556,208),(541,186)],11); fgate=buf([(848,241),(860,228),(872,208),(880,186)],11)
court=box(700,584,770,640); wplaza=box(688,302,782,318); tix=box(655,640,815,664)
main=U([ring,west,east,wgate,fgate,court,tix,buf([(550,277),(566,274),(590,266)],13),ell(552,276,9,5),buf([(626,264),(608,264),(592,262)],6),buf([(650,404),(658,404)],16,2),box(690,660,780,673),box(810,648,866,655)])
m.pave(main,P["granite"],"stone",cell=3.4,seed=2,col2="#d8c9ad",var=.05)
m.pave(U([street,ave,wplaza,box(686,226,784,238)]),"#dfd6c6","brick",seed=3,col2="#b9694f",var=.06)
for r in(70,75): m.dot(FX,FY,.01,"#fff"); m.c.new_path(); m.c.arc(FX,FY,r,0,6.2832); m.c.set_source_rgba(*hx("#a8927a"),.8); m.c.set_line_width(.7); m.c.stroke()
for a in range(0,360,15): x,y=FX+72.5*math.cos(math.radians(a)),FY+72.5*math.sin(math.radians(a)); m.dot(x,y,1.5,"#c0a486","#9c8267",.15)
m.dot(735,600,9,"#d2bd9d","#a8927a",.5); m.dot(735,600,6,"#e6dcc8","#a8927a",.4); m.dot(735,600,2.6,"#b99b78")
# side links behind the White House: his board has the avenue stop at a dead end, B and C let you keep walking
if V!="A": m.pave(U([buf([(690,310),(676,312),(660,318)],7),buf([(780,310),(796,312),(812,318)],7)]),"#dfd6c6","brick",seed=4,col2="#b9694f")
# ═════ the fountain, like the entrance photo: teal pool, black fence, flower beds, palms, with green terrace seating all the way around
def fountain():
    seat=Point(FX,FY).buffer(66,48).difference(Point(FX,FY).buffer(53,48)); m.nogo.append(Point(FX,FY).buffer(66))
    m.geom(Point(FX,FY).buffer(66.6,48),"#d9ceb8"); m.c.new_path()
    for i,r in enumerate((66,62.7,59.4,56.1)): m.geom(Point(FX,FY).buffer(r,48).difference(Point(FX,FY).buffer(r-3.3,48)),["#69b545","#5da83e","#69b545","#5da83e"][i]); m.geom(Point(FX,FY).buffer(r-2.5,48).difference(Point(FX,FY).buffer(r-3.3,48)),"#efe7d6","#9d927d",.14)
    m.geom(Point(FX,FY).buffer(52.8,48),P["granite"],"#a8987e",.3)
    for a in range(0,360,45):   # stone steps down through the seating
        t=math.radians(a+22.5); u=(math.cos(t),math.sin(t)); v=(-u[1],u[0])
        for k in range(9): r=53+k*1.5; m.poly([(FX+u[0]*(r+e)+v[0]*w,FY+u[1]*(r+e)+v[1]*w) for e,w in((0,-2.6),(1.5,-2.6),(1.5,2.6),(0,2.6))],"#f1e9da" if k%2 else "#ddd2bd","#a8987e",.1)
    fb=Point(FX,FY).buffer(48.5,48).difference(Point(FX,FY).buffer(45.2,48)); gaps=U([m_ for m_ in[LS([(FX,FY),(FX+60*math.cos(math.radians(a)),FY+60*math.sin(math.radians(a)))]).buffer(2.6) for a in range(0,360,45)]])
    m.geom(Point(FX,FY).buffer(49,48),"#cdbf9f"); m.flowers(fb.difference(gaps),["#8a3fa8","#d8447e","#f08a2c","#7a5cc9","#ffffff"],2.6,3)
    m.nogo.pop(); m.nogo.append(Point(FX,FY).buffer(53)); m.geom(Point(FX,FY).buffer(45,48),"#efe9dc","#8d8676",.3); m.geom(Point(FX,FY).buffer(43.4,48),"#2ca9b4","#1a6c7c",.4)
    for i in range(12): m.dot(FX,FY,43-i*3.3,mix("#2fb0b8","#167d9c",i/11))
    q=random.Random(4)
    for _ in range(420): a=q.uniform(0,6.28); r=42*math.sqrt(q.random()); x,y=FX+r*math.cos(a),FY+r*math.sin(a); m.seg([(x,y),(x+q.uniform(1,2.8),y)],"#ffffff",.16,.35)
    for r in(14,28): m.c.new_path(); m.c.arc(FX,FY,r,0,6.2832); m.c.set_source_rgba(1,1,1,.35); m.c.set_line_width(.5); m.c.stroke()
    for i in range(8): a=i*math.pi/4; m.jet(FX+14*math.cos(a),FY+14*math.sin(a),9,.8)
    for i in range(16): a=i*math.pi/8+.2; m.jet(FX+28*math.cos(a),FY+28*math.sin(a),6+5*(i%2),.7)
    for i in range(32): a=i*math.pi/16; m.jet(FX+39*math.cos(a),FY+39*math.sin(a),3,.45)
    m.jet(FX-20,FY-6,24,1.4); m.jet(FX+20,FY-6,24,1.4); m.jet(FX,FY,19,1.6)
    for a in range(0,360,9):   # palms on the walkway edge, not in front of the steps
        if abs((a-22.5)%45-0)<6 or abs((a-22.5)%45-45)<6: continue
        t=math.radians(a);
        if a%18==0: m.tree("palm",FX+65*math.cos(t),FY+65*math.sin(t))
    for a in range(0,360,15): t=math.radians(a+7); m.lamp(FX+50.5*math.cos(t),FY+50.5*math.sin(t))
    m.people(seat,260,3); m.people(Point(FX,FY).buffer(52).difference(Point(FX,FY).buffer(49.4)),70,4)
fountain()
WHITE="#f7f4ec"; STONE="#eee8da"
def columns(x0,x1,y,z0,z1,n,col=WHITE):
    for i in range(n): x=x0+(x1-x0)*i/(n-1); m.poly([(x-.45,y-z0*LEAN),(x+.45,y-z0*LEAN),(x+.45,y-z1*LEAN),(x-.45,y-z1*LEAN)],col,INK,.12); m.seg([(x+.22,y-z0*LEAN),(x+.22,y-z1*LEAN)],"#b9b4a6",.18)
def flag(x,y,z,h=7,kind="us"):
    t=y-(z+h)*LEAN; m.seg([(x,y-z*LEAN),(x,t)],"#d8d8d8",.22); m.poly([(x,t),(x+3.2,t+.2),(x+3.2,t+2.1),(x,t+1.9)],"#ffffff",INK,.08)
    if kind=="us": [m.poly([(x,t+.1+i*.52),(x+3.2,t+.3+i*.52),(x+3.2,t+.55+i*.52),(x,t+.35+i*.52)],"#c8313a") for i in range(4)]; m.poly([(x,t),(x+1.4,t+.1),(x+1.4,t+1.1),(x,t+1)],"#2c4a86")
    else: m.poly([(x,t),(x+.9,t+.06),(x+.9,t+1.95),(x,t+1.9)],"#d0252f"); m.poly([(x+2.3,t+.15),(x+3.2,t+.2),(x+3.2,t+2.1),(x+2.3,t+2.05)],"#d0252f"); m.dot(x+1.6,t+1.05,.42,"#d0252f")
def white_house():
    # the hidden ride building between the two fronts
    m.bld(735,360,74,48,13,WHITE,"#c4c4be","flat",win=2,trim="#ffffff",ac=False,key=386,glow=0); m.add(386.1,lambda:[m.roof(m.rect(735+q*22,360,16,26),13.6,"#9fb4bb" if q else "#aeb0ab","flat" if q else "hip",3,ac=False) for q in(-1,1,0)])
    # south front: house, bowed porch with columns, two low wings with end pavilions
    m.shadow(m.rect(735,396,62,17),18)
    for sx in(-1,1):
        m.bld(735+sx*41,397,20,7,5.5,WHITE,"#c9c7bf","flat",win=1,trim="#ffffff",ac=False,key=399,ww=1.3,wh=2.4,gap=2.6,glow=0); m.bld(735+sx*56,396,14,14,9,WHITE,"#b9b7af","flat",win=2,trim="#ffffff",ac=False,key=400,glow=0)
    m.blds.append(Polygon(m.rect(735,396,62,17)))
    def f():
        P_=m.rect(735,396,62,17); a,b=P_[3],P_[2]; m.wall(a,b,0,18,WHITE,3,"#41586a","#ffffff",1.0,ww=1.25,wh=2.3,gap=4.0); m.roof(P_,18,"#b4b5b0","flat",ac=False)
        for i in range(32): x=704.6+i*1.96; m.seg([(x,404.5-18*LEAN),(x,404.5-19.6*LEAN)],"#ffffff",.42)
        m.seg([(704,404.5-19.6*LEAN),(766,404.5-19.6*LEAN)],"#ffffff",.7); m.roof(m.rect(735,395,38,9),19.5,"#8f9290","hip",2.6); [m.poly([(735+q*13-1.1,397.4-20*LEAN),(735+q*13+1.1,397.4-20*LEAN),(735+q*13+1.1,394.4-20*LEAN),(735+q*13-1.1,394.4-20*LEAN)],"#ffffff",INK,.12) for q in(-1,1)]
        r=11.5; c=[(735+r*math.cos(t),404.5+r*.8*math.sin(t)) for t in np.linspace(math.pi,0,15)]
        m.poly([(p[0],p[1]) for p in c]+[(p[0],p[1]-3*LEAN) for p in c[::-1]],"#e9e4d6",INK,.16); m.poly([(p[0],p[1]-3*LEAN) for p in c],"#f4f0e5",INK,.12)
        for p in c[1:-1:2]: m.poly([(p[0]-.55,p[1]-3*LEAN),(p[0]+.55,p[1]-3*LEAN),(p[0]+.55,p[1]-16.6*LEAN),(p[0]-.55,p[1]-16.6*LEAN)],"#ffffff",INK,.13); m.seg([(p[0]+.3,p[1]-3*LEAN),(p[0]+.3,p[1]-16.6*LEAN)],"#c2bdae",.2)
        m.poly([(p[0],p[1]-16.4*LEAN) for p in c]+[(p[0],p[1]-18.2*LEAN) for p in c[::-1]],"#ffffff",INK,.15); m.poly([(p[0],p[1]-18.2*LEAN) for p in c],"#d5d3cb",INK,.14); flag(735,396,21.5,10)
    m.add(405,f)
    # north front, facing the avenue: its porch points up the page, so the roofs show
    m.bld(735,327,60,15,16,WHITE,"#a9aaa6","flat",win=2,trim="#ffffff",ac=False,key=334); m.bld(735,317.5,17,8,14,WHITE,"#c4c2ba","gable",90,rh=3.5,ac=False,key=322)
    for sx in(-1,1): m.bld(735+sx*41,328,22,7,6,WHITE,"#c9c7bf","flat",ac=False,win=1,trim="#ffffff",key=331)
    m.blds.append(box(686,320,784,404))
    # south lawn: small round fountain, flower scrolls, curved drive
    drive=buf([(676,428),(690,414),(712,410),(735,418),(758,410),(780,414),(794,428)],3.6); m.pave(drive,P["granite"],"stone",cell=2,seed=9)
    m.water(ell(735,424,6,4),"#2fb0b8","#167d9c","#f1ead9",.9); [m.jet(735+dx,424,h,.6) for dx,h in((0,8),(-3,4),(3,4))]
    for sx in(-1,1):
        for k,(a,b,c,d,rr) in enumerate(((16,424,6,2.6,14),(30,425,7,2.2,-10),(44,421,6,2.4,-20),(23,407.5,7,1.6,0),(41,407,8,1.8,0),(56,410,6,2,0))): m.flowers(ell(735+sx*a,b,c,d,sx*rr),["#d8324a","#ffffff","#3d5fb8"],3,5+k)
        for k in range(9): m.tree("bush",735+sx*(14+k*5.2),404.5+(k%2)*.6)
        m.lamp(735+sx*12,412); m.lamp(735+sx*30,417)
    m.nogo.append(box(700,402,770,434))
white_house()
def capitol():
    x,y=735,214
    for k in range(5): m.poly([(x-15-k*.9,y+16.5+k*1.0),(x+15+k*.9,y+16.5+k*1.0),(x+15+k*.9,y+17.5+k*1.0),(x-15-k*.9,y+17.5+k*1.0)],"#f1ece0" if k%2 else "#d8d1c1","#9a9484",.1)
    for sx in(-1,1): m.bld(x+sx*22,y+1,20,18,11,STONE,"#b8b6ae","flat",win=2,trim="#ffffff",ac=False,ww=1.2,wh=2.1); m.bld(x+sx*40,y+1,18,26,13,STONE,"#c1bfb7","flat",win=2,trim="#ffffff",ac=False,key=y+14,ww=1.2,wh=2.3,gap=3)
    P_=m.rect(x,y,28,30); m.blds.append(Polygon(P_)); m.shadow(P_,22)
    def f():
        m.wall(P_[3],P_[2],0,14,STONE,None); m.poly([(x-13,y+17.5-2*LEAN),(x+13,y+17.5-2*LEAN),(x+13,y+15-2*LEAN),(x-13,y+15-2*LEAN)],"#efe9dc"); [m.poly([(x-10+i*4,y+15-2*LEAN),(x-8+i*4,y+15-2*LEAN),(x-8+i*4,y+15-9*LEAN),(x-10+i*4,y+15-9*LEAN)],"#3f5566") for i in range(6)]; columns(x-12.5,x+12.5,y+17.3,2,12,10); m.poly([(x-14.4,y+17.3-12*LEAN),(x+14.4,y+17.3-12*LEAN),(x+14.4,y+17.3-13.6*LEAN),(x-14.4,y+17.3-13.6*LEAN)],"#ffffff",INK,.14)
        m.roof(P_,14,"#c4c2ba","flat",ac=False); m.poly([(x-14.4,y+17.3-13.6*LEAN),(x+14.4,y+17.3-13.6*LEAN),(x,y+17.3-18.5*LEAN)],"#f7f3e9",INK,.15); m.poly([(x-10,y+17.3-14.2*LEAN),(x+10,y+17.3-14.2*LEAN),(x,y+17.3-17.4*LEAN)],"#dcd5c6")
        m.drum(x,y-1,11.5,14,17,"#efe9dc"); m.drum(x,y-1,10,17,24,"#e2dccd",14);
        for i in range(12): a=math.pi*(i+.5)/12; px,py=x+10.6*math.cos(a),y-1+10.6*math.sin(a); m.seg([(px,py-17*LEAN),(px,py-24*LEAN)],"#ffffff",.55)
        m.drum(x,y-1,10.9,24,25.4,"#ffffff"); m.dome(x,y-1,9.6,25.4,11,"#f3efe5",14); m.drum(x,y-1,1.9,36,40,"#ffffff"); m.dome(x,y-1,1.7,40,2,"#efe9dc",0); m.seg([(x,y-1-42*LEAN),(x,y-1-45*LEAN)],"#6e5a3a",.45)
    m.add(y+15.5,f)
    for sx in(-1,1): m.flowers(ell(x+sx*30,y+17.2,9,1.7),["#d8324a","#ffffff","#3d5fb8"],3,7)
capitol()
# ═════ Liberty Square's avenue: brick and stone town buildings, shoulder to shoulder on both sides
BR=("#a5523c","#8f4636","#c9b79a","#b8674a","#e6dcc6","#7d3f33"); BRR=("#5f6468","#6b6258","#4f565c")
m.row([(726,248),(726,303)],15,1,BR,BRR,(11,15),(8,11.5),"hip",21,2,trim="#f4efe3",rh=3,flatp=.4); m.row([(744,303),(744,248)],15,1,BR,BRR,(11,15),(8,11.5),"hip",22,2,trim="#f4efe3",rh=3,flatp=.4)
m.row([(626,248.5),(708,248.5)],12,1,BR,BRR,(9,13),(8,12),"hip",23,2,aw=[("#2f4f86","#f4efe3")],trim="#f4efe3",rh=3,flatp=.5) if False else None
m.row([(690,234),(640,234)],14,1,BR,BRR,(10,13),(8,12),"hip",24,2,aw=[("#2f4f86","#f4efe3"),("#a3303a","#f4efe3")],trim="#f4efe3",rh=3,flatp=.5); m.row([(832,234),(782,234)],14,1,BR,BRR,(10,13),(8,12),"hip",25,2,aw=[("#2f4f86","#f4efe3"),("#a3303a","#f4efe3")],trim="#f4efe3",rh=3,flatp=.5)
m.row([(712,260),(712,300)],14,1,BR,BRR,(9,12),(9,13),"flat",26,2,trim="#f4efe3"); m.row([(758,300),(758,260)],14,1,BR,BRR,(9,12),(9,13),"flat",27,2,trim="#f4efe3")
m.row([(770,249),(832,249)],12,1,BR,BRR,(9,12),(8,12),"hip",28,2,trim="#f4efe3",rh=3,flatp=.5)
def cart(x,y,c1,c2="#ffffff"): m.bld(x,y,3.4,2.2,1.4,"#d9b04a","#fff","flat",ac=False,reg=False); m.umbrella(x,y-.6,c1,c2,2)
cart(731,284,"#f2d23c"); m.tables(box(728,262,731,300),["#c8313a","#2c4a86"],5.5,2,.6); m.tables(box(739.5,256,742.5,300),["#c8313a","#2c4a86"],6,3,.6)
for y in range(252,302,12): m.strings((727,y),(743,y),["#c8313a","#ffffff","#2c4a86"],9,1.2,.6)
m.lamps([(735,250),(735,304)],7.6,12)
# ═════ Great North: the arena, the pancake lodge, the dock grill on its own little lake, painted wood houses
CW=("#b23a34","#2f6a92","#e0a63a","#3f7f5c","#d9d2c0","#7c4a36","#c4622f"); CR=("#4a4f55","#5d4a3e","#3d5a50")
def arena():
    x,y=505,250; P_=m.rect(x,y,84,56); m.blds.append(Polygon(P_)); m.shadow(P_,18)
    def f():
        a,b=P_[3],P_[2]
        for i in range(12): u0,u1=(a[0]+84*i/12,a[0]+84*(i+1)/12); m.wall((u0,a[1]),(u1,a[1]),0,11,CW[i%7],2,"#2f4554","#f2ecde",1,ww=1.5,wh=1.7,gap=3.2,glow=.4)
        m.roof(P_,11,"#a8443a","barrel",11)
        for i in range(1,9): xx=a[0]+84*i/9; m.seg([(xx,m.up((0,P_[0][1]+56*(.5-.5*math.cos(t))),11+11*math.sin(t))[1]) for t in np.linspace(0,math.pi,14)],"#7f2f29",.45)
        for i in range(9):
            x0_,x1_=a[0]+84*i/9,a[0]+84*(i+1)/9; pr=None
            for t in np.linspace(0,math.pi,13):
                yy=m.up((0,P_[0][1]+56*(.5-.5*math.cos(t))),11+11*math.sin(t))[1]
                if pr: m.poly([(x0_,pr),(x1_,pr),(x1_,yy),(x0_,yy)],sh(("#a8443a","#8f3a32","#b8553f")[i%3],1.18-.42*t/math.pi),None)
                pr=yy
            m.seg([(x0_,m.up((0,P_[0][1]+56*(.5-.5*math.cos(t))),11+11*math.sin(t))[1]) for t in np.linspace(0,math.pi,14)],"#6f2a25",.35)
        lf=[(0,-8),(1.6,-4.8),(3.6,-5.8),(3,-2),(5,-3.8),(5.6,-2.4),(8,-2.6),(7,0),(8,1.2),(3.6,4.4),(4,6),(.5,5.4),(.6,8.6)]; m.poly([(x+p*1.35,y-13.5+q*1.15) for p,q in lf]+[(x-p*1.35,y-13.5+q*1.15) for p,q in lf[::-1]],"#f7f3ea")
    m.add(y+27,f)
    m.bld(x+44,y+8,18,26,14,"#8a5a3a","#4a4f55","gable",90,rh=7,win=2,trim="#f2ecde",ac=False,key=y+20); m.add(y+21.5,lambda:(flag(x+37,y+21,13,8,"ca"),flag(x+51,y+21,13,8,"ca")))
arena()
m.water(blob(671,274,16,23,4,.12),"#2d86b8","#1c5f94","#8a7a5e",1.1)
def dock(x0,y0,x1,y1): m.geom(box(x0,y0+.5,x1,y1+.7),"#5b4028"); m.pave(box(x0,y0,x1,y1),"#b98a58","plank",edge=None); m.path.pop()
dock(640,254,667,263); dock(660,261,664,276); m.bld(634,257,15,9,5,"#7c4a36","#3d5a50","gable",win=1,aw=("#c8313a","#ffffff"),trim="#f2ecde",ac=False); m.tables(box(646,255.5,666,262),["#c8313a","#3f7f5c"],4,5)
m.bld(628,280,38,18,8,"#8a5a3a","#5d4a3e","gable",rh=8,win=1,trim="#e8d6b2",glow=.8,chim=1,ac=False); m.bld(616,285,12,16,8,"#8a5a3a","#5d4a3e","gable",90,rh=5,win=1,trim="#e8d6b2",glow=.8,ac=False,key=290.5); m.bld(640,285,12,16,8,"#8a5a3a","#5d4a3e","gable",90,rh=5,win=1,trim="#e8d6b2",glow=.8,ac=False,key=290.5)
def canoe(x,y,c): m.add(y,lambda:(m.poly([(x-2.4,y),(x-1.2,y-.6),(x+1.2,y-.6),(x+2.4,y),(x+1.2,y+.6),(x-1.2,y+.6)],c,INK,.12),m.seg([(x-1.3,y),(x+1.3,y)],"#e9d3a6",.4)))
for x,y,c in((674,268,"#c8313a"),(672,283,"#e0a63a"),(679,277,"#2f6a92")): canoe(x,y,c)
m.row([(604,232),(566,206)],12,-1,CW,CR,(7,10),(7,10),"gable",31,2,trim="#f2ecde"); m.row([(590,214),(632,232)],0.01,1,CW,CR,seed=1) if False else None
m.row([(634,233),(604,228)],12,1,CW,CR,(7,10),(8,10),"gable",32,2,trim="#f2ecde")
m.water(blob(414,240,26,21,7,.14),"#2d86b8","#1c5f94","#8a7a5e",1.3); dock(424,252,428,264); m.bld(431,268,12,8,5,"#7c4a36","#3d5a50","gable",win=1,trim="#f2ecde",ac=False); m.bld(447,214,11,8,5,"#b23a34","#4a4f55","gable",win=1,trim="#f2ecde",ac=False); m.bld(398,272,11,8,5,"#2f6a92","#4a4f55","gable",win=1,trim="#f2ecde",ac=False)
for x,y,c in((412,238,"#c8313a"),(420,247,"#3f7f5c")): canoe(x,y,c)
# ═════ 1940s Paris: one unbroken cream and red street, tent on the right, tower at the end, like his photo
PW=("#e9dcbf","#f0e6cf","#dccaa6","#b8473c","#e6d2ae","#cfa98a"); PR=("#4f6272","#5a6c7a","#465866"); PA=[("#a3303a","#a3303a"),("#8c2730","#c9a24a"),("#a3303a","#f1e6cf")]
PS=[(656,362),(626,361),(596,353),(566,343),(536,334),(512,330)]; EI=(492,322); eplaza=ell(EI[0],EI[1],23,17)
pst=U([buf([(x,y+.8) for x,y in PS],15.5),eplaza]); m.pave(pst,P["cobble"],"cobble",seed=6,edge="#d8ccb4",ew=1.6,var=.12)
def eiffel():
    x,y=492,319; H=64; m.shadow(m.rect(x,y,26,20),20); m.sc.new_path(); m.sc.move_to(x-6,y); m.sc.line_to(x+30,y+13); m.sc.line_to(x+6,y+3); m.sc.close_path(); m.sc.set_source_rgba(0,0,0,.8); m.sc.fill()
    m.blds.append(box(x-14,y-10,x+14,y+8)); hw=lambda z:1.0+13.5*math.exp(-z/15.5)
    def f():
        yb=lambda z,d:y+d-z*LEAN; c1,c2,c3="#8d7a5e","#b09b78","#5f5140"
        for d,cc in((-hw(0)*.62,c3),(hw(0)*.45,c1)):
            for sx in(-1,1):
                O=[];I=[]
                for z in np.linspace(0,H,40): w=hw(z); t=max(.35,w*.36*(1-min(1,z/34))+.3); k=d*w/hw(0); O.append((x+sx*w,yb(z,k))); I.append((x+sx*max(0,w-t*(1 if z<30 else 3)),yb(z,k)))
                m.poly(O+I[::-1],cc,INK,.13)
                for i in range(0,38,1): m.seg([O[i],I[i+1]],c2 if d>0 else c1,.13); m.seg([I[i],O[i+1]],c2 if d>0 else c1,.13)
            if d>0:
                for z in np.linspace(26,60,22): w=hw(z)*.98; k=d*hw(z)/hw(0); m.seg([(x-w,yb(z,k)),(x+w,yb(z+1.5,k))],c2,.15); m.seg([(x+w,yb(z,k)),(x-w,yb(z+1.5,k))],c2,.15)
        for z,e in((14,1.6),(27,1.0),(57,.7)):
            w=hw(z)+e; k=hw(z)*.45; m.poly([(x-w,yb(z,k+.8)),(x+w,yb(z,k+.8)),(x+w,yb(z+2,k+.8)),(x-w,yb(z+2,k+.8))],"#a18d6c",INK,.13); m.poly([(x-w,yb(z+2,k+.8)),(x+w,yb(z+2,k+.8)),(x+w,yb(z+2,-k-.8)),(x-w,yb(z+2,-k-.8))],"#c4b08c",INK,.13)
        a=[(x+t*8.6,yb(9.5*math.sqrt(max(0,1-t*t))+1,6)) for t in np.linspace(-1,1,17)]; m.seg(a,"#5f5140",.8); m.seg(a,"#b09b78",.4); m.seg([(x,yb(59,0)),(x,yb(70,0))],"#5f5140",.5)
    m.add(y+4,f)
    m.bld(x,y+9,19,7,5.5,"#e3d3b0","#4f6272","mansard",rh=3,win=1,wc="#ffce7a",trim="#f6eeda",aw=("#8c2730","#c9a24a"),ac=False,key=y+13,glow=.9)
eiffel()
def cirque():
    x,y=562,305; r=22; m.blds.append(ell(x,y,r,r*.95)); m.shadow([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.2,20)],15)
    def f(): m.drum(x,y,r,0,7,"#a3283a",10,"#ffcf6a"); m.cone(x,y,r+1,7,12,"#b52f42",20,"#8e2133"); m.cone(x,y,7.5,18.2,9,"#b52f42",16,"#d9b04a"); m.dot(x,y-27.6*LEAN,.7,"#f0c85a",INK,.1); m.seg([(x+(r+1)*math.cos(a),y+(r+1)*math.sin(a)-6.8*LEAN) for a in np.linspace(0,math.pi,24)],"#f0c85a",.8)
    m.add(y+15,f); m.bld(x+3,y+24,15,7,8,"#8e2133","#d9b04a","mansard",18,rh=3,win=1,wc="#ffd98a",trim="#f0c85a",ac=False,glow=1); m.blds.append(ell(x,y,r+1,r+1))
cirque()
pn=dict(depth=13,walls=PW,roofs=PR,hs=(11,14),ws=(8,12),kind="mansard",win=2,aw=PA,trim="#f6eeda",rh=4,wc="#46606f")
m.row([(648,353.5),(626,354),(598,346),(588,342.5)],side=-1,seed=41,**pn); m.row([(538,326),(518,322)],side=-1,seed=42,**pn); m.row([(646,318),(648,340)],side=1,seed=43,**{**pn,"depth":12}); m.row([(634,309),(604,298)],side=-1,seed=44,**{**pn,"depth":12}); m.row([(632,325),(598,313)],side=1,seed=45,**{**pn,"depth":13,"aw":None})
m.row([(628,341),(600,332)],side=-1,seed=140,**{**pn,"aw":None}); m.row([(536,322),(538,300)],side=-1,seed=141,**{**pn,"depth":9,"aw":None}); m.row([(648,346),(648,310)],side=-1,seed=142,**{**pn,"depth":12}); m.row([(638,340),(638,316)],side=-1,seed=143,**{**pn,"depth":11,"aw":None}); m.row([(606,330),(592,300)],side=1,seed=144,**{**pn,"depth":9,"aw":None}); m.row([(518,342),(536,345),(566,354),(596,364),(624,371.5),(646,372)],side=1,seed=46,**{**pn,'hs':(6.5,8.5),'rh':3,'win':1,'depth':12}); m.row([(471,309),(480,301.5),(492,299.5),(506,302),(515,312)],side=-1,seed=47,**{**pn,"depth":11}); m.row([(648,376),(648,386)],side=1,seed=48,**{**pn,"depth":12})
m.tables(box(596,356.5,622,359.8),["#a3303a"],3.6,7,.8); m.tables(box(640,312,648,338).intersection(west.buffer(-1)),["#a3303a"],3.4,8,.7); m.lamps(PS,6.1,10)
for i in range(3): a,b=(572+i*18,337+i*5.5),(566+i*18,349+i*5.5); m.strings(a,b,["#ffe6a0"],7,1.2,.4,16)
for x,y in((548,342.4),(575,350),(605,359),(556,333),(603,350)): m.tree("oak",x,y)
def flyin():   # three theaters behind Paris fronts
    x,y=612,411; m.bld(x,y,56,44,17,"#d8c7a4","#a2a39c","flat",win=2,trim="#f6eeda",ac=True,key=y+22,wc="#46606f"); m.add(y+22.5,lambda:[m.dome(x-19+i*19,y+1,8.2,17,3.6,"#8da3ae",8) for i in range(3)])
    m.row([(648,388),(648,444)],side=1,seed=49,**{**pn,"depth":10,"hs":(14,18)}); m.row([(582,444),(648,444)],side=-1,seed=149,**{**pn,"depth":9,"hs":(12,17),"aw":None}); m.row([(576,390),(576,444)],side=-1,seed=150,**{**pn,"depth":7,"hs":(12,16),"aw":None})
flyin()
# ═════ Eldermore: crooked dark roofs, the castle, and the forest coaster behind it
EWc=("#8d8372","#a3957d","#74695c","#6b6f68","#9a8468"); ER=("#3f4a55","#4b4038","#55504a","#394047")
lane=[(486,338),(484,352),(486,372),(494,392),(508,410),(526,424)]; eld=U([buf(lane,8.5),ell(528,424,13,9),buf([(548,406),(543,414),(534,420)],6)]);
if V!="A": eld=U([eld,buf([(528,426),(538,438),(540,452),(538,464)],6)])
m.pave(eld,P["moss"],"cobble",seed=7,edge="#6f6d60",ew=1.2,var=.16)
def portal(x,y): m.add(y,lambda:(m.poly([(x-6,y),(x+6,y),(x+6,y-11*LEAN),(x-6,y-11*LEAN)],"#7d7768",INK,.2),m.poly([(x+3.4*math.cos(t),y-(4.2+3.8*math.sin(t))*LEAN) for t in np.linspace(0,math.pi,14)]+[(x-3.4,y),(x+3.4,y)],"#5a3fb0",INK,.2),m.dot(x,y-4*LEAN,1.9,"#b79bff",alpha=.8),m.dot(x,y-4*LEAN,.9,"#ffffff",alpha=.8),[m.cone(x+q*6,y-1,1.9,11,6,"#394047",8) for q in(-1,1)]))
portal(485,350); m.blds.append(box(478,347,492,351))
en=dict(depth=10,walls=EWc,roofs=ER,hs=(7,11),ws=(6,9),kind="gable",win=2,trim=None,rh=5.5,wc="#ffcf7a",chim=.7,glow=0)
m.row([(490.5,353),(491,371),(498.5,389),(511.5,405),(520,413)],side=-1,seed=51,**en); m.row([(504,414.5),(489.5,396),(481.5,374),(479.5,353)],side=-1,seed=52,**en); m.row([(541,418),(541,430)],side=-1,seed=53,**{**en,"ws":(6,8)}); m.row([(521,433.5),(512,428)],side=-1,seed=54,**en) if V=="A" else None
def castle(x,y):
    m.blds.append(box(x-20,y-13,x+20,y+13)); m.shadow(box(x-19,y-12,x+19,y+12).exterior.coords[:-1],12); w="#a59c8a"; r="#3b4a5e"
    tw=[(-18,-11,3.2,17,9),(18,-11,3.2,17,9),(-5,-10,4,26,12),(7,-8,3,21,10),(-18,11,3,13,8),(18,11,3,13,8)]
    m.bld(x,y-9,32,9,12,w,r,"gable",rh=6,win=2,wc="#ffcf7a",ac=False,reg=False,glow=0,key=y-6)
    for sx in(-1,1): m.bld(x+sx*17,y,4,22,8,w,"#8d8472","flat",ac=False,reg=False,key=y+8)
    m.bld(x,y+11,34,3,7,w,"#8d8472","flat",ac=False,reg=False,key=y+12); m.add(y+13,lambda:(m.poly([(x+2.6*math.cos(t),y+12.5-(2+2.8*math.sin(t))*LEAN) for t in np.linspace(0,math.pi,12)]+[(x-2.6,y+12.5),(x+2.6,y+12.5)],"#3a2c22",INK,.15)))
    m.geom(box(x-15,y-4,x+15,y+9.5),"#9a927f")
    for a,b,rr,h,c in tw: m.add(y+b+(4 if b>0 else .5),lambda a=a,b=b,rr=rr,h=h,c=c:(m.drum(x+a,y+b,rr,0,h,w,3,"#ffcf7a"),m.cone(x+a,y+b,rr+.7,h,c,r,12)))
castle(548,392)
def hagrid():
    m.water(blob(400,368,13,10,12),"#2b5f6e","#1c4450","#6d6a5c",1.2)
    m.pave(buf([(480,398),(468,410),(456,418)],6),P["moss"],"cobble",seed=8,edge="#6f6d60"); m.bld(446,424,22,16,9,"#8d8372","#55504a","gable",rh=6,win=1,wc="#ffcf7a",ac=False,glow=0); m.bld(431,430,16,12,7,"#74695c","#4b4038","gable",90,rh=5,ac=False); m.bld(462,364,17,22,10,"#6b6f68","#4b524d","flat",ac=False)
    for x,y in((420,398),(436,340),(392,410)): m.bld(x,y,9,2,6,"#8d8372","#8d8372","flat",ac=False); m.bld(x-4,y-4,2,8,4,"#8d8372","#8d8372","flat",ac=False); m.cone and m.add(y+.5,lambda x=x,y=y:m.drum(x+5,y,1.8,0,8,"#8d8372"))
    T=[(446,412,4),(430,402,3),(410,386,3),(392,392,8),(382,372,14),(388,346,9),(404,336,3),(424,330,4),(446,326,10),(462,312,7),(446,300,3),(420,300,3),(396,302,9),(383,318,15),(386,338,6),(404,350,3),(428,354,3),(450,346,6),(468,340,4),(470,350,3),(452,366,2.5),(434,374,7),(424,390,11),(400,416,9),(386,434,4),(404,444,3),(430,446,3),(456,442,4),(468,428,5),(462,414,4)]
    m.coaster(T,"#6a5138","#3c3228","#7a5f42",w=1.1,step=6)
hagrid()
# ═════ Fiesta Plaza: orange stucco, tile roofs, paper flags, a round plaza with the bandstand
FW=("#e8853a","#d9563a","#f0b24a","#e06b8a","#f3d9a4","#c9473a","#e89a5c"); FR=("#b5583a","#a34a32","#c46a44"); PAP=["#e0409a","#36a56a","#f0a02c","#7a4bc0","#2f9ad0","#e84a3a"]
fp=U([ell(870,262,27,19),buf([(892,262),(930,262),(966,268),(992,280)],9)]); m.pave(fp,P["terra"],"brick",seed=10,edge="#e9cfa2",ew=1.4,col2="#c97b4a");
fn=dict(depth=13,walls=FW,roofs=FR,hs=(8,12),ws=(8,12),kind="hip",win=2,aw=[("#2f7d6a","#f3e6c8"),("#c9473a","#f3e6c8"),("#7a4bc0","#f3e6c8")],trim="#f6e6c4",rh=3,wc="#5b3a2a",glow=.5)
m.row([(842,252),(853,241.5)],side=-1,seed=60,**fn) if False else None
m.row([(890,248),(876,241.5),(866,241)],side=1,seed=61,**fn); m.row([(842,276),(832,290)],side=1,seed=62,**{**fn,"depth":12}); m.row([(858,282),(874,282.5),(890,277)],side=1,seed=63,**fn); m.row([(792,262),(826,262)],side=1,seed=64,**fn); m.row([(838,255),(836,268)],side=1,seed=74,**{**fn,"depth":11}); m.row([(796,277),(820,277)],side=1,seed=65,**fn)
def casa(x,y):
    m.geom(box(x-22,y-14,x+22,y+14),P["terra"])
    for a,b,w,d,h in((0,-10,46,9,10),(-18.5,1,9,18,8),(18.5,1,9,18,8)): m.bld(x+a,y+b,w,d,h,"#e8853a","#b5583a","hip",rh=3,win=2,trim="#f6e6c4",wc="#6b3a24",ac=False,glow=.6)
    m.bld(x,y+13,46,6,6,"#e8853a","#b5583a","hip",rh=2,win=1,trim="#f6e6c4",wc="#6b3a24",aw=("#c9473a","#f3e6c8"),ac=False,glow=.6); m.blds.append(box(x-23,y-15,x+23,y+16)); m.tables(box(x-13,y-4,x+13,y+8),["#c9473a","#2f7d6a","#f0b24a"],4.2,9,1); m.bld(x-20,y-10,6,6,15,"#f3d9a4","#b5583a","hip",rh=4,ac=False,reg=False,key=y-6)
casa(921,239); m.row([(900,268),(930,268.5),(962,274),(984,284)],side=1,seed=66,**fn); m.row([(990,272),(968,262),(947,257.5)],side=1,seed=67,**fn); m.row([(1002,276),(998,290)],side=-1,seed=68,**fn)
def bandstand(x,y): m.shadow(m.rect(x,y,9,9),5); m.blds.append(ell(x,y,5,5)); m.add(y+4,lambda:(m.drum(x,y,4.8,0,1.2,"#f3e6c8"),[m.seg([(x+4.2*math.cos(a),y+4.2*math.sin(a)-1.2*LEAN),(x+4.2*math.cos(a),y+4.2*math.sin(a)-5*LEAN)],"#f6e6c4",.35) for a in np.arange(.4,6.4,.785)],m.cone(x,y,5.4,5,4,"#c9473a",8,"#e8853a"),m.dot(x,y-9.4*LEAN,.5,"#f0c85a",INK,.1)))
bandstand(870,262)
m.row([(892,276),(902,272)],side=1,seed=161,**fn); m.row([(932,254),(948,252)],side=1,seed=162,**fn) if False else None; m.row([(900,282),(985,298)],side=-1,seed=163,**{**fn,'aw':None}); m.row([(986,252),(948,240)],side=1,seed=164,**{**fn,'aw':None}); m.row([(880,232),(896,232)],side=1,seed=165,**{**fn,'aw':None}); m.row([(836,300),(860,297),(888,296)],side=-1,seed=166,**{**fn,'aw':None}) if False else None
for a in range(0,360,30): t=math.radians(a); m.strings((870,262-3),(870+26*math.cos(t),262+18*math.sin(t)),PAP,8,1.3,.75)
for i in range(6): m.strings((900+i*15,258+max(0,i-3)*4),(900+i*15,268+max(0,i-3)*4),PAP,8,.8,.7)
m.tables(ell(870,262,25,17).difference(ell(870,262,14,10)),["#2f7d6a","#c9473a","#f0b24a","#7a4bc0"],4.6,10,.55)
for a in range(20,380,45): m.tree("palm",870+25*math.cos(math.radians(a)),262+17.5*math.sin(math.radians(a)))
# parade barn, costume shop and kitchens: every park has them, hidden in the trees
for x,y,w,d,h in((1058,228,40,26,8),(1024,222,18,16,7),(1062,272,30,18,6),(478,204,34,9,6)): m.bld(x,y,w,d,h,"#c9c8bf","#aeb2ae","flat",win=None)
m.pave(U([box(1022,247,1082,259),box(1022,212,1026,259)]),"#8a8d8e","none",edge="#b9b7ac",ew=.6)
# ═════ Wonder Gardens: rainbow path, giant flowers, the big carousel, the family coaster
CAR=(880,334); wp=[(816,394),(834,392),(852,382),(868,368),(890,364),(918,368),(950,372),(984,366)]; wg=[buf(wp,9.5),Point(*CAR).buffer(27).difference(Point(*CAR).buffer(17)),buf([(878,362),(880,366)],9),ell(990,362,13,9),buf([(848,364),(852,382)],7),buf([(934,356),(934,370)],7)]
if V!="A": wg.append(buf([(990,362),(1016,350),(1022,332),(1002,318),(970,316),(940,320),(906,330)],7))
wgp=U(wg); m.pave(wgp,"#efe2cf","rainbow",seed=12,edge="#f4ead4",ew=1.2,var=.05)
def carousel(x,y):
    r=15; m.blds.append(ell(x,y,r,r)); m.shadow([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.2,20)],10); H=["#e0523d","#f5b63e","#7cc06a","#3f9fd0","#a56cc0","#e58db8"]
    def f():
        m.drum(x,y,r+1,0,1,"#e9d7b0"); m.drum(x,y,3,1,7,"#f0c85a",5,"#e0523d")
        for i in range(18): a=2*math.pi*i/18; px,py=x+(r-2.6)*math.cos(a),y+(r-2.6)*math.sin(a); m.seg([(px,py-1*LEAN),(px,py-7*LEAN)],"#f0c85a",.25); m.dot(px,py-3*LEAN,.95,H[i%6],INK,.1,ry=.7)
        m.cone(x,y,r+1.4,8,7,"#6b5fc0",24,"#f0a83a")
        for i in range(24): a=2*math.pi*i/24; px,py=x+(r+1.4)*math.cos(a),y+(r+1.4)*math.sin(a)-8*LEAN; m.dot(px,py,1.15,H[i%6],INK,.1); m.dot(px,py,.42,"#fff1b0")
        m.dot(x,y-15.6*LEAN,.9,"#f0c85a",INK,.12)
    m.add(y+10,f)
carousel(*CAR)
def greenhouse(x,y,w,d):
    m.bld(x,y,w,d,6,"#cfeee6","#a8dfe0","gable",rh=8,win=1,wc="#e8fff8",trim="#ffffff",ac=False,ww=2.2,wh=3.4,gap=2.8); m.bld(x,y+d/2+2,9,6,5,"#e58db8","#f7c6d9","gable",90,rh=4,ac=False,trim="#ffffff")
greenhouse(930,347,38,22) if V=="A" else greenhouse(934,344,36,20)
m.bld(962,340,34 if V=="A" else 24,20,8,"#f5cf4e","#e0523d","hip",rh=4,win=1,trim="#ffffff",aw=("#3f9fd0","#ffffff"),ac=False) if V=="A" else m.bld(1000,340,26,18,8,"#f5cf4e","#e0523d","hip",rh=4,win=1,trim="#ffffff",aw=("#3f9fd0","#ffffff"),ac=False)
m.bld(848,358,16,10,6,"#e58db8","#7cc8c0","hip",rh=3,win=1,trim="#ffffff",aw=("#e0409a","#ffffff"),ac=False); m.umbrella(848,350,"#ffffff","#e0409a",2.6)
wn=dict(depth=9,walls=("#7cc8c0","#f5b63e","#e58db8","#8fb8e8","#b9dd7a","#c9a0e0"),roofs=("#e0523d","#3f9fd0","#7a5cc9","#f0a83a","#4fa85a"),hs=(5,8),ws=(6,9),kind="hip",win=1,trim="#ffffff",rh=4,aw=[("#e0523d","#ffffff"),("#3f9fd0","#ffffff")])
m.row([(852,318),(864,308),(880,304.5),(896,307)],side=-1,seed=71,**wn); m.row([(908,378.5),(926,381),(944,380.5)],side=1,seed=72,**{**wn,"ws":(6,8)}) if V=="A" else None
FL=["#e0409a","#f5b63e","#e0523d","#8a5cc9","#ffffff","#f58a3a"]
for i,(x,y,a,b,r) in enumerate(((836,372,12,6,-20),(846,404,15,6,-25),(832,410,7,5,0),(900,385,9,4,0),(906,316,9,5,30),(966,358,11,3.4,0),(838,336,9,6,30),(836,320,8,5,0),(1012,372,8,5,30),(1040,352,12,7,0),(1064,340,9,10,0),(1050,322,13,5,0),(985,304,13,4,0),(948,306,14,5,0),(1072,318,8,5,0),(1035,306,12,4,0))): m.flowers(ell(x,y,a,b,r),FL,2.4,20+i,"#f0dcae")
def bigflower(x,y,c,h=8): m.add(y,lambda:(m.seg([(x,y),(x+.3,y-h*LEAN)],"#3f8f45",.7),[m.dot(x+2*math.cos(a),y-h*LEAN+1.7*math.sin(a),1.25,c,INK,.12) for a in np.arange(0,6.28,.9)],m.dot(x,y-h*LEAN,1.2,"#f5cf4e",INK,.12)))
for i,(x,y) in enumerate(((840,400),(852,407),(828,376),(842,370),(906,318),(836,330),(1040,350),(1066,338),(1048,320),(985,303),(948,304),(1030,306),(1074,320),(898,386))): bigflower(x,y,FL[i%4],7+i%3*2)
for i,(x,y) in enumerate(((1058,372),(1076,356),(1026,374))):   # giant flower pots
    m.blds.append(ell(x,y,4,4)); m.add(y+2,lambda x=x,y=y,i=i:(m.drum(x,y,3.6,0,5,FL[i]),m.dot(x,y-5*LEAN,3,"#4a3a2c"),[m.dot(x+2*math.cos(a),y-7*LEAN+1.6*math.sin(a),1.3,FL[(i+2)%6],INK,.1) for a in np.arange(0,6.28,1)]))
def sign(x,y): m.shadow(m.rect(x,y,11,3),8); m.blds.append(box(x-6,y-2,x+6,y+2)); m.add(y+1.5,lambda:(m.poly([(x-5.5,y+1.5),(x+5.5,y+1.5),(x+5.5,y+1.5-3*LEAN),(x-5.5,y+1.5-3*LEAN)],"#f5bf26",INK,.15),m.poly([(x-6,y+1.5-3.4*LEAN),(x+6,y+1.5-3.4*LEAN),(x+6,y+1.5-9*LEAN),(x-6,y+1.5-9*LEAN)],"#1f7fd6",INK,.15),m.poly([(x-6,y+1.5-9*LEAN),(x+6,y+1.5-9*LEAN),(x+6,y-1.5-9*LEAN),(x-6,y-1.5-9*LEAN)],"#4f9fe8",INK,.12),[m.dot(x+k*3.6,y-9.4*LEAN,1.1,"#3a90e0",INK,.12,ry=.8) for k in(-1,0,1)],m.seg([(x-3.8,y+1.5-7*LEAN),(x+3.8,y+1.5-7*LEAN)],"#d8242e",.9),m.seg([(x-2.8,y+1.5-5*LEAN),(x+2.8,y+1.5-5*LEAN)],"#d8242e",.8)))
sign(828,404)
def rainbow():
    m.bld(1000,384,26,12,6,"#f5b63e","#e0523d","hip",rh=4,win=1,trim="#ffffff",aw=("#3f9fd0","#ffffff"),ac=False); m.pave(U([buf([(990,368),(988,376)],6),box(976,390,1026,396)]),"#efe2cf","rainbow",seed=13,edge="#d8242e",ew=.7)
    T=[(1004,396,3),(976,398,3),(948,396,4),(924,392,10),(906,400,17),(900,416,20),(910,432,13),(930,440,6),(950,434,4),(964,420,9),(956,408,15),(940,414,18),(934,428,12),(944,444,5),(968,448,3),(994,442,8),(1010,428,16),(1026,418,20),(1046,414,14),(1062,424,8),(1060,438,5),(1044,446,8),(1024,444,13),(1006,434,9),(1000,420,5),(1014,408,4),(1040,402,6),(1064,398,12),(1080,408,15),(1082,428,10),(1076,444,6),(1064,448,4),(1070,420,4),(1070,390,5),(1056,384,5),(1034,388,4)]
    H=["#e0523d","#ef8a3a","#f5cf4e","#5fb85a","#3f9fd0","#6d6fd0","#a56cc0"]; m.coaster(T,"#e0523d","#e0523d","#d8342e",w=1.15,step=6.5,colors=lambda t:mix(H[int(t*3*7)%7],H[(int(t*3*7)+1)%7],(t*21)%1))
rainbow()
# ═════ Africa: almost ready behind its fence, opening early 2027
JG=blob(1030,498,72,48,31,.12).union(blob(972,470,40,16,32)); AFB=U([Z['africa'].buffer(-9).buffer(7),blob(1060,470,40,20,3)])
def africa():
    g=Z["africa"].intersection(PARK.buffer(-2)).difference(ring.buffer(5)).difference(east.buffer(4)).difference(box(700,584,826,666)); jungle=JG; m.ground(g.difference(jungle),DRY,14,.18); m.ground(jungle.intersection(g),JUN,15,.3)
    m.pave(U([buf([(814,532),(836,536),(856,534),(880,530),(912,520),(945,522),(975,538),(1010,556),(1040,572)],9),buf([(912,520),(936,494),(965,482),(1005,484),(1040,500),(1052,530),(1040,572)],8),buf([(880,530),(884,560),(900,590),(930,606),(975,608),(1020,600),(1040,572)],8),ell(876,532,16,11)]),P["mud"],"dirt",seed=16,edge="#8a5f38",ew=1)
    m.water(blob(972,574,24,13,17),"#4a9aa0","#2f747c","#b08a52",1.6); m.water(U([blob(1000,508,17,9,18),buf([(1000,508),(1030,518),(1060,512),(1084,520)],6)]),"#2f8f86","#1f6a66","#5f5a42",1.1)
    for x,y,r in((846,556,6),(858,562,5),(866,512,6),(850,508,5),(896,548,6),(905,506,5),(890,508,4.5),(924,538,5)): m.blds.append(ell(x,y,r,r)); m.shadow([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.2,12)],6); m.add(y+r*.6,lambda x=x,y=y,r=r:(m.drum(x,y,r*.82,0,3.4,"#c98a52",4,"#5b3a24"),m.cone(x,y,r+.8,3.2,r*.95,"#c9a35a",18,"#b98f48",line=False),m.cone(x,y,r*.3,3.2+r*.72,r*.3,"#a87c3c",8)))
    for x,y,w,d in((1056,488,34,24),(872,596,36,22)): m.bld(x,y,w,d,8,"#b9814f","#9d9a86","flat")
    def rocks(cx,cy,a,seed):
        q=random.Random(seed); m.nogo.append(ell(cx,cy,a,a*.6))
        for i in range(16): x,y,r=cx+q.uniform(-a,a)*.9,cy+q.uniform(-a,a)*.5,q.uniform(1.4,3.6); m.add(y,lambda x=x,y=y,r=r:(m.dot(x+.6,y+.4,r,"#7a4a2a",INK,.12,ry=r*.75),m.dot(x-.2*r,y-.35*r,r*.72,"#d08a52",ry=r*.5)))
    rocks(944,560,8,1); rocks(1010,588,10,2); rocks(930,488,7,3); rocks(1070,560,9,4); rocks(905,622,8,5)
    T=[(870,584,3),(900,578,5),(930,584,11),(944,600,14),(960,618,9),(986,628,4),(1014,624,8),(1036,610,13),(1052,592,9),(1040,582,4),(1016,580,4),(996,594,8),(976,592,11),(956,586,6),(940,618,4),(916,632,8),(888,630,11),(862,622,7),(852,602,4)]; m.coaster(T,"#c8702c","#8a4a20","#7a5a3a",w=1,step=6)
    T2=[(1044,476,4),(1010,470,12),(984,476,22),(966,496,26),(980,520,17),(1006,528,8),(1034,520,14),(1056,506,25),(1078,494,28),(1080,474,18),(1064,468,7)]; m.coaster(T2,"#e8b23a","#b5852a","#3f6a5a",w=1.1,step=8)
    def crane(x,y,h,rx): m.add(y,lambda:(m.seg([(x-.7,y),(x-.7,y-h*LEAN)],"#e8b21c",.35),m.seg([(x+.7,y),(x+.7,y-h*LEAN)],"#e8b21c",.35),[m.seg([(x-.7,y-z*LEAN),(x+.7,y-(z+2)*LEAN)],"#e8b21c",.2) for z in range(0,h,2)],m.seg([(x-8,y-h*LEAN+1),(x+rx,y-h*LEAN-3)],"#e8b21c",.9),m.seg([(x,y-(h+5)*LEAN),(x+rx*.8,y-h*LEAN-2.4)],"#7a6a2a",.15),m.seg([(x+rx*.7,y-h*LEAN-2),(x+rx*.7,y-h*LEAN+12)],"#444444",.15),m.poly([(x-9.5,y-h*LEAN+.4),(x-6.5,y-h*LEAN+.1),(x-6.5,y-h*LEAN+2.2),(x-9.5,y-h*LEAN+2.4)],"#8a8d8e",INK,.12)))
    crane(1022,548,34,26); crane(898,566,28,20)
    for x,y,c in((886,556,"#f0b21c"),(1000,560,"#f0b21c"),(1030,560,"#ffffff"),(860,582,"#f0b21c")): m.bld(x,y,5,2.6,2.2,c,c,"flat",ac=False,reg=False)
    fence=[(809,468),(815,500),(817,516)],[(817,549),(812,575),(806,592)]
    for F in fence: m.row(F,1.2,-1,("#d98a3a","#c9743a"),("#8a5a34",),(3.4,3.8),(5,6),"flat",80,None)
    m.bld(818,532,3,30,4,"#d98a3a","#e8b04a","flat",ac=False)
africa()
# ═════ front entrance and ticket building
for sx in(-1,1):
    x=735+sx*52; m.bld(x,601,30,18,8,"#efe6d0","#4f7f7a","hip",rh=4,win=2,trim="#ffffff",aw=("#2f7d4a","#f4efe0"),ac=False); m.bld(735+sx*50,625,34,14,8,"#efe6d0","#4f7f7a","hip",rh=4,win=2,trim="#ffffff",aw=("#2f7d4a","#f4efe0"),ac=False); m.bld(735+sx*78,622,20,16,7,"#e3d6b8","#4f7f7a","hip",rh=4,win=2,trim="#ffffff",ac=False)
def gate():
    x,y=735,626
    for i in range(9): m.bld(x-24+i*6,y-1,1.4,4,1.3,"#5f6f73","#8fa3a6","flat",ac=False,reg=False)
    m.shadow(box(x-31,y-4,x+31,y+1).exterior.coords[:-1],8); m.blds.append(box(x-32,y-4,x+32,y+1))
    def f():
        for sx in(-1,1): m.drum(x+sx*30,y,3.4,0,12,"#efe6d0",3); m.cone(x+sx*30,y,4,12,6,"#4f7f7a",12)
        for sx in(-1,1): m.drum(x+sx*11,y,2.2,0,11,"#efe6d0"); m.cone(x+sx*11,y,2.7,11,4,"#4f7f7a",10)
        for a,b,h in((-28,-13,8),(-9,9,11),(13,28,8)): m.poly([(x+a,y-6*LEAN),(x+b,y-6*LEAN),(x+b,y-h*LEAN),(x+a,y-h*LEAN)],"#2f7d4a",INK,.18); m.poly([(x+a,y-h*LEAN),(x+b,y-h*LEAN),(x+b,y-3-h*LEAN),(x+a,y-3-h*LEAN)],"#4a9a62",INK,.15)
        m.dot(x,y-13.5*LEAN,3.4,"#2f9ad0",INK,.2); m.dot(x-.8,y-14.2*LEAN,1.5,"#5fb85a"); m.dot(x+1.3,y-12.6*LEAN,1.1,"#5fb85a")
    m.add(y+2,f)
gate()
m.bld(735,652,80,8,5.5,"#efe6d0","#4f7f7a","hip",rh=3.4,win=None,trim="#ffffff",ac=False)
m.add(657,lambda:[m.poly([(697+i*6.3,656-1*LEAN),(701+i*6.3,656-1*LEAN),(701+i*6.3,656-3.6*LEAN),(697+i*6.3,656-3.6*LEAN)],"#35586e","#ffffff",.25) for i in range(12)])
m.bld(850,656,26,5,4,"#d9d6cc","#6b7074","flat",ac=False)
for i in range(3): m.bld(868+i*9,661,8.4,2.6,3,"#3a3f42","#d9a03a","flat",ac=False,reg=False)
for sx in(-1,1): m.flowers(ell(735+sx*24,600,4,9),["#8a3fa8","#d8447e","#f08a2c","#ffffff"],3,40); m.flowers(ell(735+sx*30,644,12,2),["#8a3fa8","#d8447e","#f08a2c","#ffffff"],3,41)
# ═════ Tundra Forest. Three ways to do it
hf=None
def jeep(P_,w=3.6):
    g=buf(P_,w); m.pave(g,"#a88a62","dirt",seed=30,edge="#8f8a7c",ew=.7); q=smooth(P_,10); m.seg(q,"#8c7048",.5,.5); return g
def jeepcar(x,y): m.bld(x,y,3.6,1.9,1.3,"#f4f4f0","#e8e8e2","flat",ac=False,reg=False); m.add(y+.6,lambda:m.poly([(x-1,y-1.9),(x+1,y-1.9),(x+1,y-1.1),(x-1,y-1.1)],"#26292c"))
def bridge(x,y,w,d,rot=0): P_=m.rect(x,y,w,d,rot); m.poly([(p[0],p[1]+.8) for p in P_],"#4a3422"); m.pave(Polygon(P_),"#b98a58","plank",edge=None); m.seg([P_[0],P_[1]],"#6b4a2c",.5); m.seg([P_[3],P_[2]],"#6b4a2c",.5)
def lodge(x,y,w,d): m.bld(x,y,w,d,8,"#8a5a34","#5a4433","gable",rh=8,win=1,wc="#ffcf7a",trim="#d9b27a",ac=False,chim=1,glow=1); m.bld(x-w*.28,y+d*.32,w*.24,d*.7,7.5,"#8a5a34","#5a4433","gable",90,rh=5,win=1,wc="#ffcf7a",trim="#d9b27a",ac=False,key=y+d*.6); m.bld(x+w*.28,y+d*.32,w*.24,d*.7,7.5,"#8a5a34","#5a4433","gable",90,rh=5,win=1,wc="#ffcf7a",trim="#d9b27a",ac=False,key=y+d*.6)
def games(x,y,rot=0):   # The Lumberjack Games: log arena still being built, with a crane
    m.blds.append(ell(x,y,23,17)); m.shadow([(x+21*math.cos(a),y+15*math.sin(a)) for a in np.linspace(0,6.2,16)],5)
    def f():
        for i in range(5): m.geom(ell(x,y-i*.0,22-i*2.2,16-i*1.7),["#8a5a34","#b98a58"][i%2],INK,.12)
        m.geom(ell(x,y+1,11,8),"#b08e63",INK,.15); m.geom(ell(x-3,y+2,5,3),"#2d86b8",INK,.12)
        for a,b in((3,-1),(6,2),(2,4)): m.seg([(x+a,y+b),(x+a+3,y+b)],"#7a5230",1); m.dot(x+a+3,y+b,.5,"#d9b27a")
        for sx in(-1,1): m.seg([(x+sx*20,y),(x+sx*20,y-11*LEAN)],"#6b4a2c",.9)
        m.seg([(x-20,y-10.5*LEAN),(x+20,y-10.5*LEAN)],"#6b4a2c",.9)
    m.add(y+8,f); m.add(y+10,lambda:(m.seg([(x+16,y+10),(x+16,y+10-24*LEAN)],"#e8b21c",.8),m.seg([(x+10,y+10-24*LEAN),(x-10,y+7-24*LEAN)],"#e8b21c",.8),m.seg([(x-6,y+7.4-24*LEAN),(x-6,y+1-12*LEAN)],"#444",.15)))
def station(x,y,rot=0): m.bld(x,y,30,14,9,"#59646b","#6f7a80","flat",win=1,wc="#8ff0b0",trim="#98a4a8",ac=True); m.bld(x-9,y+9,9,6,6,"#8fb0a0","#59646b","flat",win=None,ac=False)
def pk(L): return lambda X,Y:np.maximum(0,np.max(np.stack([h*np.clip(1-np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2),0,1)**.82 for x,y,rx,ry,h in L]),0))
GRN,WHT="#27d07a","#f3f5f1"
if V=="A":
    loop_=[(470,462),(530,456),(600,458),(608,470),(610,530),(604,546),(560,550),(490,550),(474,538),(468,500)]; t=U([LS([tuple(p) for p in smooth(loop_,8,True)]+[tuple(loop_[0])]).buffer(4),buf([(660,540),(636,542),(604,546)],9),buf([(486,550),(470,562),(452,560)],8),buf([(560,550),(562,562)],9),buf([(468,500),(452,504)],7)])
    m.pave(t,P["dirt"],"dirt",seed=17,edge="#8a7a5e",ew=1.2)
    J=[(560,492),(585,478),(596,500),(588,526),(560,534),(530,520),(506,534),(484,520),(482,490),(500,472),(526,480),(540,498),(560,492)]; jeep(J); m.bld(545,506,26,20,8,"#8a7a5e","#6f7a55","flat",win=None); m.water(blob(508,503,10,6,20),"#2d86b8","#1c5f94","#7d7b74")
    games(424,500); m.pave(U([buf([(462,561),(478,570),(486,586)],7),buf([(624,543),(622,566)],7),buf([(562,560),(566,590)],7)]).difference(t),P['dirt'],'dirt',seed=18,edge=None); mt=m.mountain((378,540,482,640),pk([(412,592,36,34,38),(444,598,30,28,27),(396,606,24,24,22)]),snow=20,falls=((420,600,628,1.6),)); m.nogo.append(mt)
    station(500,578); T=[(486,578,6),(470,590,10),(452,604,30),(440,620,34),(456,634,20),(480,636,6),(500,630,8)]+m.loop(516,622,12,3,0,10)+[(536,614,4),(548,604,12),(544,590,22),(528,586,16),(514,594,6),(498,604,8),(488,618,18),(470,622,24),(452,612,12),(470,600,7)]; m.coaster(T,GRN,'#12a35a',WHT,w=1.5,step=8)
    lodge(576,578,40,18); m.bld(622,572,18,9,5,"#8a5a34","#5a4433","gable",rh=4,win=1,aw=("#c8313a","#f3e6c8"),ac=False,trim="#d9b27a"); m.tables(box(556,592,598,602),["#c8702c","#3f7f5c"],4.4,30)
    J_=[(585,480),(560,533),(486,520)]
elif V=="B":
    tr=[[(660,526),(636,530),(612,522),(588,512),(560,518),(532,532),(504,528),(484,520)],[(588,512),(574,486),(545,468),(512,470),(492,486),(484,512)],[(626,528),(612,552),(590,570),(560,576),(524,572),(498,554),(486,530)],[(538,464),(545,468)]]
    t=U([buf(tr[0],9.5)]+[buf(p,7.5) for p in tr[1:]]+[ell(484,520,12,11)]); m.pave(t,P["dirt"],"dirt",seed=17,edge="#8a7a5e",ew=1.2)
    m.water(buf([(566,455),(556,480),(540,498),(520,508),(512,535),(520,556),(508,590),(520,620),(500,650)],5),"#2d86b8","#1c5f94","#7d7b74",1.1)
    J=[(604,498),(590,482),(566,492),(548,486),(528,486),(510,494),(505,512),(518,520),(530,546),(552,556),(580,552),(600,538),(612,512),(604,498)]; jeep(J); bridge(574,515,8,7,10); bridge(522,531,9,9,20); bridge(561,481,7,9,20); m.bld(548,504,24,16,8,"#8a7a5e","#6f7a55","flat")
    m.pave(U([buf([(490,556),(480,574),(470,602)],7),buf([(604,488),(588,490),(578,492)],7),buf([(622,534),(630,550),(632,566)],7),buf([(592,570),(590,590)],8)]).difference(t),P['dirt'],'dirt',seed=18,edge=None); mt=m.mountain((378,452,482,582),pk([(424,518,46,44,46),(400,540,30,30,30),(452,500,28,28,28),(446,545,26,24,22)]),snow=25,falls=((432,524,566,1.8),)); m.nogo.append(mt); m.water(blob(434,572,13,6,22),"#2d86b8","#1c5f94","#7d7b74")
    station(478,590); T=[(462,592,5),(446,600,8),(424,606,18),(400,602,32),(386,584,36),(392,566,24),(384,610,8),(396,632,5),(420,638,6)]+m.loop(444,634,12,3,0,10)+[(466,628,4),(492,622,10),(520,612,20),(548,606,24),(566,616,16),(556,632,6),(530,636,5),(506,630,12),(482,612,14),(490,602,5)]; m.coaster(T,GRN,'#12a35a',WHT,w=1.5,step=8)
    lodge(592,596,40,18); m.bld(636,560,18,9,5,"#8a5a34","#5a4433","gable",rh=4,win=1,aw=("#c8313a","#f3e6c8"),ac=False,trim="#d9b27a"); m.tables(box(574,576,612,584),["#c8702c","#3f7f5c"],4.4,30); games(612,634) if False else games(628,472)
    J_=[(604,498),(552,555),(508,500)]
else:
    tr=[[(660,526),(638,530),(616,540),(592,558),(560,570),(524,574),(490,572),(462,566)],[(616,540),(612,508),(594,480),(566,464),(542,462),(526,474),(524,500),(530,530),(526,574)],[(612,508),(584,506),(556,512),(526,506)]]
    t=U([buf(tr[0],9.5),buf(tr[1],7.5),buf(tr[2],6),ell(458,566,14,10)]); m.pave(t,P["dirt"],"dirt",seed=17,edge="#8a7a5e",ew=1.2)
    m.water(blob(484,546,26,12,20,.1),"#2d86b8","#1c5f94","#7d7b74",1.3); m.water(buf([(566,452),(574,476),(570,496),(576,520),(566,540),(545,548),(508,552)],4.5),"#2d86b8","#1c5f94","#7d7b74",1)
    J=[(602,526),(604,506),(596,490),(580,476),(560,474),(540,476),(536,492),(544,504),(540,522),(538,544),(552,556),(576,550),(590,538),(602,526)]; jeep(J); bridge(604,508,7,9,0); bridge(541,508,7,8,0); bridge(572,509,8,7,0); bridge(529,549,9,8,90); m.bld(558,529,22,14,7,"#8a7a5e","#6f7a55","flat")
    m.pave(U([buf([(440,568),(424,582)],8),buf([(612,544),(612,570),(616,604)],7),buf([(612,560),(632,563)],7),buf([(576,566),(576,590)],8)]).difference(t),P['dirt'],'dirt',seed=18,edge=None); mt=m.mountain((378,454,522,548),pk([(446,504,44,40,48),(478,506,34,32,36),(414,512,36,34,34),(502,512,20,24,20),(394,520,20,22,20)]),snow=27,falls=((484,508,546,2.4),(466,514,546,1.3))); m.nogo.append(mt)
    station(424,572); T=[(410,572,5),(394,562,10),(384,546,24),(392,532,36),(410,528,38),(420,540,24),(402,554,8),(386,580,5),(384,604,10),(396,624,24),(418,632,28),(440,626,14),(456,614,5)]+m.loop(478,610,12,3,0,10)+[(502,606,4),(524,602,9),(546,608,19),(554,622,22),(540,634,14),(514,636,5),(486,632,6),(462,636,14),(436,612,18),(420,600,9),(436,590,5)]; m.coaster(T,GRN,'#12a35a',WHT,w=1.5,step=8)
    lodge(500,592,42,18) if False else lodge(588,584,40,18); m.bld(636,556,18,9,5,"#8a5a34","#5a4433","gable",rh=4,win=1,aw=("#c8313a","#f3e6c8"),ac=False,trim="#d9b27a"); m.tables(box(560,576,574,596).union(box(562,597,612,604)),["#c8702c","#3f7f5c"],4.4,30); games(618,622)
    J_=[(602,520),(552,556),(538,490)]
for x,y in J_: jeepcar(x,y)
# ═════ rocks through the forest, then trees everywhere that isn't something else
def boulders(g,n,seed,c1="#7d7b74",c2="#a9a69e"):
    q=random.Random(seed); fr=prepared.prep(g.difference(U([p.buffer(1.5) for p in m.path]+[b.buffer(1) for b in m.blds]+m.nogo))); x0,y0,x1,y1=g.bounds; k=0
    for _ in range(n*12):
        x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if k<n and fr.contains(Point(x,y)): k+=1; r=q.uniform(.7,2.4); m.add(y,lambda x=x,y=y,r=r:(m.dot(x+.4,y+.3,r,sh(c1,.75),INK,.12,ry=r*.75),m.dot(x-.18*r,y-.25*r,r*.74,c2,ry=r*.52)))
boulders(Z["tundra"],260,3); boulders(Z["elder"],90,4,"#5f6058","#85867a"); boulders(Z["north"],70,5)
F=[("tundra",[("pine",7),("snowpine",1.2),("dark",.5),("bush",.8)],4.0),("elder",[("gloom",5),("pine",3),("dark",2),("bush",.6)],4.2),("north",[("pine",5),("maple",3.2),("oak",1),("bush",.7)],4.3),("paris",[("oak",3),("dark",2),("bush",2)],4.4),("liberty",[("oak",5),("dark",3),("palm",1.2),("blossom",.7),("bush",1)],4.6),("fiesta",[("palm",4),("oak",3),("dark",2),("bush",1.6)],4.4),("wonder",[("palm",3),("oak",3),("blossom",.6),("jacaranda",.5),("bush",3.4)],5.4)]
tot=0
BUSH=lambda x,y:[m.tree("bush",x+a,y+b) for a,b in((-3.5,1),(3.4,1.6),(0,2.6))]
def cabin(x,y,R): m.bld(x,y,R.uniform(6,8.5),R.uniform(5,6.5),3.6,"#8a5a34",("#5a4433","#4b5a4a","#6b4a3a")[R.randrange(3)],"gable",R.choice((-12,0,0,14)),rh=3.6,win=1,wc="#ffcf7a",trim="#d9b27a",ac=False,chim=1,glow=1); BUSH(x,y+4)
def tents(x,y,R):
    for a,b,c in((-3,0,"#c8702c"),(2.4,-1,"#e6dcc6"),(1,3,"#4f7f5c")): m.shadow(m.rect(x+a,y+b,3,3),2); m.add(y+b+1,lambda a=a,b=b,c=c:m.cone(x+a,y+b,1.9,0,3.2,c,6))
    m.blds.append(ell(x,y,5.5,4.5)); m.add(y+3.4,lambda:(m.dot(x-2.6,y+3.2,.8,"#5a5a58",INK,.1),m.dot(x-2.6,y+2.9,.45,"#ffb03a")))
def logs(x,y,R):
    m.blds.append(ell(x,y,4.6,3)); m.shadow(m.rect(x,y,8,3),2)
    m.add(y+1,lambda:[(m.seg([(x-3.4,y+1.2-k*.95),(x+3.4,y+1.2-k*.95)],INK,1.25),m.seg([(x-3.4,y+1.2-k*.95),(x+3.4,y+1.2-k*.95)],("#7a5230","#8f6338")[k%2],1),m.dot(x+3.5,y+1.2-k*.95,.5,"#e0b985",INK,.08)) for k in range(4)])
def tower(x,y,R): m.shadow(m.rect(x,y,4,4),12); m.blds.append(ell(x,y,3,3)); m.add(y+2,lambda:([m.seg([(x+a,y+b),(x+a*.7,y+b*.7-11*LEAN)],"#6b4a2c",.4) for a in(-2,2) for b in(-1.4,1.4)],[m.seg([(x-1.9,y+1-z*LEAN),(x+1.8,y+1-(z+3)*LEAN)],"#8a6238",.25) for z in(0,3,6)],m.poly([(x-2.3,y+1.6-11*LEAN),(x+2.3,y+1.6-11*LEAN),(x+2.3,y+1.6-14*LEAN),(x-2.3,y+1.6-14*LEAN)],"#8a5a34",INK,.12),m.cone(x,y,3.4,14,2.6,"#4b5a4a",4)))
def ruin(x,y,R): m.bld(x,y,R.uniform(5,8),1.6,R.uniform(3,6),"#7d7768","#8d8776","flat",ac=False); m.add(y+1,lambda:(m.drum(x+4.4,y+.5,1.5,0,6,"#837c6c",2,"#2a2622"))); m.blds.append(ell(x+4.4,y+.5,1.6,1.6)); BUSH(x,y+2)
def hut(x,y,R): m.bld(x,y,6,5.5,3.4,"#8d8372","#4b4038","gable",R.choice((-16,10,0)),rh=4.6,win=1,wc="#ffcf7a",ac=False,chim=1,glow=1); BUSH(x,y+3.6)
def shroom(x,y,R):
    for a,b,h,c in((0,0,5,"#e0523d"),(3.4,1.4,3.4,"#e58db8"),(-3,1.6,3,"#f5b63e")): m.add(y+b,lambda a=a,b=b,h=h,c=c:(m.drum(x+a,y+b,.7,0,h,"#f3ead4"),m.dome(x+a,y+b,2.2,h,1.8,c,0),[m.dot(x+a+p,y+b+q-(h+.9)*LEAN,.32,"#ffffff") for p,q in((-1,.4),(.7,-.3),(.2,.9))]))
    m.blds.append(ell(x,y,5,3.4)); m.flowers(ell(x,y+3.4,5.4,1.6),FL,3,R.randrange(99),"#f0dcae")
def spiral(x,y,R):
    m.blds.append(ell(x,y,7,5.4)); m.geom(ell(x,y,7.4,5.8),"#efe2cf"); 
    for k in range(3): m.flowers(ell(x,y,6.6-k*2.1,5.2-k*1.7).difference(ell(x,y,5.4-k*2.1,4.2-k*1.7)),[FL[k],FL[k+1],"#ffffff"],4,R.randrange(99),"#f0dcae")
    bigflower(x,y,FL[R.randrange(4)],7)
def bed(x,y,R): m.flowers(ell(x,y,R.uniform(5,9),R.uniform(2.4,4),R.uniform(-30,30)),FL,2.8,R.randrange(99),"#f0dcae"); m.blds.append(ell(x,y,5,2.6))
def topiary(x,y,R):
    m.blds.append(ell(x,y,5.5,4)); m.geom(ell(x,y,5.8,4.3),'#efe2cf'); m.flowers(ell(x,y,5.2,3.7),['#f5b63e','#ffffff','#e0523d'],3,R.randrange(99),'#f0dcae')
    for a,b,r in((0,0,2.1),(-3,1,1.3),(3,1,1.3)): m.add(y+b,lambda a=a,b=b,r=r:[(m.dot(x+a,y+b-z*LEAN,rr,'#2f7d33','#24502a',.12),m.dot(x+a-rr*.3,y+b-z*LEAN-rr*.3,rr*.55,'#63b04a')) for z,rr in((r,r),(r*2.6,r*.7),(r*3.7,r*.42))])
def hedge(x,y,R):
    m.blds.append(box(x-7,y-5.5,x+7,y+5.5)); m.geom(box(x-7.4,y-5.8,x+7.4,y+5.8),"#e9dcc0","#b9a888",.2)
    for q in range(3): w,d=6.6-q*2.1,5-q*1.6; m.add(y+d,lambda w=w,d=d:[m.poly([(x+a*w,y+b*d),(x+a2*w,y+b2*d),(x+a2*w,y+b2*d-1.6),(x+a*w,y+b*d-1.6)],"#2f7d33","#24502a",.1) for a,b,a2,b2 in((-1,-1,1,-1),(-1,1,-.2,1),(.2,1,1,1))]+[m.seg([(x+a*w,y-d-1),(x+a*w,y+d-1)],"#3f9440",.9) for a in(-1,1)])
def mudhut(x,y,R): r=R.uniform(3,4.6); m.blds.append(ell(x,y,r,r)); m.shadow([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.2,12)],4); m.add(y+r*.6,lambda:(m.drum(x,y,r*.82,0,3,"#c98a52",3,"#5b3a24"),m.cone(x,y,r+.8,2.8,r*.95,"#c9a35a",16,"#b98f48",line=False))); BUSH(x,y+r+1)
def redrock(x,y,R):
    m.nogo.append(ell(x,y,5,3.6)); q=random.Random(R.random())
    for i in range(9): a,b,r=x+q.uniform(-4,4),y+q.uniform(-2.4,2.4),q.uniform(1.2,2.8); m.add(b,lambda a=a,b=b,r=r:(m.dot(a+.5,b+.4,r,"#7a4a2a",INK,.12,ry=r*.8),m.dot(a-.2*r,b-.4*r,r*.72,"#d08a52",ry=r*.55)))
def grove(x,y,R): m.nogo.append(ell(x,y,3,2)); [m.tree("palm",x+a,y+b) for a,b in((-3,0),(2.6,-1),(0,2.6))]; BUSH(x,y+2)
m.scatter(Z["africa"].buffer(-6),[mudhut,redrock,grove,redrock],40,13,9,2)
tundra_clear=Z["tundra"].buffer(-5)
m.scatter(tundra_clear,[cabin,logs,tents,tower,cabin,logs],34 if V!="A" else 30,13,5); m.scatter(Z["elder"].buffer(-4),[hut,ruin,ruin,hut],20,12,6,2.5); m.scatter(Z["north"].buffer(-3),[cabin,logs,cabin],13,14,7); m.scatter(Z["wonder"].buffer(-3),[bed,topiary,shroom,spiral,bed,topiary],52,11,8,1.6)
for k,w,g in F: tot+=m.forest(Z[k].difference(U([Z[q] for q,_,_ in F if q!=k and q in("tundra","elder")])) if k in("north","paris") else Z[k],w,g,seed=hash(k)%99 if False else len(k)*7)
af=Z["africa"]; jg=JG; tot+=m.forest(jg.intersection(af),[("palm",4),("dark",5),("oak",2),("bush",1.5)],4.1,seed=5); tot+=m.forest(Z["africa"].difference(PARK.buffer(-6)),[("oak",4),("dark",4),("palm",2)],4.4,seed=15) if False else 0; tot+=m.forest(af.difference(jg),[("acacia",3),("palm",.8),("bush",3)],7.2,seed=6)
rest=box(364,176,1106,671).difference(U(list(Z.values()))); tot+=m.forest(rest,[("oak",4),("dark",4),("palm",1.6),("bush",.6)],4.6,seed=8); tot+=m.forest(box(364,687,1106,696),[("oak",4),("dark",4),("palm",1.6)],4.8,seed=9)
# ═════ people and lamps
for g,n,sd in((ring,420,1),(west,190,2),(east,170,3),(U([street,ave]),230,4),(court,120,5),(tix,110,6),(pst,170,7),(eld,120,8),(fp,190,9),(wgp,230,10),(t,190,11),(wgate,36,12),(fgate,36,13)): m.people(g,n,sd)
m.lamps(WW,6.6,13); m.lamps(EW,6.6,13); m.lamps([(626,241),(836,241)],6.9,14)
# ═════ names. Only the places on his board
if LAB:
    L=m.label; L(520,436 if V=="A" else 0,"",) if False else None
    TL={"A":[(540,470,"Tundra Forest"),(548,520,"Mountain Ranger Rescue"),(424,566,"Cave Dweller"),(424,520,"The Lumberjack Games"),(576,596,"Timberline Grill"),(626,584,"Ranger Outpost")],"B":[(560,540,"Tundra Forest"),(550,498,"Mountain Ranger Rescue"),(420,484,"Cave Dweller"),(628,490,"The Lumberjack Games"),(594,612,"Timberline Grill"),(634,574,"Ranger Outpost")],"C":[(480,590,"Tundra Forest"),(570,526,"Mountain Ranger Rescue"),(420,546,"Cave Dweller"),(618,640,"The Lumberjack Games"),(590,601,"Timberline Grill"),(634,570,"Ranger Outpost")]}[V]
    [L(q[0],q[1],'','small') for q in ()]; L(*TL[0],"land","#2f5f43"); [L(*q) for q in TL[1:]]
    for q in((596,330,"1940s Paris","#a3303a"),(488,436 if V=="A" else 443,"Eldermore","#5a3fa0"),(590,218,"Great North","#b23a34"),(735,264,"Liberty Square","#2c4a86"),(940,292,"Fiesta Plaza","#d9563a"),(866,392,"Wonder Gardens","#1f7fd6"),(944,546,"Africa, opening early 2027","#8a5f2a")): L(q[0],q[1],q[2],"land",q[3])
    for q in((735,372,"Presidential Protection"),(735,236,"The Capitol"),(735,560,"Fountain with terrace seating"),(735,634,"Main entrance"),(735,664,"Ticket building"),(505,279,"Icebound"),(628,295,"Maple Ridge Pancake House"),(652,250,"Muskoka Dock Grill"),(562,322,"Le Cirque Fantastique"),(484,312,"Eiffel Tower and\nLa Tour Brasserie","place","#1d2b38",-52,-2),(636,344,"Café Montmartre"),(612,432,"Flyin' Through Europe"),(530,360,"Galerie de Paris"),(590,378,"Leonardo's salon"),(425,412,"Hagrid's Motorcycle Run"),(560,412,"Castle courtyard"),(880,346,"Skyspinner Carousel"),(1010,440,"Rainbow Run"),(932,358,"The Teacup Garden Café"),((962,350,"Sprout House Kitchen") if V=="A" else (1002,350,"Sprout House Kitchen")),(846,366,"Petal Pops"),(921,256,"Casa del Sol"),(880,180,"To Element Fire"),(541,180,"To Element Water")): L(*q)
if LAB:
    for q in((466,350,"Portal to Eldermore"),(520,373,"The Lantern & Cauldron"),(468,397,"Curios of Eldermore"),(556,434,"Sweetroot Confectionery"),(808,263,"La Paletería"),(806,282,"Dulcería Estrella"),(890,229,"Brasa Pollería"),(890,281,"El Mercado"),(764,291,"All Elements"),(703,284,"Founders' Frozen Lemonade")): m.label(*q,"small")
im=m.finish(LAB); cv2.imwrite(f"draft{V}{'' if LAB else '_clean'}.png",im); print(V,im.shape,"trees",tot,"buildings",len(m.blds))
