# ═════════ Fiesta Plaza: the dance floor, Casa del Sol, Brasa, the ice cream stand, El Mercado and the flower-colored streets
FQ=random.Random(31)
for n_,c in dict(fpink="#e8558a",fturq="#27b5b0",fyel="#f3bb3a",forg="#ee7f35",fpur="#8d57b8",flime="#8dbf46",fred="#d8413a",fblu="#3486c8",fcrm="#f8e6c4").items(): M(n_,c,.85,.1,.5,.2)
M("clay","#c4613c",.85,.22,.9,.6,"course",.75); M("clayd","#a94d2e",.85,.22,.9,.6,"course",.75); FCOL=("fpink","fturq","fyel","forg","fpur","flime","fblu","fred")
def casita(x,y,w,d,H,wall,yaw=0,arch=True,awn=None,name=None,roof=None,terr=False,par=True):   # a bright adobe house: curved top on the front wall, tile roof or a terrace
    b=B(x,y,yaw); q=b.rect(w,d,0,d/2); roof=roof or "clay"; b.prism(q,0,H,wall,"fcrm")
    if terr: b.rim(q,H,.5,1.0,wall); [b.box(1.2,1.0,H,H+.8,"clayd","leaf1",cx=u,cy=v) for u,v in ((-w*.33,d*.75),(w*.33,d*.3))]; b.box(w*.5,d*.4,H+2.4,H+2.6,"wood","wood",cx=0,cy=d*.55); [b.cyl(.1,H,H+2.4,"wood",cx=u,cy=v,n=5) for u in (-w*.24,w*.24) for v in (d*.37,d*.73)]
    else: b.hip(w,d,H,min(w,d)*.26,roof,cy=d/2,o=.7,th=.3)
    if par: P_=[(-w/2,0,H-.2),(w/2,0,H-.2),(w/2,0,H+.7),(w*.32,0,H+.8)]+[(w*.32*math.cos(t),0,H+.8+1.6*math.sin(t)) for t in np.linspace(.1,math.pi-.1,12)]+[(-w*.32,0,H+.8),(-w/2,0,H+.7)]; b.face(P_,wall); P2=[(u,.5,z) for u,_,z in P_]; b.face(P2[::-1],wall); [b.face([P_[(i+1)%len(P_)],P_[i],P2[i],P2[(i+1)%len(P_)]],"fcrm") for i in range(2,len(P_))]; b.box(1.1,.2,H+.5,H+1.6,"winlit","fcrm",cy=-.08)
    n=max(2,round(w/3)); fl=2 if H>6.4 else 1
    for f in range(fl):
        for j in range(n):
            u=-w/2+w/n*(j+.5); z=1.0+f*3.5; 
            if f==0 and arch: pts=[(u-.95,-.05,.2),(u+.95,-.05,.2)]+[(u+.95*math.cos(t),-.05,2.0+.95*math.sin(t)) for t in np.linspace(0,math.pi,9)]; b.face(pts,"winlit" if j%2 else "glassd"); [b.box(.22,.16,.1,2.0,"fcrm","fcrm",cx=u+o,cy=-.1) for o in (-1.05,1.05)]
            else: b.box(1.2,.12,z,z+1.7,"glassd" if j%2 else "winlit","fcrm",cx=u,cy=-.07); [b.box(.45,.14,z,z+1.7,FCOL[(j+int(x))%8],"fcrm",cx=u+o,cy=-.1) for o in (-.86,.86)]; b.box(1.7,.55,z-.35,z-.08,"clayd","leaf1",cx=u,cy=-.3); [ball(b,u+o,-.32,z+.02,.2,.2,.18,FQ.choice(("fpink","fred","fyel")),5,3) for o in (-.5,0,.5)]
    if awn: b.awning((-w*.44,-.05),(w*.44,-.05),3.1,1.7,.55,awn,"fcrm")
    b.names=[wall if q_=="trim" else q_ for q_ in b.names]; b.done("casita"); solid.append(aff.rotate(sbox(x-w/2-.8,y-d-.8,x+w/2+.8,y+1.8),-yaw,origin=(x,y)))
    if name: a=math.radians(yaw); letter(name,x+.3*math.sin(a),-y-.35*math.cos(a),H-1.0,.8,a,"icel" if "icel" in MATS else "white",d=.12)
