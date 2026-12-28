"""Element Water. The plan is water_plan.py; each land is its own file (w_rock, w_pirate, w_desert, w_copper, w_abyss, w_signs, w_plants)."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from water_plan import *; from paint2 import Ground
from mathutils import noise as mno
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "w1"; GN="gw"; PLAT=[]; MODS=("rock","desert","pirate","copper","abyss","signs"); ONLY=os.environ.get("ONLY",",".join(MODS)).split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=47); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
_s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])   # stone, fans, rounds and herringbone, the same as in Element Earth
GRA=("#cfc3ae","#ddd2bf","#e9dfce"); GRB=("#bdab90","#cbba9f","#d8c9b0")
# ── what the ground is made of: jungle floor, then sand that fades into it around the canyon, soot by the factories, moss by the station
G(W0.buffer(-1),("#33682c","#437a35","#588f41"),(16,5),edge=0,shadow=0)
for q_,c_,o_,b_ in ((canyon.buffer(9).union(desert.buffer(9)).union(POOL.buffer(15)),"#cf9c5a",1.0,3.2),(sbox(286,262,506,498).buffer(-14),"#6f7048",.45,12),(pirate.buffer(9),"#b28b54",.55,4),(LG.buffer(17),"#6f8a4a",.35,5),(sbox(240,0,520,232),"#2f7a5c",.35,16)): g.tint(q_.intersection(W0.buffer(-20)),c_,o_,b_)
dz_=U([canyon.buffer(8),desert.buffer(8),POOL.buffer(13)]); Qs=random.Random(3)
for _ in range(1500):   # the sand is never one flat color
    x0,y0,x1,y1=dz_.bounds; x,y=Qs.uniform(x0,x1),Qs.uniform(y0,y1)
    if dz_.contains(Point(x,y)): g.tint(ell(x,y,Qs.uniform(.6,3),Qs.uniform(.4,1.6),Qs.uniform(0,90)),Qs.choice(("#b57f42","#e0b878","#a86f3a","#d9ae6a")),.5,.5)
# ── water: the resort's lagoon at the back keeps its blue. The park's own lagoon is dark and natural
g.water(SEA); g.water(LG,wall="#5b5038",wallh=1.4,cols=("#6f8f74","#3f736c","#235760","#143f4d"),deep=17,sand=False); g.water(POOL,wall="#7a5030",wallh=1.2,cols=("#4a8a88","#2f7078","#1f5a66"),deep=9,sand=False)
# ── paths
SND=("#c3a878","#d2b98a","#e0ca9f"); DEKC=("#8f6a44","#a37b52","#b68e63")
lay(prom,SND,flag(2.6),rim="#8f7650"); lay(fire,GRA,flag(3.0),rim="#a08a6c"); q_=ent.intersection(sbox(100,482,230,560)); lay(q_,GRA,flag(3.0),rim=None)
for r_,c_ in ((6.0,"#a98a5c"),): [g.line(list(l.coords),c_,.3) for l in getattr(LG.buffer(12.2).boundary.intersection(prom.buffer(-.4)),"geoms",[]) if l.length>4]
G(ell(165,450.5,17,11.6),("#b3905c","#c4a26c"),radial(165,450.5,[3,6,9,12,17],30),rim="#7a5f3a",shadow=0); G(ell(165,450.5,13.6,9.2),("#9a7a4c","#ab8a58"),None,rim="#d8c394",shadow=0); G(ell(165,450.5,12.6,8.4),("#b3905c","#c4a26c"),radial(165,450.5,[4,8,12],24),rim=None,shadow=0)
for k in range(8): a=k*.7854; q=11.6 if k%2==0 else 7.6; f_=[(165+q*math.cos(a),450.5+q*.67*math.sin(a)),(165+2.6*math.cos(a+.7854),450.5+1.8*math.sin(a+.7854)),(165,450.5),(165+2.6*math.cos(a-.7854),450.5+1.8*math.sin(a-.7854))]; G(PC(f_).buffer(0),(("#7d2f28","#8c3a30") if k%2==0 else ("#2f5f74","#3a6d82")),None,rim="#e6d3a2",shadow=0,edge=.05)
G(ell(165,450.5,4.4,3.3),("#22323a","#2f424c"),None,rim="#d8b45c",shadow=0)
lay(pirate,("#a47c4c","#b88f5c","#c9a26e"),None,rim="#6f5232"); lay(desert,("#c28849","#d49b5a","#e2af70"),None,rim="#99643a")
QR=random.Random(12)
for q_,cs in ((pirate,("#8a6438","#d0aa78","#7a5630")),(desert,("#ad7238","#ecc08a","#9a6230"))):   # foot-worn dirt, pebbles and plank ends
    x0,y0,x1,y1=q_.bounds
    for _ in range(1500):
        x,y=QR.uniform(x0,x1),QR.uniform(y0,y1)
        if q_.contains(Point(x,y)): G(ell(x,y,QR.uniform(.15,.5),QR.uniform(.12,.32),QR.uniform(0,90)).intersection(q_),(QR.choice(cs),)*2,None,(4,2),rim=None,edge=.05,shadow=.1)
cx_,cy_,ca_,cb_=COURT   # a compass laid into the planks in front of the ride
G(ell(cx_,cy_+1,12.4,9.4),("#8a6440","#99734c"),radial(cx_,cy_+1,[3,6,9,12.4],32),rim="#4f3a24",shadow=.1); G(ell(cx_,cy_+1,10.2,7.7),("#c9ac78","#d6bb88"),None,rim="#4f3a24",shadow=0)
for k in range(16):
    a=k*.3927; q=(9.6,4.6,6.6,4.6)[k%4]; w_=.5; f_=[(cx_+q*math.cos(a),cy_+1+q*.76*math.sin(a)),(cx_+2.2*math.cos(a+w_),cy_+1+1.7*math.sin(a+w_)),(cx_,cy_+1),(cx_+2.2*math.cos(a-w_),cy_+1+1.7*math.sin(a-w_))]; G(PC(f_).buffer(0),(("#8c2f28","#9b3a31") if k%4==0 else ("#3a2c22","#4a392c") if k%2==0 else ("#a5834f","#b08f5a")),None,rim=None,shadow=0,edge=.05)
COBB=("#8b8076","#9c9085","#ada196"); lay(copper,("#a89a80","#b9ab91","#c9bca3"),fans(2.2,60),rim="#5b4a40"); lay(TERR.intersection(copper),("#94614e","#a6705b"),herring(.8,55),rim="#4a3a34")
for r_,c_ in ((26,("#7d5244","#8d6252")),(22.6,("#a89a80","#c0b298")),(19.4,("#7d5244","#8d6252")),(16.4,("#8d8378","#a0958a")),(13.6,("#2f3338","#3d4248")),(12.0,("#6a6c70","#7e8084"))): G(ell(*TT,r_,r_*.86),c_,herring(.9,60) if r_<13 else radial(*TT,[0,r_*.5,r_],40),rim="#4a3a34",shadow=.1,edge=.1)
ABY=("#a5b4c2","#b7c4d0","#c9d4dd"); lay(abyss,ABY,grid(3.0,34),rim="#f2f7fa")
for z_ in polys(abyss):   # thin lines of blue light set into the floor, one meter in from every edge
    for q_ in polys(z_.buffer(-1.25)): [g.line(list(c.coords),"#27c4ea",.34) for c in [q_.exterior]+list(q_.interiors) if c.length>14]
G(U([z for z in BRG]),("#97a6b4","#a9b7c4"),grid(1.5,40),rim="#f2f7fa",shadow=0); G(hring.buffer(-1.6),("#97a6b4","#a9b7c4"),radial(*HYD,[40,44,48,52,56,60],72),rim=None,shadow=0,edge=0)
def basin(q,cols=("#3aa9c4","#1f7f9f","#175f7f"),rim="#f2f7fa",glow="#27c4ea"): G(q.buffer(.9),(rim,)*2,None,edge=.15,shadow=.3); G(q,cols,None,(6,2),rim=None,edge=.35,shadow=0); g.wet[:]=np.where(g.mask(q)>127,255,g.wet); [g.line(list(z.buffer(1.7).exterior.coords),glow,.3) for z in polys(q)] if glow else None
for q_ in ((254,97,8.5,5.0),(344,14,5.2,4.4),(392,195.5,6.4,3.8),(498,176.5,6,2.4),(LOBBY[0],LOBBY[1]+11.4,9,4.0),(160.5,90.5,3.4,5.0),(226,96,4.6,3.4)): basin(ell(*q_))
G(ell(262,150,18,18.8),("#2f7a45","#3f8f50"),(12,4),edge=.2,shadow=0)
for q_ in (ell(262,150,8.6,8.8),ell(251.6,141,3.4,3.4),ell(272.6,141,3.4,3.4),ell(250.6,158.4,3.4,3.4),ell(273.4,158.4,3.4,3.4)): basin(q_)
for a_,c_ in (((251.6,141),(262,150)),((272.6,141),(262,150)),((250.6,158.4),(262,150)),((273.4,158.4),(262,150))): basin(LineString([a_,c_]).buffer(.9),glow=None)
# the survey ship's pad, with flower beds in rings all the way around it
PDX,PDY=PAD; bed=ell(PDX,PDY,25.5,21.6).difference(ell(PDX,PDY,17.6,15.4)).difference(abyss.buffer(.2)); G(bed,("#2f7a45","#4a9a55"),(8,3),edge=.15,shadow=.2)
G(ell(PDX,PDY,16.4,14.3),("#4a5866","#5a6977"),radial(PDX,PDY,[5,9,13,16.4],24),rim="#27c4ea",shadow=0)
for r_ in (14.2,9.0): g.line([(PDX+r_*math.cos(a),PDY+r_*.875*math.sin(a)) for a in np.linspace(0,6.2832,80)],"#ffb14a" if r_>12 else "#e9f3f7",.5)
# boats' channel, the raft river and the open stretch of rapids at the bottom of the canyon
CH1=("#58b9c0","#2f97a8","#1d7488"); CH2=("#7fdcd8","#3fbcc4","#1f94a8")
def chan(l,w,cols,rim): q=l.buffer(w/2+.7); G(q,(rim,)*2,None,edge=.2,shadow=.35); q=l.buffer(w/2); G(q,cols,None,(6,2),rim=None,edge=.35,shadow=0); g.wet[:]=np.where(g.mask(q)>127,255,g.wet)
def froth(l,w,n,lo=.3,hi=1.1):
    for _ in range(int(l.length*n)):
        t=QR.uniform(0,l.length); a,c=l.interpolate(t),l.interpolate(min(l.length,t+.6)); dx,dy=c.x-a.x,c.y-a.y; d=math.hypot(dx,dy) or 1; o=QR.uniform(-.42,.42)*w; L_=QR.uniform(lo,hi)*1.6; x,y=a.x-dy/d*o,a.y+dx/d*o; g.line([(x,y),(x+dx/d*L_,y+dy/d*L_)],"#e9fbfa",QR.uniform(.14,.34))
for x_,y_,a_,s_ in ((172,361.6,.35,1.0),(170.4,353.4,1.4,1.25)):   # churned up water where the boats land
    for _ in range(150): t=a_+QR.gauss(0,.62); r0=QR.uniform(.5,8.5)*s_; L_=QR.uniform(.5,1.7); g.line([(x_+r0*math.cos(t),y_+r0*math.sin(t)),(x_+(r0+L_)*math.cos(t+.1),y_+(r0+L_)*math.sin(t+.1))],"#d9f0f1" if QR.random()<.7 else "#a9d6da",QR.uniform(.16,.5))
for x_,y_,r_ in [(q[0],q[1],3.4 if q[3]=="c" else 1.9 if q[3]=="r" else 1.35) for q in FNTS]:
    for k in range(int(r_*26)): t=QR.uniform(0,6.28); r0=r_*math.sqrt(QR.uniform(.1,1.5)); g.line([(x_+r0*math.cos(t),y_+r0*math.sin(t)*.9),(x_+r0*math.cos(t+.2),y_+r0*math.sin(t+.2)*.9)],"#cfe9ea",QR.uniform(.14,.34))
chan(FLUME,5.6,("#3f7f80","#2c6870","#1d5360"),"#5d4228"); froth(FLUME,5,1.0)
RIVER=LineString([(166+27*s_,248) if False else (166+x_,262+y_) for x_,y_ in curve([(-29,-14),(-25,2),(-12,15.4),(10,15.4),(24,4),(29,-14)],False,12)]); chan(RIVER,6.4,CH2,"#6f4a2c"); froth(RIVER,5.6,2.2); chan(RAPIDS,8.4,CH2,"#94552f"); froth(RAPIDS,7.6,5.0,.4,1.6)
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
water_=water; water=U([water_])
exec(open("common_terrain.py").read()); solid=[]; TRACKW=[]
def flatlagoon(H): return H
for nm_ in MODS:
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"w_{nm_}.py").read(),f"w_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("w_plants.py").read(),"w_plants.py","exec"))
exec(open("common_render.py").read())
