# ═════════ Ignition Labs: gray paddocks of steel and concrete where the fire experiments happen
c_=open("coaster.py").read(); exec(c_[c_.index("def cat_"):]); LQ=random.Random(404); CAGE=[]
def ibeam(b,p,q,r=.30,m="pdk"): stick(b,p,q,r*1.35,m,4)
def flood(b,x,y,z,yaw=0,s=1.0):   # a bank of cold white floodlights
    b.box(2.6*s,.4,z,z+1.3*s,"pdk","pdk",cx=x,cy=y); [b.box(.95*s,.3,z+.18*s,z+1.1*s,"ltcy","ltcy",cx=x+q*1.0*s-.0,cy=y-.24) for q in (-.6,.6)]
def pwall(P0,P1,H=11,no=None,bay=8.4,solid_=True,lights=True):
    """a paddock wall: heavy steel frames with X bracing, panels of bars and plate, a glow along the bottom. Front on the right side of travel"""
    (x0,y0),(x1,y1)=P0,P1; L=math.hypot(x1-x0,y1-y0); yaw=math.degrees(math.atan2(-(y1-y0),x1-x0)); n=max(1,round(L/bay)); w=L/n; b=B(x0,y0,yaw)
    b.box(L+1.4,2.6,0,1.5,"cnc2","cnc",cx=L/2); b.box(L,.5,1.5,1.95,"glow","glow",cx=L/2,cy=-.7)
    for i in range(n+1):
        u=w*i; h=H+(1.6 if i%2==0 else 0); [ibeam(b,(u,v,0),(u,v*.5,h),.34) for v in (-.9,1.6)]; [ibeam(b,(u,-.8,h*q),(u,1.4,h*(q+.25)),.18) for q in (.1,.35,.6)]; b.box(1.2,3.4,0,2.0,"cnc","cnc",cx=u,cy=.3)
        if lights and i%2==0: flood(b,u,-1.0,h-.4)
    [ibeam(b,(0,-.6,z),(L,-.6,z),.26) for z in (2.3,H*.52,H-.3)]; ibeam(b,(0,.7,H-.3),(L,.7,H-.3),.2)
    for i in range(n):
        u=w*i; k=(i+int(x0))%4
        if k==0: [stick(b,(u+.5+(w-1)*q/11,-.45,2.4),(u+.5+(w-1)*q/11,-.45,H-.4),.11,"pdl",5) for q in range(12)]
        elif k==1:
            b.box(w-.9,.3,2.4,H*.52-.2,"pdl","pdl",cx=u+w/2,cy=-.35); [ibeam(b,(u+.4,-.62,a),(u+w-.4,-.62,c),.2) for a,c in ((H*.52+.2,H-.5),(H-.5,H*.52+.2))]; [stick(b,(u+.5+(w-1)*q/8,-.35,H*.52),(u+.5+(w-1)*q/8,-.35,H-.4),.08,"pdl",4) for q in range(9)]
        elif k==2:
            b.box(w-.9,.3,2.4,H-.6,"hexp","hexp",cx=u+w/2,cy=-.3)
            for r_ in range(int((H-3.4)/1.3)):
                for q in range(int((w-1.4)/1.35)): b.cyl(.0,0,0,"pdl") if False else ring(b,u+1.0+q*1.35+(.67 if r_%2 else 0),-.5,3.1+r_*1.3,.52,.10,"pdl",axis="y",n=6,m=4)
        else: b.box(w-.9,.3,2.4,H-.6,"pdl","pdl",cx=u+w/2,cy=-.3); [b.box(w-1.0,.16,z,z+.16,"pdk","pdk",cx=u+w/2,cy=-.52) for z in np.arange(3.4,H-.8,1.5)]; b.box(2.2,.2,H*.52+.6,H*.52+3.0,"white","white",cx=u+w/2,cy=-.6)
        if k==3 and no: a=math.radians(yaw); ux,uy=u+w/2,-.78; sgn(no,x0+ux*math.cos(a)-uy*math.sin(a)*1,y0-(ux*math.sin(a)+uy*math.cos(a)),H*.52+.85,1.8,yaw,"pdk",None,.1)
    b.done("pwall"); solid.append(LineString([P0,P1]).buffer(2.2)) if solid_ else None
