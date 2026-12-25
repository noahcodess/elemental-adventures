import sys, math, random, time, os
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union, polygonize
from shapely.prepared import prep
from shapely import affinity
from places import *; import places, cv2
from paint import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1100; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 12; OUT=sys.argv[3] if len(sys.argv)>3 else "/home/claude/work/map3d/h2"
VIEW=(114,-520,574,-84); G0=(98,-600,592,-62); R=random.Random(5); K=float(os.environ.get("K","5"))
def curve(p,close=True,n=10):
    q=[];k=len(p)
    for i in range(k if close else k-1):
        g=lambda j:p[j%k] if close else p[max(0,min(k-1,j))]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n):
            t=s/n; q.append(tuple(.5*((2*b[z])+(-a[z]+c[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(-a[z]+3*b[z]-3*c[z]+d[z])*t**3) for z in (0,1)))
    if not close: q.append(p[-1])
    return q
sc=lambda *p:LineString(curve(list(p),False)); C=(342,-206)
river=Polygon(curve([(80,-640),(166,-640),(160,-560),(168,-500),(162,-440),(170,-380),(163,-310),(171,-240),(168,-180),(174,-100),(80,-90)]))
lagoon=Polygon(curve([(20,-122),(80,-138),(150,-133),(230,-139),(300,-134),(400,-138),(470,-135),(560,-141),(660,-136),(660,-10),(20,-10)]))
basin=Polygon(curve([(308,-112),(305,-140),(297,-160),(289,-184),(288,-210),(297,-234),(316,-250),(342,-256),(368,-250),(387,-234),(396,-210),(395,-184),(387,-160),(379,-140),(376,-112)]))
water=unary_union([river,lagoon,basin]).buffer(3).buffer(-3)
walk=basin.buffer(10).difference(water).intersection(sbox(180,-300,480,-134))
land=Polygon(curve([(192,-142),(190,-200),(190,-300),(190,-342),(204,-351),(260,-351),(342,-350),(430,-351),(484,-348),(490,-330),(490,-240),(490,-150),(480,-138),(400,-138),(300,-138),(230,-138)],n=8)).difference(water)
plaza_n=Polygon(curve([(300,-346),(299,-378),(312,-392),(342,-397),(372,-392),(385,-378),(384,-346)]))
hotel=Polygon(curve([(196,-424),(214,-430),(258,-432),(302,-436),(330,-430),(344,-414),(346,-388),(336,-370),(300,-366),(230,-366),(200,-370),(192,-392)]))
pier1=sbox(264,-141,272,-120).union(sbox(253,-122,283,-100)); pier2=sbox(222,-141,228,-112).union(sbox(210,-118,240,-111)); pierN=sbox(406,-158,436,-133)
# roads
road=[(sc((444,-640),(444,-560),(443,-480),(444,-420),(452,-394),(476,-382),(520,-380),(620,-380)),9.5),(sc((443,-487),(400,-488),(352,-487),(330,-474),(326,-456)),6.5),(sc((446,-404),(436,-392),(424,-386),(414,-383)),7)]
loops=[Point(326,-442).buffer(14).difference(Point(326,-442).buffer(7.5)),Point(404,-378).buffer(11.5).difference(Point(404,-378).buffer(5))]
serv=[(sc((499,-381),(500,-340),(500,-240),(500,-152)),6.5),(sc((352,-487),(300,-497),(230,-497),(194,-484),(184,-456),(183,-400),(183,-300),(183,-160)),5.5),(LineString([(520,-381),(520,-318)]),8),(LineString([(392,-489),(392,-468)]),7)]
rd=unary_union([l.buffer(w/2) for l,w in road+serv]+loops); lots=[sbox(356,-470,430,-400),sbox(512,-324,640,-160)]; lotp=unary_union([x.buffer(1.5) for x in lots])
wk=unary_union([sc((516,-352),(490,-358),(440,-360),(384,-362)).buffer(4.6),sc((308,-436),(310,-412),(306,-396),(312,-384)).buffer(3.2),sc((393,-372),(384,-370),(376,-368)).buffer(4),sc((386,-402),(386,-394),(380,-386)).buffer(2.6),LineString([(504,-353),(520,-338),(520,-324)]).buffer(3.4)])
for blob in (land.buffer(16),hotel.buffer(14),water.buffer(11)) if False else (land.buffer(14),hotel.buffer(12),river.buffer(12)): pass
g=Ground(*G0,k=K)
for blob in (land.buffer(14),hotel.buffer(12),plaza_n.buffer(9),water.buffer(10)): g.tint(blob,"#6f9a42",.35,3)
dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
import numpy as np
def pav(L,f):
    for y in np.arange(-352,-136,3.2): dr(L,f,[(186,y),(494,y)],42)
    for i,y in enumerate(np.arange(-352,-136,3.2)): [cv2.line(L,f((x+(i%2)*3.2,y)),f((x+(i%2)*3.2,y+3.2)),42,1,cv2.LINE_AA,4) for x in np.arange(186,494,6.4)]
g.lay(land,("#d9cdb8","#e4dac7","#eee6d6"),(26,7),edge=.14,rim="#b9ae98",lines=pav,gain=.08)
def band(a,b): return basin.buffer(b).difference(basin.buffer(a)).intersection(land)
for a,b,c in ((14,15.2,("#4f8fa0","#5f9fae")),(16.2,16.9,("#4f8fa0","#5f9fae")),(24,25,("#7fa9b0","#8db6bb"))): g.lay(band(a,b),c,edge=0,shadow=0)
for off,c in ((0,("#5b98a7","#6aa7b3")),(3.4,("#8fb7bc","#9cc3c6"))):   # swells inlaid in the paving
    for s in (-1,1): g.lay(LineString([(C[0]+s*(9.5+off+2.2*math.sin((y+264)*.2)),y) for y in np.arange(-315,-265,1)]).buffer(.75 if off==0 else .45).intersection(land),c,edge=0,shadow=0)
for cx in (446,238):
    for off in (0,2.6): g.lay(LineString([(cx+off+3*math.sin(y*.09),y) for y in np.arange(-300,-150,2)]).buffer(.5).intersection(land),("#7fa9b0","#8db6bb"),edge=0,shadow=0)
tl=lambda x0,y0,x1,y1,s:(lambda L,f:[dr(L,f,[(x,y0),(x,y1)],48) for x in np.arange(x0,x1,s)]+[dr(L,f,[(x0,y),(x1,y)],48) for y in np.arange(y0,y1,s)])
g.lay(plaza_n,("#d6cdbb","#e8dfce"),(22,6),edge=.16,rim="#b9ae98",lines=tl(296,-392,390,-344,3.4)); g.lay(hotel,("#dccfb3","#ece1c8"),(22,6),edge=.16,rim="#bdb197",lines=tl(188,-440,350,-362,3.4)); g.lay(wk,("#d3cab8","#e2d9c8"),edge=.2,rim="#b9b09b")
B4=lambda *p:Polygon(curve(list(p),n=6))
beds=[B4((317,-309),(328,-310),(328,-274),(318,-272)),B4((356,-310),(367,-309),(366,-272),(356,-274)),B4((312,-388),(325,-388),(326,-372),(308,-374)),B4((359,-388),(372,-388),(377,-374),(358,-372)),B4((302,-358),(310,-360),(311,-350),(303,-350)),B4((373,-360),(382,-358),(381,-350),(373,-350)),
 B4((284,-262),(292,-266),(296,-260),(288,-254)),B4((437,-196),(440,-206),(442,-190),(439,-182)),B4((443,-256),(446,-262),(448,-250),(445,-246)),B4((300,-262),(308,-267),(306,-272),(297,-268)),B4((376,-267),(384,-262),(387,-268),(378,-272)),B4((398,-256),(404,-252),(406,-262),(400,-266)),B4((398,-176),(402,-170),(404,-182),(401,-186)),
 B4((444,-168),(452,-172),(452,-166),(446,-162)),B4((240,-140),(260,-140),(258,-144),(243,-144)),B4((196,-300),(208,-300),(208,-295),(196,-294)),B4((234,-300),(246,-299),(246,-295),(235,-295))]
hbeds=[B4((200,-420),(214,-424),(216,-414),(203,-408)),B4((280,-428),(300,-428),(306,-416),(292,-412),(278,-418)),B4((196,-384),(206,-388),(210,-374),(200,-371)),B4((258,-374),(292,-374),(294,-369),(256,-369)),B4((296,-394),(304,-392),(303,-376),(296,-378))]
for q in beds+hbeds: g.lay(q,("#6f9f45","#8bb95a"),edge=.2,rim="#efe9db",shadow=.3)
g.lay(rd,("#74777c","#82858a"),(18,4),edge=.2,rim="#d6d3c8"); g.lay(lotp,("#7b7e84","#8a8d92"),(22,4),edge=.12,rim="#d6d3c8"); [g.lay(Point(*c).buffer(r),("#7fae4c","#97c05e"),edge=.2,rim="#d6d3c8") for c,r in (((326,-442),6.9),((404,-378),4.4))]
g.line(list(road[0][0].coords),"#e9d27a",.35)
for i in range(9): g.line([(497-.4,-357.6+i*1.0),(503.4,-357.6+i*1.0)],"#f0f0ec",.55) if False else g.line([(496.8+i*.8,-358),(496.8+i*.8,-349)],"#f0f0ec",.42)
for l in lots:
    a,b,c,d=l.bounds; y=b+7
    while y<d-4: [g.line([(x,y-4.8),(x,y+4.8)],"#e6e8ea",.22) for x in range(int(a)+4,int(c)-2,3)]; g.line([(a+4,y),(int(c)-3,y)],"#e6e8ea",.22); y+=17.6
# basketball court and splash pad
cx,cy=324,-398; crt=sbox(cx-14,cy-7.5,cx+14,cy+7.5); g.lay(crt.buffer(1.6),("#2f6f9f","#357bac"),edge=.05,rim="#e6e2d6",shadow=.2); g.lay(crt,("#d07b45","#da8a55"),edge=0,shadow=0)
for q in ([(cx-13.4,cy-7),(cx+13.4,cy-7),(cx+13.4,cy+7),(cx-13.4,cy+7),(cx-13.4,cy-7)],[(cx,cy-7),(cx,cy+7)],[(cx+1.8*math.cos(t/3),cy+1.8*math.sin(t/3)) for t in range(20)])+tuple([(cx+s*13.4,cy-2.4),(cx+s*8,cy-2.4),(cx+s*8,cy+2.4),(cx+s*13.4,cy+2.4)] for s in (-1,1))+tuple([(cx+s*(12-6.6*math.cos(t/20*3.14-1.57)),cy+6.6*math.sin(t/20*3.14-1.57)) for t in range(21)] for s in (-1,1)): g.line(q,"#ffffff",.28)
splash=Point(218,-386).buffer(8.5); g.lay(splash,("#5fc0d6","#7ad0e0"),edge=.1,rim="#ffffff",shadow=.15); [g.lay(Point(218+a,-386+b_).buffer(r),c,edge=0,shadow=0) for a,b_,r,c in ((-3,-3,2,("#ffd35e","#ffd35e")),(3,1,2.6,("#ff8f6b","#ff8f6b")),(-2,4,1.6,("#ffffff","#ffffff")))]
g.water(water,wall="#8a7a58",wallh=1.8,deep=24)
ringl=[basin.buffer(5).exterior]
def planks(L,f):
    e=basin.buffer(5).exterior; n=int(e.length/1.0)
    for i in range(n): p=e.interpolate(i); q=e.interpolate(i+.2); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; nx,ny=-dy/l*7,dx/l*7; cv2.line(L,f((p.x-nx,p.y-ny)),f((p.x+nx,p.y+ny)),110,1,cv2.LINE_AA,4)
g.lay(walk,("#a8713f","#bd8650","#cf9b62"),(9,2.5),edge=.2,rim="#7d512c",lines=planks,shadow=.2)
for q in (pier1,pier2,pierN): g.lay(q,("#a8713f","#c08a54"),(9,2.5),edge=.15,rim="#7d512c",lines=lambda L,f:[dr(L,f,[(200,y),(440,y)],100) for y in np.arange(-160,-98,1)],shadow=.55)
glow=basin.buffer(.9).difference(basin).intersection(sbox(180,-300,480,-140)); g.lay(glow,("#7ff0f4","#a9f6f6"),edge=0,shadow=0)   # light strip along the water's edge
g.save("/tmp/gh2"); print("ground",round(time.process_time()))
# ───────── 3D
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more()
me=bpy.data.meshes.new("g"); x0,y0,x1,y1=G0; me.from_pydata([(x0,-y1,0),(x1,-y1,0),(x1,-y0,0),(x0,-y0,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new()
for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; KK=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/gh2_col.jpg"); KK.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/gh2_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.22; KK.new(w.outputs[0],mp.inputs[0]); KK.new(mp.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
solid=[]; names=[]
def footprint(b):
    r=math.radians(b.rot); c,s=math.cos(r),math.sin(r); return MultiPoint([(b.at[0]+x*c-y*s,-(b.at[1]+x*s+y*c)) for x,y,z in b.v]).convex_hull
def place(fn,x,y,rot=None,face=None,**k):
    r=rot if rot is not None else math.degrees(math.atan2(face[0]-x,face[1]-y)); b=B(x,y,r); getattr(places,fn)(b); f=footprint(b); solid.append(f); names.append(fn); b.done(fn); return f
for a in (("gate",342,-336,0),("launch",222,-327,0),("customs",272,-329,0),("coffee",303,-330,0),("burgers2",391,-327,0),("fingers",421,-326,0),("cargo",462,-328,0),("row",272,-284,0),("shake",306,-285,0),("glassstore",378,-286,0),("sneakers",399,-286,0),("bricks",418,-286,0),("candy",436,-286,0),
 ("cheesecake",424,-206,-90),("cantina",425,-173,-90),("island",468,-284,-90),("piano",467,-254,-90),("steelship",468,-219,-90),("churras",470,-181.5,-90),("sails",461,-150.5,0),("nobu",421,-146,0),
 ("shed",213,-272.5,90),("kraken",212,-229,90),("shrimper",212,-194,90),("captains",215,-161,8),("boathouse",263,-158,62),("oyster",268,-110,0)): place(*a)
for n,x,y in (("boba",274,-259),("cookies",253,-248),("bears",249,-233),("donuts",248,-218.4),("scoops",248,-204.4),("pretzel",248,-190.4),("seaglass",250,-175.6),("trunkshop",425,-264),("giftbox",434,-248),("watch",437,-233),("cinnabon",415,-250)): place(n,x,y,face=C)
place("bottle",257,-262.5,face=C); place("mariner",258,-446,0)
for i in range(len(solid)):
    for j in range(i): 
        q=solid[i].intersection(solid[j]).area
        if q>1.5: print("OVERLAP",names[i],names[j],round(q))
    if names[i] not in("oyster","nobu","sails") and solid[i].intersection(water).area>2: print("IN WATER",names[i],round(solid[i].intersection(water).area))
    q=solid[i].intersection(walk).area
    if q>3: print("ON BOARDWALK",names[i],round(q))
    q=solid[i].intersection(rd).area
    if q>2: print("ON ROAD",names[i],round(q))
# lighthouse with its gift shop: kept as it was
LG=(391,-147); b=B(*LG); b.cyl(7.6,0,3,"stone","roofw",n=24); r0=4.6
for i in range(6): z=3+i*4.6; b.cyl(r0-i*.36,z,z+4.6,"red" if i%2 else "white",n=26,r1=r0-(i+1)*.36)
z=30.6; b.cyl(4,z,z+.7,"dark","dark"); b.rim(b.circ(3.9,16),z+.7,.2,1.1,"white"); b.cyl(1.9,z+.7,z+4.2,"glassw","glassw",n=12); b.cyl(2.6,z+4.2,z+7,"red",n=16,r1=.1); b.cyl(.2,z+7,z+9,"gold",n=5); b.box(9,6,0,4.6,"white","roof",cx=-9.6,cy=2.4); b.wins(b.rect(9,6,-9.6,2.4),.6,4.2,1,2.6,"glassw","trim",.6,.6); b.gable(9,6,4.6,3,"tile","white",cx=-9.6,cy=2.4); solid.append(footprint(b)); b.done("lighthouse")
for i in range(30):
    a=R.uniform(0,6.283); r=R.uniform(9,14); s=R.uniform(1,2.4); x,y=LG[0]+r*math.cos(a),LG[1]+r*.8*math.sin(a)
    if water.buffer(2).contains(Point(x,y)) and not any(q.buffer(s).contains(Point(x,y)) for q in solid+[walk,pierN]): b=B(x,y,R.uniform(0,90)); b.cyl(s,-.4,s*.55,"rock","rock",n=6,r1=s*.55); b.done()
# the tall ship: a prop for the Harbor Lights show, moored out of reach, lights along every edge
def ship(x,y,rot,S):
    b=B(x,y,rot,.3); L,W=28*S,5.8*S; b.T=move(z=5.2*S); hull(b,L,W,5.6*S,(("red",0,.36),("white",.36,.42),("navy",.42,.74),("cream",.74,.82),("navy",.82,.95),("gold",.95,1)),"deck",n=28,m=16,sheer=.3,stern=.8)
    for s in (-1,1):
        for i in range(13): t=-.74+i*.115; w=W*(max(0,1-max(0,t)**2.6)**.8)*(1-.2*max(0,-t)**2.2)*.985; b.box(1*S,.3*S,-1.35*S+1.6*S*t*t*.5,-.55*S+1.6*S*t*t*.5,"black","black",cx=L*t,cy=s*w)
        tube(b,[(L*t,s*(W*(max(0,1-max(0,t)**2.6)**.8)*(1-.2*max(0,-t)**2.2)+.12),5.6*S*.3*t*t*(1.3 if t>0 else .8)+.15) for t in [i/20*1.94-.97 for i in range(21)]],.2*S,"neonc",5)
    b.box(10*S,8*S,-.4,3.4*S,"woodd","deck",cx=-20*S); b.wins(b.rect(10*S,8*S,-20*S),.4*S,3*S,1,1.8*S,"glassw","gold",.6,.7); b.rim(b.rect(10*S,8*S,-20*S),3.4*S,.25*S,.8*S,"gold"); b.box(4*S,3*S,3.4*S,5.2*S,"white","deck",cx=-21*S); stick(b,(-17*S,0,3.4*S),(-17*S,0,5*S),.15*S,"gold"); ring(b,-17*S,0,5.2*S,.9*S,.13*S,"wood",axis="x",n=14,m=5)
    b.box(7*S,3.6*S,-.4,1.5*S,"white","deck",cx=1*S); b.box(4*S,2.4*S,-.4,1.1*S,"woodd","glasst",cx=-7*S); b.box(3*S,2.2*S,-.2,1.5*S,"woodd","wood",cx=14*S); b.T=move(-3*S,3.6*S,1.4*S); hull(b,2.6*S,.8*S,.9*S,(("white",0,.8),("red",.8,1)),"wood",n=8,m=5); b.T=move(-3*S,-3.6*S,1.4*S); hull(b,2.6*S,.8*S,.9*S,(("white",0,.8),("red",.8,1)),"wood",n=8,m=5); b.T=move(z=5.2*S)
    stick(b,(25*S,0,1.4*S),(39*S,0,6.4*S),.42*S); ball(b,29.4*S,0,2.2*S,1.1*S,.45*S,.7*S,"gold",10,6)
    M3=((-13.5,30),(1.5,35),(14.5,30))
    for mx,mh in M3:
        stick(b,(mx*S,0,0),(mx*S,0,mh*S),.44*S); b.cyl(1.05*S,mh*.56*S,(mh*.56+.9)*S,"woodd","deck",cx=mx*S,n=10,r1=1.35*S)
        for k in range(4):
            z0=(4.6+k*(mh-7)/4)*S; hh=((mh-7)/4-.9)*S; w0=(9.8-k*1.75)*S; w1=(8.7-k*1.75)*S; stick(b,(mx*S,-w1-1,z0+hh),(mx*S,w1+1,z0+hh),.23*S); tube(b,[(mx*S-.25,-w1-1,z0+hh+.3),(mx*S-.25,w1+1,z0+hh+.3)],.13*S,"neonc",4) if k in(1,3) else None; G=8
            P=lambda uu,vv:((mx+.9)*S+2.9*S*max(0,math.sin(uu*3.1416))*max(0,math.sin((.1+vv*.9)*3.1416))**.8,(uu*2-1)*(w0+(w1-w0)*vv),z0+hh*vv)
            for u in range(G):
                for v in range(5): q=[P(u/G,v/5),P((u+1)/G,v/5),P((u+1)/G,(v+1)/5),P(u/G,(v+1)/5)]; b.face(q,"white",True)
        for s in (-1,1):
            for d in (-2.6,-1,.6): stick(b,(mx*S,s*.3,mh*.56*S),((mx+d-1)*S,s*W*.97,.4*S),.07*S,"rope",4)
        b.face([(mx*S,0,(mh+.2)*S),((mx-4.4)*S,.4,(mh-.3)*S),(mx*S,0,(mh-1.9)*S)],"red"); b.face([(mx*S,.02,(mh+.2)*S),(mx*S,.02,(mh-1.9)*S),((mx-4.4)*S,.42,(mh-.3)*S)],"red")
    for z,xx in ((25,33),(20,29),(14,36)): b.face([(15*S,0,z*S),(xx*S,.9*S,(4.4 if xx>30 else 3)*S),(17*S,.2,4.6*S)],"sail"); b.face([(15*S,.05,z*S),(17*S,.25,4.6*S),(xx*S,.95*S,(4.4 if xx>30 else 3)*S)],"sail")
    b.T=None; f=footprint(b); b.done("ship"); return f
M("spray","#e8fbff",.5,.03); ship(338.5,-208,-64,1.1)
def fount(x,y,r,mat="stone"):
    b=B(x,y); b.cyl(r,0,1.1,mat,"trim",n=36); b.cyl(r*.88,1.1,1.15,"trim","pool",n=36); b.cyl(r*.24,1,2.4,mat,"pool"); b.cyl(r*.07,2.4,5,"white","white",r1=r*.02)
    for i in range(14): a=i*.4488; tube(b,[((r*.24+(r*.52)*k/6)*math.cos(a),(r*.24+(r*.52)*k/6)*math.sin(a),1.3+1.9*math.sin(k/6*3.1416)) for k in range(7)],.12,"white",4,False)
    solid.append(footprint(b)); b.done()
fount(342,-383,8); fount(404,-378,3)
# Harbor Lights: floating fountain ring around the ship
b=B(); JET=B()
for i in range(34):
    a=i/34*6.283; x,y=C[0]+44*math.cos(a),C[1]+2+40*math.sin(a); D=random.Random(i)
    if not basin.buffer(-4).contains(Point(x,y)): continue
    b.cyl(.9,0,.35,"steel",("neonc","neonp","neono")[i%3],cx=x,cy=-y,n=10); dx,dy=(C[0]-x)*.1,-(C[1]-y)*.1; h=6+3*math.sin(i*1.1)**2
    for t in range(46):
        f=t/45; a2=D.uniform(0,6.28); w=.12+1.15*f**1.6; q=.5-.22*f; ball(JET,x+dx*f*1.2+w*math.cos(a2),-y+dy*f*1.2+w*math.sin(a2),.4+h*math.sin(f*2.5)*D.uniform(.82,1),q,q,q*1.15,"spray",6,4)
b.done(); JET.done("jet").pass_index=1
for x,y in ((300,-176),(384,-180),(318,-242),(368,-240)): b=B(x,y); b.cyl(.9,0,3.4,"dark","gold",n=8); b.cyl(.3,3.4,4.4,"neonc","neonc",n=6); b.done()   # mooring posts
# covered lanes, light canopies and the taxi dock
def shade_(x,y,w,d,rot,c):
    b=B(x,y,rot); [b.cyl(.25,0,5.4,"steel","steel",cx=sx*w/2,cy=sy*d/2,n=6) for sx in (-1,1) for sy in (-1,1)]; n=8
    for i in range(n):
        for j in range(4): q=lambda u,v:(-w/2+w*u,-d/2+d*v,5.4+1.5*(4*(u-.5)**2)*(1 if (v>.5)==(u>.5) else -.2)+.8*math.sin(v*3.14)); b.face([q(i/n,j/4),q((i+1)/n,j/4),q((i+1)/n,(j+1)/4),q(i/n,(j+1)/4)],c if (i//2)%2 else "steel",True)
    solid.append(footprint(b)); b.done()
shade_(243,-262,9,7,0,"teal") if False else None
b=B(225,-114.5); b.box(16,4.6,3.6,4,"steel","tinteal"); [b.cyl(.2,0,3.6,"steel",cx=x,cy=y,n=6) for x in (-7,7) for y in (-1.8,1.8)]; b.box(3,2.4,0,2.8,"white","navy",cx=-4); [b.cyl(.35,-.2,1.6,"dark","gold",cx=-14+i*5.6,cy=-4.2,n=6) for i in range(6)]; b.done()
b=B(225,-146); b.box(10,5,3.8,4.2,"steel","glassb"); [b.cyl(.2,0,3.8,"steel",cx=x,cy=y,n=6) for x in (-4.4,4.4) for y in (-2,2)]; [b.box(1.2,2.6,0,2.3,"white","steel",cx=x) for x in (-2.6,0,2.6)]; solid.append(footprint(b)) if False else None; b.done()
def boat(x,y,rot,s=1,c="white",top="teal",cab=True):
    b=B(x,y,rot,.7*s); hull(b,7*s,2.1*s,1.7*s,((c,0,.72),(top,.72,1)),"deck",n=14,m=8,sheer=.24,stern=.92)
    if cab: b.box(6.4*s,2.9*s,-.3,1.5*s,"glass","white",cx=-1.2*s); b.box(7.4*s,3.4*s,1.5*s,1.8*s,top,"white",cx=-1.2*s); b.box(3*s,2*s,1.8*s,2.1*s,top,top,cx=-1.8*s)
    b.done()
for a in ((214,-104,4,1.1,"white","teal"),(238,-103,176,1.05,"white","orange"),(130,-300,94,1,"white","blue"),(476,-104,176,1.15,"white","teal"),(180,-98,8,1,"white","red"),(536,-96,188,.9,"white","yellow"),(352,-106,-12,1.1,"white","navy"),(145,-452,88,.9,"white","orange"),(291,-113,86,.7,"white","blue"),(291,-104,94,.7,"white","red"),(246,-108,90,.7,"white","green"),(442,-150+30,100,.8,"white","maroon")): boat(*a)
# ───────── hotel deck
def pool(pts,rim="white"):
    c=curve([(a,-y) for a,y in pts],n=6); c=c if Polygon(c).exterior.is_ccw else c[::-1]; q=list(Polygon(c).buffer(1.1).exterior.coords)[:-1]; q=q if Polygon(q).exterior.is_ccw else q[::-1]; b=B(); b.prism(q,0,.35,rim,rim); b.prism(c,.35,.4,rim,"pool"); b.done(); s=Polygon(curve(pts,n=6)).buffer(1.2); solid.append(s); return s
PL=pool([(234,-406),(250,-412),(268,-410),(284,-404),(290,-394),(282,-384),(268,-384),(256,-390),(244,-386),(232,-392)]); pool([(222,-406),(227,-409),(230,-405),(226,-401)])
b=B(262,-398); b.cyl(3.4,0,1.2,"sandy","lawnm",n=16); b.done()
for x,y,w,d,c in ((286,-377.5,16,6,"tilet"),(212,-398,8,6,"tileb")): b=B(x,y); b.box(w,d,0,4,"white","roof"); b.wins(b.rect(w,d),.8,3.6,1,2.6,"glassw","trim",.7,.7); b.hip(w,d,4,2.4,c,o=1.2); solid.append(footprint(b)); b.done()
b=B()
e=PL.buffer(3.2).exterior; n=int(e.length/1.9)
for i in range(n):
    p=e.interpolate(i*1.9)
    if hotel.buffer(-3).contains(p) and not any(s.contains(p) for s in solid) and i%9<7: b.box(.85,2.1,.3,.55,"white","white",cx=p.x,cy=-p.y); b.box(.85,.6,.55,1.15,("teal","navy")[i//9%2],cx=p.x,cy=-p.y+.85)
for x in range(226,254,6): b.box(4,3.4,2.8,3,"white",("teal","white")[x//6%2],cx=x,cy=374.6); [b.box(.2,.2,0,2.8,"white",cx=x+sx*1.8,cy=374.6+sy*1.5) for sx in (-1,1) for sy in (-1,1)]; b.box(2.6,2,.3,.8,"wood","white",cx=x,cy=374.6)
for x,y in ((312,-377),(326,-378)): b.cyl(1.6,0,.9,"stonew","ember",cx=x,cy=-y,n=12); [b.box(1,1,0,.8,"teal",cx=x+3*math.cos(k*1.047),cy=-y+3*math.sin(k*1.047)) for k in range(6)]
for s in (-1,1): stick(b,(324+s*15,398,0),(324+s*15,398,4.2),.16,"dark"); b.box(.2,2,3.4,4.8,"white",cx=324+s*14.2,cy=398); ring(b,324+s*13.6,398,3.7,.45,.07,"orange",n=10,m=4)
b.done(); solid+= [crt.buffer(1.6),splash,sbox(222,-377,254,-372)]
for a in range(6): b=B(218+5*math.cos(a*1.05),-386+5*math.sin(a*1.05)); tube(b,[(0,0,0),(0,0,2.4),(.6,0,2.9)],.12,"white",5); b.done()
# ───────── planting: every plant is checked against its real radius so nothing grows through a wall, a deck or a road
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; FL=[shrub(20+i,("palm1",)+c) for i,c in enumerate((("red","white"),("yellow","orange"),("pink","white"),("purple","pinkl")))]; UM=[umbrella(*c) for c in (("teal","white"),("navy","white"),("orange","white"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
S=unary_union(solid); paved=unary_union([land,plaza_n,hotel,wk,walk,pier1,pier2,pierN]); hard=unary_union([water,rd,lotp,S]); T=[]
gaps=unary_union([S.buffer(.1),rd,lotp,water]); pg,pw,pr,ps_=prep(S),prep(water),prep(unary_union([rd,lotp])),prep(paved)
far=lambda x,y,d:all((x-a)**2+(y-c)**2>max(d,e)**2 for a,c,e in T if abs(x-a)<12 and abs(y-c)<12)
wkp=prep(unary_union([walk,pier1,pier2,pierN]))
def can(x,y,r,wall,pave=True):   # r: how wide it is near the ground, wall: how far leaves reach
    p=Point(x,y); return not(wkp.intersects(p.buffer(wall)) or pg.intersects(p.buffer(wall)) or pw.intersects(p.buffer(r)) or pr.intersects(p.buffer(r)) or (pave and ps_.intersects(p.buffer(r))))
def add(kind,x,y,s,d,z=0): T.append((x,y,d)); put(R.choice(kind),x,y,s,R.uniform(0,6.28),z,ix=1)
for q in beds+hbeds:   # beds: palms first, then flowers and shrubs, all inside the kerb
    a,b_,c,d=q.bounds; big=q.area>60
    for _ in range(40):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if q.buffer(-1.8).contains(Point(x,y)) and can(x,y,1,4.2,False) and far(x,y,7.5): add(PM if R.random()<.75 else TR,x,y,R.uniform(.62,.8),7.5)
    pal=R.sample(range(4),2)
    for _ in range(int(q.area*2.4)):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if q.buffer(-1.05).contains(Point(x,y)) and can(x,y,.8,1.1,False) and all((x-u)**2+(y-v)**2>(1.35 if e<3 else 1.6)**2 for u,v,e in T if abs(x-u)<3 and abs(y-v)<3): T.append((x,y,1.3)); put(FL[pal[int(_%2)]] if R.random()<.42 else R.choice(SH),x,y,R.uniform(.62,.85),R.uniform(0,6),ix=1)
for _ in range(7000):   # open ground: groves with grass between them
    x,y=R.uniform(100,590),R.uniform(-596,-64); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07)
    if v>.3 and can(x,y,5,5.4) and far(x,y,7): add(TR if R.random()<.8 else PM,x,y,R.uniform(.8,1.15),R.uniform(6,7.5))
    elif R.random()<.04 and can(x,y,5,5.4) and far(x,y,13): add(R.choice((TR,PM)),x,y,R.uniform(.8,1.1),8)
def along(line,step,kind,s,r,wall,off=0,jit=.4,d=3.5,pave=True):
    for i in range(int(line.length/step)):
        p=line.interpolate((i+.5)*step); q=line.interpolate((i+.5)*step+.3); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; x,y=p.x-dy/l*off+R.uniform(-jit,jit),p.y+dx/l*off+R.uniform(-jit,jit)
        if can(x,y,r,wall,pave) and far(x,y,d): add(kind,x,y,s*R.uniform(.88,1.12),d)
along(river.buffer(5).exterior,9,PM,.9,1.5,5,jit=1.4,d=6); along(river.buffer(3).exterior,2.6,SH,1.15,1.4,1.7,jit=.9,d=1.7); along(lagoon.buffer(3).exterior,3,SH,1.1,1.4,1.7,jit=.7,d=1.7)
for q in (land,hotel,plaza_n): along(q.buffer(1.9).exterior,1.75,SH,1.05,1.35,1.6,jit=.12,d=1.3); along(q.buffer(5).exterior,9.5,PM,.85,1.3,5,jit=.5,d=6)
for l,w in road: 
    for s in (-1,1): along(l,11,PM if s>0 else TR,.85,2,5.2,off=s*(w/2+5.4),d=7)
for l,w in serv[:2]: 
    for s in (-1,1): along(l,1.8,SH,1.05,1.2,1.6,off=s*(w/2+1.9),jit=.1,d=1.3)
for l in lots: along(l.buffer(3.4).exterior,1.9,SH,1.05,1.3,1.6,jit=.1,d=1.3); along(l.buffer(6).exterior,12,TR,.8,2,5.4,jit=.4,d=8)
# boardwalk: tables, lamps and potted palms in a steady rhythm, with a clear lane down the middle
blk=prep(S.buffer(1.9)); e=basin.buffer(7.9).exterior; n=int(e.length/5.2)
for i in range(n):
    p=e.interpolate(i*5.2)
    if walk.buffer(-1.6).contains(p) and not blk.contains(p) and i%4!=3: put(UM[(i//4)%3],p.x,p.y,.92,R.uniform(0,.7))
b=B(); e=basin.buffer(1.5).exterior
for i in range(int(e.length/8)):
    p=e.interpolate(i*8)
    if walk.contains(p): b.cyl(.14,0,4.6,"steel",cx=p.x,cy=-p.y,n=5); b.dome(.5,4.5,.7,"glassw",cx=p.x,cy=-p.y,n=8,k=3)
def pot(x,y,s=.55):
    if can(x,y,.1,2.6,False) and far(x,y,5) and not rd.contains(Point(x,y)): b.cyl(1.25,0,1.1,"white","hedge",cx=x,cy=-y,n=14,r1=1.45); T.append((x,y,5)); put(R.choice(PM),x,y,s,R.uniform(0,6),.9,ix=1)
e=basin.buffer(20).exterior
for i in range(int(e.length/11)): p=e.interpolate(i*11); pot(p.x,p.y) if land.buffer(-3).contains(p) and not(330<p.x<354 and p.y<-240) else None
for y in range(-296,-160,17): pot(446,y,.5); pot(236,y,.5)
for x in range(212,310,16): pot(x,-303.5,.5)
for x in range(372,480,16): pot(x,-303.5,.5)
for y in range(-1,0): pass
def lamp(x,y): 
    if can(x,y,.1,1,False): b.cyl(.13,0,5.6,"dark",cx=x,cy=-y,n=5); b.box(1.6,.3,5.5,5.7,"dark","dark",cx=x,cy=-y); b.box(1.2,.24,5.4,5.5,"glassw","glassw",cx=x,cy=-y)
[lamp(x,y) for y in range(-290,-150,15) for x in (240,443)]; [lamp(x,-300) for x in range(204,488,14)]
def bench(x,y,r=0):
    if can(x,y,.1,1.3,False): q=B(x,y,r); q.box(2.6,.7,.5,.75,"wood","wood"); q.box(2.6,.15,.75,1.4,"wood",cy=.35); q.done()
for y in range(-308,-268,8): bench(330.4,y,90); bench(353.6,y,-90)
[bench(C[0]+66*math.cos(a),C[1]+60*math.sin(a),-math.degrees(a)-90) for a in [math.radians(k) for k in range(185,356,17)] if land.contains(Point(C[0]+66*math.cos(a),C[1]+60*math.sin(a)))]
# strings of lights over the entrance court
for y in (-306,-296,-286,-276): P=[(322+40*t/12,-y,8.2-2.6*math.sin(t/12*3.1416)) for t in range(13)]; tube(b,P,.06,"dark",3,False); [ball(b,p[0],p[1],p[2]-.3,.3,.3,.34,"glassw",6,4) for p in P[1:-1]]; [b.cyl(.16,0,8.3,"steel",cx=x,cy=-y,n=6) for x in (322,362)]
b.done("bits")
b=B(500.5,-200,0); b.box(2.6,7,.6,3.6,"white","white"); b.box(2.5,2,.6,2.6,"teal","teal",cy=4.6); b.done(); b=B(182.6,-262,0); b.box(2.4,6,.6,3.4,"white","white"); b.box(2.3,1.8,.6,2.5,"navy","navy",cy=4); b.done()
for l in lots:
    a,b_,c,d=l.bounds; y=b_+7
    while y<d-4:
        for x in range(int(a)+4,int(c)-5,3):
            for s in (-1,1):
                if R.random()<.68: put(R.choice(CR),x+1.5,y+s*2.5,1,0 if R.random()<.5 else math.pi)
        y+=17.6
for x,y,r in ((444.8+2.2,-450,0),(441.4,-520,math.pi),(470,-385.4,1.57),(540,-377.6,-1.57),(322.6,-452,.5),(396,-383,2.2)): put(R.choice(CR),x,y,1,r)
b=B(441.6,-436,0); b.box(2.5,11,.5,3.4,"teal","white"); b.wins(b.rect(2.5,11),1.6,2.9,1,1.8,"glass",None,.8,.8); b.done()   # hotel shuttle
sc_=bpy.context.scene; camera(*VIEW,PX,samples=SPP); bpy.data.lights["s"].energy=2.85; vl=sc_.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_object_index=True
BD=os.environ.get("BORDER")
if BD: u0,v0,u1,v1=map(float,BD.split(",")); rr=sc_.render; rr.use_border=True; rr.use_crop_to_border=False; rr.border_min_x,rr.border_max_x=(u0-VIEW[0])/460,(u1-VIEW[0])/460; rr.border_min_y,rr.border_max_y=1-(v1-VIEW[1])/436,1-(v0-VIEW[1])/436
ims=sc_.render.image_settings
try: ims.media_type="MULTI_LAYER_IMAGE"
except Exception as ex: print("media",ex)
ims.file_format="OPEN_EXR_MULTILAYER"; ims.color_depth="16"; sc_.render.filepath=OUT+".exr"; print("objects",len(bpy.data.objects)); t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
