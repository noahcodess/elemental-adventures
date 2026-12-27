# ═════════ the park tram: it opened with the park and runs on the ground, beside the walkways and behind the lands
M("tcream","#f6eccf",.45,.06,.3,.05,spec=.5); M("tgrn","#1f6a4f",.4,.08,.3,.05,spec=.6); M("tgrnd","#174d3a",.45,.08); M("tcreamd","#e2d6b2",.55,.06); M("sigr","#e23b32",.4,.05,1,0,emit=.8); M("sigw","#f7f3ea",.6,.05)
def along_(l,t): p,q=l.interpolate(max(0,t-.4)),l.interpolate(min(l.length,t+.4)); m=l.interpolate(t); return m.x,m.y,math.degrees(math.atan2(-(q.y-p.y),q.x-p.x))
def tcar(b,x,y,yaw,end=0,L=8.4):   # one section of a street tram: low floor, big windows, rounded nose
    T0=getattr(b,"T",None); b.T=move(x,-y,0,yaw); h=1.3
    if end: s=end; body=[(-s*L/2,-h),(s*(L/2-1.7),-h),(s*(L/2-.5),-h*.82),(s*(L/2+.15),-h*.42),(s*(L/2+.3),0),(s*(L/2+.15),h*.42),(s*(L/2-.5),h*.82),(s*(L/2-1.7),h),(-s*L/2,h)]; body=body if s>0 else body[::-1]
    else: body=[(-L/2,-h),(L/2,-h),(L/2,h),(-L/2,h)]
    b.prism(body,.22,1.15,"tgrn","tgrn"); b.prism(moff(body,.04),1.0,1.16,"gold2","gold2"); b.prism(moff(body,-.05),1.15,2.55,"glassd","glassd"); b.prism(moff(body,.02),2.5,2.85,"tcream","tcream"); b.prism(moff(body,-.3),2.85,3.02,"tcream","tcream")
    [b.box(.16,2.64,1.15,2.55,"tcream","tcream",cx=-L/2+.5+k*(L-1.0-(1.6 if end else 0))/5+(1.6 if end<0 else 0)) for k in range(6)]; b.box(3.4 if not end else 2.4,1.5,3.02,3.42,"tcreamd","tgrn",cx=-end*1.0); b.box(1.2,.5,3.42,3.5,"metal","metal",cx=-end*1.0)
    if end: [ball(b,end*(L/2+.02),k*.8,.85,.2,.2,.17,"bulbs",6,4) for k in (-1,1)]
    b.T=T0
def train(l,t0,n=3):   # one tram: three sections with bellows between them
    b=B()
    for i in range(n):
        tcar(b,*along_(l,t0+i*9.0),(-1 if i==0 else 1 if i==n-1 else 0))
        if i: x,y,a=along_(l,t0+i*9.0-4.5); b.T=move(x,-y,0,a); b.box(.9,2.2,.4,2.75,"sblk","sblk"); b.T=None
    b.done("tram"); TRAINS.append((t0-5,t0+(n-1)*9.0+5))
TRAINS=[]; at=lambda x,y:TRL.project(Point(x,y)); tm,tl=at(641,597.4),at(664,217.7)
train(TRL,tm-9,3); train(TRL,tl-9,3); train(TRL,at(862,600),3); train(TRL,at(388.6,330),3); train(TRL,at(1080,560),3)
def shelter_(x,y,L,name,yn):   # iron and glass platform roof, with a name board; the platform is south of the track
    b=B(x,y); n=int(L/5.5)
    for k in range(n+1): u=-L/2+1+(L-2)*k/n; b.cyl(.26,.0,.7,"marble",cx=u,cy=-.4,n=8,r1=.18); b.cyl(.13,.7,3.9,"green9",cx=u,cy=-.4,n=7); [stick(b,(u,-.4,3.0),(u,-.4+s*1.6,3.85),.07,"green9",5) for s in (-1,1)]
    b.hip(L,4.6,3.9,1.2,"copg",cy=-.2,o=.3,flat=.34); [b.box(L*.86,.12,3.75,3.95,"gold2","gold2",cy=s*2.4) for s in (-1,1)]; [bench(b,-L/2+4+k*7.5,-1.2) for k in range(int((L-6)/7.5)+1)]
    b.box(L*.34,.3,4.7,6.3,"tgrnd","tgrnd",cy=-1.6); b.box(L*.35,.36,6.2,6.4,"gold2","gold2",cy=-1.6); b.done("station"); letter(name,x,-y-1.8,4.95,.86,0,"bulbs",d=.12); solid.append(sbox(x-L/2,y-1.5,x+L/2,y+2.6))