def rocks(x,y,r,h,seed,lit=True,n=9):   # jagged rock, lit orange from the fire behind it
    q_=random.Random(seed); b=B(x,y)
    for i in range(n):
        a=6.283*i/n+q_.uniform(-.3,.3); d=q_.uniform(.1,1)*r; X,Y=d*math.cos(a),d*.7*math.sin(a); H=h*q_.uniform(.45,1.1)*(1.15-.5*d/r); R_=r*q_.uniform(.26,.46); m=6; o=[(X+R_*q_.uniform(.75,1.2)*math.cos(6.283*k/m),Y+R_*q_.uniform(.7,1.1)*math.sin(6.283*k/m)) for k in range(m)]; mid=[(X+(u-X)*.72+q_.uniform(-.4,.4),Y+(v-Y)*.72,H*q_.uniform(.45,.62)) for u,v in o]; tp=(X+q_.uniform(-.7,.7),Y+q_.uniform(-.3,.5),H); mt=q_.choice(("jrk","jrk2","jrk","jrkh") if lit else ("jrk","jrk2"))
        for k in range(m): j=(k+1)%m; b.face([(*o[k],-.5),(*o[j],-.5),mid[j],mid[k]],mt); b.face([mid[k],mid[j],tp],mt if k%3 else "jrk2")
    b.done("rocks")
def firetower(x,y,h,s=1.0):   # a steel test tower with a burner on top
    b=B(x,y); w=2.2*s; [ibeam(b,(sx*w,sy*w,0),(sx*w*.55,sy*w*.55,h),.22) for sx in (-1,1) for sy in (-1,1)]
    for k in range(int(h/3)):
        z0,z1=k*3,(k+1)*3; f=lambda z:w*(1-.45*z/h); [stick(b,(-f(z0)*q,sy*f(z0),z0),(f(z1)*q,sy*f(z1),z1),.11,"pdl",4) for sy in (-1,1) for q in (-1,1)]; [stick(b,(-f(z1),sy*f(z1),z1),(f(z1),sy*f(z1),z1),.12,"pdk",4) for sy in (-1,1)]
    b.box(3.6*s,3.6*s,h,h+.4,"pdl","pdl"); b.cyl(1.1*s,h+.4,h+1.8,"pdk","coal",n=14,r1=1.6*s); flame(b,0,0,h+1.5,2.1*s,LQ); gpipe(b,[(w+.7,-w,0),(w+.7,-w,h*.6),(.8,-1,h)],.22,2.4); b.done("firetower"); solid.append(Point(x,y).buffer(w+1))
