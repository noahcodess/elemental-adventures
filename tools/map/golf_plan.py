"""Vallee Reserve Elemental Jacksonville: the championship course from Noah's own board, the clubhouse side of it, and a second, very compact nine right next to the cart barn.
Meters on his board: x right, y down. On the resort map that is (x+1250, y-60)."""
import json,math,os,random,sys,numpy as np,cv2
from shapely.geometry import LineString,Point,Polygon as PC,box as sbox,MultiPolygon
from shapely.ops import unary_union as U
import shapely.affinity as aff
PART=os.environ.get("GPART","main"); MAIN=PART=="main"
VIEW={"main":(-42,-250,1082,800),"road":(290,-501,420,-215),"sw":(-114,640,10,802)}[PART]; G0={"main":(-66,-274,1106,824),"road":(262,-525,448,-190),"sw":(-138,616,40,826)}[PART]
B_=json.load(open("/home/claude/work/board/golf/board_now.json" if os.path.exists("/home/claude/work/board/golf/board_now.json") else os.path.join(os.path.dirname(os.path.abspath(__file__)),"golf_board.json"))); Lx=lambda v:v/1.4; Ly=lambda v:v/1.4-240
def curve(P,close=False,n=8):
    P=[tuple(map(float,p)) for p in P]; k=len(P); o=[]
    for i in range(k if close else k-1):
        g=(lambda j:P[j%k]) if close else (lambda j:P[max(0,min(k-1,j))]); a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n): t=s/n; o.append(tuple(.5*(2*b[z]+(c[z]-a[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in (0,1)))
    return o if close else o+[P[-1]]
sc=lambda *p,n=8:LineString(curve(p,False,n)); cv=lambda *p,n=8:PC(curve(p,True,n)).buffer(0)
ell=lambda x,y,a,b,r=0:aff.rotate(aff.scale(Point(x,y).buffer(1,32),a,b),r)
def blob(x,y,a,b,seed,rot=0,j=.16,n=9): R=random.Random(seed); return cv(*[(x+(lambda u,v:u*math.cos(rot)-v*math.sin(rot))(a*math.cos(t)*(1+R.uniform(-j,j)),b*math.sin(t)*(1+R.uniform(-j,j))),y+(lambda u,v:u*math.sin(rot)+v*math.cos(rot))(a*math.cos(t)*(1+R.uniform(-j,j)),b*math.sin(t)*(1+R.uniform(-j,j)))) for t in np.arange(n)*2*math.pi/n])
sub=lambda l,a,b:LineString([l.interpolate(t).coords[0] for t in np.linspace(a,b,max(3,int((b-a)/6)))])
def dirn(l,t): p,q=l.interpolate(max(0,t-2)),l.interpolate(min(l.length,t+2)); d=math.hypot(q.x-p.x,q.y-p.y) or 1; return (q.x-p.x)/d,(q.y-p.y)/d
# ── the holes. PAR and the middle line of each come straight from the board
PAR={}; MID={}
for e in B_.values():
    g=(e.get("groups") or [""])[0]
    if g[:1]=="h" and g[1:].isdigit():
        k=int(g[1:])
        if e["type"]=="stroke": MID[k]=LineString([(Lx(e["x"]+u),Ly(e["y"]+v)) for u,v in np.array(e["points"]).reshape(-1,2)]).simplify(.4)
        if e["type"]=="text" and "Par" in e["text"]: PAR[k]=int(e["text"].split()[1][0])
c18=list(MID[18].coords); MID[18]=sc((736,170),(690,180),(590,200),(500,220),(425,235))      # its tee moves a few steps left, because it stood in the middle of the 17th fairway
YD={k:round(l.length*1.0936) for k,l in MID.items()}
S9={1:[(368,28),(361,-20),(363,-64)],2:[(360,-88),(357,-140),(364,-190)],3:[(376,-214),(420,-222),(468,-218)],4:[(490,-206),(500,-165),(496,-124)],5:[(482,-106),(440,-126),(400,-150)],6:[(392,-124),(432,-106),(470,-84)],7:[(490,-56),(444,-62),(398,-62)],8:[(390,-36),(432,-34),(476,-22)],9:[(488,2),(444,4),(400,12)]}
SID={k:sc(*p) for k,p in S9.items()}; SYD={k:round(l.length*1.0936) for k,l in SID.items()}
# ── water: his lake and ponds, with softer shapes
LAKE=cv((652,-58),(676,-50),(694,-22),(696,14),(704,50),(694,88),(668,106),(640,100),(622,70),(626,34),(612,4),(616,-30),(632,-52))
PONDS=[cv((588,250),(606,234),(636,230),(668,236),(700,234),(714,248),(700,266),(664,268),(628,262),(602,266)),cv((458,566),(470,546),(490,544),(510,556),(515,578),(500,597),(478,600),(462,588)),cv((652,630),(672,620),(700,618),(728,624),(738,636),(722,648),(690,646),(662,650)),cv((908,642),(918,624),(940,619),(960,630),(966,648),(952,664),(928,666)),cv((957,-44),(970,-58),(990,-54),(1000,-36),(996,-14),(978,-5),(962,-20)),blob(431,-184,25,13,4,.05)]
LAG=PC([(-90,-81),(-90,17)]+curve([(-34,17),(20,16.5),(80,18),(140,16.6),(200,17.6),(246,17),(270,14),(286,4),(297,-6),(302.5,-16),(301,-24),(291,-39),(266,-59),(235,-70),(180,-78),(100,-80.4),(40,-81)],False,8)+[(-90,-81)]).buffer(0)
WATER=U([LAKE]+PONDS); 
# ── fairways, greens, tees, sand
def hole(k,l,par,short=False,seed=0):
    R=random.Random(100+k*7+seed); L=l.length; h={"par":par,"l":l,"L":L}; gx,gy=l.coords[-1]; dx,dy=dirn(l,L); a=math.atan2(dy,dx)
    gr=blob(gx,gy,(9.2 if short else 14.5)*R.uniform(.95,1.1),(7.6 if short else 11.6)*R.uniform(.92,1.08),k+seed,a+R.uniform(-.7,.7),.10); h["green"]=gr; h["fringe"]=gr.buffer(1.7 if short else 2.8)
    wd=9.5 if short else 15.5
    if par>3: s0,s1=62,L-13; T=np.linspace(s0,s1,int((s1-s0)/9)); ph=R.uniform(0,6); W=[wd*(1+.16*math.sin(ph+t*.034)+.07*math.sin(2*ph+t*.09)) for t in T]
    else: s0,s1=L*(.44 if short else .70),L-(6 if short else 10); T=np.linspace(s0,s1,7); W=[wd*(.62 if short else .8)*(1+.12*math.sin(3*i)) for i in range(7)]
    lf,rt=[],[]
    for t,w in zip(T,W): p=l.interpolate(t); ux,uy=dirn(l,t); lf.append((p.x+uy*w,p.y-ux*w)); rt.append((p.x-uy*w,p.y+ux*w))
    h["fair"]=PC(curve(lf,False,4)+curve(rt[::-1],False,4)).buffer(0).buffer(-6 if not short else -3).buffer(6 if not short else 3); te=[]
    for t,w,b in ((0,4.6,6.2),(13,4.2,5.4),(25,3.8,5.0)) if not short else ((0,3.2,3.8),): p=l.interpolate(t); ux,uy=dirn(l,3); o=R.uniform(-1.6,1.6); te.append(aff.rotate(sbox(p.x-b-uy*o,p.y-w+ux*o,p.x+b-uy*o,p.y+w+ux*o).buffer(-1.3).buffer(1.3),math.degrees(math.atan2(uy,ux)),origin="center"))
    h["tees"]=te; h["a"]=a; h["sand"]=[]; h["R"]=R; return h
HO={k:hole(k,MID[k],PAR[k]) for k in sorted(MID)}; SH={k:hole(k,SID[k],3,True,50) for k in SID}; ALLH=list(HO.values())+list(SH.values())
# ── the club, all of it where he drew it
GAR=sbox(27,42,214,180).buffer(-9).buffer(9); ARC=(258.,119.); RL=30.; 
LOB=sbox(128,254,218,297); PAV=sbox(193,212,214,256); RNG=sbox(24,297,224,322); FLD=sbox(24,326,224,549)
CLB=sbox(300,152,416,204); PRO=sbox(306,108,364,140); CART=sbox(368,108,418,140); TER=sbox(307,219,402,245); BARN=sbox(352,46,440,98); MAINT=sbox(183,687,269,731); HALF=sbox(822,322,874,352); SNK=sbox(832,282,864,300); DOCK=sbox(246,18,302,36); MINI=sbox(25,211,116,285).buffer(-5).buffer(5); PUTT=cv((234,248),(252,241),(270,246),(275,262),(270,280),(276,297),(262,306),(244,303),(233,290),(238,270))
BLD=U([GAR,LOB,PAV,RNG,CLB,PRO,CART,TER,BARN,MAINT,HALF,SNK])
# ── roads
RW=[sc((22,63),(14,70),(10,84),(9.6,130),(9.4,200),(9.4,330),(10,430),(18,500),(40,558),(70,616),(94,668),(112,708),(125,745),(128,770)),sc((342,-501),(342,-440),(344,-380),(343,-320),(334,-268),(331,-210),(332,-140),(330,-60),(327,-6),(320,34),(306,66),(287,94)),sc((258,149),(256,166),(248,184),(230,197),(204,201.6),(160,202),(100,202),(9.4,202))]
RDW=[5.2,5.2,4.8]; LOOP=Point(ARC).buffer(RL+4.6,48).difference(Point(ARC).buffer(RL-4.6,48)); DROP=sbox(182,194.6,226,207.4).buffer(-3).buffer(3); SRV=[sc((9.4,560),(9.4,560.1)),sc((112,706),(150,716),(186,712)),sc((398,98),(398,104),(396,106)),sc((214,112),(222,115),(230,117)),sc((330,20),(344,34),(350,60),(356,72))]
DL=[sc((128,768),(131,778),(133.3,790),(133.3,826)),sc((128,768),(140,778),(147,790),(147,826))]
RD=U([l.buffer(w) for l,w in zip(RW,RDW)]+[LOOP,DROP]+[l.buffer(3.6) for l in SRV[1:]]+[l.buffer(3.7) for l in DL]).buffer(4).buffer(-4).difference(U([GAR,BARN,Point(ARC).buffer(RL-4.6)])); MED=sbox(136.9,786,143.4,830)
RD=RD.difference(MED.buffer(.1)); YARD=sbox(350,98,452,106).buffer(1); CYARD=sbox(424,98,456,142).buffer(-2).buffer(2)
# ── walks and terraces near the club
WALKS=[sc((258,151),(262,166),(282,184),(296,192)),sc((294,119),(300,119)),sc((203.5,209),(203.5,215)),sc((231.4,226),(252,222),(278,214.6),(300,212)),sc((218,276),(228,276),(232,262),(230,240),(222,228)),sc((354,212),(354,219)),sc((402,232),(410,238),(414,250)),sc((300,232),(294,246),(290,256)),sc((284,36),(284,60),(276,82),(268,88)),sc((120,224),(122,248),(122,290)),sc((120,226),(150,222),(190,220)),sc((418,160),(430,150),(432,142)),sc((226,310),(232,318),(262,318),(280,300),(292,274))]
FORE=U([sbox(293,104,306,206),sbox(300,140,418,153)]).buffer(2).buffer(-2); TERR=U([sbox(300,204,416,218),sbox(303,245,404,253),sbox(402,214,412,250)]).buffer(3).buffer(-3); PLZ=U([sbox(176,210,231,256),sbox(120,250,226,256)]).buffer(2).buffer(-2); CIRW=Point(ARC).buffer(RL+9.4,48).difference(Point(ARC).buffer(RL+4.9,48)); RSIDE=sbox(224,290,232,330)
QUAY=sbox(238,17,308,40).buffer(-2).buffer(2); HPAT=U([sbox(816,316,880,360),sbox(824,276,872,318)]).buffer(-3).buffer(3)
HARD0=U([l.buffer(2.3) for l in WALKS]+[FORE,TERR,PLZ,CIRW,RSIDE,QUAY,HPAT,CYARD,YARD]).difference(U([RD.buffer(.3),GAR,LOB,RNG,CLB,PRO,CART,BARN]))
POOLS=[sbox(179.6,216,188.0,250).buffer(-1.6).buffer(1.6),sbox(219.0,216,227.4,250).buffer(-1.6).buffer(1.6),sbox(330,207.5,346,214.5).buffer(-2).buffer(2),sbox(362,207.5,378,214.5).buffer(-2).buffer(2)]
CLUB=U([sbox(-20,20,300,215),sbox(20,200,232,330),sbox(280,40,456,256),FLD,PUTT.buffer(6),HPAT.buffer(8),MAINT.buffer(12)])
TRAM={"tr-garage":(222,78,"Garage"),"tr-circle":(288,146,"Arrival Circle"),"tr-lobby":(172,209.6,"Lobby"),"tr-range":(236,324,"The Range"),"tr-club":(424,206,"Clubhouse"),"tr-short":(388,33,"Short Course"),"tr-half":(884,338,"Halfway House"),"tr-turn":(806,690,"Hole 3")}
# ── sand: next to the greens and along the fairways, never on top of anything else
def clear(q,own,m=5):
    if q.intersects(U([WATER.buffer(4),BLD.buffer(8),RD.buffer(6),HARD0.buffer(5),FLD.buffer(6),PUTT.buffer(6)])): return False
    for h in ALLH:
        if h is own: continue
        if q.distance(h["fair"])<m or q.distance(h["fringe"])<m or any(q.distance(t)<m for t in h["tees"]): return False
    return all(q.distance(s)>3 for h in ALLH for s in h["sand"])
for h in ALLH:
    R=h["R"]; s_=h["par"]==3 and h["L"]<125; gx,gy=h["l"].coords[-1]; n=0; want=2 if s_ else R.choice((3,3,4))
    for a in (h["a"]+math.pi+.9,h["a"]+math.pi-.95,h["a"]+.35,h["a"]-1.2,h["a"]+1.5):
        if n>=want: break
        a+=R.uniform(-.2,.2); r=(13.6 if s_ else 21.5)*R.uniform(.97,1.08); q=blob(gx+r*math.cos(a),gy+r*math.sin(a),(4.2 if s_ else 7.6)*R.uniform(.85,1.2),(2.6 if s_ else 4.1)*R.uniform(.85,1.15),int(gx*7+a*50),a+math.pi/2,.2,8).difference(h["fringe"].buffer(1.2))
        if q.geom_type=="Polygon" and q.area>9 and clear(q,h): h["sand"].append(q); n+=1
    if h["par"]>3:
        for f in ((.48,.70) if h["par"]==4 else (.40,.62,.82)):
            for sd in R.sample((1,-1),2):
                t=h["L"]*(f+R.uniform(-.04,.04)); p=h["l"].interpolate(t); ux,uy=dirn(h["l"],t); w=next((u for u in np.arange(6,30,.5) if not h["fair"].contains(Point(p.x-uy*u*sd,p.y+ux*u*sd))),16)+1.0; q=blob(p.x-uy*w*sd,p.y+ux*w*sd,9.0*R.uniform(.8,1.2),4.6*R.uniform(.85,1.2),int(p.x+f*99),math.atan2(uy,ux)+R.uniform(-.3,.3),.22,9)
                if clear(q,h): h["sand"].append(q); break
SAND=U([s for h in ALLH for s in h["sand"]]); FAIR=U([h["fair"] for h in ALLH]).difference(WATER.buffer(2.5)); GREENS=U([h["fringe"] for h in ALLH]+[PUTT.buffer(2)]); TEES=U([t for h in ALLH for t in h["tees"]])
# ── cart paths find their own way: around everything, through the trees, sharing the path wherever they can
ST=3.0; NX,NY=int(1150/ST),int(1060/ST); PX0,PY0=-60,-250
def ras(q,m=0):
    a=np.zeros((NY,NX),np.uint8); q=q.buffer(m) if m else q
    for z in getattr(q,"geoms",[q]):
        if z.geom_type!="Polygon" or z.is_empty: continue
        cv2.fillPoly(a,[np.int32([((x-PX0)/ST*16,(y-PY0)/ST*16) for x,y in z.exterior.coords])],1,8,4)
        for h in z.interiors: cv2.fillPoly(a,[np.int32([((x-PX0)/ST*16,(y-PY0)/ST*16) for x,y in h.coords])],0,8,4)
    return a>0
CACHE="/tmp/golf_paths_v3.json"; KEY=str(hash((len(HO),tuple(round(h["L"],1) for h in ALLH),tuple(YD.values()))))
def route():
    from skimage.graph import MCP_Geometric
    cost=np.full((NY,NX),3.0,np.float32); cost[ras(FAIR,5)]=16; cost[ras(FAIR)]=60; cost[ras(U([GREENS,TEES]),5)]=30; cost[ras(U([GREENS,TEES]))]=400; cost[ras(SAND,3.5)]=300; cost[ras(U([WATER,LAG]),6)]=2500; cost[ras(BLD,5)]=2500; cost[ras(FLD,5)]=2500; cost[ras(MINI,2)]=2500; cost[ras(RD,1)]=160; cost[ras(POOLS and U(POOLS),1)]=2500; cost[:2]=cost[-2:]=9999; cost[:,:2]=cost[:,-2:]=9999; cost[ras(sbox(-60,-250,320,-60))]=9999; cost[ras(sbox(-60,560,170,820))]=2500
    out=[]; ij=lambda p:(int((p[1]-PY0)/ST),int((p[0]-PX0)/ST))
    def go(a,b):
        m=MCP_Geometric(cost); m.find_costs([ij(a)],[ij(b)]); P=m.traceback(ij(b)); 
        for i,j in P: cost[max(0,i-0):i+1,max(0,j-0):j+1]=np.minimum(cost[max(0,i-0):i+1,max(0,j-0):j+1],1.0)
        out.append([a]+[(PX0+(j+.5)*ST,PY0+(i+.5)*ST) for i,j in P[1:-1]]+[b]); return b
    def side(h,t,w,o=None):   # the freer side of the hole at t
        p=h["l"].interpolate(t); ux,uy=dirn(h["l"],t); c=[(p.x-uy*w*s,p.y+ux*w*s) for s in (1,-1)]; f=lambda q:cost[ij(q)]+(.004*math.dist(q,o) if o else 0); return min(c,key=f)
    for H,start,end in ((HO,(414,250),(430,206)),(SH,(384,44),(384,40))):
        cur=start
        for k in sorted(H):
            h=H[k]; s_=H is SH; tee=side(h,4,9 if s_ else 11,cur); cur=go(cur,tee)
            if not s_: m=side(h,h["L"]*.55,27,cur); cur=go(cur,m)
            g=side(h,h["L"]-2,15 if s_ else 25,cur); cur=go(cur,g)
            if k==9 and not s_: cur=go(cur,(414,250)); cur=(436,150); 
        go(cur,end)
    for a,b in (((436,150),(384,44)),((884,338),(860,366)),((806,690),(790,700)),((226,684),(300,664)),((414,250),(430,206)),((432,142),(436,150)),((292,274),(284,262)),((262,318),(292,274))): go(a,b)
    return out
def load():
    if os.path.exists(CACHE): d=json.load(open(CACHE)); 
    else: d=route(); json.dump([[list(map(float,p)) for p in q] for q in d],open(CACHE,"w"))
    return d
CPL=[]
for P in load():
    if len(P)<3: continue
    l=LineString(P).simplify(2.6); q=np.array([l.interpolate(t).coords[0] for t in np.linspace(0,l.length,max(3,int(l.length/11)))]); w=np.pad(q,((1,1),(0,0)),mode="edge"); s=(w[:-2]+2*w[1:-1]+w[2:])/4; s[0],s[-1]=q[0],q[-1]; CPL.append(LineString(curve(s,False,4)))
CARTP=U([l.buffer(1.55) for l in CPL]).buffer(1.1).buffer(-1.1); CARTP=U([PC(z.exterior,[h for h in z.interiors if PC(h).area>60]) for z in getattr(CARTP,"geoms",[CARTP])]).difference(U([RD.buffer(.2),BLD.buffer(1),WATER.buffer(1),U(POOLS)]))
# ── storage sheds tucked into the trees
def spots(n=14):
    R=random.Random(8); o=[]; no=U([FAIR.buffer(9),GREENS.buffer(10),TEES.buffer(8),SAND.buffer(6),WATER.buffer(9),CLUB.buffer(4),RD.buffer(12),LAG.buffer(12),*[l.buffer(9) for l in SID.values()],*[l.buffer(10) for l in MID.values()]])
    cp=CARTP
    for _ in range(6000):
        p=Point(R.uniform(240,1060),R.uniform(-225,770))
        if len(o)<n and not no.contains(p) and 9<cp.distance(p)<16 and all(p.distance(q)>120 for q in o): o.append(p)
    return [(p.x,p.y) for p in o]
SHED=spots()
if __name__=="__main__":
    print("par",sum(PAR.values()),"yards",sum(YD.values()),YD); print("short",sum(SYD.values()),SYD); bad=[]
    H=[(f"h{k}",h) for k,h in HO.items()]+[(f"s{k}",h) for k,h in SH.items()]
    for i,(n,h) in enumerate(H):
        A=U([h["fair"],h["fringe"]]+h["tees"])
        for m,j in H[i+1:]:
            d=A.distance(U([j["fair"],j["fringe"]]+j["tees"]))
            if d<7: bad.append((n,m,round(d,1)))
        for nm,q in (("bld",BLD),("water",WATER),("road",RD),("hard",HARD0),("range",FLD),("putt",PUTT),("lag",LAG)):
            d=A.distance(q)
            if d<4: bad.append((n,nm,round(d,1)))
    print("close",bad); print("path on green/tee/sand/water",[round(CARTP.intersection(q).area) for q in (GREENS,TEES,SAND,WATER)],"fairway",round(CARTP.intersection(FAIR).area)); print("sheds",len(SHED),"garage m2",round(GAR.area))
    k=1.5; x0,y0,x1,y1=-66,-500,1106,824; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(120,170,110),np.uint8)
    def dr(q,c):
        m=np.zeros(im.shape[:2],np.uint8)
        for z in getattr(q,"geoms",[q]):
            if z.geom_type=="Polygon" and not z.is_empty: t=np.zeros_like(m); cv2.fillPoly(t,[np.int32([((x-x0)*k,(y-y0)*k) for x,y in z.exterior.coords])],255); [cv2.fillPoly(t,[np.int32([((x-x0)*k,(y-y0)*k) for x,y in h.coords])],0) for h in z.interiors]; m|=t
        im[m>0]=c
    for q,c in ((FAIR,(140,215,160)),(U([h["fringe"] for h in ALLH]),(120,230,140)),(U([h["green"] for h in ALLH]+[PUTT]),(90,200,90)),(TEES,(255,255,255)),(SAND,(190,230,245)),(LAG,(200,140,60)),(WATER,(210,160,80)),(FLD,(150,220,150)),(MINI,(140,230,200)),(RD,(110,110,110)),(HARD0,(200,210,215)),(CARTP,(210,215,235)),(BLD,(70,120,190)),(U(POOLS),(230,180,90))): dr(q,c)
    [cv2.circle(im,(int((x-x0)*k),int((y-y0)*k)),6,(0,0,255),-1) for x,y in SHED]; [cv2.circle(im,(int((x-x0)*k),int((y-y0)*k)),7,(255,0,255),-1) for x,y,_ in TRAM.values()]
    [cv2.putText(im,str(n),(int((h["l"].coords[-1][0]-x0)*k)-8,int((h["l"].coords[-1][1]-y0)*k)+6),0,.6,(0,0,0),2) for n,h in H]
    for x in range(0,1101,100): cv2.line(im,(int((x-x0)*k),0),(int((x-x0)*k),im.shape[0]),(150,190,150),1); cv2.putText(im,str(x),(int((x-x0)*k),12),0,.4,(0,0,200),1)
    for y in range(-500,801,100): cv2.line(im,(0,int((y-y0)*k)),(im.shape[1],int((y-y0)*k)),(150,190,150),1); cv2.putText(im,str(y),(2,int((y-y0)*k)),0,.4,(0,0,200),1)
    cv2.imwrite("/tmp/plan.png",im)
