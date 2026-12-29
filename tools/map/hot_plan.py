"""Celestia Gardens Resort, across the river from Celestial Park. Runs inside cel_plan.py when HOTEL is 1, 2 or 3 (three layouts of the same hotel). Same meters as the park."""
HL=int(os.environ["HOTEL"]); VIEW=(296,-60,690,424); G0=(226,-92,722,456); HY=208
HD=19.0; FH=3.5; GF=5.6     # how deep a wing is, one floor, the ground floor
arcp=lambda c,r,a0,a1,n=40:[(c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
# the outline of the river's east bank and the lagoon's round end
_sh2=[(-270,364),(-60,361.6),(-10,358),(40,356),(100,357.4),(144,358),(200,357.4),(250,358.4),(300,356.4),(345,357),(420,357),(480,357),(540,361),(590,372),(630,392),(652,420),(656,452)]; LAG=PC(sc(*_sh2).coords[:]+[(640,490),(-270,490)]); SEA=U([LAG,RIV]).buffer(2).buffer(-2)
if HL==1:    # The Crescent: one long curve hugging the park, pool garden behind it
    NAME="The Crescent"; HC=(462,HY); HRR=17.5; WNG=[LineString(arcp((292,HY),170,-6.2,-41.5)),LineString(arcp((292,HY),170,6.2,41.5))]; FL=[(9,10,8,9,7,6),(8,7,10,8,9,6)]; WL_=[(1.7,.85,1.75,.8,1.4,1.0),(1.35,1.6,.85,1.7,.8,1.2)]
    LOOPC=(516,196,25,20); RDH=[sc((560,-100),(560,40),(556,110),(546,160),(538,184))]; HLOT=sbox(582,34,676,178); HDR=[LineString([(560,70),(584,70)]),LineString([(557,140),(584,140)])]; POOLC=(560,288,0); PC2=(505,196)
    TERR=PC([(424,190),(446,184),(450,208),(446,232),(424,226)]); BX=424
    HP=[sc((452,146),(438,145),(425,138),(412,126)),sc((452,272),(434,268),(424,254),(427,242),(432,228)),sc((412,126),(411,116),(420,107)),sc((478,238),(488,250),(506,262),(520,268)),sc((437,322),(446,336),(452,350)),sc((520,300),(490,322),(462,338),(452,346))]
elif HL==2:  # The Courtyard: a horseshoe that opens to the river, pool in the middle
    NAME="The Courtyard"; HC=(545,HY); HRR=17.5; WNG=[LineString([p for p in arcp((482,HY),63,-17,-90)]+[(470,145),(424,145)]),LineString([p for p in arcp((482,HY),63,17,90)]+[(470,271),(424,271)])]; FL=[(8,9,8,8,7,6),(7,8,6,7,5,4)]; WL_=[(1.4,.8,1.6,.8,1.7,1.0),(1.2,.8,1.7,.8,1.6,1.1)]
    LOOPC=(600,196,25,20); RDH=[sc((600,-100),(600,60),(600,130),(600,178))]; HLOT=sbox(630,20,686,172); HDR=[LineString([(600,54),(632,54)]),LineString([(600,136),(632,136)])]; POOLC=(478,206,90); PC2=(589,196)
    TERR=PC([(414,192),(428,190),(430,208),(428,226),(414,224)]); BX=414
    HP=[sc((424,196),(446,176),(480,166),(508,178),(524,200)),sc((424,220),(446,240),(480,250),(508,238),(524,216)),sc((424,283),(422,310),(440,336),(452,350)),sc((560,240),(552,290),(500,330),(456,346))]
else:        # The Wings: the lobby stands right at the river and two wings sweep back from it
    NAME="The Wings"; HC=(446,HY); HRR=17.5; WNG=[LineString([(455,194),(478,170),(506,146),(536,126),(568,110)]),LineString([(455,222),(478,246),(506,270),(536,290),(568,306)])]; WNG=[LineString(sc(*w.coords).coords) for w in WNG]; FL=[(8,9,8,8,7,6),(8,9,7,8,6,5)]; WL_=[(1.5,.8,1.7,.8,1.6,1.0),(1.3,.8,1.8,.8,1.5,1.2)]
    LOOPC=(506,HY,24,19); RDH=[sc((612,-100),(612,60),(610,150),(596,196),(560,208),(530,208))]; HLOT=sbox(628,60,686,300); HDR=[LineString([(611,110),(630,110)]),LineString([(602,HY-20),(630,HY-20)])]; POOLC=(470,312,0); PC2=(496,HY)
    TERR=PC([(414,194),(428,190),(432,208),(428,226),(414,222)]); BX=414
    HP=[sc((432,184),(424,170),(424,150),(440,130)),sc((430,232),(424,248),(424,266),(436,282)),sc((452,344),(452,352))]
HWG=[]     # every block of the two wings: outline, floors, does it stand out a little
for w,fl,wl in zip(WNG,FL,WL_):
    n=len(fl); cut=np.r_[0,np.cumsum(wl)]; cut=cut/cut[-1]*w.length; L_=w.parallel_offset(HD/2,"left"); R_=w.parallel_offset(HD/2,"right")
    for i in range(n):
        tw=wl[i]<.9; o=2.2 if tw else (.5 if i%3==0 else 0); T=np.linspace(max(0,cut[i]-(.7 if tw else 0)),min(w.length,cut[i+1]+(.7 if tw else 0)),9); f=lambda t,s,d:(lambda p,q:(lambda dx,dy:(p.x-dy*s*d/math.hypot(dx,dy),p.y+dx*s*d/math.hypot(dx,dy)))(q.x-p.x,q.y-p.y))(w.interpolate(max(0,t-.2)),w.interpolate(min(w.length,t+.2)))
        HWG.append((PC([f(t,-1,HD/2+o) for t in T]+[f(t,1,HD/2+o) for t in T[::-1]]).buffer(0),fl[i],(0 if tw else 1+i%3)))
ROT=Point(HC).buffer(HRR,48); HOT=U([z for z,_,_ in HWG]+[ROT])
# ── the bridge: it starts at the hotel's own park gate, on the north side of the terrace, sweeps around over the river and lands on the River Walk
GTX,GTY=425.0,184.5          # the gate, where tickets get scanned
BCL=sc((352,160.4),(364,159.4),(378,158.2),(393,157.6),(406,159.4),(416.5,164.6),(423,173.4),(GTX,GTY-1.5)); BLN=BCL.length; TC=BCL.project(Point(391,157.7)); BH=6.6
BZ=lambda t:BH*(1-((t-TC)/(TC if t<TC else BLN-TC))**2)
BWD=lambda t:4.3+4.0*math.exp(-(t/8)**2)+2.7*math.exp(-((BLN-t)/7)**2)+2.5*math.exp(-((t-TC)/8.5)**2)
def bpt(t,q):    # a spot on the bridge: t meters from the park's end, q meters to the right of the middle
    p=BCL.interpolate(t); a,b=BCL.interpolate(max(0,t-.4)),BCL.interpolate(min(BLN,t+.4)); dx,dy=b.x-a.x,b.y-a.y; n=math.hypot(dx,dy); return p.x-dy/n*q,p.y+dx/n*q
BRG=PC([bpt(t,-BWD(t)) for t in np.linspace(0,BLN,70)]+[bpt(t,BWD(t)) for t in np.linspace(BLN,0,70)]).buffer(0)
LANDW=U([Point(343,160.6).buffer(9.6),sbox(320,155.6,344,165.6)]); GATEP=sbox(412.5,182,438.5,202).buffer(-3).buffer(3)
# ── the pool garden: a winding pool around a round pool bar, sun beds, cabanas
prt=lambda q:aff.translate(aff.rotate(q,POOLC[2],origin=(0,0)),POOLC[0],POOLC[1])
if HL!=2: HPOOL=prt(cv((-38,-13),(-27,-19),(-15,-14),(-12,-4),(-2,1),(10,-2),(17,-13),(29,-18),(39,-9),(37,6),(25,15),(8,19),(-10,18),(-27,12),(-37,0),n=9)); PBAR=prt(Point(0,-15.5)); SPA0=prt(ell(-34,20,3.2,3.2)); DECK=prt(cv((-50,-14),(-36,-30),(-10,-33),(16,-33),(40,-30),(51,-12),(48,12),(30,28),(4,32),(-24,28),(-44,16),n=9))
else: HPOOL=prt(cv((-30,-10),(-22,-19),(-8,-20),(4,-15),(18,-20),(29,-12),(31,4),(20,14),(6,10),(-6,15),(-20,16),(-30,6),n=9)); PBAR=prt(Point(0,-1)); HPOOL=HPOOL.difference(PBAR.buffer(7.4)); DECK=prt(ell(0,-2,40,29))
SPA=prt(ell(-34,20,3.2,3.2)) if HL!=2 else prt(ell(0,22.5,3.2,3.2))
if HL!=2: DECK=U([DECK,SPA.buffer(5)]).buffer(6).buffer(-6)
# ── roads, lot, paths
LX,LY,LA_,LB_=LOOPC; hrd=U([l.buffer(5.0) for l in RDH]+[ell(LX,LY,LA_+4.6,LB_+4.6).difference(ell(LX,LY,LA_-4.6,LB_-4.6))]+[l.buffer(4.2) for l in HDR]).buffer(4).buffer(-4).difference(HLOT); hloti=ell(LX,LY,LA_-4.6,LB_-4.6)
hrd=hrd.difference(HOT.buffer(2.5)); rd=U([rd,hrd]); lots=U([lots,HLOT.buffer(1.5)])
BANK=RIV.buffer(8.4).exterior; RPM=LineString([p for p in RIV.buffer(8.6).exterior.simplify(.3).coords if p[0]>384 and 128<p[1]<340]); RPM=RPM if RPM.length>60 else None
_rp=[]; 
for y in np.arange(132,344,6):
    q=RIV.intersection(LineString([(330,y),(470,y)])); _rp.append((max(q.bounds[2],0)+8.4,y))
RPM=sc(*([(427,196)]+[p for p in _rp if p[1]>202]+[(424,350),(452,351)]))       # the riverside walk, all the way down to the boats
DKH=sbox(434,343,478,358)
hpaths=U([RPM.buffer(2.9),TERR.buffer(3),GATEP,DECK,DKH]+[l.buffer(2.6) for l in HP]+[HOT.buffer(4.6),ell(LX,LY,LA_+8.6,LB_+8.6).difference(ell(LX,LY,LA_+4.9,LB_+4.9))]).buffer(1.2).buffer(-2.4).buffer(1.2)
hpaths=hpaths.difference(U([hrd.buffer(.3),HLOT.buffer(1.6),HPOOL.buffer(.9),RIV.buffer(2),SPA.buffer(.6)])); hpaths=U([z for z in getattr(hpaths,"geoms",[hpaths]) if z.area>50])
_in=U([z for z in getattr(paths,"geoms",[paths])]).difference(HG.buffer(5.4).difference(U([ell(*NODES[3][0],10.6,10),LOOPL.buffer(5),RWK.buffer(2.8)])))   # the old stub to the hotel is gone, the bridge took over
paths=U([_in,LANDW,hpaths]).difference(SEA.buffer(.6)); paths=U([paths,DKH]); paths=U([PC(z.exterior,[h for h in z.interiors if PC(h).area>42]) for z in getattr(paths,"geoms",[paths]) if z.area>60])
HG=LineString([(312,138),(312.5,138.5)]); NODES=NODES[:3]+[((316,140),10.6,10)]
GARD=U([GARD,HOT.buffer(26),hpaths.buffer(12),DECK.buffer(10),hrd.intersection(sbox(0,60,900,400)).buffer(9)]).buffer(16).buffer(-16).difference(lots); FIELD=PC([(-260,-120),(-4,-120),(20,-60),(8,0),(6,130),(30,150),(18,240),(34,300),(30,372),(-260,372)])
# ── how good are the views? every room on every floor: does its window face the fountain, and is anything in the way
def views():
    tot=ok=0; dst=[]
    for z,fl,_ in HWG:
        c=list(z.exterior.coords)
        for (ax,ay),(bx,by) in zip(c,c[1:]):
            L=math.hypot(bx-ax,by-ay); mx,my=(ax+bx)/2,(ay+by)/2; nx,ny=(by-ay)/L,-(bx-ax)/L
            if z.contains(Point(mx+nx*.3,my+ny*.3)): nx,ny=-nx,-ny
            if U([q for q,_,_ in HWG]+[ROT]).buffer(-.2).contains(Point(mx+nx*1.2,my+ny*1.2)): continue
            r=L/4.2*(fl-1); tot+=r; dx,dy=OR[0]-mx,OR[1]-my; d=math.hypot(dx,dy); cs=(dx*nx+dy*ny)/d
            if cs>math.cos(math.radians(50)) and not LineString([(mx+nx*1.5,my+ny*1.5),OR]).intersects(HOT.buffer(-.5)): ok+=r; dst.append((d,r))
    return round(tot),round(ok),round(sum(a*b for a,b in dst)/max(1,sum(b for _,b in dst)))
