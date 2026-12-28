"""The two walkways out of the back of Element Earth: straight promenades with a round garden in the middle, benches, lamps and winding ribbons of flowers.
SIDE=w goes to Element Water (a little brook runs through the flowers), SIDE=e to Element Fire (a line of low fire does). Resort meters: x right, y down.   python3 prom.py <spp> <out>"""
import sys, re, time, os, cv2, json, math, random, numpy as np
from shapely.prepared import prep
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely import affinity as aff
import types; _fp=__import__("fire_plan"); U,sc,cv,PC,ell=(getattr(_fp,k) for k in ("U","sc","cv","PC","ell"))
SIDE=os.environ.get("SIDE","w"); WAT=SIDE=="w"
CX,Y1=(553.5,512) if WAT else (928.5,514); HW=7.8; VIEW=(505,462,607,634) if WAT else (878,474,980,634); G0=(VIEW[0]-24,VIEW[1]-18,VIEW[2]+24,VIEW[3]+22)
TOP=ell(550.5,493.5,16.5,10) if WAT else ell(928.5,496.5,16.5,10); MID=ell(CX,549,12 if WAT else 13,11.4); PB=ell(560,602,13.6,13) if WAT else ell(914,601,14.2,13)
walk=U([sbox(CX-HW,492,CX+HW,588),U([Point(CX,588).buffer(HW),Point(PB.centroid.x,PB.centroid.y).buffer(11)]).convex_hull])
NK=[(s,y) for s in (-1,1) for y in (525.5,571.5 if s>0 or not WAT else 566,583 if s>0 else 0) if y]; NOOK=[ell(CX+s*(HW+.5),y,3.1,2.5) for s,y in NK]
main=U([TOP,walk,MID,PB]).buffer(5).buffer(-8).buffer(3); path=U([main]+NOOK).buffer(1.2).buffer(-1.2)
# old paving that carries on around it
if WAT: OLDP=U([PC([(511,455),(580,455),(580,479),(560,487.5),(552.2,496),(533.8,496),(527,487.5),(513,482)]),PC([(505,587),(545,587),(575,592),(583,634),(562,634),(556,612),(505,612)])])
else: OLDP=U([PC([(896,460),(965,460),(965,479),(945,487.5),(937.2,496),(918.8,496),(912,487.5),(898,482)]),PC([(878,604),(900,604),(907,634),(889,634),(889,618),(878,617)])])
paths=U([path,OLDP])
if WAT: CORE=U([PC([(538.4,506),(568,502),(571,530),(575,560),(578,592),(571,597),(571,608),(562,616),(549,612),(545.8,603),(545.8,590),(548.4,582),(548.4,572),(546,571),(538.4,562),(538.4,524),(533,520),(531,507)]),TOP.buffer(.8),path.buffer(.3)]); KEEPB=[sbox(500,525,537.4,590),sbox(500,571,545.9,592),PC([(574.4,597),(607,597),(607,634),(500,634),(500,617.5),(560,617.5),(574.4,612)]),sbox(500,455,607,480)]
else: CORE=U([PC([(909,500),(948,500),(949,560),(945,588),(930,603),(926,615),(902,615),(899.6,603),(899.6,592),(896,588),(905,540)]),TOP.buffer(.8),path.buffer(.3)]); KEEPB=[PC([(870,590),(888,590),(898.6,597),(898.6,634),(870,634)]),sbox(870,616.5,990,634),sbox(870,455,990,480)]
if len(sys.argv)<2: json.dump({"core":[[list(z.exterior.coords)] for z in getattr(CORE,"geoms",[CORE])],"keep":[list(z.exterior.coords) for z in KEEPB]},open(f"out/prom{SIDE}.json","w")); print("plan",SIDE); sys.exit()
SPP=int(sys.argv[1]); OUT=sys.argv[2]; VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; PX=round(VW*3000/464); GN="gp"+SIDE; PLAT=[]; R=random.Random(9); K=9.0
from ekit import *; from paint2 import Ground
W0=sbox(*G0); g=Ground(*G0,k=K,seed=53); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read()); _s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])
G(W0.buffer(-1),("#35692c","#457c35","#5a9141"),(16,5),edge=0,shadow=0)
CRM=("#cdbfa6","#d9ccb5","#e4d9c5"); DKB=(("#5f7f92","#6f90a3","#82a3b4") if WAT else ("#4d4744","#5b5450","#6a625d")); LTB=(("#b9d3da","#cbe0e5") if WAT else ("#c08a5c","#d09c6c")); RM="#4a6474" if WAT else "#352f2c"
# lawn strip in front of the flowers
G(path.buffer(9.5).buffer(3).buffer(-3).difference(paths).intersection(sbox(0,500,2000,596)),("#5f9a3c","#74ad4a","#8bc05a"),(6,3),edge=.05,shadow=.1)
lay(OLDP,CRM,flag(3.0),rim="#a08a6c"); lay(path,CRM,flag(2.2),rim="#8d7a5f")
G(path.buffer(-.4).difference(path.buffer(-1.05)),DKB,None,rim=RM,shadow=0,edge=.08); G(path.buffer(-1.45).difference(path.buffer(-1.7)),LTB,None,rim=RM,shadow=0,edge=.05)
for y in np.arange(506,590,10.6):   # a stone band across, wherever two lamps stand
    if not (536<y<562): G(sbox(CX-HW+1.45,y-.5,CX+HW-1.45,y+.5),LTB,grid(1.0,44),rim=RM,shadow=0,edge=.06)
