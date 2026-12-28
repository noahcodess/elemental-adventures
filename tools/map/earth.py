"""Element Earth. The plan is earth_plan.py; each area is its own file (e_front, e_fount, e_white, e_lib, e_paris)."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from earth_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "o1"; GN="ge"; PLAT=[]; water=Point(-9999,0).buffer(1); ONLY=os.environ.get("ONLY","front,fount,white,lib,paris,tundra,elder,north,fiesta,wonder,tram,signs").split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=43); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
def flag(s,v=60,seed=5):   # big cut stones that don't line up
    def d(L,f):
        Q=random.Random(seed); y=BB[1]
        while y<BB[3]:
            h=Q.choice((s*.7,s,s*1.2)); dr(L,f,[(BB[0],y),(BB[2],y)],v); x=BB[0]+Q.uniform(0,s)
            while x<BB[2]: dr(L,f,[(x,y),(x,y+h)],v); x+=Q.choice((s,s*1.4,s*1.9))
            y+=h
    return d
def radial(cx,cy,rs,n,v=60):
    def d(L,f):
        for a,b_ in zip(rs,rs[1:]): dr(L,f,[(cx+a*math.cos(t),cy+a*math.sin(t)) for t in np.linspace(0,6.2832,120)],v); [dr(L,f,[(cx+a*math.cos(t),cy+a*math.sin(t)),(cx+b_*math.cos(t),cy+b_*math.sin(t))],v) for t in np.arange((rs.index(a)%2)*3.1416/n,6.283,6.2832/n)]
    return d
def fans(s,v=70):   # the scalloped cobbles of Paris streets
    def d(L,f):
        for i,y in enumerate(np.arange(BB[1]-s,BB[3]+s,s*.5)):
            for x in np.arange(BB[0]-s,BB[2]+s,s): xx=x+(i%2)*s/2; [dr(L,f,[(xx+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(3.5,5.9,7)],v if r>s*.4 else int(v*.6)) for r in (s*.5,s*.36,s*.22)]
    return d
def herring(s,v=60):
    def d(L,f):
        for i,y in enumerate(np.arange(BB[1],BB[3]+s,s)):
            for x in np.arange(BB[0]-s*2,BB[2],s*2): xx=x+(i%2)*s; dr(L,f,[(xx,y),(xx+s,y+s),(xx+2*s,y)],v)
    return d
def G(q,cols,lines=None,noise=(14,4),**k):   # paint one shape; lines draws its joints
    global BB
    if isinstance(lines,tuple): noise,lines=lines,None
    for z in polys(q.intersection(W0)):
        if z.area>.005: BB=[math.floor(v/12)*12 for v in z.bounds[:2]]+[z.bounds[2]+2,z.bounds[3]+2]; g.lay(z,cols,noise,lines=lines,**{**dict(edge=.16,shadow=.25),**k})
GRN=("#4f7d34","#639343","#7aa854"); BEDC=("#5c4a34","#6d5840","#7d6750"); GRA=("#cfc3ae","#ddd2bf","#e9dfce"); GRB=("#bdab90","#cbba9f","#d8c9b0")
G(W0.buffer(-1),("#42702f","#54843b","#699a49"),(16,5),edge=0,shadow=0)
# road
rdq=roadband.intersection(W0.buffer(-.5)); G(rdq,("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd")
G(MR.buffer(2.4).intersection(W0.buffer(-.5)),("#7fa84f","#9bbf66"),edge=.2,rim="#e6e3d8",shadow=.2)
for l in mrs: stripe(l,W_,.22,(3,4),None); [stripe(par(l,d),W_,.2,None,None) for d in (-3.9,3.9)]
[[g.line([(702+i*2.3,y0),(702+i*2.3,y1)],W_,1.0) for i in range(29)] for y0,y1 in ((739.4,747.2),(752.8,760.6))]; G(sbox(700,747.2,768.5,752.8),GRA,flag(2.4),rim="#a8957a"); G(SPL.intersection(W0),GRA,flag(2.8),rim="#a8957a")
# walkways: warm cut stone with darker bands along both edges
lay(U([west,east,wgate,fgate]),GRA,flag(3.0),rim="#a08a6c")
for l in (WW,EW): [g.line(list(par(l,d).coords),"#b39a78",.55) for d in (-5.1,5.1)]; [g.line(list(par(l,d).coords),"#8d7657",.14) for d in (-4.6,4.6)]
for l in (WW,EW):   # a round inlay every so often, never where the tram crosses
    for t in np.arange(14,l.length-22,24):
        p=l.interpolate(t)
        if tramw.buffer(4.5).intersects(p) or (l is WW and 283<p.y<300): continue
        G(p.buffer(2.7),GRB,radial(p.x,p.y,[0,1.2,2.7],10),rim="#8d7657",shadow=0); G(p.buffer(1.05),("#a9855a","#bd9a6c"),None,rim="#7d6543",shadow=0)
lay(outer.difference(roadband),GRA,flag(3.0),rim="#a08a6c")
lay(RINGP,GRA,radial(FX,FY,[66,69.2,72.5,75.8,79],72),rim="#a08a6c")
for r,w,c in ((67.2,.8,"#b08d64"),(77.8,.8,"#b08d64"),(72.5,.3,"#8d7657")): g.line([(FX+r*math.cos(t),FY+r*math.sin(t)) for t in np.linspace(0,6.2832,200)],c,w)
for i in range(24): a=i*.2618+.1309; x,y=FX+72.5*math.cos(a),FY+72.5*math.sin(a); G(Point(x,y).buffer(2.5),GRB,radial(x,y,[0,1.1,2.5],10),rim="#8d7657",shadow=0); G(PC([(x+(2.1 if k%2==0 else .8)*math.cos(k*.7854+a),y+(2.1 if k%2==0 else .8)*math.sin(k*.7854+a)) for k in range(8)]),("#2f8f98","#46a9ae"),None,rim="#8d7657",edge=0,shadow=0)
G(Point(FX,FY).buffer(66),("#d9ccb4","#e6dac4"),radial(FX,FY,[49.2,52.4],60),edge=0)
# the entrance plaza: rings and sun rays around the globe, and a bronze line all the way to the fountain
gx1,gy1=GLOBE[:2]; lay(front,GRA,flag(2.8,seed=8),rim="#a08a6c"); PP=PLZ.buffer(-3.4)
for o0,o1,cc in ((3.6,5.0,("#2f8f98","#46a9ae")),(8.6,9.6,GRB)): G(RIN.buffer(-o0).difference(RIN.buffer(-o1)).intersection(sbox(600,600,870,684)),cc,grid(1.0,50) if o0<4 else None,rim="#8d7657",shadow=0)
for k in range(24): a=k*.2618; G(PC([(gx1+20*math.cos(a-.016),gy1+20*math.sin(a-.016)),(gx1+80*math.cos(a-.012),gy1+80*math.sin(a-.012)),(gx1+80*math.cos(a+.012),gy1+80*math.sin(a+.012)),(gx1+20*math.cos(a+.016),gy1+20*math.sin(a+.016))]).intersection(RIN.buffer(-9.8)).intersection(PP),("#b99a72","#c9ad86"),None,edge=0,shadow=0)
G(Point(gx1,gy1).buffer(18.6),GRB,radial(gx1,gy1,[11,13.2,15.8,18.6],40),rim="#8d7657",shadow=0)
for k in range(16): a=k*.3927; q=PC([(gx1+11.6*math.cos(a-.05),gy1+11.6*math.sin(a-.05)),(gx1+18*math.cos(a),gy1+18*math.sin(a)),(gx1+11.6*math.cos(a+.05),gy1+11.6*math.sin(a+.05))]); G(q,("#a9855a","#c09c6c"),None,edge=0,shadow=0)
G(sbox(733.8,591.6,736.2,637),("#a9855a","#c09c6c"),grid(1.2,70),edge=0,shadow=0); [G(sbox(x,601,x+1.0,640),("#8d7657","#a08a6c"),None,edge=0,shadow=0) for x in (725,744)]
# Liberty Square brick, with stone sidewalks and the tram lane set into the street
BRK=("#a86f52","#b98065","#c79379"); lay(U([street.difference(WLK),ave,npl,links]),BRK,herring(.75,55),rim="#d9cdb6"); lay(patio,GRA,flag(1.6),rim="#b8a88c"); lay(capw,("#e6dccb","#f1e9da"),flag(1.5),rim="#a5907a")
[G(q,GRA,flag(1.8),rim="#b8a88c",shadow=.1) for q in (sbox(618,205.2,852,208),sbox(745.8,220.4,852,222.6),sbox(618,220.4,724.2,222.6),sbox(724.6,222.8,727.6,304),sbox(742.4,222.8,745.4,304))]
def star5(x,y,r): G(Point(x,y).buffer(r+.6),GRB,radial(x,y,[0,r*.4,r*.7,r+.6],20),rim="#7d3f33",shadow=0); q=PC([(x+(r if k%2==0 else r*.4)*math.sin(k*.62832),y-(r if k%2==0 else r*.4)*math.cos(k*.62832)) for k in range(10)]); G(q,("#24406b","#2f5085"),None,rim="#e9e2d2",shadow=0)
star5(735,234,4.4); star5(735,310.5,4.4); G(Point(735,262).buffer(5),GRB,radial(735,262,[0,3,5],18),rim="#7d3f33",shadow=0)
for s in (-1,1):   # brick garden walks behind the avenue, with a round for benches
    pass
# White House drives and lawn garden
lay(slawn,GRN,None,rim=None); lay(sdrive,GRA,flag(1.6),rim="#b8a88c")
# Paris: gray cobbles in fans, stone sidewalks, gravel walks in the tower garden
COB=("#a29c91","#b1aba0","#bfb9ae"); lay(garden,("#5b9040","#6ea64c","#83b95c"),None,rim="#cbbd9c"); lay(paths_g,("#d8c69f","#e4d5b2"),None,rim="#a08f6c")
inP=U([sbox(460,332,486,360),sbox(476,326,576,342),PC([(476,308),(480,306),(492,306),(504,312),(504,328),(476,328)]),PC([(535,316),(548,308),(566,302.4),(576,305),(576,328),(535,328)]),sbox(496,356,578,392),FLY,PC([(585,287),(601,295),(616,302),(630,309.6),(636,322),(646,340),(647.6,356),(584,356)]),sbox(636,372,649.6,427)]).buffer(.9).difference(WLK); lay(inP,("#8f8674","#a09684"),bond(1.4,.7,50),rim=None); lay(pst,COB,fans(2.4,62),rim="#d9ccb4")
nl,sl_=off(S1,-7.6),off(S1,7.6); [G(l.buffer(1.5,cap_style=2).difference(WLK).difference(sbox(580,300,637,380)),("#c7b99f","#d6c9b1"),flag(1.5),rim="#a3947a",shadow=.15) for l in (nl,sl_)]
lay(Point(CIR[:2]).buffer(22).intersection(sbox(580,318,628,350)),("#b59a72","#c7ad84"),radial(CIR[0],CIR[1],[19,20.6,22],50),rim="#8d7657")
# the lands of part 2: packed earth trails, wet cobbles in Eldermore, timber decking in Great North, terracotta in Fiesta Plaza, rainbow bricks
lay(trails,("#a98d66","#b99d75","#c9af87"),None,rim="#7d6a4c"); [G(l.buffer(2.3),("#9a7a55","#a98a63","#b89a72"),None,rim="#7a6347",shadow=0) for l in (jeep,jeep2)]; [g.line(list(par(l,o).coords),"#7f6345",.35) for l in (jeep,jeep2) for o in (-.8,.8)]
lay(elane,("#6d6964","#7e7a74","#908b84"),fans(2.0,80),rim="#4b4844"); G(COURT.intersection(elane).buffer(-1.6),("#87827b","#98938b"),radial(566,449,[4,8,12,17,23,30,38,48,60,74],30),rim="#5b5751",shadow=0); G(ell(566,449,8.4,8.4),("#6d6964","#7a756f"),radial(566,449,[4,6.2,8.4],20),rim="#4b4844",shadow=0); G(ell(491,424,6,4.8).intersection(elane),("#5d5955","#6f6b66"),radial(491,424,[0,2,4,6],14),rim="#46423f",shadow=0)
QM=random.Random(9)   # where two kinds of paving meet, loose stones from one spill into the other, so it changes little by little instead of at a line
def spill(src,dst,cols,reach=6.5,n=330):
    e_=src.buffer(.4).intersection(dst.buffer(.4)); 
    if e_.is_empty: return
    x0,y0,x1,y1=e_.buffer(reach).bounds
    for _ in range(int(n*max(1,(x1-x0)*(y1-y0)/320))):
        x,y=QM.uniform(x0,x1),QM.uniform(y0,y1); p=Point(x,y); d_=src.distance(p)
        if dst.contains(p) and 0<=d_<reach and QM.random()<(1-d_/reach)**1.7: r_=QM.uniform(.26,.46); G(PC([(x+r_*QM.uniform(.8,1.15)*math.cos(k*1.047),y+r_*QM.uniform(.7,1.0)*math.sin(k*1.047)) for k in range(6)]).intersection(dst),cols,None,rim="#5b554e",edge=.05,shadow=.08)
spill(elane,trails,("#9a8f7c","#aa9f8b"),4.6,300)
lay(gnorth,("#b8aa96","#c8bba7","#d8ccb9"),flag(2.2),rim="#7f7262"); lay(fiesta,("#a65f45","#b87254","#c98a69"),fans(1.7,66),rim="#efd9ae"); [G(ell(FP[0],FP[1],FP[2]*q,FP[3]*q),c,None,rim="#f3e3c0",shadow=0) for q,c in ((.86,("#e2a04a","#ecb25e")),(.70,("#cf5f3f","#dc7350")),(.52,("#2f8f98","#46a9ae")),(.36,("#e2a04a","#ecb25e")),(.18,("#cf5f3f","#dc7350")))]
[G(PC([(FP[0]+FP[2]*.84*math.cos(a-.05),FP[1]+FP[3]*.84*math.sin(a-.05)),(FP[0]+FP[2]*.2*math.cos(a),FP[1]+FP[3]*.2*math.sin(a)),(FP[0]+FP[2]*.84*math.cos(a+.05),FP[1]+FP[3]*.84*math.sin(a+.05))]),("#f3e3c0","#fbf0d6"),None,edge=0,shadow=0) for a in np.arange(0,6.28,.3927)]
lay(wonder,("#d9ccb4","#e4d9c4","#ece3d1"),flag(2.1),rim="#b7a78a")
HXC=(("#ea6a5a","#f08474"),("#f4b63f","#f8c964"),("#58b7d6","#79c9e2"),("#7cc47a","#98d293"),("#a487d6","#b9a0e2"),("#ef8fb4","#f4a9c6"),("#f09245","#f5a967"),("#3fb0a6","#62c2b8")); QH=random.Random(77); hr=1.22; hexa=lambda x,y,r:PC([(x+r*math.cos(k*1.0472+.5236),y+r*math.sin(k*1.0472+.5236)) for k in range(6)])
wi_=prep(wonder.buffer(-.35)); wb_=wonder.bounds; HXS={}; hxy=lambda i,j:(wb_[0]+(i+(j%2)*.5)*hr*1.7321,wb_[1]+j*hr*1.5); NBR=lambda i,j:[(i-1,j),(i+1,j)]+[(i+(j%2)-q,j+s_) for q in (0,1) for s_ in (-1,1)]
for _ in range(4200):   # some alone, some in little bunches like a honeycomb
    i,j=QH.randrange(int((wb_[2]-wb_[0])/(hr*1.7321))),QH.randrange(int((wb_[3]-wb_[1])/(hr*1.5)))
    if not wi_.contains(hexa(*hxy(i,j),hr)) or any(abs(i-u)<4 and abs(j-v)<4 for u,v in HXS): continue
    bunch=[(i,j)]
    for _ in range(QH.choice((0,0,1,2,3,4,5))): n_=QH.choice(NBR(*QH.choice(bunch))); bunch+=[n_] if n_ not in bunch and wi_.contains(hexa(*hxy(*n_),hr)) else []
    c0=QH.randrange(8)
    for k,q in enumerate(bunch): HXS[q]=(c0+k*QH.choice((1,3,5)))%8
for q,c in HXS.items(): G(hexa(*hxy(*q),hr*.97),HXC[c],None,(6,3),rim="#f3e9d6",edge=.06,shadow=.04)
print("hexagons",len(HXS),flush=True)
def melt(q,other,cols,lines,w=1.15):   # two walkways that run into each other share one flat floor: no curb left standing across the way
    global BB
    for z in polys(q):
        e_=z.boundary.intersection(other.buffer(.45)); 
        if e_.is_empty or e_.length<1: continue
        for t in polys(e_.buffer(w,cap_style=2).intersection(U([z,other]).buffer(.3).buffer(-.35))):
            if t.area>.3: BB=[math.floor(v/12)*12 for v in z.bounds[:2]]+[z.bounds[2]+2,z.bounds[3]+2]; g.lay(t,cols,(14,4),lines=lines,rim=None,edge=0,shadow=0)
FT=("#a65f45","#b87254","#c98a69"); GNC=("#b8aa96","#c8bba7","#d8ccb9")
cr_=wonder.difference(wring.buffer(5.2)).intersection(sbox(924,316,956,342)); G(cr_.buffer(1.1).difference(wring.buffer(4.9)).intersection(U([wonder,fiesta]).buffer(-.12)),FT,fans(1.7,66),rim=None,edge=0,shadow=0)
G(ell(941,331.4,4.6,4.2).difference(wring.buffer(5.05)).intersection(U([wonder,fiesta]).buffer(.05).buffer(-.3)),FT,fans(1.7,66),rim=None,edge=0,shadow=0)
melt(gnorth,wgate.difference(WLK),GNC,flag(2.2)); melt(fiesta,U([links,npl]),FT,fans(1.7,66)); melt(gnorth,U([links,npl]),GNC,flag(2.2))
# the park tram: a street tram, so its rails sit flat in a small road, brick or stone panels where people cross
lay(tramw.intersection(W0.buffer(-1)),("#7b7d82","#898b90","#95979b"),None,rim="#d8d3c6"); T1_=TRL.intersection(W0.buffer(-1)); lay(plat,("#d9cfbb","#e6decd"),flag(1.2),rim="#8a7d66")
for x,y,w,rot in XING: tn=TRL.interpolate(TRL.project(Point(x,y))); tq=TRL.interpolate(TRL.project(Point(x,y))+.5); a=math.degrees(math.atan2(tq.y-tn.y,tq.x-tn.x)); G(aff.rotate(sbox(x-w/2,y-TRW,x+w/2,y+TRW),a,origin=(x,y)),("#8f5f4c","#a06d58","#b07c66"),bond(1.0,.5,60),rim="#e9e2d2",shadow=0); [G(aff.rotate(sbox(x-w/2,y+s*(TRW+.75)-.45,x+w/2,y+s*(TRW+.75)+.45),a,origin=(x,y)),("#e3b73a","#efc754"),grid(.45,60),edge=0,shadow=0) for s in (-1,1)]
for z in getattr(T1_,"geoms",[T1_]): [g.line(list(par(z,o).coords),"#3f4247",.26) for o in (-.8,.8)]; [g.line(list(par(z,o).coords),"#dfe3e6",.13) for o in (-.62,.62)]
G(plat.buffer(-.2).intersection(U([sbox(623,599.9,720,600.7),sbox(643,220.2,686,221)])),("#e3b73a","#efc754"),grid(.45,60),edge=0,shadow=0)
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
yy_,xx_=np.mgrid[0:1,0:1]
def SINK(H):   # the fountain sits in a shallow bowl
    h,w=H.shape; yy,xx=np.mgrid[0:h,0:w]; r=np.hypot(G0[0]+xx/3-FX,G0[1]+yy/3-FY); return np.where(r<66.6,-2.9*np.clip((66.6-r)/1.6,0,1),H).astype(np.float32)
exec(open("common_terrain.py").read().replace("zat=lambda","Hm=SINK(Hm)\nzat=lambda",1)); solid=[]; BLD=[]
for nm_ in ("front","fount","white","lib","paris","tundra","elder","north","fiesta","wonder","tram","signs"):
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"e_{nm_}.py").read(),f"e_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("e_plants.py").read(),"e_plants.py","exec"))
exec(open("common_render.py").read())
