"""Elemental Harbor, version 3: sunken show bowl with stands, boat dock, attached buildings, hotel up close, bus and pickup curb."""
import sys, time, os, cv2, numpy as np
from shapely.geometry import box as sbox, MultiLineString
from shapely.ops import unary_union
from shapely.prepared import prep
from props import *; import props, places
from paint import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1100; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 12; OUT=sys.argv[3] if len(sys.argv)>3 else "/home/claude/work/map3d/h3"
VIEW=(110,-560,574,-78); G0=(94,-640,594,-40); R=random.Random(5); K=float(os.environ.get("K","5")); WL=-4.2
sc=lambda *p:LineString(curve(list(p),False)); C=(342,-206); PC=Polygon
def pol(a,r): t=math.radians(a); return C[0]+r*math.sin(t),C[1]-r*math.cos(t)          # a: degrees clockwise from straight up
def arc(r0,r1,a0,a1,n=20): A=[a0+(a1-a0)*i/n for i in range(n+1)]; return PC([pol(a,r1) for a in A]+[pol(a,r0) for a in A[::-1]])
river=PC(curve([(60,-700),(146,-700),(143,-600),(149,-520),(141,-450),(150,-390),(143,-310),(151,-240),(147,-180),(154,-100),(60,-90)]))
lagoon=PC(curve([(0,-122),(80,-138),(150,-133),(230,-139),(300,-134),(400,-138),(470,-135),(560,-141),(680,-136),(680,10),(0,10)]))
basin=PC(curve([(308,-112),(305,-140),(297,-160),(289,-184),(288,-210),(297,-234),(316,-250),(342,-256),(368,-250),(387,-234),(396,-210),(395,-184),(387,-160),(379,-140),(376,-112)]))
water=unary_union([river,lagoon,basin]).buffer(3).buffer(-3); CUT=sbox(200,-300,480,-159)
bowl=basin.buffer(9).intersection(CUT); ENT=[(0,5.2),(-48,2.3),(48,2.3),(-94,2.3),(94,2.3)]; strips=[LineString([C,pol(a,80)]).buffer(w) for a,w in ENT]; stripu=unary_union(strips)
land=PC(curve([(204,-141),(203,-200),(203,-300),(204,-334),(212,-338),(260,-338),(342,-340),(430,-338),(472,-336),(480,-324),(480,-240),(480,-150),(474,-139),(400,-138),(300,-138),(230,-138)],n=8)).difference(water).difference(bowl)
# ───────── roads: one main road, Harbor Way in and out, a one way bus and pickup curb, a hotel circle, two service roads
main_=sc((444,-720),(444,-600),(444,-500),(444,-430),(449,-403),(464,-387),(492,-381),(560,-380),(660,-380)); way=LineString([(444,-422),(337,-422)]); wayh=sc((338,-422),(327,-420),(319,-412),(315,-400))
busr=LineString(curve([(334,-420),(335,-408),(337,-396),(345,-389.5),(380,-389),(420,-389),(454,-390)],False)); eastS=sc((500,-380),(500,-340),(500,-240),(500,-156)); westS=sc((444,-530),(360,-530),(240,-530),(196,-524),(178,-506),(176,-470),(176,-400),(176,-300),(176,-166))
HC=(314,-386); circ_=Point(HC).buffer(13).difference(Point(HC).buffer(6)); lotin=[(LineString([(392,-422),(392,-436)]),8),(LineString([(556,-380),(556,-322)]),8.5)]
rd=unary_union([main_.buffer(5.4),way.buffer(4.4),wayh.buffer(4),busr.buffer(5),eastS.buffer(3.2),westS.buffer(2.9),circ_,Point(500,-157).buffer(8.5),Point(176,-166).buffer(8)]+[l.buffer(w/2) for l,w in lotin])
lots=[sbox(352,-512,432,-435),sbox(516,-324,640,-160)]; lotp=unary_union([x.buffer(1.5) for x in lots])
island=sbox(343,-415.6,437,-396).buffer(-3).buffer(3).difference(rd.buffer(1.2)); 
plaza_n=PC(curve([(306,-346),(303,-364),(313,-371),(330,-374),(331,-383.4),(380,-383.6),(440,-383.6),(440,-376),(404,-374),(386,-362),(378,-346)],n=6)).difference(rd.buffer(.5))
wk=unary_union([sc((436,-379.6),(456,-378),(470,-374.6),(492,-371.4),(530,-370.4),(600,-370.4)).buffer(1.9),sc((511,-371),(510.5,-350),(511,-338),(520,-331)).buffer(1.9),LineString([(520,-331),(520,-322)]).buffer(1.9),LineString([(348,-437),(348,-384)]).buffer(1.9),LineString([(348,-430),(434.6,-430)]).buffer(1.5),
 sc((296,-444),(296,-410),(293,-396)).buffer(2.4),sc((292,-372),(298,-366),(310,-361)).buffer(3),LineString([(452.5,-560),(452.5,-430)]).buffer(1.5),sc((452.5,-430),(457,-407),(469,-394.6),(494,-388.6),(560,-387.6),(600,-387.6)).buffer(1.5)])
hotel=PC(curve([(190,-440),(188,-480),(194,-504),(216,-514),(270,-516),(318,-514),(334,-504),(337,-470),(332,-444),(312,-436),(250,-434)])); pad=PC(curve([(192,-398),(214,-406),(264,-406),(296,-400),(299,-384),(296,-368),(262,-361),(216,-361),(192,-370)]))
paved_g=unary_union([land,plaza_n,hotel,pad,wk])
g=Ground(*G0,k=K)
for blob in (land.buffer(14),hotel.buffer(10),pad.buffer(10),plaza_n.buffer(9),water.buffer(9),island): g.tint(blob,"#6f9a42",.35,3)
dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
def grid(x0,y0,x1,y1,s,v=46): return lambda L,f:[dr(L,f,[(x,y0),(x,y1)],v) for x in np.arange(x0,x1,s)]+[dr(L,f,[(x0,y),(x1,y)],v) for y in np.arange(y0,y1,s)]
def bond(x0,y0,x1,y1,w,h,v=60):
    def d(L,f):
        for i,y in enumerate(np.arange(y0,y1,h)): dr(L,f,[(x0,y),(x1,y)],v); [dr(L,f,[(x+(i%2)*w/2,y),(x+(i%2)*w/2,y+h)],v) for x in np.arange(x0,x1,w)]
    return d
def slant(x0,y0,x1,y1,s,v=52): return lambda L,f:[dr(L,f,[(x,y0),(x+(y1-y0),y1)],v) for x in np.arange(x0-(y1-y0),x1,s)]+[dr(L,f,[(x,y0),(x-(y1-y0),y1)],v) for x in np.arange(x0,x1+(y1-y0),s)]
def rings(L,f):
    for r in np.arange(58,98,2.4): dr(L,f,[pol(a,r) for a in range(-150,151,3)],56)
    for a in np.arange(-150,150,3): dr(L,f,[pol(a,58),pol(a,98)],40)