def medal(c,rx,ry,qs):
    for q,cols in qs: G(ell(*c,rx*q,ry*q),cols,radial(*c,[0,rx*q*.5,rx*q],34),rim=RM,shadow=.03,edge=.08)
MC,PC_,TC=(CX,549),(PB.centroid.x,PB.centroid.y),(TOP.centroid.x,TOP.centroid.y)
medal(MC,8.4,7.4,((1,DKB),(.955,CRM),(.86,LTB),(.835,CRM))); medal(PC_,10.2,9.6,((1,DKB),(.96,CRM),(.44,LTB),(.40,CRM))); medal(TC,10.8,6.3,((1,DKB),(.96,CRM),(.40,LTB),(.35,CRM)))
for c,rx,ry in ((PC_,9.4,8.8),(TC,10,5.8)):   # a slim compass star in the stone
    for k in range(8):
        a=k*.7854; q=.93 if k%2==0 else .74; w_=.075 if k%2==0 else .06
        for sg,cc in ((1,LTB),(-1,DKB)): G(PC([(c[0]+rx*q*math.cos(a),c[1]+ry*q*math.sin(a)),(c[0]+rx*.45*math.cos(a+sg*w_*2),c[1]+ry*.45*math.sin(a+sg*w_*2)),(c[0]+rx*.45*math.cos(a),c[1]+ry*.45*math.sin(a))]),cc,None,rim=RM,shadow=0,edge=.04)
# ── the ribbons. d is how far from the edge of the walkway, and it wanders as you walk
def edge(s,y): return CX+s*(HW+(4.6 if WAT else 5.6)*math.exp(-((y-549)/8.6)**2)*(1 if s>0 or not WAT else .86))
def red(s,y):   # the real edge, for the lamps
    q=main.intersection(LineString([(CX,y),(CX+s*40,y)])); return q.bounds[2] if s>0 else q.bounds[0]