def gtank(b,x,y,r,h,m="steelg",band="glow"): b.cyl(r,0,h,m,"pdl",cx=x,cy=y,n=26); b.dome(r,h,r*.34,m,cx=x,cy=y,n=26,k=4); [ring(b,x,y,h*q,r+.05,.12,"pdk",n=26,m=4) for q in (.25,.5,.75)]; b.cyl(r+.07,h*.60,h*.68,band,band,cx=x,cy=y,n=26)
# ── the walls of the paddocks
pwall((16.6,556),(26.4,538.4),15,"02"); pwall((26.4,538.4),(42,524.6),15,"03")
pwall((66,522),(112,527),14,"X",9.2,lights=True)
pwall((56,470.6),(70,457),13,"07"); pwall((74,454),(90,436),13,"08")
pwall((-9,470),(14,470),13,"05"); pwall((-12,540),(-1.4,540),13,"01")
pwall((112,452.6),(150,452.6),12,"X"); pwall((152.2,452.45),(234,452.45),11,None,8.2,False,False); solid.append(LineString([(150,452.6),(234,452.6)]).buffer(2.2))
# ── fire test cells: open bunkers with blast walls, a burner inside each one
def cell(x,y,w,d,no,k):
    b=B(x,y); H=6.4; b.box(w,1.0,0,H,"cnc","cnc2",cy=d); [b.box(1.0,d+1,0,H,"cnc","cnc2",cx=s*w/2,cy=d/2) for s in (-1,1)]; b.box(w,d,0,.3,"cnc2","soot",cy=d/2); [b.box(w+.02,.1,z,z+.5,"glow" if z>5 else "pdk","pdk",cy=d-.55) for z in (2.4,5.2)]; b.box(w+1,.5,H,H+.5,"pdk","pdk",cy=0)
    if k==0: ball(b,0,d*.5,3.6,2.7,2.7,2.7,"steelg",20,12); ring(b,0,d*.5,3.6,2.75,.2,"pdk",axis="y",n=24,m=5); [tube(b,[(u*2.6*math.cos(t),d*.5-2.72*abs(math.cos(t*.9))*.98,3.6+2.4*math.sin(t)) for t in (-.5,-.2,.1,.4,.7)],.16,"flO",5) for u in (.35,-.5)]; flame(b,.6,d*.45,5.6,1.3,LQ)
    elif k==1: [ (b.cyl(.9,.3,2.0,"pdk","coal",cx=u,cy=d*.5,n=12,r1=1.2),flame(b,u,d*.5,1.7,1.35,LQ)) for u in (-w*.28,0,w*.28)]
    elif k==2: ftank(b,0,d*.5,.3,2.4,8.6,cap="steelg",n=20,fl=3); [gpipe(b,[(s*w*.42,d*.5,2),(s*2.6,d*.5,2)],.25,1.4) for s in (-1,1)]
    else: b.cyl(2.8,.3,1.2,"pdk","coal",cy=d*.5,n=24); [tube(b,[(1.9*math.cos(a+t)*(1-.5*t/3),d*.5+1.9*math.sin(a+t)*(1-.5*t/3),1.2+2.3*t) for t in np.linspace(0,3,11)],[.45*(1-t/3.4) for t in np.linspace(0,3,11)],m,7) for a,m in ((0,"flR"),(2.1,"flO"),(4.2,"flY"))]
    b.done("cell"); solid.append(sbox(x-w/2-.6,y-d-1,x+w/2+.6,y+.6))
cell(46,549,14,10,"A",3); cell(64,549,14,10,"B",0); cell(82,549,14,10,"C",2); cell(100,549,12,10,"D",1)
cell(33,462,13,10,"E",1); cell(8,462,12,10,"F",2); cell(52,452,13,10,"G",0)
for x_,y_,h_,s_ in ((58,566,17,1.1),(28,566,14,.9),(90,566,19,1.2),(-7,452,16,1.0),(70,441,15,.95),(114,556,16,1.0),(240,470,17,1.0),(240,532,15,1.0)): firetower(x_,y_,h_,s_)
b=B()
for x_,y_,r_,h_ in ((22,446,4.4,11),(33,443,4.0,9.6),(42,446,3.4,12)): gtank(b,x_,-y_,r_,h_); solid.append(Point(x_,y_).buffer(r_+1))
gpipe(b,[(22,-451,3),(33,-448,3),(42,-450,3),(50,-450,3)],.36,2.4); [gpipe(b,[(46+18*k,-562,2.4),(64+18*k,-562,2.4)],.34,2.6) for k in range(3)]; b.done("labtanks")
for i,(x_,y_,r_,h_) in enumerate(((38,535,6,9),(58,533,6.4,10),(84,535,6,9),(22,574,6,8),(112,538,5,8),(-6,528,6,9),(14,452,4.6,7),(80,444,5,8),(62,462,4,6.6),(108,446,4.4,7),(128,560,8,9),(170,560,9,10),(214,558,8,9),(243,500,7,11),(242,450,7,9),(186,444,5,7))): rocks(x_,y_,r_,h_,i*7+3); solid.append(ell(x_,y_,r_,r_*.7))
# ── Test Kitchen 7: a steel test cell that cooks lunch
x0,y0,x1,y1=TK7; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,7.4,"pdl","cnc2"); b.box(w+1.4,1.2,7.0,8.0,"pdk","pdk",cy=0); b.rim(b.rect(w,d,0,d/2),7.4,.6,.9,"pdk")
for k in range(6): u=-w/2+w*k/5; ibeam(b,(u,-.5,0),(u,-.5,9.4),.36); ibeam(b,(u,-.5,9.4),(u,d*.4,8.0),.24)
for k in range(5):
    u=-w/2+w*(k+.5)/5; ww=w/5-1.3
    if k in(1,3): b.box(ww,.3,1.2,5.4,"wfire","wfire",cx=u,cy=-.12); b.box(ww+.5,1.4,1.0,1.4,"steelg","steelg",cx=u,cy=-.7); [flame(b,u+q,-.35,1.45,.5,LQ) for q in (-1.6,0,1.6)]
    elif k==2: b.box(ww*.7,.3,0,5.0,"wfire","wfire",cx=u,cy=-.12); b.box(ww,.4,5.0,5.5,"pdk","pdk",cx=u,cy=-.2)
    else: [stick(b,(u-ww/2+ww*q/7,-.3,1),(u-ww/2+ww*q/7,-.3,6),.11,"pdk",5) for q in range(8)]; b.box(ww,.2,1,6,"hexp","hexp",cx=u,cy=-.02)