shelter_(641,602.8,32,"MAIN ENTRANCE",0); shelter_(664.5,223.6,34,"LIBERTY SQUARE",0); shelter_(495,645.8,34,"TUNDRA FOREST",0)
b=B(1075.2,378); 
for u in np.linspace(-13,13,6): b.cyl(.26,0,.7,"marble",cx=.4,cy=u,n=8,r1=.18); b.cyl(.13,.7,3.9,"green9",cx=.4,cy=u,n=7)
b.hip(4.6,30,3.9,1.2,"copg",o=.3,flat=.34); [b.box(.12,26,3.75,3.95,"gold2","gold2",cx=s*2.4) for s in (-1,1)]; b.box(9.6,.3,4.4,6.0,"tgrnd","tgrnd",cy=-15.2); b.box(9.9,.36,5.9,6.1,"gold2","gold2",cy=-15.2); b.done("station"); letter("WONDER GARDENS",1075.2,-378-15.45,4.7,.8,0,"bulbs",d=.12); solid.append(sbox(1072,362,1078.5,395))
def gate_(x,y,yaw,arm=7.0,down=False):   # a striped arm on a post with two red lights
    b.T=move(x,-y,0,yaw); b.box(.7,.7,0,1.2,"sblk","sblk"); b.cyl(.12,1.2,3.6,"sigw",n=7); b.box(1.5,.14,2.9,3.3,"sblk","sblk"); [ball(b,k*.5,-.12,3.1,.2,.12,.2,"sigr",7,5) for k in (-1,1)]; T1=b.T; b.T=T1@move(0,.25,1.15,0,-4 if down else -58); n=8
    for k in range(n): b.box(arm/n,.16,-.13,.13,"sigr" if k%2 else "sigw","sigr" if k%2 else "sigw",cx=.4+arm/n*(k+.5))
    b.T=None
b=B()
for x,y,w,rot in XING:
    t=at(x,y); _,_,a=along_(TRL,t); ca,sa=math.cos(math.radians(a)),-math.sin(math.radians(a)); nx_,ny_=-sa,ca; dn=any(abs(t-(u+v)/2)<(v-u)/2+16 for u,v in TRAINS[2:])
    for side in (-1,1):   # two gates on each side of the track, one from each edge of the walkway
        for e in (-1,1): px=x+ca*e*(w/2+.9)+nx_*side*(TRW+1.3); py=y+sa*e*(w/2+.9)+ny_*side*(TRW+1.3); gate_(px,py,a+(180 if e>0 else 0),min(7.5,w*.46),dn); solid.append(Point(px,py).buffer(.8))
b.done("crossings")
# a low green railing along the track wherever guests are close by, open at the crossings and platforms
b=B(); b.fine=True; OPEN=U([aff.rotate(sbox(x-w/2-.8,y-6,x+w/2+.8,y+6),0) for x,y,w,_ in XING]+[plat.buffer(.6),street.buffer(1),WW.buffer(6.6),EW.buffer(6.6)])
for s in (-1,1):
    q=off(TRL,s*(TRW+.45)).difference(OPEN).intersection(sbox(VIEW[0]-10,VIEW[1],VIEW[2]+10,VIEW[3]))
    for l in getattr(q,"geoms",[q]):
        if l.length<4: continue
        n=int(l.length/2.4); P_=[l.interpolate(l.length*k/n) for k in range(n+1)]
        for p in P_: stick(b,(p.x,-p.y,0),(p.x,-p.y,1.05),.07,"green9",4)
        for z in (.55,1.0): tube(b,[(p.x,-p.y,z) for p in P_],.05,"green9",4,False)
b.done("railing"); solid.append(tramw.buffer(.7))