ph=lambda s:0.0 if s>0 else 2.1; NAR=lambda s:WAT and s<0
dA=lambda s,y:1.3+.85*math.sin(y/5.6+ph(s)); wA=lambda s,y:1.9+.7*math.sin(y/4.3+1.3+ph(s)); dR=lambda s,y:5.35+(1.0 if NAR(s) else 1.75)*math.sin(y/6.3+.6+ph(s)); wB=lambda s,y:2.1+.8*math.sin(y/5.2+2.2+ph(s)); dF=lambda s,y:(7.0 if NAR(s) else 13.2)+(.5 if NAR(s) else 1.8)*math.sin(y/7.7+1+ph(s))
YT,YB=503,586
RILL=[np.array([(edge(s,y)+s*dR(s,y),y) for y in np.arange(YT+1,(569 if NAR(s) else 590 if WAT else 584),.7)]) for s in (-1,1)]
blob=lambda q,w,sd:U([Point(x,y).buffer(w*(1+.30*math.sin(y*.9+sd)+.14*math.sin(y*2.3+sd))) for x,y in q]).buffer(.2).buffer(-.2)
for i,q in enumerate(RILL):
    if WAT: G(blob(q,1.35,i),("#8a8172","#a39a88"),None,rim="#5f6b4a",shadow=.1); G(blob(q,.98,i),("#175f8d","#2a8bb6","#49abc9"),None,(3,1),rim="#0f4567",shadow=0,edge=.35); [g.line([(x+R.uniform(-.4,.4),y),(x+R.uniform(-.4,.4),y+R.uniform(.5,1.2))],"#a9e4ee",.10) for x,y in q[::2]]
    else: G(blob(q,1.45,i),("#1d1a1a","#312c2b","#453d3a"),None,(2,1),rim="#141212",shadow=.1); g.line([(x+.35*math.sin(y*1.9),y) for x,y in q],"#c2471a",.42); g.line([(x+.35*math.sin(y*1.9),y) for x,y in q],"#ffb545",.16)
g.save("/tmp/"+GN); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
WL=-.6; water=Point(-9999,0).buffer(1); exec(open("common_terrain.py").read()); solid=[]; TRACKW=[]
exec(compile(open("f_kit.py").read(),"f_kit.py","exec")); _l=open("f_labs.py").read(); exec(_l[:_l.index("def ftube(")])
for n_,c_ in dict(cact="#5f8a4a",slat2="#8a8a88").items():
    if n_ not in MATS: M(n_,c_,.85,.2)
_p=open("e_plants.py").read(); exec(_p[:_p.index("# what grows where")]) ; _w2=open("w_plants.py").read()
exec(_w2[:_w2.index("CAC=[")].replace(_w2[_w2.index("_p=open("):_w2.index("FNP=[")],"")); BAN=[banana(i) for i in range(4)]; FRN=[fern(i) for i in range(3)]
M("pv0","#17689a",.4,.08,.4,.1,spec=.6); M("pv1","#5cc6de",.3,.08,.4,.1,spec=.7); M("pvw","#f4f7f6",.5,.08); M("pstn","#8f98a0" if WAT else "#4a4340",.9,.2,.8,.3); M("pstn2","#c9d3d6" if WAT else "#8a7a6c",.9,.2,.8,.3); M("lpole","#34505f" if WAT else "#2a2625",.5,.06,spec=.5); M("orb","#fff3cf",.4,.02,1,0,emit=1.5)
# ── the gate at the top
b=B(CX,Y1); hw=HW+2.6
if WAT:   # two breaking waves hold up the name
    for s in (-1,1):
        b.cyl(1.7,0,1.1,"pstn","pstn2",cx=s*hw,n=12); Z=np.linspace(0,1,14); tube(b,[(s*(hw+.5*math.sin(q*4.4)),0,1+q*7.4) for q in Z],[1.05-.5*q for q in Z],"pv0",10); tube(b,[(s*(hw+.5*math.sin(q*4.4+.5)),-.8+.2*q,1+q*7.2) for q in Z],.24,"pv1",6); tube(b,[(s*(hw-.34+.5*math.sin(q*4.4+1.1)),-.72+.2*q,1.2+q*6.8) for q in Z],.12,"pvw",5)
        a_=np.linspace(0,5.0,18); tube(b,[(s*(hw-.9+(1.35-.2*t)*math.cos(t)*1.0),0,8.7+(1.35-.2*t)*math.sin(t)) for t in a_],[.55-.085*t for t in a_],"pv0",9); tube(b,[(s*(hw-.9+(1.35-.2*t)*math.cos(t)),-.42,8.7+(1.35-.2*t)*math.sin(t)) for t in a_],.13,"pvw",5)
        solid.append(Point(CX+s*hw,Y1).buffer(1.7))
    X_=np.linspace(-hw+.4,hw-.4,40); top=lambda x:8.7+.9*math.cos(x/hw*1.5)
    for i in range(39): x0,x1=X_[i],X_[i+1]; [b.face([(x0,y_,5.3),(x1,y_,5.3),(x1,y_,top(x1)),(x0,y_,top(x0))][::d_],"pv0") for y_,d_ in ((-.45,1),(.45,-1))]; b.face([(x0,-.45,top(x0)),(x1,-.45,top(x1)),(x1,.45,top(x1)),(x0,.45,top(x0))],"pvw")
    tube(b,[(x,-.3,top(x)+.12+.16*math.sin(x*2.2)) for x in X_],.3,"pv1",6); b.box(2*hw-.6,1.0,5.05,5.32,"pv1","pv1"); b.done("gatew"); sgn("ELEMENT WATER",CX,Y1+.66,5.95,2.05,0,"pvw",None,.2)