b.box(w-2,.5,1.3,1.7,"glow","glow",cy=-.4); [ (b.box(5.6,6.4,7.4,10.4,"cnc","cnc2",cx=u,cy=d*.6),b.cyl(1.7,10.4,12.4,"pdk","coal",cx=u,cy=d*.6,n=18,r1=2.2),flame(b,u,d*.6,12.0,1.6,LQ)) for u in (-11,11)]; [b.cyl(1.0,7.4,14.4,"steelg","coal",cx=u,cy=d*.75,n=14) for u in (-3.4,0,3.4)]; [ball(b,u+.4*k,d*.75+.3*k,15+1.0*k,.6+.2*k,.6+.2*k,.5+.17*k,"puff",8,6) for u in (-3.4,3.4) for k in range(4)]; [flood(b,u,-.9,8.4) for u in (-w/2+1.4,w/2-1.4)]
b.names=["pdk" if q=="trim" else q for q in b.names]; b.done("tk7"); board((x0+x1)/2,y1+.6,20,"TEST KITCHEN 7",5.7,1.35,0,"pdk","lith",None,1.75,"pdl"); solid.append(sbox(x0-1,y0-1,x1+1,y1+1.6))
b=B(); [ctable(b,x_,y_,"tb") for x_,y_ in ((19,502),(25,503.4),(31,502),(37,503.4),(43,502),(49,503),(22,508),(29,509.6),(36,508.6),(43,509),(32,515))]; b.done("labtables")
# ── Spin Test X: a launched spinning coaster through its own proving ground
STN=(108,492,136,506); NOSUP=prep(U([sbox(105,488,139,510),ENTX,MAIN.buffer(7)]))
P_=[(106,499,2.6),(118,499,2.6),(136,499,2.6),(158,499,3.0),(172,498.4,4.2),(183,497,9.4),(192,494,15.2),(200,488,18.0),(204,479,16.0),(200,470,11.4),(190,465,9.6),(178,466,12.4),(168,471,14.6),(160,478,12.2),(152,483,7.0),(142,482,4.4),(132,476,6.0),(125,468,9.0),(117,462,10.6),(111,468,8.6),(114,477,6.0),(124,483.4,4.6),(138,489.6,3.6),(158,491.6,3.4),(178,489.4,4.6),(196,482,6.4),(212,474,9.6),(222,466.6,13.4),(227.4,476,14.6),(224,488,11.0),(216,498,6.6),(218,512,4.4),(224,524,7.4),(222,536,11.0),(212,542,13.0),(201,537,10.4),(195,527,7.0),(186,520,6.4),(176,524,9.0),(168,533,12.6),(157,540.6,13.6),(147,535,10.0),(148,524,7.0),(158,517,5.2),(166,510,5.0),(160,505.6,4.4),(146,508.6,3.6),(138,517,3.4),(133,528,5.6),(123,537,7.6),(113,533,6.4),(108,522,4.6),(101.4,512,3.0),(101,503,2.6)]
W,T,Up,S_=track(cat_(P_),True,"trkx","trks","tri","pdk",13,9.0,skip=(),fins=((.03,.10),(.455,.50)),gauge=.72,scale=1.0)
def spinc(b,k):   # round cars that spin
    b.cyl(1.35,.2,.55,"pdk","pdk",n=18); b.cyl(1.35,.55,1.35,"steelg" if k%2 else "trkx","pdk",n=18,r1=1.5); ring(b,0,0,1.38,1.5,.12,"ltcy" if k%2 else "flO",n=18,m=5); [ (ball(b,.7*math.cos(a+k),.7*math.sin(a+k),1.55,.32,.32,.42,("red","blue","yellow","green")[int(a)%4],7,5),ball(b,.7*math.cos(a+k),.7*math.sin(a+k),2.05,.2,.2,.22,"peach",6,4)) for a in (.8,2.35,3.9,5.5)]
