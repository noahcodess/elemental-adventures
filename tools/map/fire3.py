"""Element Fire. The plan is fire_plan.py; f_city (streets and shops), f_hotel, f_rides (bank, Phoenix, theater, station hall), f_labs (Ignition Labs), f_plants."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from fire_plan import *; from paint2 import Ground
from mathutils import noise as mno
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "f1"; GN="gf"; PLAT=[]; MODS=("city","hotel","rides","labs"); ONLY=os.environ.get("ONLY",",".join(MODS)).split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=53); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
_s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])
G(W0.buffer(-1),("#33682c","#437a35","#588f41"),(16,5),edge=0,shadow=0)
for q_,c_,o_,b_ in ((city.buffer(5).union(sbox(30,40,250,430).buffer(-20)),"#54503a",.6,9),(XYD.buffer(3),"#6b6b5c",.7,6)): g.tint(q_.intersection(W0.buffer(-20)),c_,o_,b_)
g.water(SEA)
# ── old setts, dark and uneven, with soot in the joints
QR=random.Random(12); CBA=("#6f665f","#80766d","#93887d"); CBB=("#5f5751","#6e655e","#7e746b")
YDS=U([city.buffer(7).buffer(-6),sbox(4,290,104,312),sbox(52,196,84,206),sbox(50,240,84,272),sbox(12,334,86,362),sbox(50,356,92,374),sbox(118,270,150,303),sbox(146,192,251,271),sbox(110,296,176,304),sbox(112,396,156,428),sbox(3,238,24,274),ell(46,152,28,17),sbox(52,150,84,206),sbox(54,184,86,200)]).buffer(3).buffer(-3).difference(city).intersection(sbox(-60,120,300,440))
lay(YDS,("#6a4a40","#77544a","#845e52"),herring(1.5,60),rim="#33291f")
lay(city,CBA,fans(1.9,95),rim="#3d3632")
G(MAIN.buffer(3.0).intersection(city.buffer(-2)),CBB,herring(.95,90),rim="#4a413b",shadow=.05); G(WST.buffer(2.8).intersection(city.buffer(-2)).difference(MAIN.buffer(3.2)),CBB,herring(.95,90),rim="#4a413b",shadow=.05)
for _ in range(900):   # soot, patches and single new stones
    x,y=QR.uniform(0,176),QR.uniform(146,440)
    if city.contains(Point(x,y)): g.tint(ell(x,y,QR.uniform(.5,2.6),QR.uniform(.4,1.5),QR.uniform(0,90)).intersection(city),QR.choice(("#2f2a28","#a3968a","#4a403a","#8a5a44")),QR.uniform(.15,.4),.5)
# the neighbors' light stone runs in at both ends and breaks up into cobbles and concrete
for z_,lim,ax in ((WST.buffer(5.9).intersection(sbox(-60,290,0,330)),(0,10),0),(MAIN.buffer(6.6).intersection(sbox(-20,577,40,640)),(577,562),1)):
    ENDS=globals().setdefault("ENDS",[]); ENDS.append((z_,lim,ax))
# the main plaza: a big sun of dark stone and brick around the Eternal Furnace
px_,py_=109,225.6
for r_,c_ in ((25,("#7a4a3c","#8a5746")),(22.4,CBA),(15.5,("#4a4340","#59514c")),(13.6,("#8a5746","#9a6450")),(9.6,("#3a3533","#48413d"))): G(ell(px_,py_,r_,r_*.80),c_,radial(px_,py_,[0,r_*.55,r_],44),rim="#2f2926",shadow=.05,edge=.1)
for k in range(16): a=k*.3927; q=(22,17.6)[k%2]; w_=.13; G(PC([(px_+q*math.cos(a),py_+q*.8*math.sin(a)),(px_+13.8*math.cos(a+w_),py_+11*math.sin(a+w_)),(px_+13.8*math.cos(a-w_),py_+11*math.sin(a-w_))]),("#b0703a","#c98a48") if k%2==0 else ("#8a4a3a","#9a5644"),None,rim="#2f2926",shadow=0,edge=.05)
for c_,r_ in (((103,336),8.6),((33,257),6.6),((182,285.6),8.0),((99.4,176),7.6)):
    for q,cs in ((1,("#7a4a3c","#8a5746")),(.82,("#4a4340","#59514c")),(.5,("#8a5746","#9a6450"))): G(ell(*c_,r_*q,r_*q*.84),cs,radial(*c_,[0,r_*q*.5,r_*q],28),rim="#2f2926",shadow=0,edge=.08)
# fire runs under the streets: a glowing line under iron grates on both sides of every main street, and a ring around the plaza
FLOW=[]
def flow(line,w=.62):
    for z in ([line] if line.geom_type=="LineString" else list(line.geoms)):
        if z.geom_type!="LineString" or z.length<3: continue
        c=list(z.coords); g.line(c,"#2a2320",w*1.35); g.line(c,"#b8431a",w*.62); g.line(c,"#f08a35",w*.24); FLOW.append(z)
cin=city.buffer(-1.1).difference(sbox(-60,290,9,330)); _off=lambda l,d:l.parallel_offset(abs(d),"left" if d>0 else "right"); _x=U([PLZ.buffer(-1),XSQ.buffer(-3)])
for l_,d_ in ((MAIN,4.6),(MAIN,-4.6),(WST,4.4),(WST,-4.4)): flow(_off(l_,d_).intersection(cin).difference(_x).difference(MAIN.buffer(4.2) if l_ is WST else WST.buffer(4.0)))
flow(LineString(list(ell(px_,py_,28.5,22.6).exterior.coords)))
# ── Ignition Labs: wet concrete slabs with old yellow markings, and gray gravel under the coaster
LPAD=U([sbox(37,537,108,556),sbox(-2,441,14,464),sbox(16,434,60,464),sbox(20,534,40,552),sbox(30,556,120,569)]).buffer(2).buffer(-2).difference(U([city,labs.buffer(.4),XYD]))
lay(LPAD,("#6c7072","#7a7e80","#888c8e"),grid(5.2,70),rim="#3f4448")
CON=("#8b8e8f","#9b9e9f","#abaeae"); lay(labs,CON,grid(4.2,48),rim="#4a4e52")
for _ in range(260):
    x,y=QR.uniform(-6,130),QR.uniform(434,598)
    if labs.contains(Point(x,y)): g.tint(ell(x,y,QR.uniform(.8,3.4),QR.uniform(.5,1.8),QR.uniform(0,90)).intersection(labs),QR.choice(("#5a5d5f","#6f5a4a","#c2c5c4","#3f4244")),QR.uniform(.15,.4),.7)
for (gx_,gy_),d_ in ((GATEL,-5.4),(GATEC,6.4),(GATEL,5.4)):
    X_,Y_=MAIN.interpolate(MAIN.project(Point(gx_,gy_))+d_).coords[0]; q0,q1=MAIN.interpolate(MAIN.project(Point(gx_,gy_))+d_-1).coords[0],MAIN.interpolate(MAIN.project(Point(gx_,gy_))+d_+1).coords[0]; l=math.dist(q0,q1); ux_,uy_=(q1[0]-q0[0])/l,(q1[1]-q0[1])/l
    for k in range(-6,7): c_=[(X_-uy_*(k+q)*.98+ux_*w_,Y_+ux_*(k+q)*.98+uy_*w_) for q,w_ in ((0,-.7),(.5,-.7),(1.1,.7),(.6,.7))]; G(PC(c_).intersection(labs.buffer(-.4)),("#d9a83a","#e6b94a"),None,rim=None,shadow=0,edge=0)
for z_,lim,ax in ENDS:
    lay(z_.intersection(paths),("#cdbfa6","#d9ccb5","#e4d9c5"),flag(2.6),rim="#a08a6c")
    for _ in range(260):
        t=QR.random()**1.5; v=lim[0]+(lim[1]-lim[0])*t; x,y=(v,QR.uniform(304,320)) if ax==0 else (QR.uniform(0,18),v)
        if paths.buffer(-.8).contains(Point(x,y)): G(aff.rotate(sbox(x-QR.uniform(.4,1.1),y-QR.uniform(.3,.7),x+QR.uniform(.4,1.1),y+QR.uniform(.3,.7)),QR.uniform(-8,8)),(QR.choice(("#cdbfa6","#d9ccb5","#b3a68f")),)*2,None,rim="#6b5f50",shadow=.05,edge=.1)
lay(XYD,("#77797a","#868889","#979a9a"),None,rim="#4a4e52")
for _ in range(1500):
    x,y=QR.uniform(104,232),QR.uniform(452,549)
    if XYD.contains(Point(x,y)): G(ell(x,y,QR.uniform(.1,.32),QR.uniform(.08,.24),QR.uniform(0,90)),(QR.choice(("#5f6162","#a9acab","#6a5a4e","#8f9291")),)*2,None,(4,2),rim=None,edge=.05,shadow=.12)
for _ in range(34):   # scorch marks from the tests
    x,y=QR.uniform(112,226),QR.uniform(458,544); r_=QR.uniform(2,5.4)
    if XYD.buffer(-3).contains(Point(x,y)): g.tint(ell(x,y,r_,r_*.7,QR.uniform(0,90)),"#1f1c1b",.55,1.4); g.tint(ell(x,y,r_*.4,r_*.28),"#c2561f",.4,.7)
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
water=U([SEA])
exec(open("common_terrain.py").read()); solid=[]; TRACKW=[]
exec(compile(open("f_kit.py").read(),"f_kit.py","exec"))
for nm_ in MODS:
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"f_{nm_}.py").read(),f"f_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("f_plants.py").read(),"f_plants.py","exec"))
exec(open("common_render.py").read())
