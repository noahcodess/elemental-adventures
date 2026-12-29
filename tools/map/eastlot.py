"""The big Elemental Harbor parking lot east of the Harbor. Its west edge matches harbor.py, so the two pictures join inside the lot."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from steam import *; from azure import *; from west_plan import sc,cv,PC,WL; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 900; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "e1"; GN="ge"; PLAT=[]
VIEW=(506,-520,880,-78); G0=(480,-590,910,-40); R=random.Random(15); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
g=Ground(*G0,k=K,seed=12); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
water=PC([(440,-136),(470,-135),(560,-141),(680,-136),(840,-138),(960,-138),(960,20),(440,20)]); main_=LineString([(470,-380),(960,-380)]); LOT0,LOT1=sbox(516,-324,700,-160),sbox(700,-324,804,-160); LOT=sbox(516,-324,804,-160);   # LOT1: two more sections, added at the end of 2026
lin=[LineString([(x,-380),(x,-322)]) for x in (556,660,792)]
lotp=LOT.buffer(1.5); rd=unary_union([main_.buffer(5.4)]+[l.buffer(4.25) for l in lin]).buffer(7).buffer(-7).difference(lotp)
for q in (lotp.buffer(8),water.buffer(9)): g.tint(q,"#6a9440",.35,3)
wk=unary_union([LineString([(480,-370.6),(960,-370.6)]).buffer(1.5),LineString([(480,-388.05),(960,-388.05)]).buffer(1.7),LineString([(516,-354),(790,-354)]).buffer(1.5),LineString([(752,-370),(752,-324)]).buffer(1.6),LineString([(545,-354),(545,-324)]).buffer(1.6),LineString([(608,-370),(608,-324)]).buffer(1.6)]).difference(rd.buffer(.3)); lay(wk,("#c9c4b8","#dbd6ca"),grid(2.4,34))
g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.2,rim="#d6d3c8"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.12,rim="#d6d3c8"); jx=unary_union([Point(x,-380).buffer(8) for x in (556,660,792)]+[lotp.buffer(3)])
for d in (-.28,.28): stripe(par(main_,d),Y_,.18,None,None)
for d in (-4.9,4.9): stripe(par(main_,d),W_,.2)
for l in lin: [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
for x in (556,660,792): zebra(x,-371.8+1.4,8,"x"); arrow(x-2,-345,90); arrow(x+2.4,-345,-90); g.line([(x+.5,-370),(x+3.6,-370)],W_,.5)
for x in (600,720): arrow(x,-378,0); arrow(x+20,-383,180)
lot(LOT0,(545,608,660),lambda x,y,s:y<-300 and abs(x-545)<14 and s<0); lot(LOT1,(752,),lambda x,y,s:False)
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/"+GN); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); exec(open("common_terrain.py").read())
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]; block_=unary_union([rd,lotp,wk,LineString([(480,-389.4),(840,-389.4)]).buffer(1.5)]); pB,pW=prep(block_),prep(water.buffer(2)); T=[]
def can(x,y,r,d): p=Point(x,y); return not pB.intersects(p.buffer(r)) and not pW.intersects(p.buffer(r)) and all((x-u)**2+(y-v)**2>max(d,e)**2 for u,v,e in T)
def add(k,x,y,s,d): T.append((x,y,d)); put(R.choice(k),x,y,s,R.uniform(0,6.28),zat(x,y),ix=1)
def along(l,step,k,s,r,d,off=0,jit=.1):
    for i in range(int(l.length/step)):
        p,q=l.interpolate((i+.5)*step),l.interpolate((i+.5)*step+.3); dx,dy=q.x-p.x,q.y-p.y; n=math.hypot(dx,dy) or 1; x,y=p.x-dy/n*off+R.uniform(-jit,jit),p.y+dx/n*off+R.uniform(-jit,jit)
        if can(x,y,r,d): add(k,x,y,s*R.uniform(.9,1.1),d)
along(LOT.buffer(3.4).exterior,1.8,SH,1.05,1.3,1.3); along(LOT.buffer(6).exterior,12,TR,.8,2,7); [along(main_,11,TR if o>0 else PM,.82,2,7,o) for o in (12.4,-12.4)]; along(LineString([(480,-144),(900,-144)]),3,SH,1.1,1.4,1.7); along(LineString([(700,-148),(900,-148)]),9,PM,.95,1.6,6)
for q in GREEN: c=q.centroid; put(R.choice(TR),c.x,c.y-1.6,.62,R.uniform(0,6),ix=1); [put(R.choice(SH),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
for _ in range(7000):
    x,y=R.uniform(482,904),R.uniform(-585,-150); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07)
    if (v>(.3 if x<712 else -.5)) and not(x<578 and y>-560 and R.random()<.8) and can(x,y,4.2,R.uniform(5.8,7)): add(TR if R.random()<.8 else PM,x,y,R.uniform(.8,1.15),6)
for x,y,bl in STALL:
    if R.random()<(.4 if bl else .7): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
for x,y,r in ((640,-377.6,math.pi/2),(700,-382.4,-math.pi/2),(590,-382.4,-math.pi/2),(658,-340,math.pi)): put(R.choice(CR),x,y,1,r)
boat(640,-112,4,1.1,"white","teal",z=WL); boat(710,-122,184,1,"white","red",z=WL)
exec(open("common_render.py").read())