def papel(p,q,z=6.2,sag=1.1,n=None):   # strings of cut-paper flags
    b=B(); b.fine=True; L=math.hypot(q[0]-p[0],q[1]-p[1]); n=n or max(5,int(L/1.25)); P_=[(p[0]+(q[0]-p[0])*u,-(p[1]+(q[1]-p[1])*u),z-sag*4*u*(1-u)) for u in np.linspace(0,1,n+1)]; tube(b,P_,.03,"iron2",3,False); ux,uy=(q[0]-p[0])/L*.55,-(q[1]-p[1])/L*.55
    for k in range(n): a,c=P_[k],P_[k+1]; m=[(a[i]+c[i])/2 for i in range(3)]; f=[(m[0]-ux,m[1]-uy-.45,m[2]-1.35),(m[0]+ux,m[1]+uy-.45,m[2]-1.35),(m[0]+ux,m[1]+uy,m[2]),(m[0]-ux,m[1]-uy,m[2])]; b.face(f,FCOL[k%8]); b.face(f[::-1],FCOL[k%8])
    b.done("papel")
# ── Casa del Sol: a hacienda around a courtyard, bell wall over the door, patio in front
x0,y0,x1,y1=CASA.bounds; cx=(x0+x1)/2; b=B(cx,0); w=x1-x0
def wing(cx_,yc,w_,d_,H,wall="fyel"): b.box(w_,d_,0,H,wall,wall,cx=cx_,cy=-yc); b.hip(w_,d_,H,2.4,"clay",cx=cx_,cy=-yc,o=.8,th=.3)
wing(0,y0+2.4,w,4.8,5.6); wing(-w/2+2.8,(y0+y1)/2,5.6,y1-y0-2,5.6); wing(w/2-2.8,(y0+y1)/2,5.6,y1-y0-2,5.6); wing(0,y1-4.2,w,5.0,5.2); b.box(w-10,y1-y0-9,0,.2,"clayd","fcrm",cy=-(y0+y1)/2+.6); b.cyl(2.0,.2,.9,"fturq","aqua" if "aqua" in MATS else "lakes",cy=-(y0+y1)/2+1.4,n=8); b.cyl(.4,.9,2.4,"fcrm","lakes",cy=-(y0+y1)/2+1.4,n=8); yf=-(y1-1.7); n=9
for j in range(n):
    u=-w/2+w/n*(j+.5)
    if abs(u)<4: continue
    pts=[(u-1.5,yf-.06,.2),(u+1.5,yf-.06,.2)]+[(u+1.5*math.cos(t),yf-.06,2.7+1.5*math.sin(t)) for t in np.linspace(0,math.pi,11)]; b.face(pts,"winlit"); [b.box(.3,.3,.1,2.8,"fcrm","fcrm",cx=u+o,cy=yf-.12) for o in (-1.65,1.65)]; b.box(2.6,.7,.1,.7,"clayd","leaf1",cx=u,cy=yf-.6); [ball(b,u+o,yf-.6,.85,.3,.3,.28,FQ.choice(("fpink","fred","fpur")),6,4) for o in (-.9,-.3,.3,.9)]