def boards(x0,y0,x1,y1,s=1.0,v=100): return lambda L,f:[dr(L,f,[(x0,y),(x1,y)],v) for y in np.arange(y0,y1,s)]
RIM="#c3baa6"
g.lay(land,("#d9cdb8","#e4dac7","#eee6d6"),(26,7),edge=.14,rim="#b9ae98",lines=grid(186,-352,494,-136,3.2,34),gain=.08)
mainw=sbox(328.6,-318,355.4,-262).intersection(land)
prom=Point(C).buffer(90,64).intersection(sbox(200,-292,484,-138)).difference(mainw).intersection(land)
lanes=sbox(196,-292,490,-136).difference(Point(C).buffer(90,64)).difference(mainw).intersection(land)
north=sbox(196,-326,328.6,-292).union(sbox(355.4,-326,488,-292)).intersection(land)
g.lay(lanes,("#a9825a","#bd956a","#caa57b"),(10,3),edge=.16,rim=RIM,lines=boards(196,-300,490,-136,1.15,84),shadow=.2)         # Pier Lane, the same boards on both sides
g.lay(north,("#8fa3ad","#a3b5bd","#b4c4ca"),(16,4),edge=.16,rim=RIM,lines=bond(196,-326,490,-290,4.2,2.1,62),shadow=.2)         # Front Street: blue gray stone
g.lay(prom,("#e6dcc6","#efe6d3","#f6efe0"),(20,5),edge=.14,rim=RIM,lines=rings,shadow=.2)                                        # the promenade: rings around the water
for r,c,w in ((66,"#4f8fa0",.9),(68.4,"#8db6bb",.45),(82.6,"#4f8fa0",.7)): g.lay(arc(r-w,r+w,-132,132,60).intersection(prom),(c,c),edge=0,shadow=0)
for off,c in ((0,("#5b98a7","#6aa7b3")),(3.4,("#8fb7bc","#9cc3c6"))):   # the main walkway keeps its swells
    for s in (-1,1): g.lay(LineString([(C[0]+s*(9.5+off+2.2*math.sin((y+264)*.2)),y) for y in np.arange(-317,-263,1)]).buffer(.75 if off==0 else .45).intersection(land),c,edge=0,shadow=0)
g.lay(wk,("#cfcdc4","#dedcd3"),edge=.2,rim="#aeaca2",lines=grid(290,-564,604,-318,2.4,26)); g.lay(plaza_n,("#cfd3cf","#dfe2dc","#eceee8"),(22,6),edge=.16,rim="#b1b3aa",lines=slant(296,-392,444,-344,3.2,44))
g.lay(hotel,("#e2d6bd","#eee4ce","#f5eddb"),(22,6),edge=.16,rim="#c9bda3",lines=grid(184,-520,342,-430,3.4,36)); g.lay(pad,("#d9dcd8","#e9ebe6"),(22,6),edge=.16,rim="#b8bab2",lines=grid(188,-410,304,-356,3.4,40)); 
# pool garden paths
timb=[PC(curve([(236,-444),(262,-441),(292,-444),(300,-456),(303,-478),(296,-496),(270,-503),(236,-503),(212,-498),(203,-480),(206,-456),(220,-446)]))]
for q in timb: g.lay(q,("#c59b6b","#d5ad7e","#dfbb8e"),(10,3),edge=.14,rim="#a9825a",lines=boards(200,-506,306,-438,1.2,64),shadow=.2)
B4=lambda *p:PC(curve(list(p),n=6))
beds=[B4((317,-309),(328,-310),(328,-274),(318,-272)),B4((356,-310),(367,-309),(366,-272),(356,-274))]+[arc(70,75.6,s*a0,s*a1).buffer(-1.4).buffer(1.4) for s in (-1,1) for a0,a1 in ((20,40),(56,86),(102,124))]
beds+=[B4((307,-352),(313,-352),(313,-366),(307,-362)),B4((371,-350),(377,-352),(384,-364),(396,-372),(386,-376),(373,-372))]
hbeds=[B4((194,-446),(210,-444),(204,-452),(200,-470),(193,-466)),B4((192,-484),(200,-486),(204,-498),(216,-506),(208,-510),(196,-502)),B4((232,-509),(262,-512),(286,-509),(262,-506.4)),B4((305,-446),(318,-442),(322,-452),(308,-456)),B4((304,-474),(309,-470),(309,-494),(303,-496)),B4((323,-498),(332,-492),(334,-476),(329,-476)),B4((196,-399),(206,-402),(204,-394),(195,-388)),B4((268,-402),(286,-400),(284,-396),(268,-398))]
for q in beds+hbeds: g.lay(q,("#6f9f45","#8bb95a"),edge=.2,rim="#efe9db",shadow=.3)
RDP=rd.buffer(5).buffer(-5).difference(rd).intersection(sbox(296,-440,572,-364)); RDP=[p for p in RDP.geoms if p.area>.3 and Point(329,-392).distance(p.centroid)>4]   # smooth corners where roads meet; the grass between the roundabout and the curb lane stays
RDP=unary_union([rd]+RDP+[unary_union([way.buffer(4.4),wayh.buffer(4),circ_]).buffer(12).buffer(-12).intersection(Point(315,-399).buffer(10)).difference(Point(HC).buffer(6.2))]).buffer(.02)   # and the road flares into the roundabout
g.lay(RDP,("#6f7278","#7d8086"),(18,4),edge=.2,rim="#d6d3c8"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.12,rim="#d6d3c8")
g.lay(Point(HC).buffer(5.6),("#7fae4c","#97c05e"),edge=.2,rim="#efe9db"); g.lay(island,("#74a546","#8dbb5a"),edge=.15,rim="#d9d6cb",shadow=.3); g.lay(sbox(346,-416.4,350,-394.6),("#cfcdc4","#dedcd3"),edge=.2,rim="#aeaca2")
# paint on the road
W_="#f1f1ec"; Y_="#edc95c"
def off(l,d,a=0,b=None): q=l.parallel_offset(abs(d),"left" if d>0 else "right"); return [q] if q.geom_type=="LineString" else list(q.geoms)
clear=unary_union([sbox(437,-429,456,-415),sbox(446,-398,462,-383),sbox(495,-388,505,-373),sbox(550,-388,562,-373),sbox(439,-536,450,-524)])
def stripe(l,c,w,dash=None):
    for q in (l if isinstance(l,list) else [l]):
        q=q.difference(clear)
        for z in ([q] if q.geom_type=="LineString" else q.geoms):
            if z.length>2: g.line(list(z.coords),c,w,dash)
for d in (-.28,.28): stripe(off(main_,d),Y_,.18)
for d in (-4.9,4.9): stripe(off(main_,d),W_,.2)
stripe(way.difference(sbox(386,-430,398,-410)),Y_,.22,(3,2.2)); stripe(wayh,Y_,.2,(2.4,2)); stripe(westS,"#d9dadb",.16,(2.5,4)); stripe(eastS,"#d9dadb",.16,(2.5,4)); stripe(LineString([(348,-390.6),(446,-390.6)]),W_,.2,(2.6,2.2))
def walkx(x,y,L,W,ax):   # zebra crossing; ax is the way people walk
    n=int(L/1.15)
    for i in range(n): t=-L/2+(i+.5)*L/n; g.line([(x+t,y-W/2),(x+t,y+W/2)] if ax=="x" else [(x-W/2,y+t),(x+W/2,y+t)],W_,.6) 
for a in ((348,-422,3.6,8.2,"xx"),): pass
for i in range(4): g.line([(346.6+i*.95,-426),(346.6+i*.95,-418)],W_,.5); g.line([(346.6+i*.95,-393.6),(346.6+i*.95,-384.4)],W_,.5)
for i in range(4): g.line([(497.2,-372.8+i*.95),(502.8,-372.8+i*.95)],W_,.5); g.line([(552,-371.8+i*.95),(560,-371.8+i*.95)],W_,.5)
for i in range(4): g.line([(439,-433.4+i*.95),(449.2,-433.4+i*.95)],W_,.5); g.line([(310.6,-374.6+i*0),(310.6,-374.6)],W_,.1)
def arrow(x,y,a,s=1.0,turn=0):
    t=math.radians(a); u=(math.cos(t),math.sin(t)); n=(-u[1],u[0]); P=lambda f,k:(x+u[0]*f*s+n[0]*k*s,y+u[1]*f*s+n[1]*k*s); g.line([P(-2,0),P(1.2,0)],W_,.3*s); g.line([P(.7,-.85),P(2,0),P(.7,.85)],W_,.34*s); g.line([P(1,0),P(1.8,0)],W_,.5*s)
