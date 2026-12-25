"""Ironworks Factory Resort: long rounded wings that snake over the terrain, with roads, buses and boats passing underneath."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from steam import *; import steam, props
from iron_plan import *; from paint import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 900; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 8; OUT=sys.argv[3] if len(sys.argv)>3 else "i1"
R=random.Random(7); K=float(os.environ.get("K","5")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
g=Ground(*G0,k=K,seed=8); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
def bond(x0,y0,x1,y1,w,h,v=60):
    def d(L,f):
        for i,y in enumerate(np.arange(y0,y1,h)): dr(L,f,[(x0,y),(x1,y)],v); [dr(L,f,[(x+(i%2)*w/2,y),(x+(i%2)*w/2,y+h)],v) for x in np.arange(x0,x1,w)]
    return d
def slant(x0,y0,x1,y1,s,v=52): return lambda L,f:[dr(L,f,[(x,y0),(x+(y1-y0),y1)],v) for x in np.arange(x0-(y1-y0),x1,s)]+[dr(L,f,[(x,y0),(x-(y1-y0),y1)],v) for x in np.arange(x0,x1+(y1-y0),s)]
def boards(x0,y0,x1,y1,s=1.1,v=88): return lambda L,f:[dr(L,f,[(x0,y),(x1,y)],v) for y in np.arange(y0,y1,s)]
B4=lambda *p:PC(curve(list(p),n=6)); RIM="#b3a48f"
plats=[p for p,h in PLAT]; platu=unary_union(plats); dryland=lambda q:q.difference(water.buffer(2.6)).difference(rd.buffer(.4))
arrive=B4((-142,-424),(-104,-428),(-96,-420),(-94,-380),(-100,-366),(-120,-368),(-142,-372),(-146,-396)); arrive=dryland(arrive.union(hall.buffer(5)))
court=dryland(B4((-140,-288),(-108,-288),(-104,-262),(-106,-226),(-106,-196),(-132,-194),(-140,-206))); quay=dryland(PC(curve([(-112,-290),(-98,-300),(-92,-286),(-76,-250),(-54,-222),(-48,-196),(-64,-192),(-104,-194),(-114,-240)])))
deckE=east.buffer(-3).difference(water.buffer(3)); deckS=south.buffer(-2.6); front=dryland(B4((-146,-172),(-100,-170),(-54,-172),(-52,-140),(-96,-137),(-140,-130),(-158,-140)))
walks=unary_union([sc((-32,-470),(-36,-458),(-40,-452)).buffer(2),LineString([(-116,-500),(-116,-440)]).buffer(1.6),LineString([(-103.4,-600),(-103.4,-430)]).buffer(1.6),sc((-103,-519),(-70,-519.6),(-34,-518)).buffer(1.6),sc((-111,-366),(-110,-330),(-108,-284)).buffer(1.6),sc((-142,-130),(-166,-150),(-172,-190),(-172,-228)).buffer(1.8),sc((-172,-246),(-172,-330),(-170,-380),(-166,-420)).buffer(1.8),sc((64,-404),(68,-350),(67,-290),(64,-246)).buffer(1.5)]).difference(water.buffer(2))
for blob in (water.buffer(9),arrive.buffer(9),front.buffer(8),W.buffer(9),platu.buffer(4)): g.tint(blob,"#6a9440",.35,3)
rockz=unary_union([p.buffer(1.4).difference(p.buffer(-2.6)) for p in plats]+[water.buffer(3.2).difference(water).intersection(unary_union([canal.buffer(8)]))]).difference(rd.buffer(1)); g.lay(rockz,("#6d5c4b","#8c7965","#a8947d"),(5,1.6),edge=.25,shadow=.4)
brickp=lambda c:dict(cols=c,noise=(14,4)); lay=lambda q,cols,lines,rim=RIM,**k:g.lay(q,cols,(14,4),edge=.16,rim=rim,lines=lines,shadow=.25,**k) if not q.is_empty else None
lay(walks,("#c3b7a4","#d5cab8"),bond(-200,-610,120,-120,2.4,1.2,40)); lay(arrive,("#a3664a","#b87a5b","#c98d6d"),slant(-150,-432,-88,-360,2,54)); lay(court,("#8c8378","#a19788","#b3a998"),bond(-142,-292,-100,-190,3,1.5,64)); lay(quay,("#9a7450","#b08a62","#c09b73"),boards(-120,-302,-44,-188)); lay(front,("#c9b99c","#dccdb2","#e8dbc3"),bond(-160,-176,-50,-126,3.4,1.7,44)); lay(deckE,("#c7a383","#d8b797","#e4c8aa"),slant(-74,-420,70,-240,2.6,40)); lay(deckS,("#9d6a4e","#b27f60","#c49374"),bond(-28,-216,66,-150,2.6,1.3,58))
# cogs set into the paving
def inlay(x,y,r,c1,c2,n=14,t=0):
    o=[]
    for i in range(n):
        a=i/n*6.283+t; d=6.283/n
        for k,q in ((-.3,.86),(-.2,1),(.2,1),(.3,.86)): o.append((x+r*q*math.cos(a+k*d),y+r*q*math.sin(a+k*d)))
    G=PC(o).difference(Point(x,y).buffer(r*.6)); sp=unary_union([LineString([(x,y),(x+r*.7*math.cos(i*1.047+t),y+r*.7*math.sin(i*1.047+t))]).buffer(r*.07) for i in range(6)]+[Point(x,y).buffer(r*.2)]); g.lay(G.union(sp),(c1,c2),edge=.1,shadow=0)
for a in ((-131.4,-250,5.6,12,0),(-114,-214,6,14,.1),(-96,-152,9,16,0),(-80,-157.6,6,12,.13),(-116,-157,7,14,.2),(-34,-272,8,14,0),(-20,-262,5.4,11,.1)): inlay(a[0],a[1],a[2],"#5a4a3c","#6b5847",a[3],a[4])
POOL=(20,-326); beds=[B4((-6,-296),(4,-292),(14,-293),(12,-288),(-4,-288)),B4((-8,-330),(0,-333),(0,-306),(-7,-304)),B4((24,-392),(38,-392),(39,-374),(28,-370)),B4((-62,-288),(-44,-289),(-48,-282),(-60,-281)),B4((-54,-262),(-44,-256),(-34,-252),(-32,-256),(-46,-264)),
 B4((-140,-284),(-130,-286),(-130,-268),(-139,-262)),B4((-142,-170),(-126,-168),(-128,-160),(-144,-160)),B4((-76,-170),(-58,-170),(-60,-162),(-74,-163)),B4((-150,-146),(-134,-142),(-120,-140),(-126,-134),(-146,-134)),B4((-82,-146),(-60,-148),(-58,-140),(-80,-139)),B4((-141,-418),(-133,-420),(-138,-408),(-143,-400)),B4((-142,-380),(-134,-374),(-124,-370),(-134,-369)),B4((-18,-172),(-6,-171),(-6,-162),(-16,-160)),B4((26,-168),(52,-168),(50,-161),(28,-160)),B4((22,-204),(50,-206),(48,-197),(24,-196)),B4((-104,-272),(-98,-274),(-97,-262),(-103,-262)),B4((-100,-218),(-86,-218),(-88,-212),(-100,-211)),B4((-74,-206),(-62,-204),(-64,-198),(-76,-199)),B4((23,-257),(35,-259),(36,-251),(25,-249)),B4((-138,-232) ,(-130,-233),(-129,-222),(-138,-220))]
beds=[q.difference(rd.buffer(1.5)).difference(water.buffer(3)) for q in beds]; beds=[q for q in beds if q.geom_type=="Polygon" and q.area>12]
for q in beds: g.lay(q,("#6f9f45","#8bb95a"),edge=.2,rim="#6b4a35",shadow=.3)
W_="#f1f1ec"; Y_="#edc95c"; g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.2,rim="#cfcabd"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.12,rim="#d6d3c8"); g.lay(Point(AC).buffer(6),("#7fae4c","#97c05e"),edge=.2,rim="#6b4a35"); g.lay(busr.intersection(sbox(-240,-500,-146,-380)).buffer(3.4,cap_style=2),("#8a5a4e","#97665a"),edge=.05,shadow=0)
def stripe(l,c,w,dash=None):
    q=l.difference(sbox(-120,-522,-98,-506)).difference(Point(AC).buffer(16))
    for z in ([q] if q.geom_type=="LineString" else q.geoms):
        if z.length>2: g.line(list(z.coords),c,w,dash)
def par(l,d): q=l.parallel_offset(abs(d),"left" if d>0 else "right"); return q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length)
for d in (-.28,.28): stripe(par(main_,d),Y_,.18)
[stripe(par(main_,d),W_,.2) for d in (-4.7,4.7)]; stripe(out_,Y_,.2,(3,2.2)); stripe(lotr,Y_,.2,(2.4,2)); stripe(busr,W_,.18,(2.6,2.2))
def arrow(x,y,a,s=1.0):
    t=math.radians(a); u=(math.cos(t),math.sin(t)); n=(-u[1],u[0]); P=lambda f,k:(x+u[0]*f*s+n[0]*k*s,y+u[1]*f*s+n[1]*k*s); g.line([P(-2,0),P(1.2,0)],W_,.3*s); g.line([P(.7,-.85),P(2,0),P(.7,.85)],W_,.34*s)
for a in ((-112.6,-540,90),(-107.4,-530,-90),(-112.6,-450,90),(-107.6,-436,-90),(-60,-512,0),(-60,-516,180),(-165,-430,0),(-119,-330,90),(-114.6,-322,-90),(-172,-236,180),(-166,-240,0)): arrow(*a)
for i in range(4): g.line([(-115,-503.6+i*.95),(-105,-503.6+i*.95)],W_,.5); g.line([(-121.6,-283.4+i*.95),(-112.4,-283.4+i*.95)],W_,.5); g.line([(-174,-242.4+i*0),(-174,-242.4)],W_,.1); g.line([(-173.4+i*.95,-242),(-173.4+i*.95,-234)],W_,.5)
def word(t,x,y,h):
    m=np.zeros((g.H,g.W),np.uint8); s=h*g.k/22; (w,_),_b=cv2.getTextSize(t,cv2.FONT_HERSHEY_DUPLEX,s,2); px=(np.array((x,y))-g.o)*g.k; cv2.putText(m,t,(int(px[0]-w/2),int(px[1]+h*g.k/2)),cv2.FONT_HERSHEY_DUPLEX,s,255,max(1,int(g.k*.28)),cv2.LINE_AA); a=(m/np.float32(255))[...,None]; g.im=g.im*(1-a)+np.array([241,241,236],np.float32)*a
word("BUS ONLY",-178.6,-430.6,1.6)
STALL=[]; GREEN=[]; a,b_,c,d=lot.bounds; y=b_+8; mid=(a+c)/2
while y<d-5:
    for u,v in ((a+3.4,a+7.4),(c-7.4,c-3.4)): q=sbox(u,y-4.4,v,y+4.4).buffer(-1.4).buffer(1.4); GREEN.append(q); g.lay(q,("#77a848","#90bd5c"),edge=.2,rim="#e2dfd4",shadow=.2)
    x=a+8.2; near=y+17.6>d-5
    while x<c-8.6:
        if abs(x+1.45-mid)<3.4: x+=2.9; continue
        for s in (-1,1):
            blue=near and x<a+24 and s==1; STALL.append((x+1.45,y+s*2.45,blue))
            if blue: g.lay(sbox(x+.15,y,x+2.75,y+4.8),("#3b78b8","#4a86c4"),edge=0,shadow=0)
        [g.line([(xx,y-4.8),(xx,y+4.8)],"#e9ebec",.2) for xx in (x,x+2.9)]; x+=2.9
    g.line([(a+8.2,y),(mid-2.6,y)],"#e9ebec",.2); g.line([(mid+2.6,y),(c-8,y)],"#e9ebec",.2); g.lay(sbox(mid-1.5,y-5,mid+1.5,y+5),("#cfcdc4","#dedcd3"),edge=.1,shadow=.1)
    if y+12<d: [g.line([(mid-1.1+i*1.1,y+5.6),(mid-1.1+i*1.1,y+11.8)],W_,.5) for i in range(3)]; [arrow(x,y+8.7,0 if int((y-b_)/17.6)%2 else 180,.8) for x in range(int(a)+14,int(c)-10,26) if abs(x-mid)>5]
    y+=17.6
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/gi"); print("ground",round(time.process_time()))
# ───────── ground in 3D: canals cut in, plateaus raised
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals()
q=4; shp=(int((G0[3]-G0[1])*q),int((G0[2]-G0[0])*q))
def ras(p):
    m=np.zeros(shp,np.uint8); [cv2.fillPoly(m,[((np.array(z.exterior.coords)-(G0[0],G0[1]))*q).astype(np.int32)],255) for z in ([p] if p.geom_type=="Polygon" else p.geoms)]; [cv2.fillPoly(m,[((np.array(h.coords)-(G0[0],G0[1]))*q).astype(np.int32)],0) for z in ([p] if p.geom_type=="Polygon" else p.geoms) for h in z.interiors]; return m
Hm=np.zeros(shp,np.float32)
for p,h in PLAT: Hm=np.maximum(Hm,h*np.clip(cv2.distanceTransform(ras(p),cv2.DIST_L2,5)/q/1.7,0,1))
dw=cv2.distanceTransform(255-ras(water),cv2.DIST_L2,5)/q; nat=ras(unary_union([river,lagoon]).buffer(6).difference(canal.buffer(5)))>0; Hm=WL+(Hm-WL)*np.clip(dw/np.where(nat,2.6,1.5),0,1)
for c_ in CUTS: Hm=np.where(ras(c_)>0,np.minimum(Hm,WL-.6),Hm)
zat=lambda x,y,q=4:float(Hm[max(0,min(shp[0]-1,int((y-G0[1])*q))),max(0,min(shp[1]-1,int((x-G0[0])*q)))])
st=.8; nx,ny=int((G0[2]-G0[0])/st)+1,int((G0[3]-G0[1])/st)+1; ix=np.clip((np.arange(nx)*st*q).astype(int),0,shp[1]-1); iy=np.clip((np.arange(ny)*st*q).astype(int),0,shp[0]-1); Z=Hm[np.ix_(iy,ix)]
gx,gy=np.meshgrid(G0[0]+np.arange(nx)*st,G0[1]+np.arange(ny)*st); V=np.stack([gx,-gy,Z],2).reshape(-1,3); i0=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); F=np.stack([i0,i0+nx,i0+nx+1,i0+1],1)
me=bpy.data.meshes.new("g"); me.from_pydata(V.tolist(),[],F.tolist()); uv=me.uv_layers.new(); vi=F.ravel(); UV=np.stack([(V[vi,0]-G0[0])/(G0[2]-G0[0]),1-(-V[vi,1]-G0[1])/(G0[3]-G0[1])],1).astype(np.float32); uv.data.foreach_set("uv",UV.ravel()); me.polygons.foreach_set("use_smooth",[True]*len(F))
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; KK=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/gi_col.jpg"); KK.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/gi_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.22; KK.new(w.outputs[0],mp.inputs[0]); KK.new(mp.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
solid=[v["g"] for v in WINGS.values()]+[hall]
# ───────── the wings
spans=unary_union([main_.buffer(6.4),out_.buffer(5.8),busr.buffer(5.4),canal.buffer(1.2)])
for n,v in WINGS.items():
    oth=unary_union([w["g"].buffer(-.4) for k,w in WINGS.items() if k!=n]+[hall.buffer(-.4)]); b=B(); wing(b,v["l"],v["w"],v["zb"],v["zt"],v["wall"],v["roof"],v["rib"],spans,joined=oth); skylight(b,LineString([v["l"].interpolate(t) for t in np.linspace(12,min(v["l"].length-12,46),12)]),v["zt"]+4.6); b.done("wing "+n)
def archway(b,x,y,w,z0,zb,n=14):
    """iron arch where something passes under a wing (on the side you can see)"""
    rx=w/2; P=[(x-rx*math.cos(3.1416*i/n),z0+(zb-z0-.5)*max(0,math.sin(3.1416*i/n))**.6) for i in range(n+1)]
    for (xa,za),(xc,zc) in zip(P,P[1:]): b.face([(xa,-y-.25,za),(xc,-y-.25,zc),(xc,-y-.25,zb),(xa,-y-.25,zb)],"ironl")
    tube(b,[(xa,-y-.4,za) for xa,za in P],.42,"brass",7); [b.box(1.6,1.6,z0-1,zb-.4,"iron","iron",cx=x+s*(rx+.6),cy=-y) for s in (-1,1)]
b=B()
for x,y,wd,z0,zb in ((-110.4,-463.8,13,0,7),(-116.4,-292,11.4,0,7.4),(-86.6,-292,17,WL,7.4),(3.6,-395.8,17,WL,7),(-38.6,-174,17,WL,7)): archway(b,x,y,wd,z0,zb)
b.done("arches")
# the foundry hall: the lobby, with sawtooth glass, a clock made of cogs and the smokestacks
b=B(); block(b,hall,-3,30,"brick","iron"); facade(b,hall,1,8.4,1,4.4,"brass",big=True); facade(b,hall,10,28,4,3.2,"iron",skip=sbox(-90,-383,-56,-376)); [band(b,hall,z,h,o_,mt) for z,h,o_,mt in ((8.8,1,.7,"brass"),(29.6,1.2,1,"iron"),(30,.5,1.2,"brass"))]
for i in range(5):
    y0=-382.6-i*7.2; y1=y0-7.2; X0,X1=-93,-53; q=[(X0,-y0,30.6),(X1,-y0,30.6),(X1,-y0-1.6,34.6),(X0,-y0-1.6,34.6)]; b.face(q,"winw" if i%2 else "glassb"); b.face([(X0,-y0-1.6,34.6),(X1,-y0-1.6,34.6),(X1,-y1,30.6),(X0,-y1,30.6)],"gun"); [b.face([(X,-y0,30.6),(X,-y0-1.6,34.6),(X,-y1,30.6)][::s],"iron") for X in (X0,X1) for s in (1,-1)]; [stick(b,(X0+k*5,-y0-.05,30.6),(X0+k*5,-y0-1.65,34.6),.16,"iron",4) for k in range(9)]
gear(b,-76,379.4,18.6,8,"gears",20,1.0,spokes=8); gear(b,-63.6,379.6,12.6,4.6,"ironl",12,.9,turn=.2); gear(b,-88.2,379.6,24,4.2,"cop",12,.9,turn=.1)
b.T=move(-76,378.2,18.6,0,0,90); b.cyl(4.4,-.2,.5,"iron","white",n=28); b.box(.4,3.4,.5,.75,"iron",cy=1.4); b.box(2.6,.4,.5,.75,"iron",cx=1); b.T=None
for i,(x,y,h) in enumerate(((-88,-414,26),(-79,-416,31),(-70,-414,26))): stack(b,x,-y,30,h,2.3)
b.box(20,14,6.2,7,"iron","glassb",cx=-100,cy=392); b.rim(b.rect(20,14,-100,392),7,.9,.7,"brass"); [b.box(.3,14,7,7.5,"brass",cx=-108+i*4,cy=392) for i in range(5)]; [b.cyl(.45,0,6.2,"iron","iron",cx=x,cy=y,n=8) for x in (-108.6,-99) for y in (386,398)]; b.done("hall"); solid.append(sbox(-110,-399,-90,-385))
PF=B()
for x,y,h in ((-88,-414,57.6),(-79,-416,62.6),(-70,-414,57.6)): puff(PF,x,-y,h,.9)
# ───────── roof machinery, pipes along the wings, extra stacks
b=B()
def along_wall(n,z,s0,s1,off,rad,mat):
    e=WINGS[n]["g"].buffer(off).exterior; L=e.length; pipe(b,[(p.x,-p.y,z) for p in [e.interpolate((s0+(s1-s0)*i/40)*L) for i in range(41)]],rad,mat,flange=False)
for a in (("A",26,.02,.46,1.2,.5,"cop"),("A",24.6,.06,.4,1.1,.34,"brass"),("B",21.4,.1,.5,1.2,.5,"brass"),("C",22.4,.5,.95,1.2,.5,"cop"),("D",18.4,.0,.5,1.2,.45,"patina"),("A",12,.52,.7,1.2,.4,"patina"),("B",11,.55,.8,1.2,.4,"cop")): along_wall(*a)
for n_,t0,t1 in (("A",70,128),("A",196,262),("B",112,150),("B",178,236),("C",24,70),("D",60,150)):   # roof vents
    L_=WINGS[n_]["l"]; zt=WINGS[n_]["zt"]
    for t in np.arange(t0,min(t1,L_.length-8),9.6):
        p=L_.interpolate(t); q=L_.interpolate(t+.3); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy); sd=1 if int(t)%2 else -1; x,y=p.x-dy/l*3.6*sd,p.y+dx/l*3.6*sd; b.cyl(.9,zt+2,zt+5.6,"iron","iron",cx=x,cy=-y,n=12); b.cyl(1.25,zt+5.6,zt+6.1,"brass","iron",cx=x,cy=-y,n=12); b.dome(1.1,zt+6.1,.7,"cop",cx=x,cy=-y,n=12,k=3)
for x,y,z,h,p in ((-160,-440,31,15,1),(-66,-472,31,17,0),(50,-392,31,17,1),(50,-290,27,15,0),(-20,-318,26,15,1),(-146,-300,26,15,0),(-152,-200,23,13,1),(54,-182,27,13,0),(-60,-182,23,13,0)): stack(b,x,-y,z,h,1.5,mat="cop2" if p else "ironl"); puff(PF,x,-y,z+h+.8,.55) if p else None
for x,y,z,rr in ((-128,-472,33.6,4),(16,-404,33.6,4),(-96,-300,28.6,3.8),(-92,-182,25.4,3.6),(28,-272,29.6,3.6)): b.cyl(rr,z-3,z+3.6,"cop" if rr>3.7 else "gun","iron",cx=x,cy=-y,n=20); b.dome(rr,z+3.6,2.2,"brass",cx=x,cy=-y,n=20,k=5); [ring(b,x,-y,z+k*2.4,rr+.1,.22,"iron",n=20,m=5) for k in (0,1)]
gear(b,-136,463.2,19,6,"gears",16,.8); gear(b,-127,463.2,13.4,3.8,"brass",12,.8,turn=.2); gear(b,-46,291.4,17,5.4,"cop",16,.8); gear(b,-37.6,291.4,12.4,3.4,"gears",11,.8,turn=.15); gear(b,-116,173.4,14.4,5,"gears",16,.8); gear(b,-107.8,173.4,10.6,3.4,"brass",11,.8,turn=.1); gear(b,-124,173.4,17,3,"ironl",10,.8)
# ───────── elevators, stairs, bridges, wheel, waterfalls
for x,y,z0,z1 in ((-39.6,-458,0,34),(-131,-314,0,27),(-73,-311.4,0,27),(39,-300,7,30),(16.6,-192,4,28),(-52.4,-191,0,24),(-168.4,-406,0,33)): elevator(b,x,-y,zat(x,y),z1); solid.append(Point(x,y).buffer(3))
truss(b,(-101,-250),(-66,-262),4.4,3.6,z2=8.2); truss(b,(-6,-362),(20,-354),9.6,3.4,z2=8); truss(b,(-26,-236),(-24,-216),7.4,3.6,z2=4.6); truss(b,(40,-240),(40,-216),7.4,3.6,z2=4.6); truss(b,(-60,-214),(-22,-204),2,3.6,z2=5); truss(b,(-12,-324),(42,-306),18,3,z2=18)   # footbridges, and one high up between two wings
SKY=fil([(-54,-384),(-54,-262),(-4,-262)],12); skyway(b,SKY,32.4)
for x,y in ((-54,-366),(-54,-326),(-54,-286),(-36,-262),(-20,-262)): legs(b,x,y,zat(x,y),30.6); solid.append(Point(x,y).buffer(3))
crane(b,-90,234,0); solid.append(sbox(-93,-237,-87,-231)); engine(b,-122,206,0,0); solid.append(sbox(-131,-209,-113,-203)); elevator(b,-6,262,7,37); [b.box(1.8,1.8,0,1.7,"timb2","brass",cx=x,cy=-y) or solid.append(Point(x,y).buffer(1.6)) for x,y in ((-84,-230),(-82,-227.6),(-85.4,-226.8),(-104,-284),(-102,-281.6))]
wheel(b,-72,340.6,3.2,9.4,3.6); wheel(b,-28,226.4,1.6,6.6,3)
b.done("machinery"); PF.done("puffs").pass_index=1
b=B(); FL=B()
def fall(x,y,w,z0,z1,d=2.2):   # water pouring off a ledge toward you
    n=9
    for i in range(n):
        f=lambda t:(-y-d*min(1,t*1.6)**.7,z1+(z0-z1)*t**1.5)
        (ya,za),(yb,zb)=f(i/n),f((i+1)/n)
        for k in range(int(w/1.1)): u=x-w/2+k*w/int(w/1.1); v=u+w/int(w/1.1); FL.face([(u,yb,zb),(v,yb,zb),(v,ya,za),(u,ya,za)],("fall","sprayw","puff")[(k*2+i//4)%3],True)
    for i in range(46): ball(FL,x+R.uniform(-w*.62,w*.62),-y-d-R.uniform(-.4,1.8),z0+R.uniform(0,.9),.7,.7,.5,"puff",6,4)
    bb=B(x,y); [bb.cyl(q_,z1-3,z1+q_*.7,"cliff","cliff2",cx=s*(w/2+1.1),cy=1,n=6,r1=q_*.6) for s in (-1,1) for q_ in (1.7,)]; bb.box(w,4,z1-.1,z1+.12,"pool","pool",cy=2); bb.done()
FALLS=[(-34,-356.8,9,WL,9.2),(25,-233.8,9,WL,7.2),(-12,-236.6,7,WL,7.2)]
for a in FALLS: fall(*a)
STEPS=[(-64,-359.6,11,11,WL+1.1,0,0),(-116,-141.6,22,9,WL+1.6,0,0),(-54,-253,10,12,WL+1.1,7,0),(5,-157,14,10,0,4,0),(40,-157,14,10,0,4,0),(-44.6,-388,6,12,0,9,90),(-121,-441,6,9,0,5,-60)]
for x,y,wd,run,z0,z1,rot in STEPS: stairs(b,x,y,wd,run,z0,z1,rot)
block(b,sbox(-70,-349.4,-57.6,-345.6),WL-.5,WL+1.1,"iron","timb2"); block(b,sbox(-61,-242,-47,-238),WL-.5,WL+1.1,"iron","timb2")
rocks=[]
for p,h in PLAT:   # boulders along the cliffs
    e=p.buffer(-.4).exterior
    for i in range(int(e.length/2.1)):
        q_=e.interpolate(i*2.1+R.uniform(-.8,.8)); s=R.uniform(1.1,2.4)
        if spans.buffer(-1).contains(q_) and canal.buffer(.2).contains(q_): continue
        if any(Point(x,y).distance(q_)<(wd/2+2.6) for x,y,wd in ((5,-155,14),(40,-155,14),(-34,-357,9),(22,-237,9),(-12,-237,7),(-54,-250,12),(-54,-240,12),(-46,-388,8),(-119,-440,8))): continue
        bb=B(q_.x,q_.y,R.uniform(0,90),zat(q_.x,q_.y)-1.6); bb.cyl(s,-2,s*.9+R.uniform(0,.8),"cliff" if i%3 else "cliff2","cliff2",n=6,r1=s*.62); bb.done(); rocks.append(q_.buffer(s))
e=canal.buffer(1.4).exterior if canal.geom_type=="Polygon" else max(canal.geoms,key=lambda z:z.area).buffer(1.4).exterior
for i in range(int(e.length/2.6)):
    q_=e.interpolate(i*2.6+R.uniform(-1,1)); s=R.uniform(.9,1.9)
    if river.buffer(4).contains(q_) or lagoon.buffer(3).contains(q_) or quay.buffer(4).contains(q_) or water.buffer(.3).contains(q_): continue
    bb=B(q_.x,q_.y,R.uniform(0,90),WL-.4); bb.cyl(s,-1,s+1.2,"cliff" if i%3 else "cliff2","cliff2",n=6,r1=s*.6); bb.done()
b.done("stairs"); FL.done("falls").pass_index=1
# quay wall and boat station on the canal, dock on the lagoon
b=B(); qw=water.buffer(2.2).difference(water).intersection(quay.buffer(5)); block(b,qw,WL,.15,"brickd","stand"); fq=water.buffer(2.2).difference(water).intersection(sbox(-150,-142,-54,-124)); block(b,fq,WL,.15,"brickd","stand")
def pier(poly,z,step=5):
    block(b,poly,z-.7,z,"iron","timb2"); a,b_,c,d=poly.bounds; [b.cyl(.35,WL,z+.9,"iron","brass",cx=x,cy=-y,n=7) for x in np.arange(a+.4,c,step) for y in (b_+.3,d-.3)]
pier(sbox(-100,-280,-94,-256),-2.8); pier(unary_union([sbox(-124,-134,-108,-130),sbox(-119,-132,-113,-112),sbox(-128,-114,-90,-107)]),-2.4); b.box(9,5,WL+4.8,WL+5.4,"cop","iron",cx=-103,cy=268) if False else None
n=10
for i in range(n): x0,x1=-124+28*i/n,-124+28*(i+1)/n; zf=lambda u:2.6+.9*math.sin(u*3.1416); b.face([(x0,107.8,zf(i/n)),(x1,107.8,zf((i+1)/n)),(x1,113.4,zf((i+1)/n)),(x0,113.4,zf(i/n))],"cop" if i%3 else "brass",True)
[b.cyl(.2,-2.4,2.8,"iron",cx=x,cy=y,n=6) for x in (-122,-114,-106,-98) for y in (108.4,112.8)]; b.done("docks")
for a in ((-90,-268,90,1.25,"white","orange"),(-92,-318,72,1.15,"white","teal"),(-39,-160,92,1.3,"white","navy"),(4,-386,86,1.15,"white","red"),(-60,-101,4,1.4,"white","teal"),(-137,-106,176,1.2,"white","orange"),(86,-470,92,1,"white","red"),(92,-352,-86,1.15,"white","teal"),(94,-190,92,1,"white","navy"),(20,-100,184,1.2,"white","yellow"),(64,-231,4,.95,"white","green"),(-160,-86,10,.9,"white","red")): boat(*a,z=WL)
# ───────── pool terrace: a pool shaped like a cog
b=B(); px_,py_=POOL; o=[]; n=12
for i in range(n):
    a=i/n*6.283; d=6.283/n
    for k,rr in ((-.32,.84),(-.2,1),(.2,1),(.32,.84)): o.append((px_+16*rr*math.cos(a+k*d),py_+14.5*rr*math.sin(a+k*d)))
CG=PC(o).buffer(.5).buffer(-.5); z=7; block(b,CG.buffer(1.1),z-1,z+.45,"brass","trim"); plate(b,CG,z+.5,"pool"); b.cyl(4.2,z,z+1.1,"iron","timb2",cx=px_,cy=-py_,n=24); b.cyl(2.6,z+1.1,z+6.4,"cop","iron",cx=px_,cy=-py_,n=18); b.dome(2.6,z+6.4,1.8,"brass",cx=px_,cy=-py_,n=18,k=5); [ring(b,px_,-py_,z+k,2.7,.2,"iron",n=18,m=5) for k in (2.4,4.4)]
for k in range(8): a=k*.7854; tube(FL2:=B(),[(px_+(3+4.6*t)*math.cos(a),-py_+(3+4.6*t)*math.sin(a),z+5.4+2.2*math.sin(t*2.6)-5*t*t) for t in [i/8 for i in range(9)]],.3,"fall",6,False); FL2.done("jet").pass_index=1
pipe(b,smooth3([(px_+20,-py_+16,z),(px_+20,-py_+16,z+8),(px_+15,-py_+12,z+8.6),(px_+15.4,-py_+4,z+6.4),(px_+17.5,-py_-3,z+4.2),(px_+13,-py_-7,z+2),(px_+10.6,-py_-6,z+.9)]),1.1,"cop",flange=False)   # pipe slide
solid.append(CG.buffer(1.6)); solid.append(Point(px_+20,py_-16).buffer(2.4))
for x,y in ((-44,-275),(8,-252)): b.cyl(3.6,7,8.6,"timb2","brass",cx=x,cy=-y,n=20); b.cyl(3.1,8.6,8.65,"brass","pool",cx=x,cy=-y,n=20); solid.append(Point(x,y).buffer(4))
b.box(9,6,7,11,"brick","iron",cx=30,cy=366); b.wins(b.rect(9,6,30,366),7.6,10.4,1,2.4,"winw","brass",.7,.8); b.box(10.4,7.6,11,11.6,"cop","cop2",cx=30,cy=366); solid.append(sbox(24,-371,36,-361)); hs=prep(unary_union(solid+beds)); e=CG.buffer(3).simplify(1).exterior
for i in range(int(e.length/1.95)):
    p=e.interpolate(i*1.95)
    if not hs.intersects(p.buffer(1.1)) and i%8<6 and deckE.contains(p): b.box(.85,2.1,7.3,7.55,"white","white",cx=p.x,cy=-p.y); b.box(.85,.6,7.55,8.15,("cop2","teal")[i//8%2],cx=p.x,cy=-p.y+.85)
b.done("pool")
# bus stop, arrival circle, signs
def fnt(x,y,rr,z=0): b=B(x,y,0,z); b.cyl(rr,0,1.1,"brickd","brass",n=30); b.cyl(rr*.86,1.1,1.15,"brass","pool",n=30); gear(b,0,0,1.3,rr*.5,"gears",12,.8,flat=True); [tube(b,[((rr*.1+(rr*.6)*k/6)*math.cos(a),(rr*.1+(rr*.6)*k/6)*math.sin(a),2+2.6*math.sin(k/6*3.1416)) for k in range(7)],.12,"fall",4,False) for a in [i*.6283 for i in range(10)]]; b.done("fountain"); solid.append(Point(x,y).buffer(rr))
fnt(*AC,4.4); fnt(-96,-152,4)
for x,y,rot in ((-133,-430.8,0),): pass
shelter(-139,-417.4,9,0); bus(-139.6,-425,8,"teal"); bus(-157,-433.2,2,"navy") if False else None; solid.append(sbox(-145,-420,-133,-414))
b=B(); b.box(16,1.4,0,1.4,"brickd","stand",cx=-92,cy=490); b.box(13,.7,1.4,5,"iron","brass",cx=-92,cy=490); b.box(12,.2,1.9,4.5,"cop",cx=-92,cy=489.5); gear(b,-92,489.4,3.2,2.6,"brass",12,.5); solid.append(sbox(-101,-492,-83,-488)); b.done("sign")
# ───────── planting
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; FLW=[shrub(20+i,("palm1",)+c) for i,c in enumerate((("red","orange"),("yellow","orange"),("red","white"),("purple","pinkl")))]; UM=[umbrella(*c) for c in (("cop2","white"),("teal","white"),("navy","white"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
bridges=unary_union([LineString(a).buffer(2.4) for a in (((-101,-250),(-66,-262)),((-6,-362),(20,-354)),((-26,-236),(-24,-216)),((40,-240),(40,-216)),((-60,-214),(-22,-204)))]+[sbox(-3,-157,13,-145),sbox(32,-157,48,-145),sbox(-112,-256,-92,-236)]+[aff.rotate(sbox(x-w_/2-1,y,x+w_/2+1,y+rn+3),rt,origin=(x,y)) for x,y,w_,rn,z0,z1,rt in STEPS]+[sbox(x-w_/2-2,y-5,x+w_/2+2,y+4) for x,y,w_,z0,z1 in FALLS])
S=unary_union([q.buffer(0) for q in solid]+rocks); hardz=unary_union([p.buffer(1.4).difference(p.buffer(-2.2)) for p in plats]); paved=unary_union([arrive,court,quay,deckE,deckS,front]); T=[]
pg,pw,pr,ps_,wkq,pbr,pcl=prep(S),prep(water.buffer(1.6)),prep(unary_union([rd,lotp])),prep(paved),prep(walks),prep(bridges),prep(hardz)
T+=[(-184,-424,11),(-172,-423,11)]
far=lambda x,y,d:all((x-a)**2+(y-c)**2>max(d,e)**2 for a,c,e in T if abs(x-a)<12 and abs(y-c)<12)
def can(x,y,r,wall,pave=True):
    p=Point(x,y); return not(wkq.intersects(p.buffer(r)) or pg.intersects(p.buffer(wall)) or pw.intersects(p.buffer(r)) or pr.intersects(p.buffer(r)) or pbr.intersects(p.buffer(min(r,1.5))) or pcl.intersects(p.buffer(min(r,1))) or (pave and ps_.intersects(p.buffer(r))))
def add(kind,x,y,s,d): T.append((x,y,d)); put(R.choice(kind),x,y,s,R.uniform(0,6.28),zat(x,y),ix=1)
for q in beds:
    a,b_,c,d=q.bounds; inn=q.buffer(-1.8); pk=prep(q.buffer(-1.05)); pal=R.sample(range(4),2)
    for _ in range(int(40*max(1,q.area/120))):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if inn.contains(Point(x,y)) and can(x,y,1,4,False) and far(x,y,7.5): add(TR if R.random()<.6 else PM,x,y,R.uniform(.6,.78),7.5)
    for _ in range(int(q.area*2.4)):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if pk.contains(Point(x,y)) and can(x,y,.8,1.1,False) and all((x-u)**2+(y-v)**2>(1.35 if e<3 else 1.6)**2 for u,v,e in T if abs(x-u)<3 and abs(y-v)<3): T.append((x,y,1.3)); put(FLW[pal[_%2]] if R.random()<.42 else R.choice(SH),x,y,R.uniform(.62,.85),R.uniform(0,6),zat(x,y),ix=1)
for q in GREEN: c=q.centroid; T.append((c.x,c.y,3)); put(R.choice(TR),c.x,c.y-1.6,.62,R.uniform(0,6),ix=1); [put(R.choice(SH),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
def along(line,step,kind,s,r,wall,off=0,jit=.4,d=3.5,pave=True):
    for i in range(int(line.length/step)):
        p=line.interpolate((i+.5)*step); q=line.interpolate((i+.5)*step+.3); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; x,y=p.x-dy/l*off+R.uniform(-jit,jit),p.y+dx/l*off+R.uniform(-jit,jit)
        if can(x,y,r,wall,pave) and far(x,y,d): add(kind,x,y,s*R.uniform(.88,1.12),d)
def rings_(p): return [p.exterior] if p.geom_type=="Polygon" else [q.exterior for q in p.geoms if q.area>30]
for e in rings_(W.buffer(1.8)): along(e,1.7,SH,1.1,1.2,1.35,jit=.15,d=1.3)
for q in (arrive,court,front,quay):
    for e in rings_(q.buffer(1.8)): along(e,1.7,SH,1.05,1.3,1.4,jit=.12,d=1.3)
    for e in rings_(q.buffer(5)): along(e,9,TR,.75,1.5,4.6,jit=.6,d=6.5)
for l,o_ in ((main_,9.6),(main_,-9.6),(out_,8),(out_,-8),(busr,7.6),(busr,-7.6)): along(l,10,TR if o_>0 else PM,.8,1.6,4.8,off=o_,d=7)
along(lot.buffer(3.4).exterior,1.8,SH,1.05,1.3,1.5,jit=.1,d=1.3); along(lot.buffer(6).exterior,11,TR,.8,2,5,jit=.4,d=8)
along(river.buffer(5).exterior,9,PM,.9,1.5,5,jit=1.4,d=6); along(river.buffer(3.8).exterior,2.6,SH,1.15,1.4,1.7,jit=.9,d=1.7); along(lagoon.buffer(3.8).exterior,3,SH,1.1,1.4,1.7,jit=.7,d=1.7)
for _ in range(9000):
    x,y=R.uniform(-208,80),R.uniform(-636,-60); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07); dense=x<-166 or y<-486
    if (v>.3 or dense and v>-.5) and can(x,y,4.4,5) and far(x,y,7): add(TR if R.random()<.86 else PM,x,y,R.uniform(.8,1.15),R.uniform(6,7.5))
    elif R.random()<.05 and can(x,y,4.4,5) and far(x,y,12): add(TR,x,y,R.uniform(.75,1.05),8)
b=B()
LP=[]
def lamp(x,y):
    if can(x,y,.3,1,False) and all((x-u)**2+(y-v)**2>81 for u,v in LP): LP.append((x,y)); z=zat(x,y); b.cyl(.36,z,z+.8,"iron",cx=x,cy=-y,n=8); b.cyl(.14,z+.8,z+4.6,"iron",cx=x,cy=-y,n=5); b.cyl(.5,z+4.6,z+5.5,"lampw","brass",cx=x,cy=-y,n=8); b.cyl(.72,z+5.5,z+6,"cop",cx=x,cy=-y,n=8,r1=.15)
for q,s in ((arrive,14),(court,14),(quay,12),(front,14),(deckE,14),(deckS,14)):
    for e in rings_(q.buffer(-2.2)): [lamp(e.interpolate(i*s).x,e.interpolate(i*s).y) for i in range(int(e.length/s))]
for x,y in ((-104,-226),(-103,-206),(-97,-204),(-91,-205),(-85,-204),(-79,-212),(-74,-216),(-72,-224),(-80,-220),(-98,-242),(14,-346),(8,-306),(8,-300),(-6,-316),(32,-298),(-40,-284),(-30,-286),(14,-166),(20,-172),(-130,-150),(-108,-150),(-70,-153),(42,-254),(49,-250),(43,-247),(52,-257)):
    if can(x,y,.3,1.8,False): put(UM[R.randrange(3)],x,y,.95,R.uniform(0,.7),zat(x,y))
b.done("lamps")
for x,y,blue in STALL:
    if R.random()<(.4 if blue else .72): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
Hr=math.pi/2
for x,y,r_ in ((-112.8,-556,math.pi),(-107.4,-520,0),(-112.8,-484,math.pi),(-107.6,-446,0),(-112.4,-392,-.2),(-124,-402.4,1.9),(-130,-386,-2.4),(-119.6,-340,math.pi-.06),(-114,-326,-.04),(-118.4,-276,math.pi),(-140,-241,-Hr),(-168,-235.8,Hr) ,(-184,-240.4,-Hr),(-54,-511,Hr),(-80,-516.2,-Hr)): put(R.choice(CR),x,y,1,r_)
bus(-104.9-2.6,-478,90,"cop2") if False else bus(-107.6,-486,90,"teal")
json.dump(dict(view=VIEW),open(OUT+".json","w"))
# ───────── render
sc_=bpy.context.scene; camera(*VIEW,PX,samples=SPP); bpy.data.lights["s"].energy=2.85; vl=sc_.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_object_index=True
BD=os.environ.get("BORDER")
if BD: u0,v0,u1,v1=map(float,BD.split(",")); rr=sc_.render; rr.use_border=True; rr.use_crop_to_border=False; rr.border_min_x,rr.border_max_x=(u0-VIEW[0])/VW,(u1-VIEW[0])/VW; rr.border_min_y,rr.border_max_y=1-(v1-VIEW[1])/VH,1-(v0-VIEW[1])/VH
ims=sc_.render.image_settings
try: ims.media_type="MULTI_LAYER_IMAGE"
except Exception as ex: print("media",ex)
ims.file_format="OPEN_EXR_MULTILAYER"; ims.color_depth="16"; sc_.render.filepath=OUT+".exr"; print("objects",len(bpy.data.objects)); t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