P_=[(-6,yf-.7,0),(6,yf-.7,0),(6,yf-.7,7.6),(4.2,yf-.7,7.9),(4.0,yf-.7,9.4),(2.6,yf-.7,9.7)]+[(2.6*math.cos(t),yf-.7,10.2+2.4*math.sin(t)) for t in np.linspace(0,math.pi,14)]+[(-2.6,yf-.7,9.7),(-4.0,yf-.7,9.4),(-4.2,yf-.7,7.9),(-6,yf-.7,7.6)]; Pb=[(u,yf+.5,z) for u,_,z in P_]; b.face(P_,"fcrm"); b.face(Pb[::-1],"fcrm"); [b.face([P_[(i+1)%len(P_)],P_[i],Pb[i],Pb[(i+1)%len(P_)]],"forg") for i in range(len(P_))]
for u,z,r in ((0,10.4,.95),(-2.6,7.7,.62),(2.6,7.7,.62)): b.face([(u+r*math.cos(t),yf-.78,z+r*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]],"sblk"); b.cyl(r*.55,z-r*.6,z+r*.35,"gold2","gold2",cx=u,cy=yf-1.0,n=10,r1=r*.25)
b.face([(-1.7,yf-.8,.1),(1.7,yf-.8,.1)]+[(1.7*math.cos(t),yf-.8,3.0+1.7*math.sin(t)) for t in np.linspace(0,math.pi,12)],"woodd")
for k in range(16): a=k*.3927; b.box(.24,.1,1.05,1.7 if k%2 else 2.0,"fyel","fyel",cx=0,cy=0) if False else None
b.names=["clayd" if q=="trim" else q for q in b.names]; b.done("casa"); letter("CASA DEL SOL",cx,yf-1.1,5.3,1.15,0,"fred",d=.2); solid.append(sbox(x0-1,y0-1,x1+1,y1+.6)); UC=[umbrella(a,"white") for a in ("fred","forg","fturq","fyel")] if True else None
[put(UC[k%4],x,253.4+(k%2)*1.4,.95,k) for k,x in enumerate((994,999.4,1004.8,1023.4,1028.8,1034))]; solid.append(sbox(991,251,1008,256.6)); solid.append(sbox(1020,251,1037,256.6))
# ── the dance floor: bandstand on the east side, the ice cream cart, strings of paper flags from a pole in the middle
X,Y=FP[0]+17.6,FP[1]+.5; b=B(X,Y); b.cyl(6.0,0,1.1,"fturq","wood",n=16); b.cyl(6.1,1.0,1.2,"fpink",n=16); [b.cyl(.2,1.1,5.4,"fcrm",cx=5.2*math.cos(a),cy=5.2*math.sin(a),n=6) for a in np.arange(.4,6.6,.785)]; b.cyl(6.6,5.4,8.6,"fpink","fpink",n=16,r1=.7); b.cyl(6.7,5.1,5.5,"fyel",n=16); b.dome(1.0,8.5,1.2,"fyel",n=12,k=4)
for a,m in ((3.6,"fred"),(3.1,"sblk"),(2.6,"fturq"),(4.1,"forg")): u,v=3.0*math.cos(a),3.0*math.sin(a); b.cyl(.3,1.1,2.3,m,cx=u,cy=v,n=7,r1=.22); ball(b,u,v,2.6,.2,.2,.24,"peach",6,4); b.cyl(.62,2.72,2.78,"fyel",cx=u,cy=v,n=12); b.cyl(.22,2.78,3.05,"fyel",cx=u,cy=v,n=8,r1=.12)
b.done("bandstand"); solid.append(Point(X,Y).buffer(7))
X,Y=FP[0]-14.5,FP[1]+7; b=B(X,Y); b.box(5.6,3.6,0,1.2,"fpink","fcrm"); [b.box(.7,.1,.1,1.1,"fturq","fturq",cx=u,cy=-1.84) for u in (-2.1,-.7,.7,2.1)]; [b.cyl(.12,1.2,3.7,"fcrm",cx=u,cy=v,n=6) for u in (-2.6,2.6) for v in (-1.6,1.6)]
for k in range(8): b.face([(-3.4+k*.85,-2.5,3.5),(-3.4+(k+1)*.85,-2.5,3.5),(-3.4+(k+1)*.85,0,4.9),(-3.4+k*.85,0,4.9)],"fturq" if k%2 else "fpink"); b.face([(-3.4+(k+1)*.85,2.5,3.5),(-3.4+k*.85,2.5,3.5),(-3.4+k*.85,0,4.9),(-3.4+(k+1)*.85,0,4.9)],"fturq" if k%2 else "fpink")
b.cyl(.55,4.8,6.2,"wood","wood",n=10,r1=.62) if False else None; b.box(.24,.2,4.8,5.8,"wood","wood"); b.prism([(-.7,-.35),(.7,-.35),(.7,.35),(-.7,.35)],5.7,7.7,"fpink","fpink"); b.box(1.42,.72,6.9,7.2,"fturq","fturq"); b.done("paleteria"); solid.append(Point(X,Y).buffer(4))
b=B(FP[0]-1,FP[1]); b.cyl(1.3,0,.6,"fturq","fyel",n=8); b.cyl(.16,.6,9.4,"fcrm",n=7); ball(b,0,0,9.7,.5,.5,.5,"fyel",9,6); b.done("pole"); solid.append(Point(FP[0]-1,FP[1]).buffer(1.6)); [papel((FP[0]-1,FP[1]),(FP[0]-1+25.5*math.cos(a),FP[1]+16.6*math.sin(a)),7.4,.8) for a in np.arange(.2,6.3,.6283)]
b=B(); DAN=[]
for k in range(9):   # dancers in wide bright skirts
    a=k*.698; x,y=FP[0]-1+9.2*math.cos(a),FP[1]+6*math.sin(a); b.cyl(1.05,.25,1.15,FCOL[k%8],FCOL[k%8],cx=x,cy=-y,n=12,r1=.2); b.cyl(1.1,.2,.36,"fcrm",cx=x,cy=-y,n=12); b.cyl(.2,1.1,1.55,"fcrm",cx=x,cy=-y,n=7); ball(b,x,-y,1.75,.18,.18,.2,"woodd",6,4)