for a in ((370,-420,0),(420,-420,0),(370,-424,180),(425,-424,180),(441.4,-470,90),(446.6,-470,-90),(441.4,-545,90),(446.6,-500,-90),(520,-378,0),(520,-383,180),(337.4,-404,95),(364,-392,0),(398,-392,0),(434,-392,0),(554,-345,90),(558.4,-345,-90),(390,-429,-90),(394.2,-429,90)): arrow(*a)
for a in ([(438.4,-426),(438.4,-422.4)],[(447.6,-431),(444.6,-431)],[(443.4,-414),(440.6,-414)],[(445,-389.6),(445,-385)],[(501,-374.4),(503,-374.4)],[(556.5,-370),(559.6,-370)]): g.line(a,W_,.5)
def word(t,x,y,h,col=W_):
    m=np.zeros((g.H,g.W),np.uint8); s=h*g.k/22; (w,_),_b=cv2.getTextSize(t,cv2.FONT_HERSHEY_DUPLEX,s,2); px=(np.array((x,y))-g.o)*g.k; cv2.putText(m,t,(int(px[0]-w/2),int(px[1]+h*g.k/2)),cv2.FONT_HERSHEY_DUPLEX,s,255,max(1,int(g.k*.28)),cv2.LINE_AA); a=(m/np.float32(255))[...,None]; g.im=g.im*(1-a)+np.array([int(col[i:i+2],16) for i in (1,3,5)],np.float32)*a
word("BUS",385,-386.4,2.2); word("PICKUP",431,-386.4,2.2)
for a,b_ in ((346,358),(361,373),(379,391)): g.line([(a,-388.6),(b_,-388.6),(b_,-384.4)],Y_,.22); g.line([(a,-388.6),(a,-384.4)],Y_,.22)
for i in range(4): g.line([(399+i*6.4,-388.6),(399+i*6.4,-384.4)],W_,.2)
# parking: green ends on every row, a footpath through the middle, blue spaces nearest the door
STALL=[]; GREEN=[]
for l in lots:
    a,b,c,d=l.bounds; y=b+8; mid=(a+c)/2 if c<500 else 545; 
    while y<d-5:
        ends=[(a+3.4,a+7.4),(c-7.4,c-3.4)]+([] if c<500 else [(576,580)]); 
        for u,v in ends: q=sbox(u,y-4.4,v,y+4.4).buffer(-1.4).buffer(1.4); GREEN.append(q); g.lay(q,("#77a848","#90bd5c"),edge=.2,rim="#e2dfd4",shadow=.2)
        near=(y+17.6>d-5) if c<500 else (y<b+10)
        x=a+8.2
        while x<c-8.6:
            if abs(x+1.45-mid)<3.4 or (c>500 and 573.5<x+1.45<582): x+=2.9; continue
            for s in (-1,1):
                blue=(near and abs(x-mid)<12 and s==(1 if c<500 else -1)); STALL.append((x+1.45,y+s*2.45,blue))
                if blue: g.lay(sbox(x+.15,min(y,y+s*4.8),x+2.75,max(y,y+s*4.8)),("#3b78b8","#4a86c4"),edge=0,shadow=0)
            for xx in (x,x+2.9): g.line([(xx,y-4.8),(xx,y+4.8)],"#e9ebec",.2)
            x+=2.9
        g.line([(a+8.2,y),(mid-2.6,y)],"#e9ebec",.2); g.line([(mid+2.6,y),(c-8,y)],"#e9ebec",.2); q=sbox(mid-1.5,y-5,mid+1.5,y+5); g.lay(q,("#cfcdc4","#dedcd3"),edge=.1,shadow=.1)
        if y+17.6<d-5 or True:
            for i in range(3): g.line([(mid-1.1+i*1.1,y+5.6),(mid-1.1+i*1.1,y+11.8)],W_,.5) if y+12<d else None
            for x in range(int(a)+14,int(c)-10,26): arrow(x,y+8.7,0 if int((y-b)/17.6)%2 else 180,.8) if y+10<d and abs(x-mid)>5 else None
        y+=17.6
# basketball court and splash pad
import shapely.affinity as aff
CX,CY=321,-463; crt=sbox(CX-6.8,CY-12.6,CX+6.8,CY+12.6); g.lay(crt.buffer(1.4),("#1f5f8f","#2a71a5"),edge=.05,rim="#e6e2d6",shadow=.2); g.lay(crt,("#d07b45","#da8a55"),edge=0,shadow=0)
T_=lambda pts:[(CX+v,CY+u) for u,v in pts]
for q in ([(-12,-6.4),(12,-6.4),(12,6.4),(-12,6.4),(-12,-6.4)],[(0,-6.4),(0,6.4)],[(1.8*math.cos(t/3),1.8*math.sin(t/3)) for t in range(20)])+tuple([(s*12,-2.4),(s*7,-2.4),(s*7,2.4),(s*12,2.4)] for s in (-1,1))+tuple([(s*(10.8-6*math.cos(t/20*3.14-1.57)),6*math.sin(t/20*3.14-1.57)) for t in range(21)] for s in (-1,1)): g.line(T_(q),"#ffffff",.28)
SPL=(214,-464); splash=Point(SPL).buffer(8); g.lay(splash,("#5fc0d6","#7ad0e0"),edge=.1,rim="#ffffff",shadow=.15); [g.lay(Point(SPL[0]+a,SPL[1]+b_).buffer(r),c,edge=0,shadow=0) for a,b_,r,c in ((-3,-3,2,("#ffd35e","#ffd35e")),(3,1,2.6,("#ff8f6b","#ff8f6b")),(-2,4,1.6,("#ffffff","#ffffff")))]
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/gh3"); print("ground",round(time.process_time()))
# ───────── 3D ground: the water sits lower than the land
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more()
q=4; mk=np.zeros((int((G0[3]-G0[1])*q),int((G0[2]-G0[0])*q)),np.uint8); deepz=water.union(bowl)
for p in ([deepz] if deepz.geom_type=="Polygon" else deepz.geoms): cv2.fillPoly(mk,[((np.array(p.exterior.coords)-(G0[0],G0[1]))*q).astype(np.int32)],255)
dist=cv2.distanceTransform(255-mk,cv2.DIST_L2,5)/q; st=1.0; nx,ny=int((G0[2]-G0[0])/st)+1,int((G0[3]-G0[1])/st)+1
ix=np.clip((np.arange(nx)*st*q).astype(int),0,mk.shape[1]-1); iy=np.clip((np.arange(ny)*st*q).astype(int),0,mk.shape[0]-1); Z=WL*np.clip(1-dist[np.ix_(iy,ix)]/2.4,0,1)
gx,gy=np.meshgrid(G0[0]+np.arange(nx)*st,G0[1]+np.arange(ny)*st); V=np.stack([gx,-gy,Z],2).reshape(-1,3); i0=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); F=np.stack([i0,i0+nx,i0+nx+1,i0+1],1)
me=bpy.data.meshes.new("g"); me.from_pydata(V.tolist(),[],F.tolist()); uv=me.uv_layers.new(); vi=F.ravel(); UV=np.stack([(V[vi,0]-G0[0])/(G0[2]-G0[0]),1-(-V[vi,1]-G0[1])/(G0[3]-G0[1])],1).astype(np.float32); uv.data.foreach_set("uv",UV.ravel()); me.polygons.foreach_set("use_smooth",[True]*len(F))
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; KK=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/gh3_col.jpg"); KK.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/gh3_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.22; KK.new(w.outputs[0],mp.inputs[0]); KK.new(mp.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
# ───────── buildings
solid=[]; names=[]; POS={}
def place(fn,x,y,rot=None,face=None,name=None,**k):
    r=rot if rot is not None else math.degrees(math.atan2(face[0]-x,face[1]-y)); b=B(x,y,r); (getattr(places,fn) if hasattr(places,fn) else globals()[fn])(b,**k); f=footprint(b); POS[fn]=(round(x,1),round(y,1)); solid.append(f); names.append(name or fn); b.done(fn); return f
