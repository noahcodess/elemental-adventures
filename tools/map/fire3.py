"""Element Fire. The plan is fire_plan.py; f_city (streets and shops), f_hotel, f_rides (bank, Phoenix, theater, station hall), f_labs (Ignition Labs), f_plants."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from fire_plan import *; from paint2 import Ground
from mathutils import noise as mno
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "f1"; GN="gf"; PLAT=[]; MODS=("city","hotel","rides","dock","labs","spin"); ONLY=os.environ.get("ONLY",",".join(MODS)).split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=53); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
_s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])
G(W0.buffer(-1),("#33682c","#437a35","#588f41"),(16,5),edge=0,shadow=0)
for q_,c_,o_,b_ in ((U([city.buffer(6),sbox(50,150,176,430)]),"#54503a",.6,9),(U([ZONE,HILLZ]).buffer(4),"#4a4a44",.7,6)): g.tint(q_.intersection(W0.buffer(-20)),c_,o_,b_)
g.water(SEA)
# ── old setts, dark and uneven, with soot in the joints
QR=random.Random(12); CBA=("#6f665f","#80766d","#93887d"); CBB=("#5f5751","#6e655e","#7e746b")
YDS=U([city.difference(DOCKW.buffer(7)).buffer(7).buffer(-6),sbox(4,290,96,312),sbox(52,150,100,212),sbox(50,240,102,272),sbox(8,322,97,362),sbox(118,262,156,303),ell(PLX,PLY,50,42).intersection(sbox(100,150,172,250)),sbox(116,398,132,434),sbox(3,238,24,274),ell(46,152,28,17),sbox(58,80,168,118),sbox(140,232,184,262)]).buffer(3).buffer(-3).difference(U([city,SEA.buffer(3)])).intersection(sbox(-4,60,300,434))
lay(YDS,("#6a4a40","#77544a","#845e52"),herring(1.5,60),rim="#33291f")
lay(city,CBA,fans(1.9,95),rim="#3d3632")
G(MAIN.buffer(3.0).intersection(city.buffer(-2)),CBB,herring(.95,90),rim="#4a413b",shadow=.05); G(WST.buffer(2.8).intersection(city.buffer(-2)).difference(MAIN.buffer(3.2)),CBB,herring(.95,90),rim="#4a413b",shadow=.05)
for _ in range(900):   # soot, patches and single new stones
    x,y=QR.uniform(0,176),QR.uniform(110,436)
    if city.contains(Point(x,y)): g.tint(ell(x,y,QR.uniform(.5,2.6),QR.uniform(.4,1.5),QR.uniform(0,90)).intersection(city),QR.choice(("#2f2a28","#a3968a","#4a403a","#8a5a44")),QR.uniform(.15,.4),.5)
# the main plaza: a big sun of dark stone and brick around the Eternal Furnace
px_,py_=109,225.6
for r_,c_ in ((25,("#7a4a3c","#8a5746")),(22.4,CBA),(15.5,("#4a4340","#59514c")),(13.6,("#8a5746","#9a6450")),(9.6,("#3a3533","#48413d"))): G(ell(px_,py_,r_,r_*.80),c_,radial(px_,py_,[0,r_*.55,r_],44),rim="#2f2926",shadow=.05,edge=.1)
for k in range(16): a=k*.3927; q=(22,17.6)[k%2]; w_=.13; G(PC([(px_+q*math.cos(a),py_+q*.8*math.sin(a)),(px_+13.8*math.cos(a+w_),py_+11*math.sin(a+w_)),(px_+13.8*math.cos(a-w_),py_+11*math.sin(a-w_))]),("#b0703a","#c98a48") if k%2==0 else ("#8a4a3a","#9a5644"),None,rim="#2f2926",shadow=0,edge=.05)
for c_,r_ in (((103,336),8.6),((33,257),6.6),((118,126),6.4),((129,263.6),5.0)):
    for q,cs in ((1,("#7a4a3c","#8a5746")),(.82,("#4a4340","#59514c")),(.5,("#8a5746","#9a6450"))): G(ell(*c_,r_*q,r_*q*.84),cs,radial(*c_,[0,r_*q*.5,r_*q],28),rim="#2f2926",shadow=0,edge=.08)
# fire runs under the streets: a glowing line under iron grates on both sides of every main street, and a ring around the plaza
FLOW=[]
def flow(line,w=.62):
    for z in ([line] if line.geom_type=="LineString" else list(line.geoms)):
        if z.geom_type!="LineString" or z.length<3: continue
        c=list(z.coords); g.line(c,"#2a2320",w*1.35); g.line(c,"#b8431a",w*.62); g.line(c,"#f08a35",w*.24); FLOW.append(z)
cin=city.buffer(-1.1).difference(U([sbox(-60,290,12,330),DOCKW.buffer(8),sbox(46.4,316,61.2,330)])); _off=lambda l,d:l.parallel_offset(abs(d),"left" if d>0 else "right"); _x=U([PLZ.buffer(-1),XSQ.buffer(-3)])
for l_,d_ in ((MAIN,4.6),(MAIN,-4.6),(WST,4.4),(WST,-4.4)): flow(_off(l_,d_).intersection(cin).difference(_x).difference(MAIN.buffer(4.2) if l_ is WST else WST.buffer(4.0)))
flow(LineString(list(ell(px_,py_,28.5,22.6).exterior.coords)))
# ── the light stone of the neighbors: up the widened walkway from Element Earth, and around the ring
CRM=("#cdbfa6","#d9ccb5","#e4d9c5")
lay(approach,CRM,flag(3.0),rim="#a08a6c"); lay(RGW,CRM,flag(2.6),rim="#a08a6c")
for r_,c_ in ((17.6,("#8f8a84","#a39c93")),(15.6,CRM),(9.6,("#8f8a84","#a39c93"))): G(ell(RX,RY,r_,r_*.93).difference(ISL),c_,radial(RX,RY,[0,r_*.6,r_],40),rim="#6f675e",shadow=.05,edge=.1)
for k_,c_ in ((0,"#e2571c"),(1,"#1f8fb8")):   # a thin line of fire around the Element Fire half, a line of water around the other half
    for r_ in (17.6,9.6): P_=[(RX+r_*math.cos(t),RY+r_*.93*math.sin(t)) for t in np.linspace(math.pi*k_+.06,math.pi*(k_+1)-.06,60)]; g.line(P_,"#3b3632",.9); g.line(P_,c_,.52); g.line(P_,"#ffc04a" if k_==0 else "#8fe3f5",.18)
g.line([(-82,317.4),(-49,317.4)],"#1f8fb8",.4); g.line([(-9,319),(9,319.4)],"#e2571c",.4)
# ── the boat station: old planks and brick
lay(DCK.intersection(sbox(0,49,400,120)),CBA,fans(1.9,95),rim="#3d3632"); lay(DCK.intersection(sbox(0,-60,400,49.4)),("#6b5648","#7a6353","#8a7160"),herring(1.7,70),rim="#3a2d25")
# ── Ignition Labs: poured concrete with channels of colored fire, burned coal ground around the coaster
CON=("#7d8285","#8d9295","#9ea3a5"); lay(labs,CON,grid(4.2,48),rim="#3f4448")
for _ in range(320):
    x,y=QR.uniform(-26,170),QR.uniform(434,575)
    if labs.contains(Point(x,y)): g.tint(ell(x,y,QR.uniform(.8,3.4),QR.uniform(.5,1.8),QR.uniform(0,90)).intersection(labs),QR.choice(("#50555a","#5f554e","#b9bdbd","#3a3f44")),QR.uniform(.15,.4),.7)
FCOL=("#e2571c","#f0b23a","#3fae5a","#2f9fd8","#7a5be0","#d8468f"); gx_,gy_=PLZL.centroid.x,PLZL.centroid.y
for r_,c_ in ((21,("#5b6165","#686e72")),(19.4,CON),(12.4,("#4a5055","#565c61")),(10.6,("#6b7175","#787e82"))): G(ell(gx_,gy_,r_,r_*.70),c_,radial(gx_,gy_,[0,r_*.5,r_],36),rim="#2f3438",shadow=.05,edge=.1)
for i in range(6):   # six channels run out from the burners, one for every color of fire they've made here
    a=math.radians(60*i+30); q=[(gx_+r*math.cos(a),gy_+r*.7*math.sin(a)) for r in (8.6,19.2)]; g.line(q,"#262a2e",1.1); g.line(q,FCOL[i],.62); g.line(q,"#fff3d0",.16)
    P_=[(gx_+20.2*math.cos(a+t),gy_+20.2*.7*math.sin(a+t)) for t in np.linspace(-.46,.46,14)]; g.line(P_,"#262a2e",.9); g.line(P_,FCOL[i],.46)
for l_,c_ in ((_off(LNE,5.5),"#2f9fd8"),(_off(LNE,-5.5),"#e2571c"),(_off(EST,4.6),"#3fae5a"),(_off(EST,-4.6),"#7a5be0")):
    for z in [l_.intersection(labs.buffer(-1)).difference(U([ell(gx_,gy_,23,17),RAV.buffer(3)]))]:
        for z in getattr(z,"geoms",[z]):
            if z.geom_type=="LineString" and z.length>3: g.line(list(z.coords),"#262a2e",.8); g.line(list(z.coords),c_,.4)
COAL=("#33353a","#3f4147","#4b4d53")
for q_ in (ZONE,HILLZ): lay(q_.difference(labs),COAL,None,rim=None)
lay(RAV.buffer(1.2),("#26282c","#303237","#3a3c41"),None,rim=None); lay(QUE.difference(labs),CON,grid(2.4,40),rim="#3f4448")
for q_,n_ in ((ZONE,2600),(HILLZ,700),(RAV,700)):
    bx=q_.bounds
    for _ in range(n_):
        x,y=QR.uniform(bx[0],bx[2]),QR.uniform(bx[1],bx[3])
        if q_.contains(Point(x,y)) and not labs.contains(Point(x,y)): G(ell(x,y,QR.uniform(.2,.9),QR.uniform(.15,.6),QR.uniform(0,90)),(QR.choice(("#1f2125","#55575e","#2b2d31","#6a6c73")),)*2,None,(4,2),rim=None,edge=.05,shadow=.15)
    for _ in range(n_//45):   # coal that is still burning
        x,y=QR.uniform(bx[0],bx[2]),QR.uniform(bx[1],bx[3])
        if q_.buffer(-2).contains(Point(x,y)) and not labs.buffer(1).contains(Point(x,y)): g.tint(ell(x,y,QR.uniform(1.4,3.6),QR.uniform(.8,2),QR.uniform(0,90)),"#c2471a",.55,1.0); g.tint(ell(x,y,QR.uniform(.5,1.2),QR.uniform(.4,.8)),"#ffb545",.6,.5)
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
water=U([SEA])
DIP=[(RAV,5.4,2.4)]; exec(open("common_terrain.py").read().replace("dw=cv2.distance","for p_,d_,e_ in DIP: Hm=np.minimum(Hm,-d_*np.clip(cv2.distanceTransform(ras(p_),cv2.DIST_L2,5)/q/e_,0,1)) if (Hm.min()>=0 or 1) else Hm\ndw=cv2.distance",1)); solid=[]; TRACKW=[]
exec(compile(open("f_kit.py").read(),"f_kit.py","exec"))
for nm_ in MODS:
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"f_{nm_}.py").read(),f"f_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("f_plants.py").read(),"f_plants.py","exec"))
exec(open("common_render.py").read())