else:     # the same steel and burners as Ignition Labs, one color of fire on each side
    for s in (-1,1): b.box(2.8,2.8,0,1.6,"pstn","pstn2",cx=s*hw); lattice(b,s*hw,0,2.0,1.6,8.6,t=.8); burner(b,s*hw,0,8.6,.95,None); solid.append(Point(CX+s*hw,Y1).buffer(1.8))
    b.box(2*hw-1.4,.9,5.9,8.7,"pdk","pdk"); [b.box(2*hw-1.2,1.1,z,z+.24,"hzy","hzy") for z in (5.8,8.6)]; [tube(b,[(u,0,8.8),(u*.5,0,9.9),(0,0,10.3)],.12,"pdk",5) for u in (-hw+1.6,hw-1.6)]; b.done("gatee"); sgn("ELEMENT FIRE",CX,Y1+.66,6.35,2.05,0,"orl",None,.2)
# ── lamps with banners, two by two
def lamp(x,y,s):
    b=B(x,y); b.cyl(.42,0,.7,"pstn","pstn2",n=8); b.cyl(.13,.7,5.3,"lpole",n=7); b.box(2.0,.12,4.9,5.03,"lpole","lpole")
    for u in (-.9,.9):
        if WAT: ball(b,u,0,5.42,.36,.36,.38,"orb",9,6); b.cyl(.22,5.0,5.12,"lpole",cx=u,n=8)
        else: b.cyl(.2,4.98,5.6,"gfire","gfire",cx=u,n=6,r1=.36); flame(b,u,0,5.05,.36); b.cyl(.44,5.6,5.9,"lpole",cx=u,n=6,r1=.07)
    u=s*.72; b.box(1.05,.07,2.4,4.6,"pv0" if WAT else "orl","pv0" if WAT else "orl",cx=u); b.box(1.15,.1,4.6,4.72,"lpole","lpole",cx=u)
    if WAT: [tube(b,[(u-.42+.84*t,-.08,z+.12*math.sin(t*9)) for t in np.linspace(0,1,9)],.06,"pvw",4) for z in (3.1,3.5,3.9)]
    else: b.face([(u-.3,-.07,2.8),(u+.3,-.07,2.8),(u+.36,-.07,3.4),(u+.12,-.07,3.8),(u,-.07,4.35),(u-.14,-.07,3.7),(u-.36,-.07,3.35)],"flY" if "flY" in MATS else "hzy")
    b.done("lamp"); solid.append(Point(x,y).buffer(.55))
for y in np.arange(506,584,10.6):
    for s in (-1,1):
        if WAT and s<0 and y>570: continue
        e_=red(s,y); lamp(e_+s*.75,y,s)
[lamp(PC_[0]+q*12.6,PC_[1]+v,(1,-1)[q>0]) for q,v in (((-1,5.6),) if WAT else ((1,6.0),))]
# ── benches in their own little bays, a clipped hedge behind and flowers at both ends
def seat(x,y,yaw,L=2.9):
    b=B(x,y); b.T=move(0,0,0,yaw); [b.box(L,.17,.44,.52,"wood","wood",cy=v) for v in (-.3,-.08,.14)]; [b.box(L,.09,z,z+.17,"wood","wood",cy=.36) for z in (.66,.9,1.13)]; [(b.box(.12,.8,0,.46,"lpole","lpole",cx=q*(L/2-.25)),b.box(.12,.12,.4,1.3,"lpole","lpole",cx=q*(L/2-.25),cy=.42)) for q in (-1,1)]; b.T=None; b.done("seat"); solid.append(Point(x,y).buffer(1.2))