def link(x0,y0,x1,y1,h,wall="white",roof="roofw",win="glassw",aw=None,front="s"):
    """a plain shop wing that closes the gap between two neighbors"""
    x,y=(x0+x1)/2,(y0+y1)/2; w,d=x1-x0,y1-y0; b=B(x,y); p=b.rect(w,d); b.flat(p,0,h,wall,roof,rim="trim",t=.7,h=.7); e={"s":0,"e":1,"n":2,"w":3}[front]; b.wins(p,.4,min(h-.6,4),1,2.8,win,"trim",.72,.78,only=[e]); 
    if h>6.5: b.wins(p,4.6,h-.4,1,2.8,"glass","trim",.6,.7,only=[e])
    if aw: a,c=p[e],p[(e+1)%4]; b.awning(a,c,4.4,1.8,.9,aw)
    if w*d>50: b.ac(0,d*.2,h)
    solid.append(footprint(b)); names.append("link"); b.done("link")
for a in (("launch",222,-327,0),("customs",268.8,-329,0),("coffee",303,-335,0),("gate",342,-336,0),("burgers2",390.7,-331,0),("fingers",417.6,-332,0),("cargo",452,-328,0),
 ("row",271.6,-287,0),("shake",303.6,-288,0),("glassstore",380.4,-289,0),("sneakers",398,-289,0),("bricks",414.6,-289,0),("candy",430,-289,0),
 ("island",472,-293.6,-90),("piano",476.4,-267.6,-90),("steelship",477,-234,-90),("churras",473,-199.6,-90),("sails",466,-150.5,0),("nobu",426,-143.5,0),
 ("shed",209,-278.6,90),("kraken",210,-238.4,90),("shrimper",206,-205,90),("captains",217,-159.5,8),("oyster",268,-110,0)): place(*a)
place("restroom",207,-184,90,name="rest1"); place("restroom",475,-177,-90,name="rest2")
for x,w in ((314.8,8.8),(369.2,8.6)): b=B(x,-336); places.glasslink(b,w,15); solid.append(footprint(b)); names.append("glasslink"); b.done()
link(286.4,-341.6,295.4,-325,8,"cream","roof",aw="green"); link(439.8,-152,447.2,-136.5,6,"white","roof2",aw="navy"); link(481,-256,486,-212.6,5.4,"white","roofw",front="w"); link(476.4,-322,486,-309.8,7,"slate","roof2",front="w")
# the two curved rows: every shop shares a wall with the next, with one low roof running behind them all
ROWL=[("boathouse",15.2,-11),("seaglass",7.1,-4.6),("pretzel",6.1,-5.8),("scoops",6.1,-5.8),("donuts",6.1,-5.8),("bears",7.1,-6.5),("cookies",5.6,-5.8),("bottle",(6.6,10.2),-4.6),("boba",5.8,-5.5)]; ROWR=[("cantina",12.6,-12),("cheesecake",13.6,-11.1),("watch",6.1,-6.5),("giftbox",7.1,-6.7),("trunkshop",7.6,-6.8),("cinnabon",5.2,-5.1)]
for row_,s,a0 in ((ROWL,-1,-131.5),(ROWR,1,119)):
    a=abs(a0); A0=a; RC=94
    for n,hw,fr in row_:
        hw=hw if type(hw)==tuple else (hw,hw); a-=math.degrees(math.atan2(hw[0],RC+fr)); x,y=pol(s*a,RC); place(n,x,y,face=C); a-=math.degrees(math.atan2(hw[1],RC+fr))
    b=B(); e=arc(91.4,98.6,s*(A0-14),s*(a+11),50); block(b,e,0,3.5,"cream","roofw"); b.rim(ring_of(e),3.5,.5,.35,"trim"); b.done("arcade")
place("mariner",240,-384,0); chk=unary_union([rd])
for i in range(len(solid)):
    for j in range(i):
        q=solid[i].intersection(solid[j]).area
        if q>6: print("OVERLAP",names[i],names[j],round(q))
    for nm,z in (("WATER",water),("BOWL",bowl),("ROAD",rd),("BEDS",unary_union(beds+hbeds))):
        q=solid[i].intersection(z).area
        if q>3: print("IN",nm,names[i],round(q))
b=B(481,-177); b.box(1.2,22,0,3.4,"white","hedge"); b.done(); b=B(200.5,-184); b.box(1.2,15,0,3.4,"white","hedge"); b.done()   # garden walls behind the restrooms
# ───────── the show bowl: stands stepping down to the water
ROWS=6; RW=1.75; base=WL+.6; inner=basin.buffer(-5); Wn=random.Random(8)
M("dock0","#b88755",.8,.16,.9,.35); M("dock1","#c29160",.8,.16,.9,.35); M("dock2","#ae7d4c",.8,.16,.9,.35); M("dock3","#cb9e6d",.8,.16,.9,.35); M("dockl","#ecd3aa",.8,.12,.9,.3); M("dockb","#8a5c36",.85,.18,.9,.4)
rad={}
def rr_(a,off):   # how far the edge "off" meters out from the water line is, looking from the middle at angle a
    k=(round(a,2),off)
    if k not in rad:
        if off not in rad: rad[off]=basin.buffer(off).exterior
        q=LineString([pol(a,20),pol(a,110)]).intersection(rad[off]); rad[k]=Point(C).distance(q)
    return rad[k]
AE=133; way_in=lambda a,r:any(abs(math.radians(a-e))*r<w for e,w in ENT); b=B(); zt=lambda i:base+(i+1)*(-base)/ROWS
def plank(a0,a1,o0,o1,z,zb,m,edge="dock2"):
    P=[pol(a0,rr_(a0,o0)),pol(a1,rr_(a1,o0)),pol(a1,rr_(a1,o1)),pol(a0,rr_(a0,o1))]; q=[(x,-y,z) for x,y in P]; b.face(q[::-1] if a1>a0 else q,m)
    b.face([(P[1][0],-P[1][1],zb),(P[0][0],-P[0][1],zb),(P[0][0],-P[0][1],z),(P[1][0],-P[1][1],z)],edge); b.face([(P[0][0],-P[0][1],zb),(P[1][0],-P[1][1],zb),(P[1][0],-P[1][1],z),(P[0][0],-P[0][1],z)],edge)
sb=B(); block(sb,basin.buffer(9).difference(inner).intersection(CUT).buffer(-.05),WL,WL+.3,"dockb","dockb"); da=1.9
for k in range(int(-AE/da),int(AE/da)):
    a0,a1=k*da+.04,(k+1)*da-.04; am=(a0+a1)/2; Y=pol(am,rr_(am,9))[1]
    if Y>-159.6: continue
    plank(a0,a1,-5,-1.5,base,WL,f"dock{Wn.randrange(4)}")
    for i in range(ROWS):
        o0,o1=-1.5+i*RW,-1.5+(i+1)*RW
        if way_in(am,60): [plank(a0,a1,o0+h*RW/2,o0+(h+1)*RW/2,zt(i-1)+(h+1)*(-base)/ROWS/2,WL,"dockl","dock2") for h in (0,1)]
        else: plank(a0,a1,o0,o1,zt(i),WL,f"dock{Wn.randrange(4)}")
sb.done("under"); nb=0
for i in range(ROWS):   # long timber benches, three planks to a bench
    a=-AE; o=-1.5+i*RW+1.05
    while a<AE:
        r=rr_(a,o); L=math.degrees(8.6/r); mid=a+L/2; ok=all(pol(x,rr_(x,9))[1]<-161 and not way_in(x,r-1.2) for x in (a,a+L*.25,mid,a+L*.75,a+L))
        if ok:
            for h,m in ((0,"dockl"),(1,"dockl")):
                A=[a+.12+t*(L-.24)/7 for t in range(8)]
                for u,v in zip(A,A[1:]): plank(u,v,o+h*.4-.42,o+h*.4-.05,zt(i)+.46,zt(i)+.3,m,"dock3")
            for x in (a+L*.06,a+L*.35,a+L*.65,a+L*.94): p=pol(x,rr_(x,o)); b.box(.3,.3,zt(i),zt(i)+.36,"dockb",cx=p[0],cy=-p[1])
            nb+=1
        a+=L+math.degrees(.3/r) if ok else .5