n_=len(W)
for i0 in (.045,.20,.40,.60,.80): cars_(W,T,Up,S_,int(i0*n_),4,3.5,spinc)
# its station: a containment hangar with the launch line running out the far end
x0,y0,x1,y1=STN; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; [ibeam(b,(u,v,0),(u,v,9),.36) for u in np.linspace(-w/2,w/2,6) for v in (0,d)]; b.box(w+1.4,d+1.4,8.6,9.4,"pdk","cnc2",cy=d/2); vault(b,w,d,9.4,4.6,"pdl","pdk",0,d/2,axis="x",n=12,over=.5,ribs="hexp",every=4)
[tube(b,[(u,d/2-(d/2+.6)*math.cos(a),9.4+4.75*math.sin(a)) for a in np.linspace(0,math.pi,15)],.26,"pdk",6,False) for u in np.linspace(-w/2,w/2,7)]; b.box(w,.5,1.2,1.7,"glow","glow",cy=-.2); [b.box(w/5-1.2,.2,2,7.6,"hexp","hexp",cx=-w/2+w*(k+.5)/5,cy=0) for k in (0,2,4)]; [b.box(w/5-1.2,.2,2,7.6,"wfire","wfire",cx=-w/2+w*(k+.5)/5,cy=0) for k in (1,3)]
ring(b,-w/2+7,d/2,17.4,3.4,.42,"trkx",axis="y",n=30,m=8); [ibeam(b,(-w/2+7-2.4*math.cos(a),d/2-.1,17.4-2.4*math.sin(a)),(-w/2+7+2.4*math.cos(a),d/2-.1,17.4+2.4*math.sin(a)),.4,"trkx") for a in (.785,-.785)]; stick(b,(-w/2+7,d/2,13.6),(-w/2+7,d/2,14.4),.4,"pdk",6); b.names=["pdk" if q=="trim" else q for q in b.names]; b.done("station"); board((x0+x1)/2,y1+.9,21,"SPIN TEST X",9.6,1.9,0,"pdk","flO",None,1.7,"pdl"); solid.append(sbox(x0,y0,x1,y1+1))
b=B(98.6,489.5); [ibeam(b,(s*4.4,0,0),(s*4.4,0,7.4),.4) for s in (-1,1)]; ibeam(b,(-4.8,0,7.4),(4.8,0,7.4),.4); b.box(8,.4,5.4,7.2,"pdk","pdk",cy=-.3); b.done("ridegate"); solid.append(sbox(93.6,488.6,103.6,490.4))
# bursts of fire the track flies past, and the big ring of burners it shoots through
b=B()
for x_,y_,h_,s_ in ((170,484,4,2.4),(186,508,4,2.2),(140,464,3.4,2.0),(208,508,4,2.0),(180,548,3,1.8),(128,548,3,1.7),(231,500,4,2.0),(160,460,3,1.6)): b.cyl(1.2*s_,0,.8,"cnc2","soot",cx=x_,cy=-y_,n=18); b.cyl(.7*s_,.8,h_*.55,"pdk","coal",cx=x_,cy=-y_,n=14,r1=.95*s_); ring(b,x_,-y_,h_*.55,.95*s_,.14,"trkx",n=16,m=5); flame(b,x_,-y_,h_*.5,s_,LQ)
for x_ in (163,): ring(b,x_,-498.9,4.6,4.4,.42,"pdk",axis="x",n=28,m=6); [flame(b,x_,-498.9+4.4*math.cos(a),4.6+4.4*math.sin(a),.55,LQ) for a in np.linspace(.1,3.04,9)]; [ibeam(b,(x_,-498.9+s*4.4,0),(x_,-498.9+s*4.3,4.6),.34) for s in (-1,1)]
for x_,y_ in ((150,470),(212,518),(128,524),(190,534)): b.box(5,4,0,3.4,"cnc","cnc2",cx=x_,cy=-y_); b.box(3.6,.2,1.2,2.4,"wfire","pdk",cx=x_,cy=-y_-2.05); b.ac(x_,-y_,3.4)
[b.box(1.6,1.2,0,1.4,LQ.choice(("trkx","steelg","pdl","yellow")),"pdk",cx=LQ.uniform(112,226),cy=-LQ.uniform(458,546)) for _ in range(26)]
b.done("yardbits")
# more machinery on the kitchen's roof
b=B((TK7[0]+TK7[2])/2,TK7[3]); [ftank(b,u,17.6,7.6,1.8,7.4,cap="steelg",n=16,fl=2) for u in (-15.6,-5.4,5.4,15.6)]; gpipe(b,[(-15.6,15.4,8.6),(15.6,15.4,8.6)],.34,2.2); [b.box(6.4,3.2,7.4,8.2,"pdk","wfire",cx=u,cy=4.6) for u in (-13,-4.3,4.3,13)]; [ibeam(b,(u,3.0,8.4),(u,6.2,8.4),.16) for u in np.linspace(-16,16,17)]; b.done("kitchenroof")
# ── gates: a steel frame with floodlights where you come up from Element Earth
X,Y,dx,dy=way(MAIN,*GATEL); X,Y,A=across(MAIN,*GATEL); b=B(X,Y,A); hw=8.6
for s in (-1,1): u=s*(hw+1.2); b.box(4.4,4.4,0,3.0,"cnc","cnc2",cx=u); [ibeam(b,(u+q,v,0),(u+q*.7,v*.7,13.6),.4) for q in (-1.5,1.5) for v in (-1.5,1.5)]; [ibeam(b,(u-1.4*q,-1.5+.04*z,z),(u+1.3*q,-1.4+.04*z,z+3.0),.2,"pdl") for z in (3,6,9) for q in (-1,1)]; b.box(4.6,.4,2.9,3.4,"glow","glow",cx=u,cy=-2.2); flood(b,u,-1.6,13.4,0,1.2); brazier(b,u,.6,13.6,1.1,False)
b.box(2*hw+1,1.0,8.2,12.0,"pdk","pdk",cy=-.6); [b.box(2*hw+1.4,1.3,z,z+.3,"trkx","trkx",cy=-.6) for z in (8.0,11.9)]; [ibeam(b,(q*hw,.9,8.4),(q*hw*.0,.9,12),.24) for q in (-1,1)]; b.done("labgate"); a_=math.radians(A); sgn("IGNITION LABS",X+1.4*math.sin(a_),Y+1.4*math.cos(a_),9.15,1.75,A,"flO",None,.2); [solid.append(Point(X+s*(hw+1.2)*math.cos(a_),Y-s*(hw+1.2)*math.sin(a_)).buffer(3)) for s in (-1,1)]
b=B()   # lamp posts, crates, cones
for x_,y_ in ((0,592),(15.6,590),(14,566),(24.6,546),(22,530),(40,507.6),(60,514.8),(74,518),(88,518.6),(104,517),(118,505),(116,494),(60,493),(74,476),(92,478),(88,456),(101,446),(12,506)):
    p=Point(x_,y_)
    if not labs.buffer(.8).contains(p) or any(q.contains(p) for q in solid): continue
    b.cyl(.14,0,6.2,"pdk",cx=x_,cy=-y_,n=6); b.box(1.9,.5,6.0,6.4,"pdk","pdk",cx=x_,cy=-y_); b.box(1.6,.4,5.82,6.0,"ltcy","ltcy",cx=x_,cy=-y_); b.box(1.7,.2,6.0,6.42,"ltcy","ltcy",cx=x_,cy=-y_-.3)
for x_,y_,n_ in ((66,500,3),(20,546,2),(108,512,2),(56,508,2),(70,486,3)): [b.box(1.5,1.2,z,z+1.1,LQ.choice(("steelg","trkx","pdl","woodd")),"pdk",cx=x_+q*1.7,cy=-y_) for q in range(n_) for z in ((0,1.1) if q==0 else (0,))]
b.done("labbits")
for q_ in ((90,500,14,10,60,ENTX),(35,508,14,6,40,KPAD),(74,488,14,14,44,labs),(18,548,8,24,40,labs),(100,450,4,12,16,labs)): people(*q_)
