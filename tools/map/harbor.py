import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from shapely.prepared import prep
from shapely import affinity
from kit3 import *; from paint import Ground
import cv2
PX=int(sys.argv[1]) if len(sys.argv)>1 else 700; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 16; OUT=sys.argv[3] if len(sys.argv)>3 else "/home/claude/work/map3d/test.png"
VIEW=(82,-500,542,-56); G0=(66,-530,560,-34); R=random.Random(5)
def curve(p,close=True,n=10):
    q=[];k=len(p)
    for i in range(k if close else k-1):
        g=lambda j:p[j%k] if close else p[max(0,min(k-1,j))]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n):
            t=s/n; q.append(tuple(.5*((2*b[z])+(-a[z]+c[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(-a[z]+3*b[z]-3*c[z]+d[z])*t**3) for z in (0,1)))
    if not close: q.append(p[-1])
    return q
# ───────── plan
C=(322,-196)
river=Polygon(curve([(90,-560),(168,-560),(160,-500),(171,-440),(162,-380),(174,-310),(166,-240),(178,-170),(172,-100),(90,-90),(98,-160),(86,-230),(100,-300),(92,-370),(104,-430),(94,-500)]))
lagoon=Polygon(curve([(20,-120),(80,-138),(150,-132),(230,-140),(300,-130),(400,-139),(470,-134),(560,-142),(640,-136),(640,-20),(20,-20)]))
basin=Polygon(curve([(276,-110),(268,-140),(256,-166),(254,-198),(266,-226),(292,-242),(322,-247),(354,-243),(382,-228),(396,-202),(394,-170),(382,-142),(374,-110)]))
water=unary_union([river,lagoon,basin])
walk=basin.buffer(11).difference(water).intersection(sbox(180,-300,480,-128))
land=Polygon(curve([(188,-150),(192,-200),(190,-250),(204,-290),(250,-309),(322,-313),(396,-311),(446,-300),(468,-266),(466,-214),(462,-160),(420,-141),(300,-141),(226,-141)])).difference(water)
marp=Polygon(curve([(192,-460),(230,-476),(300,-476),(341,-466),(346,-410),(342,-352),(318,-326),(262,-322),(212,-328),(190,-356),(184,-410)]))
# ───────── ground
g=Ground(*G0,k=5.5)
sc=lambda *p:LineString(curve(list(p),False))
walks=[(sc((204,-292),(186,-318),(179,-360),(180,-420),(186,-470),(214,-492),(262,-500),(300,-540)),3.4),(sc((470,-240),(480,-236),(492,-236)),9),(sc((262,-326),(258,-316),(262,-300)),7),(sc((452,-168),(476,-152),(510,-151),(570,-156)),3.4),(sc((300,-476),(312,-496),(360,-500),(436,-496)),3.2)]
road=[(sc((440,-560),(441,-500),(442,-420),(444,-350),(456,-333),(480,-331),(560,-331)),9.5),(sc((444,-350),(436,-330),(410,-322),(372,-322),(352,-330)),8)]
loop=Point(350,-336).buffer(13).difference(Point(350,-336).buffer(5.5))
rd=unary_union([l.buffer(w/2) for l,w in road]+[loop]); lots=[sbox(356,-468,430,-346),sbox(488,-322,600,-170)]
lotp=unary_union([x.buffer(1.5) for x in lots])
wk=unary_union([l.buffer(w/2) for l,w in walks]).difference(water)
for blob,op in ((land.buffer(16),.35),(marp.buffer(14),.3),(river.buffer(12),.3),(lagoon.buffer(9),.3)): g.tint(blob,"#6d9440",op,3)
g.lay(wk,("#cfc6b2","#ded6c4"),edge=.22,rim="#b9b09b")
def pave(L,f):
    c=f(C)
    for r in range(58,150,7): cv2.circle(L,c,int(r*g.k*16),70,1,cv2.LINE_AA,4)
    for i in range(120): a=i/120*6.283; cv2.line(L,f((C[0]+56*math.cos(a),C[1]+56*math.sin(a))),f((C[0]+160*math.cos(a),C[1]+160*math.sin(a))),52,1,cv2.LINE_AA,4)
g.lay(land,("#d9a884","#e7c19c","#efd2b0"),(26,7),edge=.2,rim="#c9b08d",lines=pave)
star=[(C[0]+q*math.cos(a),-279+q*.85*math.sin(a)) for i in range(16) for a,q in [(i/16*6.283-1.5708,13 if i%2==0 else 6)]]
def tiles(L,f):
    for x in range(180,350,4): cv2.line(L,f((x,-480)),f((x,-320)),60,1,cv2.LINE_AA,4)
    for y in range(-480,-320,4): cv2.line(L,f((180,y)),f((350,y)),60,1,cv2.LINE_AA,4)
g.lay(marp,("#d8cdb4","#e9e0ca"),(22,6),edge=.2,rim="#bdb197",lines=tiles)
gard=[Polygon(curve(p)) for p in ([(292,-466),(322,-468),(336,-456),(338,-436),(326,-424),(312,-432),(306,-450)],[(330,-414),(341,-408),(338,-386),(328,-392)],[(216,-344),(236,-350),(246,-340),(236,-329),(216,-331)],[(276,-334),(292,-348),(312,-350),(310,-332),(292,-327)],[(196,-380),(214,-388),(222,-378),(212,-362),(196,-362)],[(290,-276),(304,-281),(306,-273),(296,-268)],[(340,-273),(342,-281),(356,-276),(350,-268)],[(244,-262),(254,-268),(250,-254),(242,-250)],[(396,-262),(406,-256),(404,-246),(396,-250)],[(416,-226),(424,-222),(420,-212),(412,-216)],[(226,-214),(232,-210),(230,-204),(224,-206)])]
for q in gard: g.lay(q,("#7fae4c","#9cc566"),edge=.2,rim="#d8cfb8",shadow=.2)
g.lay(rd,("#74777c","#82858a"),(18,4),edge=.2,rim="#d6d3c8"); g.lay(lotp,("#7b7e84","#8a8d92"),(22,4),edge=.12,rim="#d6d3c8")
g.lay(Point(350,-336).buffer(4.8),("#7fae4c","#97c05e"),edge=.2,rim="#d6d3c8")
for l,w in road[:1]: g.line(list(l.coords),"#e9d27a",.35)
for l in lots:
    a,b,c,d=l.bounds; y=b+7
    while y<d-4:
        for x in range(int(a)+4,int(c)-2,3): g.line([(x,y-4.8),(x,y+4.8)],"#e6e8ea",.22)
        g.line([(a+4,y),(int(c)-2-((int(c)-2-int(a)-4)%3 or 3),y)],"#e6e8ea",.22); y+=17.6
g.water(water.buffer(3).buffer(-3),wall="#8a7a58",wallh=1.8,deep=24)
# soften the seam where the basin meets the lagoon
def planks(L,f):
    b=basin.buffer(5.5).exterior; n=int(b.length/1.15)
    for i in range(n):
        p=b.interpolate(i*1.15); q=b.interpolate(i*1.15+.2); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; nx,ny=-dy/l*8,dx/l*8; cv2.line(L,f((p.x-nx,p.y-ny)),f((p.x+nx,p.y+ny)),110,1,cv2.LINE_AA,4)
g.lay(walk,("#a8713f","#bd8650","#cf9b62"),(9,2.5),edge=.25,rim="#7d512c",lines=planks,shadow=.2)
pier=sbox(316,-243,323,-204); 
def pl2(L,f):
    for y in range(-244,-200): cv2.line(L,f((314,y)),f((326,y)),110,1,cv2.LINE_AA,4)
g.lay(pier,("#a8713f","#c08a54"),(9,2.5),edge=.2,rim="#7d512c",lines=pl2,shadow=.5)
p2=[affinity.rotate(sbox(-3,0,3,24),r,origin=(0,0)) for r in ()]
g.save("/tmp/gh"); import time; print("ground",round(time.process_time()))
# ───────── 3D
bpy.ops.wm.read_factory_settings(use_empty=True); basics()
me=bpy.data.meshes.new("g"); x0,y0,x1,y1=G0; me.from_pydata([(x0,-y1,0),(x1,-y1,0),(x1,-y0,0),(x0,-y0,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o)
m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/gh_col.jpg"); K.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/gh_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.16; K.new(w.outputs[0],mp.inputs[0]); K.new(mp.outputs[0],b.inputs["Roughness"])
tc=N.new("ShaderNodeTexCoord"); ns=N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=.55; ns.inputs["Detail"].default_value=5; K.new(tc.outputs["Object"],ns.inputs["Vector"]); bp=N.new("ShaderNodeBump"); bp.inputs["Distance"].default_value=.5; K.new(w.outputs[0],bp.inputs["Strength"]); K.new(ns.outputs[0],bp.inputs["Height"]); K.new(bp.outputs[0],b.inputs["Normal"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
used=[]
def bld(cx,cy,w,d,face=None,rot=None):
    r=rot if rot is not None else math.degrees(math.atan2(face[0]-cx,face[1]-cy)); used.append(affinity.rotate(sbox(cx-w/2-1,cy-d/2-1,cx+w/2+1,cy+d/2+1),-r,origin=(cx,cy))); return B(cx,cy,r)
F=[0]  # the front wall
def shop(cx,cy,w,d,h,roof,wall,style,face=None,rot=None,rh=5,aw=None,rows=2,step=3.4,glass="glass",par=False,ac=2,wing=None):
    b=bld(cx,cy,w,d,face,rot); p=b.rect(w,d)
    if style=="flat": b.flat(p,0,h,wall,"roof",rim="trim"); [b.ac(R.uniform(-w*.32,w*.32),R.uniform(-d*.1,d*.32),h) for _ in range(ac)]
    else: b.prism(p,0,h,wall,"roof")
    if style=="gable": b.gable(w,d,h,rh,roof,wall)
    if style=="gabley": b.gable(w,d,h,rh,roof,wall,axis="y")
    if style=="hip": b.hip(w,d,h,rh,roof,flat=.35)
    lo=h*.42; b.wins(p,0.4,lo,1,step*1.15,"glasst" if aw else glass,"trim",.74,.72); 
    if rows>1: b.wins(p,lo+.4,h-.3,rows-1,step,glass,"trim",.5,.62)
    if aw: q=b.rect(w*.94,d); b.awning(q[0],q[1],lo+.7,2.6,1.5,aw)
    b.door(p[0],p[1],0,lo*.86,2.6)
    if style in("gable","hip") and rh>=5:
        for x in ((-w*.26,w*.26) if style=="gable" else (0,)):
            if style=="gable": q=rh/(d/2); y=-d*.24; z=h+rh-abs(y)*q; e=[(x-2,y-1.6),(x+2,y-1.6),(x+2,y+1.6),(x-2,y+1.6)]; b.face([(a,c,h+rh-abs(c)*q+.75) for a,c in e],"white"); b.face([(x+(a-x)*.8,y+(c-y)*.8,h+rh-abs(y+(c-y)*.8)*q+.85) for a,c in e],"glasst")
        b.box(1.8,1.8,h,h+rh+2.2,"brick","dark",cx=w*.36,cy=d*.2)
    if style=="gabley": b.box(3,5,h+rh*.3,h+rh*.9,"glasst","glasst",cx=-w*.24,cy=0); b.cyl(1.7,h*.62,h*.62+.1,"white",cy=0)
    b.box(w*.5,.35,lo+.9,lo+2.5,"navy" if aw!="blue" else "white","trim",cy=-d/2-.25); b.box(w*.44,.1,lo+1.3,lo+2.1,"gold",cy=-d/2-.5)
    if wing: ww,dd,hh,ox,oy=wing; q=b.rect(ww,dd,ox,oy); b.flat(q,0,hh,"cream","roof2",rim="trim"); b.wins(q,.5,hh-.5,1,step,glass,"trim"); b.ac(ox,oy,hh)
    b.done("shop"); return b
# Launch Zone: the big indoor adventure park
b=bld(219,-276,50,40,rot=24); p=b.rect(50,40); b.flat(p,0,15,"purple","roof",rim="orange",t=1.2,h=1.4); [b.ac(x,y,15,3.4,2.6,1.6) for x,y in ((-16,8),(-8,12),(14,10),(18,2),(4,13))]; b.box(16,9,15,18,"cream","roof2",cx=6,cy=1)
for i in range(4): b.box(7,.5,3+i%2*4,7+i%2*4,("orange","teal","yellow","red")[i],cx=-17+i*11.4,cy=-20.2)
q=b.rect(20,8,0,-23); b.flat(q,0,9,"glasst","roofw",rim="orange"); b.wins(q,.5,8.6,2,2.4,"glasst","white",.8,.8); b.cyl(5,0,20,"orange","yellow",cx=-20,cy=-18); b.cyl(5.6,20,21,"purple","roofw",cx=-20,cy=-18); b.done()
shop(270,-287,38,24,11,"tilet","cream","gable",rot=7,rh=6,aw="red",wing=(14,12,8,-10,14))
# The Cargo Hold: a converted cargo terminal
b=bld(324,-292,54,27,rot=0); p=b.rect(54,27); b.prism(p,0,16,"brick","roof"); n=5
for i in range(n):
    a=-27+i*54/n; e=54/n; b.face([(a,-13.5,16),(a+e*.72,-13.5,21),(a+e*.72,13.5,21),(a,13.5,16)],"roofw"); b.face([(a+e*.72,-13.5,21),(a+e,-13.5,16),(a+e,13.5,16),(a+e*.72,13.5,21)],"glasst"); b.face([(a,-13.5,16),(a+e,-13.5,16),(a+e*.72,-13.5,21)],"brick"); b.box(.5,27.6,16,21.2,"trim",cx=a+e*.72)
b.rim(p,15.4,.7,.9,"trim"); b.wins(p,.6,15,3,3.6,"glassw","trim",.62,.66); b.awning((-24,-13.5),(24,-13.5),6.4,3.4,1.6,"navy"); b.box(18,.6,9,12.4,"navy",cx=0,cy=-13.9); b.box(5,5,0,27,"brick","roof2",cx=-24,cy=9); b.rim(b.rect(5,5,-24,9),27,.6,.8,"trim"); b.door(p[0],p[1],0,5.4,5); b.done()
shop(376,-288,34,22,12,"tiley","peach","hip",rot=-7,rh=5,aw="teal",wing=(12,10,9,9,13))
shop(413,-275,28,22,11,"tileb","white","gabley",rot=-20,rh=7,aw="blue",wing=(13,9,7,2,13))
shop(444,-252,28,24,12,"roof","cream","flat",rot=-42,aw="red",rows=2,ac=3)
shop(438,-200,26,26,10,"tile","cream","hip",face=(395,-200),rh=5,aw="orange",wing=(11,10,8,-6,15))
shop(432,-168,30,22,11,"tiled","peach","gable",face=(392,-172),rh=5.5,aw="yellow",wing=(12,10,7,6,13))
shop(213,-228,30,22,11,"tile","cream","gable",face=(256,-216),rh=5.5,aw="teal",wing=(10,12,7,-8,14))
shop(209,-196,28,22,12,"tilep","white","hip",face=(254,-196),rh=5,aw="purple",wing=(9,12,8,7,13))
shop(212,-165,28,22,10,"tileg","cream","gabley",face=(254,-172),rh=6,aw="green",wing=(10,10,7,-5,13))
for x,y,r,c in ((238,-250,40,"red"),(404,-238,-46,"teal"),(300,-262,8,"yellow"),(346,-263,-8,"orange")):   # kiosks
    b=bld(x,y,8,6,rot=r); b.box(7,5,0,4,"white"); b.wins(b.rect(7,5),1.4,3.6,1,4,"dark",None,.8,.8); b.hip(7,5,4,2.4,"tile" if c=="red" else "tilet" if c=="teal" else "tiley",o=1.2); b.done()
# shaded patios, a little bandstand, and low service buildings behind
def pergola(x,y,w,d,face,c="wood"):
    b=bld(x,y,w,d,face); [b.box(.5,.5,0,3.6,c,cx=a,cy=e) for a in (-w/2,0,w/2) for e in (-d/2,d/2)]; [b.box(w+1.6,.4,3.6,4,c,cy=e) for e in (-d/2,d/2)]; k=int(w/1.1); [b.box(.32,d+2,4,4.3,c,cx=-w/2+i*w/k) for i in range(k+1)]
    for i in range(int(w/4)): b.cyl(.9,0,1,"white","wood",cx=-w/2+2+i*4,n=10); [b.box(.6,.6,0,.8,"dark",cx=-w/2+2+i*4+dx,cy=dy) for dx,dy in ((1.5,0),(-1.5,0),(0,1.5),(0,-1.5))]
    b.done()
pergola(246,-199,10,16,(300,-199)); pergola(411,-187,13,7,(396,-187)); pergola(376,-265,16,7,(360,-240)); pergola(262,-268,15,7,(290,-240),"white")
b=bld(420,-243,13,13,(395,-225)); b.cyl(6.4,0,1.2,"stone","deck",n=8); [b.cyl(.3,1.2,6.4,"white",cx=5.4*math.cos(i*.7854+.39),cy=5.4*math.sin(i*.7854+.39),n=6) for i in range(8)]; b.cyl(6.6,6.4,7,"trim","trim",n=8); b.cyl(6.8,7,10.4,"tilet",n=8,r1=.6); b.cyl(.6,10.4,11.6,"gold",n=8,r1=.05); b.done()
for x,y,w,d,h,q in ((190,-250,16,20,7,84),(352,-307,22,9,6,0),(394,-300,18,10,7,-10),(452,-222,12,18,6,-8)): b=bld(x,y,w,d,rot=q); p=b.rect(w,d); b.flat(p,0,h,"cream","roof2",rim="trim"); b.wins(p,1,h-1,1,4); b.ac(-w*.2,0,h); b.ac(w*.2,d*.15,h,2,1.6,1); b.done()
# promenade fountain
def fount(x,y,r,mat="stone"):
    b=B(x,y); b.cyl(r,0,1.1,mat,"trim"); b.cyl(r*.88,1.1,1.15,"trim","pool"); b.cyl(r*.24,1,2.4,mat,"pool"); b.cyl(r*.06,2.4,4.6,"white","white",r1=r*.02)
    for i in range(14): a=i*.4488; [b.cyl(.13,1.2+1.7*math.sin(k/6*3.1416),1.6+1.7*math.sin(k/6*3.1416),"white",cx=(r*.24+(r*.52)*k/6)*math.cos(a),cy=(r*.24+(r*.52)*k/6)*math.sin(a),n=5) for k in range(7)]
    b.done(); used.append(Point(x,y).buffer(r+1))
fount(322,-266,6.5)
# gate from the parking lot
b=B(474,-237,90); used.append(sbox(468,-248,480,-226))
for x in (-8,8): b.box(3.4,3.4,0,12,"brick","trim",cx=x); b.hip(3.4,3.4,12,3,"tilet",cx=x,o=.6)
b.box(14,1.2,9,11.6,"navy","navy"); b.box(12,.3,9.6,11,"gold",cy=-.8); b.box(12,.3,9.6,11,"gold",cy=.8); b.done()
# lighthouse
g_=(389,-146); b=B(*g_); used.append(Point(*g_).buffer(12)); b.cyl(7.6,0,3,"stone","roofw",n=24); r0=4.6
for i in range(6): z=3+i*4.6; b.cyl(r0-i*.36,z,z+4.6,"red" if i%2 else "white",n=26,r1=r0-(i+1)*.36)
z=30.6; b.cyl(4,z,z+.7,"dark","dark"); b.rim(b.circ(3.9,16),z+.7,.2,1.1,"white"); b.cyl(1.9,z+.7,z+4.2,"glassw","glassw",n=12); b.cyl(2.6,z+4.2,z+7,"red",n=16,r1=.1); b.cyl(.2,z+7,z+9,"gold",n=5); b.box(9,6,0,4.6,"white","roof",cx=-9.6,cy=2.4); b.gable(9,6,4.6,3,"tile","white",cx=-9.6,cy=2.4); b.done()
for i in range(26):
    a=R.uniform(0,6.283); r=R.uniform(9,14); s=R.uniform(1,2.5); x,y=g_[0]+r*math.cos(a),g_[1]+r*.8*math.sin(a)
    if water.buffer(3).contains(Point(x,y)): b=B(x,y,R.uniform(0,90)); b.cyl(s,-.4,s*.55,"rock","rock",n=6,r1=s*.55); b.done()
# clipper ship
def clipper(x,y,rot,S=1):
    b=B(x,y,rot,.1); n=22; L=27*S; W=5.4*S
    def sec(i): t=i/n*2-1; w=W*max(0,1-max(0,t)**2.4)**.9*(1-.32*max(0,-t)**3); z=4.6*S+1.9*S*t*t*(1.25 if t>0 else 1); return t*L,max(.06,w),z
    for i in range(n):
        (xa,wa,za),(xb,wb,zb)=sec(i),sec(i+1)
        for s in (-1,1):
            for lo,hi,mt,k0,k1 in ((-.2,.36,"red",.62,.78),(.36,.7,"navy",.78,.94),(.7,.8,"white",.94,.97),(.8,1.08,"navy",.97,1)):
                q=[(xa,s*wa*k0,za*lo),(xb,s*wb*k0,zb*lo),(xb,s*wb*k1,zb*hi),(xa,s*wa*k1,za*hi)]; b.face(q if s<0 else q[::-1],mt,True)
        b.face([(xa,-wa*.95,za*.86),(xb,-wb*.95,zb*.86),(xb,wb*.95,zb*.86),(xa,wa*.95,za*.86)],"deck")
    b.box(9*S,6*S,4*S,7.6*S,"woodd","deck",cx=-19*S); b.wins(b.rect(9*S,6*S,-19*S),4.6*S,7*S,1,1.7*S,"glassw","trim"); b.box(6*S,3.6*S,4*S,6*S,"white","deck",cx=3*S); b.box(3*S,2.4*S,4*S,5.4*S,"woodd","woodd",cx=15*S)
    def stick(a,c,r,mt="woodd"): 
        a,c=Vector(a),Vector(c); d=(c-a).normalized(); e=d.orthogonal().normalized()*r; f=d.cross(e); ring=[e*math.cos(k*1.047)+f*math.sin(k*1.047) for k in range(6)]; [b.face([a+ring[k],a+ring[(k+1)%6],c+ring[(k+1)%6],c+ring[k]],mt,True) for k in range(6)]
    stick((23*S,0,6*S),(37*S,0,10.5*S),.4*S)
    for mx,mh in ((-14,33),(1.5,38),(15,33)):
        stick((mx*S,0,4*S),(mx*S,0,mh*S),.42*S)
        for k in range(4):
            z=(8+k*(mh-11)/4)*S; hh=((mh-11)/4-1)*S; w0=(9.4-k*1.65)*S; w1=(8.4-k*1.65)*S; stick((mx*S,-w1-1,z+hh),(mx*S,w1+1,z+hh),.22*S); G=6
            for u in range(G):
                for v in range(4):
                    P=lambda uu,vv:((mx+1.0)*S+2.6*S*max(0,math.sin(uu*3.1416))*max(0,math.sin((.12+vv*.88)*3.1416))**.8,(uu*2-1)*(w0+(w1-w0)*vv),z+hh*vv); b.face([P(u/G,v/4),P((u+1)/G,v/4),P((u+1)/G,(v+1)/4),P(u/G,(v+1)/4)],"sail",True)
        for s in (-1,1): stick((mx*S,0,(mh-6)*S),((mx-3)*S,s*W*.9,5*S),.09*S,"rope"); stick((mx*S,0,(mh-14)*S),((mx-1)*S,s*W*.95,5*S),.09*S,"rope")
        b.face([(mx*S,0,mh*S),((mx-3.6)*S,.3,mh*S-.3),(mx*S,0,(mh-1.8)*S)],"red")
    for z,xx in ((29,30),(23,26),(17,33)): b.face([((15.6)*S,0,z*S),(xx*S,.4*S,9*S),((17)*S,0,9.5*S)],"sail")
    b.done("clipper")
clipper(324,-186,28,1.05)
# dock boats
def boat(x,y,rot,s=1,c="white",top="teal"):
    b=B(x,y,rot,.05); p=[(-6*s,-1.9*s),(3*s,-2*s),(5.6*s,-1*s),(7*s,0),(5.6*s,1*s),(3*s,2*s),(-6*s,1.9*s)]; b.prism(p,0,1.3*s,c,"deck"); b.rim(p,1.3*s,.3*s,.4*s,top); b.box(6*s,2.8*s,1.3*s,3*s,"glass","white",cx=-1.4*s); b.box(7*s,3.3*s,3*s,3.3*s,top,top,cx=-1.4*s); b.done()
for a in ((286,-150,62,1,"white","teal"),(352,-128,-14,1.1,"white","orange"),(130,-300,96,.9,"white","blue"),(430,-104,176,1.1,"white","teal"),(210,-100,8,1,"white","red"),(500,-88,188,.8,"white","yellow"),(300,-222,120,.6,"white","navy"),(309,-228,120,.6,"red","white")): boat(*a)
# ───────── The Mariner: the bow half of an ocean liner
b=bld(262,-402,84,140,rot=0)
def hull(w,yb,yt,z=0,cut=.46):   # stern at yb (back), bow tip at yt (front, toward the water)
    H=yb-yt; e=yb-H*cut; r=[]
    for i in range(15): a=i/14; r.append((w/2*max(0,1-a**2.1)**.86 if a<1 else 0,e-(e-yt)*a))
    return [(-w/2,yb)]+[(-x,y) for x,y in r[:-1]]+[(0,yt)]+[(x,y) for x,y in r[:-1][::-1]]+[(w/2,yb)]
yb,yt=62,-64
flare=lambda k:hull(68*k,yb,yt*(.93+.07*k))
b.prism(flare(.93),0,2,"red","red"); b.prism(flare(.945),2,2.7,"white","white"); b.prism(flare(.97),2.7,9,"navy","navy"); b.prism(flare(1),9,14,"navy","deck"); b.rim(flare(1),14,.7,1.5,"white"); b.wins(flare(.972),3.3,8.6,2,2.7,"glassw","gold",.36,.5); b.wins(flare(1.002),9.6,13.2,1,2.7,"glassw","gold",.36,.5)
tiers=((60,58,-33),(56,57,-27),(52,56,-21),(47,55,-14),(42,54,-7)); z=14
for i,(w,a,c) in enumerate(tiers):
    q=hull(w,a,c,cut=.6); b.prism(q,z,z+4.2,"white","roofw" if i==4 else "deck"); b.wins(q,z+.3,z+4,1,2.3,"glass","trim",.74,.7); b.rim(q,z+4.2,.35,.8,"white"); z+=4.2
z0=z
q=hull(30,44,-3,cut=.62); b.prism(q,z,z+4.4,"glass","roofw"); b.rim(q,z+4.4,.7,.7,"white"); b.wins(q,z+.2,z+4.2,1,1.8,"glasst","white",.8,.8)
b.box(20,9,z+4.4,z+5.3,"white","pool",cy=8); b.rim(b.rect(20,9,0,8),z+5.3,.8,.4,"trim")
for y in (24,38):   # funnels, leaning back
    for k in range(6): zz=z+4.4+k*2.6; p=b.circ(5.2,24,0,y+k*.55,6.6); p2=b.circ(5.2,24,0,y+(k+1)*.55,6.6); mt="dark" if k==5 else "white" if k==3 else "red"; [b.face([(*p[i],zz),(*p[(i+1)%24],zz),(*p2[(i+1)%24],zz+2.6),(*p2[i],zz+2.6)],mt,True) for i in range(24)]
    b.face([(*c,z+20) for c in b.circ(5.2,24,0,y+3.3,6.6)],"dark"); b.face([(*c,z+20.1) for c in b.circ(4.2,24,0,y+3.3,5.4)],"rubber")
b.cyl(.35,z+4.4,z+19,"white",cy=-1,n=6); b.box(7,.3,z+13,z+13.4,"white",cy=-1); b.box(5,.3,z+16,z+16.4,"white",cy=-1)
for s in (-1,1):
    for i in range(7): b.box(2.2,6,z0-3.6,z0-1.8,"orange","orange",cx=s*24.4,cy=44-i*7.6) if i<6 else None
b.cyl(1.2,14,16,"dark",cx=-6,cy=-44,n=10); b.cyl(1.2,14,16,"dark",cx=6,cy=-44,n=10); b.box(5,3,14,15.6,"white","white",cy=-38); b.cyl(6.4,14,14.2,"green","green",cy=-28); b.cyl(.3,14,24,"white",cy=-56,n=6); b.face([(0,-56,24),(5,-55,23),(0,-56,21.6)],"red")
b.done("mariner")
# pool side and front drive of the hotel
def pool(pts,rim="white"):
    c=curve([(a,-y) for a,y in pts],n=6); c=c if Polygon(c).exterior.is_ccw else c[::-1]; q=[(p.x,p.y) for p in map(Point,Polygon(c).buffer(1.1).exterior.coords)][:-1]; q=q if Polygon(q).exterior.is_ccw else q[::-1]; b=B(); b.prism(q,0,.35,rim,rim); b.prism(c,.35,.4,rim,"pool"); b.done(); used.append(Polygon(pts).buffer(3))
pool([(200,-452),(212,-458),(222,-450),(220,-432),(211,-420),(214,-404),(205,-396),(196,-408),(199,-430)])
b=bld(204,-374,13,9,rot=14); b.box(13,9,0,4.6,"white","roof"); b.wins(b.rect(13,9),.8,4,1,3,"glasst","trim",.7,.7); b.gable(13,9,4.6,3,"tileb","white"); b.done()
b=bld(322,-372,26,14,rot=62); q=b.rect(26,14)
for s in (-1,1): [b.cyl(.5,0,6,"white",cx=x,cy=s*5.6,n=8) for x in (-11,-4,4,11)]
b.box(27,14,6,7.2,"white","roofw"); b.rim(q,7.2,.8,.6,"gold"); b.done()
fount(350,-336,3.6); fount(322,-446,7,"trim")
b=B()   # lounge chairs around the pool
for i in range(34):
    e=Polygon([(200,-452),(212,-458),(222,-450),(220,-432),(211,-420),(214,-404),(205,-396),(196,-408),(199,-430)]).buffer(5+ (i%2)*3.4).exterior; p=e.interpolate(i/34*e.length)
    if marp.buffer(-5).contains(p) and p.x<226: b.box(.9,2.3,.3,.6,"white","white",cx=p.x,cy=-p.y); b.box(.9,.7,.6,1.3,("teal","orange","white")[i%3],cx=p.x,cy=-p.y+.9)
b.done()
for x,y in ((192,-420),(228,-424),(192,-398)): b=bld(x,y,6,6,rot=0); [b.box(.35,.35,0,3.6,"wood",cx=a,cy=e) for a in (-2.6,2.6) for e in (-2.6,2.6)]; b.hip(5.6,5.6,3.6,2.4,"sandy",o=.8); b.done()
for q,(dx,k) in (((214,-352),(0,1)),): pass
# ───────── plants, tables, cars
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; FL=[shrub(9,("palm1","red","white")),shrub(10,("palm1","yellow","orange"))]; UM=[umbrella(*c) for c in (("red","white"),("teal","white"),("yellow","white"),("blue","white"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
bl=unary_union(used); hard=unary_union([water.buffer(1.5),rd.buffer(1.5),lotp,bl]); soft=unary_union([hard,land,marp,wk.buffer(1)])
ph,ps=prep(hard.buffer(1)),prep(soft.buffer(2.5)); T=[]
def far(x,y,d): return all((x-a)**2+(y-c)**2>max(d,e)**2 for a,c,e in T)
def add(kind,x,y,s,d): T.append((x,y,d)); put(R.choice(kind),x,y,s,R.uniform(0,6.28))
for q in gard:
    a,b_,c,d=q.bounds; n=0
    for _ in range(60):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if q.buffer(-1.6).contains(Point(x,y)) and not ph.contains(Point(x,y)):
            z=R.random()
            if z<.4 and far(x,y,5.5): add(PM if R.random()<.6 else TR,x,y,R.uniform(.6,.8),4.5)
            elif far(x,y,1.7): T.append((x,y,1.5)); put(R.choice(FL if z>.72 else SH),x,y,R.uniform(.8,1.2),R.uniform(0,6))
# groves: clumps with open grass between them, like a real park map
import math as mt
for _ in range(5200):
    x,y=R.uniform(70,556),R.uniform(-526,-36); v=mt.sin(x*.035+1.3)*mt.cos(y*.041+.6)+.55*mt.sin(x*.09+y*.07)
    if ps.contains(Point(x,y)) or ps.contains(Point(x,y-6)): continue
    if v>.35 and far(x,y,6.6): add(TR if R.random()<.8 else PM,x,y,R.uniform(.8,1.2),R.uniform(5.5,7.5))
    elif R.random()<.035 and far(x,y,13): add(R.choice((TR,PM)),x,y,R.uniform(.8,1.15),8)
def along(line,step,kind,s,off=0,jit=.6,d=3.5,lim=ph):
    n=int(line.length/step)
    for i in range(n):
        p=line.interpolate((i+.5)*step); q=line.interpolate((i+.5)*step+.3); dx,dy=q.x-p.x,q.y-p.y; l=mt.hypot(dx,dy) or 1; x,y=p.x-dy/l*off+R.uniform(-jit,jit),p.y+dx/l*off+R.uniform(-jit,jit)
        if not lim.contains(Point(x,y)) and far(x,y,d): add(kind,x,y,s*R.uniform(.85,1.15),d)
along(river.buffer(4).exterior,8,PM,.95,jit=1.6,d=5,lim=ps); along(river.buffer(3).exterior,2.6,SH,1.2,jit=1.2,d=1.6,lim=ps); along(lagoon.buffer(4).exterior,10,PM,1,jit=2,d=5,lim=ps); along(lagoon.buffer(2.6).exterior,2.8,SH,1.2,jit=1,d=1.6,lim=ps)
along(land.exterior,8.5,PM,.85,jit=.5,d=5,lim=prep(unary_union([hard.buffer(2.5),wk.buffer(2)]))); along(land.buffer(-1).exterior,1.9,SH,1.15,jit=.3,d=1.3,lim=prep(unary_union([hard.buffer(.4),wk.buffer(1.5)]))); along(marp.buffer(-1).exterior,1.9,SH,1.15,jit=.3,d=1.3,lim=prep(unary_union([hard.buffer(.4),wk.buffer(1.5)]))); along(marp.buffer(-4).exterior,9,PM,.9,jit=.5,d=5)
along(basin.buffer(15).exterior,13,PM,.72,jit=.4,d=5,lim=prep(unary_union([bl.buffer(1.5),water.buffer(9)])))
for l,w in road: 
    for s in (-1,1): along(l,11,PM if s>0 else TR,.85,off=s*(w/2+5),d=6)
for l in lots:
    a,b_,c,d=l.bounds; along(LineString([(a-3,b_-3),(c+3,b_-3),(c+3,d+3),(a-3,d+3),(a-3,b_-3)]),2,SH,1.1,d=1.3,jit=.2)
for x0,y0,n in ((196,-462,5),(224,-442,5),(194,-392,3),(226,-416,4)):
    for i in range(n): x,y=x0+R.uniform(-1,1),y0+i*7.5; put(R.choice(UM[:2]+[UM[3]]),x,y,1,R.uniform(0,1)) if not ph.contains(Point(x,y)) else None
ring=basin.buffer(8.4).exterior; n=int(ring.length/8.5)
for i in range(n):
    p=ring.interpolate(i*8.5)
    if p.y<-150 and abs(p.x-319.5)>8 and i%5!=4: put(UM[(i//5)%4],p.x+R.uniform(-.6,.6),p.y+R.uniform(-.6,.6),1.05,R.uniform(0,.7))
for r,k in ((68,26),(76,20)):
    for i in range(k):
        a=mt.pi*(1.02+i/k*.96); x,y=C[0]+r*mt.cos(a)*1.02,C[1]+(r-6)*mt.sin(a); 
        if not prep(bl.buffer(2.4)).contains(Point(x,y)) and far(x,y,4) and R.random()<.6: put(R.choice(UM),x,y,.95,R.uniform(0,1))
b=B()   # lamp posts, bollards
for i in range(int(ring.length/11)):
    p=basin.buffer(1.6).exterior.interpolate(i*11)
    if p.y<-134: b.cyl(.16,0,5.4,"dark",cx=p.x,cy=-p.y,n=5); b.dome(.55,5.3,.8,"glassw",cx=p.x,cy=-p.y,n=8,k=3)
b.done()
for (x,y) in ((288,-268),(300,-272),(344,-272),(356,-268),(246,-262),(398,-258),(414,-224),(230,-206),(414,-186),(232,-178)):
    if not prep(bl.buffer(.5)).contains(Point(x,y)):
        q=B(x,y); q.cyl(2.3,0,.9,"stone","hedge",n=16); q.done(); [put(R.choice(FL),x+1.2*mt.cos(k*2.1),y+1.2*mt.sin(k*2.1),.75,k,.8) for k in range(3)]
for l in lots:
    a,b_,c,d=l.bounds; y=b_+7
    while y<d-4:
        for x in range(int(a)+4,int(c)-5,3):
            for s in (-1,1):
                if R.random()<.66: put(R.choice(CR),x+1.5,y+s*2.5,1,0 if R.random()<.5 else mt.pi)
        y+=17.6
camera(*VIEW,PX,samples=SPP); bpy.context.scene.render.filepath=OUT; bpy.context.scene.render.threads_mode="AUTO"
print("objects",len(bpy.data.objects)); import time; t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