print("benches",nb)
glow=inner.boundary.intersection(CUT).buffer(.35).difference(inner); block(b,glow,base,base+.16,"neonc","neonc"); b.done("stands")
b=B(); e=basin.buffer(9.4).exterior; n=int(e.length/4.2)   # pilings and rope along the top, a lantern on every third one
def rope(p,q,z,sag=.5): tube(b,[(p.x+(q.x-p.x)*t/6,-(p.y+(q.y-p.y)*t/6),z-sag*math.sin(t/6*3.1416)) for t in range(7)],.11,"ropel",5,False)
M("ropel","#e8d9b4",.9,.1)
for k in range(n):
    p,q=e.interpolate(k*e.length/n),e.interpolate((k+1)*e.length/n%e.length); A_=lambda p:math.degrees(math.atan2(p.x-C[0],C[1]-p.y)); on=lambda p:CUT.buffer(-1).contains(p) and not way_in(A_(p),58)
    if on(p):
        b.cyl(.42,-.2,1.7,"dockb","dockl",cx=p.x,cy=-p.y,n=9); b.cyl(.47,1.05,1.3,"ropel",cx=p.x,cy=-p.y,n=9)
        if k%3==0: b.cyl(.14,1.7,4.4,"dockb",cx=p.x,cy=-p.y,n=6); b.cyl(.5,4.4,5.4,"glassw","navy",cx=p.x,cy=-p.y,n=8); b.cyl(.7,5.4,5.9,"navy",cx=p.x,cy=-p.y,n=8,r1=.15)
        if on(q) and not any(way_in(A_(p)*(1-t)+A_(q)*t,58) for t in (.25,.5,.75)): rope(p,q,1.25)
e=basin.buffer(-4.6).exterior; n=int(e.length/4)
for k in range(n):
    p,q=e.interpolate(k*e.length/n),e.interpolate((k+1)*e.length/n%e.length)
    if CUT.contains(p): b.cyl(.34,WL,base+1,"dockb","white",cx=p.x,cy=-p.y,n=8); rope(p,q,base+.8,.35) if CUT.contains(q) else None
for a,w_ in ENT:   # timber gateways with a life ring at each way in
    r=rr_(a,9)+.6; x,y=pol(a,r); t=math.radians(a); n_=(math.cos(t),math.sin(t)); W=w_*1.08 if a==0 else w_+.5
    for s_ in (-1,1): px_,py_=x+n_[0]*W*s_,y+n_[1]*W*s_; b.cyl(.5,-.2,2.6 if a==0 else 4.6,"dockb","dockl",cx=px_,cy=-py_,n=9); b.cyl(.56,1.6,2,"ropel",cx=px_,cy=-py_,n=9); a and None
    if a==0: continue
    b.T=move(x,-y,0,-a); b.box(2*W+1.4,.5,4.3,4.9,"dockb","dock1"); b.T=None; b.T=move(x,-y,0,-a); ring(b,0,-.5 if False else 0,5.7,.75,.24,"white",axis="y",n=16,m=6,alt="red",every=4); b.T=None
b.done("rails")
# quay walls along the built shore, and piers on piles
b=B(); qz=sbox(196,-160,486,-120); block(b,water.buffer(2.6).difference(water).intersection(qz),WL,.12,"stone","roofw"); b.done("quay")
def pier(poly,z=0,step=6):
    b=B(); block(b,poly,z-.7,z,"woodd","deck"); a,b_,c,d=poly.bounds; [b.cyl(.35,WL,z-.4,"woodd",cx=x,cy=-y,n=6) for x in np.arange(a+.6,c,step) for y in np.arange(b_+.6,d+.1,step) if poly.contains(Point(x,y))]; [b.cyl(.38,WL,z+.9,"woodd","white",cx=x,cy=-y,n=6) for x in np.arange(a+.3,c,step) for y in (d-.2,)]; b.done("pier")
pier1=sbox(264,-141,272,-120).union(sbox(253,-122,283,-100)); pierN=sbox(411,-141,441,-131); pier(pier1,.2); pier(pierN,.2)
# the boat dock beside the lighthouse
DZ=-2.4; b=B(); ramp=sbox(401.5,-140,408.5,-120); zr=lambda x,y:DZ*max(0,min(1,(y+138)/17)); plate(b,ramp,zr,"deck"); [b.face([(x,140,0),(x,120,DZ),(x,120,DZ-.8),(x,140,-.8)][::s],"woodd") for x in (401.5,408.5) for s in (1,-1)]; [stick(b,(x,140,1.1),(x,120,DZ+1.1),.1,"white",4) for x in (401.7,408.3)]; [b.cyl(.1,zr(0,-y),zr(0,-y)+1.1,"white",cx=x,cy=y,n=4) for x in (401.7,408.3) for y in range(121,140,3)]; b.done("ramp")
dock=unary_union([sbox(400,-121,452,-109)]+[sbox(x,-110,x+3,-89) for x in (400,424.5,449)]); pier(dock,DZ,5)
b=B(428,-115.4,0,DZ); places.ferry(b); b.done("terminal"); b=B(405,-139.6,0); [b.cyl(.35,0,6.2,"white","white",cx=s*4.2,n=8) for s in (-1,1)]; b.box(9.6,.9,5,7,"navy","white"); b.box(8.6,.2,5.4,6.6,"white",cy=-.5); b.done("dock sign")
for a in ((413.6,-97,88,1.5,"white","teal"),(438.2,-97,-88,1.5,"white","navy"),(391,-103,82,1.1,"white","orange"),(461,-108,96,1.1,"white","red"),(436,-126,2,.95,"white","green"),(352,-94,-12,1.1,"white","navy"),(128,-300,94,1,"white","blue"),(130,-452,88,.9,"white","orange"),(180,-104,8,1,"white","red"),(536,-104,188,1,"white","yellow"),(500,-92,184,1.3,"white","teal"),(226,-94,176,1.05,"white","orange"),(291,-113,86,.7,"white","blue"),(291,-104,94,.7,"white","red"),(246,-108,90,.7,"white","green"),(126,-520,95,1.2,"white","teal")): boat(*a[:6],z=WL)
b=B(); [ball(b,x,124-2.4*math.sin((x-312)/62*3.14),WL+.3,.6,.6,.6,("orange","white")[i%2],8,5) for i,x in enumerate(range(312,375,4))]; tube(b,[(x,124-2.4*math.sin((x-312)/62*3.14),WL+.25) for x in range(312,373,2)],.1,"rope",4); b.done("buoys")   # keeps boats out of the show
# lighthouse with its gift shop: kept as it was
LG=(391,-147); b=B(*LG); b.cyl(9.4,WL,.1,"stone","roofw",n=28); b.box(14,9,WL,.1,"stone","roofw",cx=-8,cy=2.4); b.cyl(7.6,0,3,"stone","roofw",n=24); r0=4.6
for i in range(6): z=3+i*4.6; b.cyl(r0-i*.36,z,z+4.6,"red" if i%2 else "white",n=26,r1=r0-(i+1)*.36)
z=30.6; b.cyl(4,z,z+.7,"dark","dark"); b.rim(b.circ(3.9,16),z+.7,.2,1.1,"white"); b.cyl(1.9,z+.7,z+4.2,"glassw","glassw",n=12); b.cyl(2.6,z+4.2,z+7,"red",n=16,r1=.1); b.cyl(.2,z+7,z+9,"gold",n=5); b.box(9,6,0,4.6,"white","roof",cx=-9.6,cy=2.4); b.wins(b.rect(9,6,-9.6,2.4),.6,4.2,1,2.6,"glassw","trim",.6,.6); b.gable(9,6,4.6,3,"tile","white",cx=-9.6,cy=2.4); solid.append(footprint(b)); names.append("lighthouse"); b.done("lighthouse")
for i in range(60):
    a=R.uniform(0,6.283); r=R.uniform(10,15); s=R.uniform(1.2,2.8); x,y=LG[0]+r*math.cos(a),LG[1]+r*.85*math.sin(a)
    if water.contains(Point(x,y)) and not any(q.buffer(s*.8).contains(Point(x,y)) for q in (dock,ramp,pierN)) and x<400: b=B(x,y,R.uniform(0,90),WL); b.cyl(s,-.4,s*.8,"rock","rock",n=6,r1=s*.55); b.done()