def pot(x,y,k,s=1.0):
    b=B(x,y); b.cyl(.55*s,0,.75*s,"pstn","soot",n=12,r1=.78*s); b.cyl(.84*s,.72*s,.86*s,"pstn2","soot",n=12); b.done("pot"); put(R.choice(k),x,y,.62*s,R.uniform(0,6),.62*s,ix=1); solid.append(Point(x,y).buffer(.8*s))
F=FLS; FA,FB,FC=((F["fl5"]+F["fl5"]+LAV,F["fl3"]*2+HYD,F["fl0"]+LAV) if WAT else (F["fl4"]*2+F["fl2"],F["fl6"]+F["fl2"],F["fl4"]+F["fl2"]+F["fl6"]))
for s,y in NK: x=CX+s*(HW+1.9); seat(x,y,-90*s); pot(CX+s*(HW+.9),y-2.7,FA,.85); pot(CX+s*(HW+.9),y+2.7,FA,.85)
# ── the round garden in the middle, with one big tree and a low stone seat around it
def garden(c,rx,ry,tree,ts,rings):
    b=B(c[0],c[1]); n=40; E=lambda q,a:(rx*q*math.cos(a),ry*q*math.sin(a))
    for i in range(n): a0,a1=6.2832*i/n,6.2832*(i+1)/n; b.prism([E(1,a0),E(1,a1),E(.84,a1),E(.84,a0)],0,.62,"pstn2","pstn2"); b.face([E(.85,a0)+(.45,),E(.85,a1)+(.45,),(0,0,.6)],"soot")
    b.done("bed"); solid.append(ell(*c,rx,ry))
    for q,k in rings:
        m=max(5,int(6.28*(rx+ry)/2*q/.92)); [put(R.choice(k),c[0]+rx*q*math.cos(6.2832*i/m),c[1]+ry*q*math.sin(6.2832*i/m),.66,R.uniform(0,6),.42,ix=1) for i in range(m)]
    if tree: put(R.choice(tree),c[0],c[1],ts,R.uniform(0,6),.4,ix=1)
garden(MC,4.5,3.9,JAC if WAT else MAP,.80,((.72,FA),(.50,FB),(.27,FC))); garden(PC_,3.3,3.0,None,1,((.72,FA),(.42,FB),(.1,FC)))
[seat(MC[0]+q*7.0,MC[1]+v,yw) for q,v,yw in ((-1,-4.6,50),(-1,4.6,130),(1,-4.6,-50),(1,4.6,-130))]
[seat(PC_[0]+u,PC_[1]+v,yw) for u,v,yw in (((-9.6,4.2,115),(-4.2,9.8,155)) if WAT else ((7.6,7.6,-140),(1.0,10.4,-176)))]
# ── planting
GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
SQ=prep(U([q.buffer(.25) for q in solid])); PH=prep(paths.buffer(.35)); RL=prep(U([LineString(q).buffer(1.25) for q in RILL])); ok=lambda x,y:not SQ.contains(Point(x,y)) and not PH.contains(Point(x,y))
ICE=prep(sbox(480,523,537.9,597)) if WAT else prep(Point(-999,0).buffer(1)); ns=0
for s in (-1,1):
    ye=YB if s>0 or not WAT else 569
    for y in np.arange(YT-1,ye+3,.74):
        e_=edge(s,min(max(y,YT),595))
        for d in np.arange(.55,14.5,.86):
            x=e_+s*(d+R.uniform(-.14,.14)); y_=y+R.uniform(-.16,.16); a0=dA(s,y); a1=a0+wA(s,y); r0=dR(s,y)+1.25; r1=r0+wB(s,y)
            if not ok(x,y_) or RL.contains(Point(x,y_)) or ICE.contains(Point(x,y_)): continue
            if a0<d<a1: k,z=(FA,.74) if d<a0+(a1-a0)*.62 else (FB,.70)
            elif r0<d<r1: k,z=FB,.80
            elif r1+.2<d<r1+1.3: k,z=(SHR,R.uniform(.55,.7))
            elif r1+1.5<d<r1+3.3: k,z=FC,.74
            elif r1+3.3<=d<14: k,z=(SHR*2+(LAV if WAT else BOU)+(FRN if not WAT else []),R.uniform(.75,1.0))
            else: continue
            if k is not FB and k is not FA and k is not FC and not far(x,y_,1.3): continue
            add(k,x,y_,z,1.3 if k is not FA and k is not FB and k is not FC else .8); ns+=1