b.done("dancers")
# ── El Mercado comes first: a market street with colorful houses on both sides, leading to the dance floor at the end
casita(910.4,248.6,9,9.4,8.4,"fpink",-14,True,"fturq"); casita(920,251.0,9.6,10,6.4,"fturq",-12,True,"fcrm"); casita(930.2,253.0,10,10.4,8.6,"forg",-10,True,"fyel"); casita(940.4,254.6,9.6,10,6.6,"fpur",-7,True,"fpink"); casita(951.4,255.8,11.4,11,8.8,"fyel",-5,True,"fred","DULCERIA"); casita(962.4,256.8,9.6,10,6.4,"fblu",-4,True,"fcrm"); casita(972.4,257.4,9.4,10.4,8.4,"fred",-3,True,"fturq"); casita(981.6,257.6,8.4,10,6.6,"flime",0,True,"fyel")
casita(911.6,289.4,9.6,11,6.4,"flime",-20,True,"fpink"); casita(921.4,292.6,9.6,12,8.4,"fblu",-16,True,"fcrm"); casita(931.6,295.2,10,12.6,6.6,"fpink",-10,True,"fturq"); casita(945.6,296.9,16.6,13,7.4,"forg",-3,True,"fred","BRASA",terr=True); casita(959.4,297.6,9.6,12.6,8.6,"fturq",0,True,"fyel"); casita(969.6,297.0,9.8,12,6.4,"fyel",4,True,"fpink"); casita(979.6,295.6,9.6,11.6,8.6,"fpur",9,True,"fcrm"); casita(989,293.2,8.6,10,6.4,"fred",15,True,"fyel")
casita(1049.4,262.6,9,10,8.2,"fblu",24,True,"fyel"); casita(1050,277.6,9.4,10,6.4,"fpink",-14,True,"fturq"); casita(1041,292.4,10,10,8.4,"fyel",-32,True,"fcrm"); casita(1030,299.4,9.6,10,6.4,"fturq",-20,True)
def stall(x,y,yaw,m1,m2):   # a market stall piled with goods
    b=B(x,y); b.T=move(0,0,0,yaw); b.box(3.2,1.8,0,1.0,"wood","wood"); [b.cyl(.08,0,2.9,"wood",cx=u,cy=v,n=5) for u in (-1.6,1.6) for v in (-1,1)]; n=6
    for k in range(n): u0,u1=-2+4*k/n,-2+4*(k+1)/n; b.face([(u0,-1.6,2.6),(u1,-1.6,2.6),(u1,1.4,3.3),(u0,1.4,3.3)],m1 if k%2 else m2); b.face([(u0,-1.6,2.25),(u1,-1.6,2.25),(u1,-1.6,2.6),(u0,-1.6,2.6)],m1 if k%2 else m2)
    [ball(b,-1.3+j*.52,-.3+(j%2)*.4-.5,1.12,.24,.24,.2,FQ.choice(FCOL),6,4) for j in range(6)]; b.T=None; b.done("stall"); solid.append(Point(x,y).buffer(2.4))
for k,t in enumerate(np.arange(15,MKT.length-8,9.4)):   # stalls down both sides of the street, room to walk in the middle
    p,p2=MKT.interpolate(t),MKT.interpolate(t+1); L_=math.hypot(p2.x-p.x,p2.y-p.y); n_=((p2.y-p.y)/L_,-(p2.x-p.x)/L_); a=math.degrees(math.atan2(-(p2.y-p.y),p2.x-p.x)); stall(p.x+n_[0]*5.4,p.y+n_[1]*5.4,a,FCOL[k%8],"fcrm" if k%2 else FCOL[(k+3)%8]); stall(p.x-n_[0]*5.4,p.y-n_[1]*5.4,a+180,FCOL[(k+4)%8],"fcrm" if k%2==0 else FCOL[(k+6)%8]); papel((p.x+n_[0]*8.6+4,p.y+n_[1]*8.6),(p.x-n_[0]*8.6+4,p.y-n_[1]*8.6),6.8,.8) if k%2==0 else None
# the garden round on the way to Liberty Square: a small kiosk with roses around it
b=B(846,258); b.cyl(4.0,0,.8,"fcrm","fturq",n=8); [b.cyl(.15,.8,4.2,"white" if "white" in MATS else "fcrm",cx=3.5*math.cos(a),cy=3.5*math.sin(a),n=6) for a in np.arange(.39,6.5,.785)]; b.cyl(4.6,4.2,6.4,"fturq","fturq",n=8,r1=.5); b.dome(.7,6.3,.9,"fyel",n=10,k=3); b.done("kiosk"); solid.append(Point(846,258).buffer(4.6))