M("spray","#e8fbff",.5,.03); ship(338.5,-208,-64,1.0,WL)
# ───────── fountains: five kinds of jets, all inside the circle
JET=B(); b=B(); J=random.Random(4); pondok=inner.buffer(-1.4)
def jet(x,y,dx,dy,h,col,w0=.1,w1=1.0,n=34,over=1.0):
    """water thrown from (x,y) toward (x+dx,y+dy), h high; over=1 lands again, over=.5 stops at the top"""
    for t in range(n):
        f=t/(n-1)*over; a2=J.uniform(0,6.28); w=w0+w1*(t/(n-1))**1.5; q=.46-.18*t/n; ball(JET,x+dx*f+w*math.cos(a2)*.6,-(y+dy*f)+w*math.sin(a2)*.6,WL+.4+4*h*f*(1-f)*J.uniform(.9,1.02),q,q,q*1.15,col,6,4)
def nozzle(x,y,c): b.cyl(.8,WL,WL+.35,"steel",c,cx=x,cy=-y,n=10)
CO=("sprayc","sprayp","sprayy","sprayv","sprayg"); NE=("neonc","neonp","neono"); ell=lambda a,k:(C[0]+k*46*math.cos(a),C[1]+2+k*41*math.sin(a)); cnt=0
for i in range(40):   # 1. outer ring, thrown in toward the ship
    a=i/40*6.283; x,y=ell(a,.97)
    if pondok.contains(Point(x,y)): dx,dy=(C[0]-x)*.13,(C[1]-y)*.13; jet(x,y,dx,dy,6.5 if i%2 else 9.5,CO[i//2%5] if i%2 else "sprayw",over=.62); nozzle(x,y,NE[i%3]); cnt+=1
for i in range(20):   # 2. leapfrog arches running along the circle
    a=i/20*6.283+.08; x,y=ell(a,.84); X,Y_2=ell(a+.27,.84)
    if pondok.contains(Point(x,y)) and pondok.contains(Point(X,Y_2)): jet(x,y,X-x,Y_2-y,6.4,CO[(i*2)%5],.05,.45,40); nozzle(x,y,NE[i%3]); cnt+=1
for i in range(10):   # 3. peacock fans
    a=i/10*6.283+.31; x,y=ell(a,.7)
    if abs((x-338.5)*math.sin(math.radians(64))-(y+208)*math.cos(math.radians(64))*-1)<9.5: continue
    for k in range(7): t=a+1.57+(k-3)*.0; s=(k-3)*2.5; jet(x,y,-math.sin(a)*s*1.5,math.cos(a)*s*1.5,10.5-abs(k-3)*1.7,CO[(i+k//2)%5],.05,.55,26,.6)
    nozzle(x,y,NE[i%3]); cnt+=7
for a in (-150,-118,-62,-28,28,62,118,150):   # 4. tall white geysers with a colored skirt
    x,y=pol(a,37)
    if not pondok.contains(Point(x,y)): continue
    jet(x,y,.2,.2,17,"sprayw",.25,1.5,64,.5); [jet(x,y,3.6*math.cos(k*.785),3.6*math.sin(k*.785),3.4,CO[int(abs(a))%5],.05,.3,16) for k in range(8)]; nozzle(x,y,"neonc"); cnt+=9
for s in (-1,1):   # 5. water flowers on the open side of the ship
    for i in range(3):
        x,y=C[0]+s*(25+(i==1)*3),C[1]-13+i*14
        for k in range(10): jet(x,y,4.6*math.cos(k*.628),4.6*math.sin(k*.628),5.2,CO[(i+(s>0)*2)%5] if k%2 else "sprayw",.05,.35,22)
        jet(x,y,.1,.1,8.5,CO[(i+3)%5],.1,.5,30,.5); nozzle(x,y,"neonp"); cnt+=11
b.done("nozzles"); JET.done("jet").pass_index=1; print("jets",cnt)
def fount(x,y,r,mat="stone"): f=props.fount(x,y,r,mat); solid.append(f)
fount(HC[0],HC[1],4.2)
# ───────── hotel gardens
def pool(pts,rim="white",z=.35):
    c=curve([(a,-y) for a,y in pts],n=8); c=c if PC(c).exterior.is_ccw else c[::-1]; q=list(PC(c).buffer(1.1).exterior.coords)[:-1]; q=q if PC(q).exterior.is_ccw else q[::-1]; b=B(); b.prism(q,0,z,rim,rim); b.prism(c,z,z+.05,rim,"pool"); b.done(); s=PC(curve(pts,n=8)).buffer(1.2); solid.append(s); return s
PL=pool([(230,-452),(246,-449),(262,-452),(276,-450),(289,-456),(292,-468),(284,-477),(270,-474),(258,-479),(246,-490),(232,-489),(226,-478),(233,-466),(226,-459)]); [pool([(x-3.4,y),(x,y-3.4),(x+3.4,y),(x,y+3.4)]) for x,y in ((216,-484),(299.6,-487))]
b=B(264,-464,0,.4); b.cyl(6.4,0,.9,"white","deck",n=30); b.cyl(4.4,.9,2,"navy","white",n=26); b.cyl(3.6,2,2.05,"navy","navy",n=26); [b.cyl(.2,.9,4,"steel",cx=4.8*math.cos(k*1.047),cy=4.8*math.sin(k*1.047),n=6) for k in range(6)]   # swim-up pool bar
for k in range(16): a,c=k*.3927,(k+1)*.3927; b.face([(7*math.cos(a),7*math.sin(a),4),(7*math.cos(c),7*math.sin(c),4),(1.6*math.cos(c),1.6*math.sin(c),6),(1.6*math.cos(a),1.6*math.sin(a),6)],"teal" if k%2 else "white")
b.cyl(1.6,6,7.2,"glassw","navy",n=16); [b.cyl(.42,-.1,1,"orange","white",cx=7.4*math.cos(k*.52),cy=7.4*math.sin(k*.52),n=8) for k in range(12)]; b.done("pool bar")
b=B(); [b.box(3,1.5,.2+.1*i,.45+.1*i,"white","deck",cx=278+i*3.4,cy=464) for i in range(0)]; b.box(21,2.2,.4,.66,"white","deck",cx=281.4,cy=464); b.done()   # bridge to the bar
b=B(239,-497); [ball(b,x,y,z,s,s*.9,s*.8,"rock",8,5) for x,y,z,s in ((-6,0,1.4,3.2),(-2,1.4,2.8,3.6),(3,1.2,2.4,3.4),(7,.2,1.2,2.8),(0,3,4.4,2.6),(4.6,3,3,2.4))]; b.box(3.4,2.6,5.6,6,"white","deck",cx=.6,cy=2.8); [b.cyl(.14,6,8.4,"steel",cx=.6+sx*1.4,cy=2.8+sy,n=5) for sx in (-1,1) for sy in (-1,1)]; b.face([(-1.2,1.4,8.4),(2.4,1.4,8.4),(2.4,4.2,9.2),(-1.2,4.2,9.2)],"tinteal")
tube(b,[(2,1.8,6.4),(6,1,5.8),(8.6,-2.4,4.8),(6.6,-5.6,3.6),(2.6,-5.4,2.6),(1,-8.4,1.6),(1.6,-11,.8)],1.05,"orange",10); tube(b,[(-1,1.8,6.2),(-5.4,-.4,5),(-7.4,-4,3.4),(-5.4,-7.4,2),(-4.4,-9.8,.8)],1.05,"yellow",10); [b.face([(x,-2.2-.02*k,3),(x+1.1,-2.2,3),(x+1.1,-3.2,.4),(x,-3.2,.4)],"sprayw") for k,x in enumerate((-2,-.8,.4))]; solid.append(footprint(b)); b.done("slides")
b=B(); hs=prep(unary_union(solid+[splash,crt.buffer(1.6)]+hbeds)); e=PL.buffer(3.4).exterior; n=int(e.length/1.9)
for i in range(n):
    p=e.interpolate(i*1.9)
    if not hs.intersects(p.buffer(1.1)) and i%9<7: b.box(.85,2.1,.3,.55,"white","white",cx=p.x,cy=-p.y); b.box(.85,.6,.55,1.15,("teal","navy")[i//9%2],cx=p.x,cy=-p.y+.85)
cab=[]
for i,x in enumerate(range(264,300,7)): cab.append(sbox(x-2.4,-505.6,x+2.4,-500.4)); b.box(4.6,4,3,3.25,"white",("teal","white","navy")[i%3],cx=x,cy=503); [b.box(.2,.2,0,3,"white",cx=x+sx*2,cy=503+sy*1.7) for sx in (-1,1) for sy in (-1,1)]; b.box(3,2.2,.3,.9,"wood","white",cx=x,cy=503); [b.box(.1,3.6,.4,2.9,"sail",cx=x+sx*2.1,cy=503.1) for sx in (-1,1)]
for x,y in ((316,-487),(326,-486)): b.cyl(1.6,0,.9,"stonew","ember",cx=x,cy=-y,n=12); [b.box(1,1,0,.8,"teal",cx=x+3*math.cos(k*1.047),cy=-y+3*math.sin(k*1.047)) for k in range(6)]
for s in (-1,1): stick(b,(CX,-CY+s*13.4,0),(CX,-CY+s*13.4,4.2),.16,"dark"); b.box(2,.2,3.4,4.8,"white",cx=CX,cy=-CY+s*12.8); ring(b,CX,-CY+s*12.2,3.7,.45,.07,"orange",n=10,m=4)
b.box(9,5,0,3.8,"white","roofw",cx=209,cy=451); b.wins(b.rect(9,5,209,451),.4,3.5,1,2.4,"glassb","white",.8,.8); b.box(10,6,3.8,4.1,"tinteal","white",cx=209,cy=451); cab.append(sbox(203,-455,215,-447))   # towel house
for y in (-458,-470,-482): P=[(303.6,-y,4.6),(309,-y,3.7),(314.2,-y,4.6)] if y!=-470 else [(303.6,-y,4.6),(308,-y,3.7),(312.4,-y,4.6)]; tube(b,P,.05,"dark",3,False)
b.done("hotel deck"); solid+= [crt.buffer(1.6),splash]+cab+[Point(316,-487).buffer(4),Point(326,-486).buffer(4)]; names+=["deck"]*(len(solid)-len(names))
for a in range(6): b=B(SPL[0]+5*math.cos(a*1.05),SPL[1]+5*math.sin(a*1.05)); tube(b,[(0,0,0),(0,0,2.4),(.6,0,2.9)],.12,"white",5); b.done()
b=B(SPL[0],SPL[1]); b.cyl(.25,0,4,"white",n=6); b.dome(2,3.8,1.4,"orange",n=14,k=4); b.done()
# ───────── bus stop, pickup curb, signals, lamps
for x in (352,367,385): shelter(x,-380.6,10,180); solid.append(sbox(x-5,-382.4,x+5,-378.8))
for x in (406,424): shelter(x,-380.4,9,180); solid.append(sbox(x-4.5,-382.2,x+4.5,-378.6))
for x,c in ((352,"teal"),(367,"navy")): bus(x,-386.2,0,c)
b=B(); signal(b,450.6,-428.6); signal(b,451.4,-415); b.T=None
for x,y in ((362,-405.5),(385,-405.5),(408,-405.5),(430,-405.5)): pole(b,x,y)
for x in range(332,440,18): pole(b,x+3,-377.6,5.4,False)
for l in lots:
    a,b_,c,d=l.bounds
    for x in np.arange(a+18,min(c,580),30):
        for y in np.arange(b_+8,d-4,35.2): pole(b,x,y,7.4)
for x,y,c in ((398,-377.4,"navy"),(345,-377.4,"tinteal")): b.cyl(.12,0,4.6,"steel",cx=x,cy=-y,n=5); b.box(2.6,.3,3.2,5,c,cx=x,cy=-y); b.box(1.8,.1,3.8,4.4,"white",cx=x,cy=-y-.2)
b.done("street"); b=B(391,-404); b.box(26,1.6,0,1.2,"stone","white"); b.box(20,.8,1.2,4.6,"navy","white"); b.box(19,.2,1.6,4.2,"white",cy=-.45); b.box(17,.1,2.1,3.7,"tinteal",cy=-.6); solid.append(sbox(377,-406,405,-401.6)); b.done("resort sign")
# ───────── planting: every plant is checked against its real radius so nothing grows through a wall, a deck or a road
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; FL=[shrub(20+i,("palm1",)+c) for i,c in enumerate((("red","white"),("yellow","orange"),("pink","white"),("purple","pinkl")))]; UM=[umbrella(*c) for c in (("teal","white"),("navy","white"),("orange","white"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
backs=[arc(90,99,-120,-34,40),arc(90,99,34,110,40),sbox(480,-190,483,-164),sbox(199,-193,202,-175)]; S=unary_union([q.buffer(0) for q in solid]+backs); paved=unary_union([land,plaza_n,hotel,pad,wk]); T=[]
pg,pw,pr,ps_=prep(S),prep(unary_union([water,bowl])),prep(unary_union([rd,lotp])),prep(paved); wkp=prep(unary_union([pier1,pierN,dock,ramp]+timb+[stripu.intersection(Point(C).buffer(76))])); wkq=prep(unary_union([wk]))
far=lambda x,y,d:all((x-a)**2+(y-c)**2>max(d,e)**2 for a,c,e in T if abs(x-a)<12 and abs(y-c)<12)
def can(x,y,r,wall,pave=True):
    p=Point(x,y); return not(wkp.intersects(p.buffer(min(wall,1.2))) or wkq.intersects(p.buffer(r)) or pg.intersects(p.buffer(wall)) or pw.intersects(p.buffer(r)) or pr.intersects(p.buffer(r)) or (pave and ps_.intersects(p.buffer(r))))
def add(kind,x,y,s,d,z=0): T.append((x,y,d)); put(R.choice(kind),x,y,s,R.uniform(0,6.28),z,ix=1)
def fillbed(q,palms=True,dens=2.4,trees=.25):
    a,b_,c,d=q.bounds; inn=q.buffer(-1.8); pk=prep(q.buffer(-1.05))
    for _ in range(int(40*max(1,q.area/120)) if palms else 0):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if inn.contains(Point(x,y)) and can(x,y,1,4.0,False) and far(x,y,7.5): add(PM if R.random()>trees else TR,x,y,R.uniform(.62,.8),7.5)
    pal=R.sample(range(4),2)
    for _ in range(int(q.area*dens)):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if pk.contains(Point(x,y)) and can(x,y,.8,1.1,False) and all((x-u)**2+(y-v)**2>(1.35 if e<3 else 1.6)**2 for u,v,e in T if abs(x-u)<3 and abs(y-v)<3): T.append((x,y,1.3)); put(FL[pal[int(_%2)]] if R.random()<.42 else R.choice(SH),x,y,R.uniform(.62,.85),R.uniform(0,6),ix=1)
for q in beds+hbeds: fillbed(q)
for q in GREEN:
    c=q.centroid
    if c.x<580: T.append((c.x,c.y,3)); put(R.choice(TR),c.x,c.y-1.6,.62,R.uniform(0,6),ix=1); [put(R.choice(SH),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
for q in (island.difference(sbox(345,-420,351,-390)),): fillbed(q.buffer(-1.2) if q.geom_type=="Polygon" else max(q.geoms,key=lambda z:z.area).buffer(-1.2),True,.8,.6)
[put(R.choice(FL),HC[0]+4.9*math.cos(a*.7),HC[1]+4.9*math.sin(a*.7),.6,a,ix=1) for a in range(9)]
for _ in range(9000):   # open ground: groves with grass between them
    x,y=R.uniform(96,592),R.uniform(-636,-64); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07)
    if v>.3 and can(x,y,5,5.4) and far(x,y,7): add(TR if R.random()<.8 else PM,x,y,R.uniform(.8,1.15),R.uniform(6,7.5))
    elif R.random()<.04 and can(x,y,5,5.4) and far(x,y,13): add(R.choice((TR,PM)),x,y,R.uniform(.8,1.1),8)
def along(line,step,kind,s,r,wall,off=0,jit=.4,d=3.5,pave=True):
    for i in range(int(line.length/step)):
        p=line.interpolate((i+.5)*step); q=line.interpolate((i+.5)*step+.3); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; x,y=p.x-dy/l*off+R.uniform(-jit,jit),p.y+dx/l*off+R.uniform(-jit,jit)
        if can(x,y,r,wall,pave) and far(x,y,d): add(kind,x,y,s*R.uniform(.88,1.12),d)
def allrings(p): return [p.exterior] if p.geom_type=="Polygon" else [q.exterior for q in p.geoms if q.area>30]
along(river.buffer(5).exterior,9,PM,.9,1.5,5,jit=1.4,d=6); along(river.buffer(3.6).exterior,2.6,SH,1.15,1.4,1.7,jit=.9,d=1.7); along(lagoon.buffer(3.6).exterior,3,SH,1.1,1.4,1.7,jit=.7,d=1.7)
outer=unary_union([land,S.intersection(sbox(180,-352,492,-130)),bowl]).buffer(1.5).buffer(-1.5)   # hedges run tight along the back walls: the Harbor ends there
for e in allrings(outer.buffer(1.75)): along(e,1.5,SH,1.12,1.3,1.35,jit=.1,d=1.2)
for e in allrings(outer.buffer(6)): along(e,8,PM+TR,.8,1.3,4.6,jit=.6,d=6)
for q in (hotel,pad,plaza_n):
    for e in allrings(q.buffer(1.9)): along(e,1.6,SH,1.05,1.35,1.5,jit=.1,d=1.3)
    for e in allrings(q.buffer(5)): along(e,9.5,PM,.85,1.3,5,jit=.5,d=6)
for l,o_ in ((main_,12.4),(main_,-12.4),(way,8),(way,-8)): along(l,11,PM if o_>0 else TR,.82,2,5.2,off=o_,d=7)
for l,w in ((eastS,6.4),(westS,5.8)):
    for s in (-1,1): along(l,1.7,SH,1.05,1.2,1.5,off=s*(w/2+1.9),jit=.1,d=1.3)
for l in lots: along(l.buffer(3.4).exterior,1.8,SH,1.05,1.3,1.5,jit=.1,d=1.3); along(l.buffer(6).exterior,12,TR,.8,2,5.4,jit=.4,d=8)
b=B()
def pot(x,y,s=.55,ok=False):
    if (ok or can(x,y,.1,2.4,False)) and far(x,y,5) and not rd.contains(Point(x,y)): b.cyl(1.25,0,1.1,"white","hedge",cx=x,cy=-y,n=14,r1=1.45); T.append((x,y,5)); put(R.choice(PM),x,y,s,R.uniform(0,6),.9,ix=1)
def lamp(x,y):
    if can(x,y,.1,1,False): b.cyl(.34,0,.7,"dark",cx=x,cy=-y,n=8); b.cyl(.13,.7,4.6,"dark",cx=x,cy=-y,n=5); b.cyl(.5,4.6,5.5,"glassw","navy",cx=x,cy=-y,n=8); b.cyl(.72,5.5,6,"navy",cx=x,cy=-y,n=8,r1=.15)
def bench(x,y,r=0):
    if can(x,y,.1,1.3,False): q=B(x,y,r); q.box(2.6,.7,.5,.75,"wood","wood"); q.box(2.6,.15,.75,1.4,"wood",cy=.35); q.done()
for y in range(-292,-150,15): pot(236,y,.5); pot(452,y,.5)
for x in list(range(206,316,17))+list(range(374,474,17)): pot(x,-303,.5); lamp(x+8,-303)
[lamp(*pol(s*a,80)) for s in (-1,1) for a in range(20,126,11)]; [bench(*pol(s*a,79.6),-s*a) for s in (-1,1) for a in (22,34,60,71,82,106,118)]
for y in range(-308,-268,8): bench(330.4,y,90); bench(353.6,y,-90)
for a in (56,64,72,80,88,100,108): 
    for s in (-1,1):
        x,y=pol(s*a,68.8)
        if can(x,y,.1,1.7,False): put(UM[(a//8)%3],x,y,.85,R.uniform(0,.7))
for y in (-306,-296,-286,-276): P=[(322+40*t/12,-y,8.2-2.6*math.sin(t/12*3.1416)) for t in range(13)]; tube(b,P,.06,"dark",3,False); [ball(b,p[0],p[1],p[2]-.3,.3,.3,.34,"glassw",6,4) for p in P[1:-1]]; [b.cyl(.16,0,8.3,"steel",cx=x,cy=-y,n=6) for x in (322,362)]
b.done("bits")
b=B(501.6,-240,0); b.box(2.6,7,.6,3.6,"white","white"); b.box(2.5,2,.6,2.6,"teal","teal",cy=4.6); b.done(); b=B(175,-262,0); b.box(2.4,6,.6,3.4,"white","white"); b.box(2.3,1.8,.6,2.5,"navy","navy",cy=4); b.done()
for x,y,blue in STALL:
    if x<590 and R.random()<(.4 if blue else .74): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
Hr=math.pi/2
for x,y,r in ((446.8,-478,0),(441.4,-520,math.pi),(446.8,-505,0),(441.4,-458,math.pi),(480,-380.6,Hr*1.1),(530,-377.6,Hr),(512,-382.4,-Hr),(360,-424.2,-Hr),(412,-419.8,Hr),(424,-419.8,Hr),(322.6,-391,-.4),(306,-392,2.6),(400,-392,Hr),(402.6,-386.4,Hr),(409,-386.4,Hr),(415.4,-386.4,Hr),(441.4,-438,math.pi)): put(R.choice(CR),x,y,1,r)
bus(441.2,-498,90,"teal"); bus(395,-424.4,180,"navy")
for f in ("wk",): pass
import json; json.dump(dict(view=VIEW,pos=POS),open(OUT+".json","w"))
# ───────── render
sc_=bpy.context.scene; camera(*VIEW,PX,samples=SPP); bpy.data.lights["s"].energy=2.85; vl=sc_.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_object_index=True; VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
BD=os.environ.get("BORDER")
if BD: u0,v0,u1,v1=map(float,BD.split(",")); rr=sc_.render; rr.use_border=True; rr.use_crop_to_border=False; rr.border_min_x,rr.border_max_x=(u0-VIEW[0])/VW,(u1-VIEW[0])/VW; rr.border_min_y,rr.border_max_y=1-(v1-VIEW[1])/VH,1-(v0-VIEW[1])/VH
ims=sc_.render.image_settings
try: ims.media_type="MULTI_LAYER_IMAGE"
except Exception as ex: print("media",ex)
ims.file_format="OPEN_EXR_MULTILAYER"; ims.color_depth="16"; sc_.render.filepath=OUT+".exr"; print("objects",len(bpy.data.objects)); t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