# clipped hedge along the back of every bench bay
for s,y in NK:
    for t in np.linspace(-1.05,1.05,7): x_,y_=CX+s*(HW+.7+2.95*math.cos(t)),y+3.0*math.sin(t); put(BH,x_,y_,.62,math.atan2(-math.cos(t)*1.0,-s*math.sin(t)),0,ix=1) if ok(x_,y_) else None
b=B()   # stones along the brook, or black rock with low flames
for s,q in zip((-1,1),RILL):
    for i,(x,y) in enumerate(q):
        for o in (-1,1):
            if R.random()<.8: r=R.uniform(.22,.46); ball(b,x+o*(1.25+R.uniform(-.25,.25)),-(y+R.uniform(-.3,.3)),.08,r,r*.8,r*.7,"rka" if WAT and R.random()<.5 else "pstn2" if WAT else "soot" if R.random()<.5 else "pstn",6,4)
        if not WAT and i%5==1: flame(b,x+.35*math.sin(y*1.9),-y,.02,R.uniform(.45,.95))
b.done("stones")
# flowering trees behind the ribbons, then the woods
ORN=(JAC+MAG+BIR) if WAT else (MAP+MPG+PM)
for s in (-1,1):
    if WAT and s<0: continue
    for y in np.arange(507,592,7.6):
        x=edge(s,min(y,590))+s*(dF(s,y)-2.6+R.uniform(-.6,.8))
        if ok(x,y): add(ORN,x,y+R.uniform(-1,1),R.uniform(.56,.72),4.4)
grv=lambda x,y,k=0,s=.030:mathutils.noise.noise(Vector((x*s+k*17.3,y*s-k*9.1,k*3.7+1.5)))
import mathutils
NG=[MAP,BIR,MPG,PNE,MPR,MAP+BSP]; JG=[PM,TR,PM,LIN,PM]; HP=prep(U([paths.buffer(2.6),U([Polygon([(CX,y0) for y0 in (YT,592)]+[(edge(s,y)+s*(dF(s,y)+1.2),y) for y in np.arange(592,YT-1,-1)]).buffer(0) for s in (-1,1)])])); FR=prep(U([aff.translate(paths,0,d) for d in (0,2,4,6)])); STOP=prep(U([Polygon(q) if not hasattr(q,"geom_type") else q for q in KEEPB]))
for _ in range(60000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(VIEW[1]-6,VIEW[3]+12); p=Point(x,y)
    if HP.contains(p) or FR.contains(p) or ICE.contains(p) or STOP.contains(p) or not ok(x,y) or not far(x,y,4.6): continue
    L=(NG if y>506 else JG) if WAT else JG; k=max(range(len(L)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)); add(L[k],x,y,R.uniform(.8,1.1),R.uniform(4.2,5.2))
for _ in range(60000):
    x,y=R.uniform(VIEW[0]-6,VIEW[2]+6),R.uniform(VIEW[1]-6,VIEW[3]+8); p=Point(x,y)
    if HP.contains(p) or ICE.contains(p) or STOP.contains(p) or not ok(x,y) or not far(x,y,1.8): continue
    add(SHR*3+(FRN if y<506 or not WAT else F["fl2"]),x,y,R.uniform(.8,1.2),1.6)
people(CX,530,4,16,34,path); people(CX,575,4,10,22,path); people(*PC_,7,6,18,path); people(*TC,8,5,14,path)
print("flowers",ns,"objects",len(bpy.data.objects),flush=True); exec(open("common_render.py").read())
