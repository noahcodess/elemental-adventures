# ═════════ entrance signs: one at every way into every land, each in that land's own style. All of them read from both sides
SQ_=random.Random(5)
def sletter(t,x,y,z,h,yaw,m,d=.14,fr=0,font=None):   # words on the south face of a sign standing at plan point x,y, turned by yaw degrees; fr is how far the face is in front of the middle
    a=math.radians(yaw); letter(t,x+fr*math.sin(a),-y-fr*math.cos(a),z,h,a,m,d=d,font=font)
def post2(x,y,yaw,span): a=math.radians(yaw); return [(x+s*span/2*math.cos(a),y-s*span/2*math.sin(a)) for s in (-1,1)]
def clear_(x,y,yaw,span,r=2.2,front=7): [solid.append(Point(p).buffer(r)) for p in post2(x,y,yaw,span)]; a=math.radians(yaw); SGN.append(PC([(x+u*math.cos(a)+v*math.sin(a),y-u*math.sin(a)+v*math.cos(a)) for u,v in ((-span/2-2.5,-3),(span/2+2.5,-3),(span/2+2.5,front),(-span/2-2.5,front))]))
SGN=[]
SF=dict(sans=None)
# every sign gets its angle from the walkway itself: across() stands square over the path, beside() stands along its edge
def way(l,x,y): t=l.project(Point(x,y)); a,c=l.interpolate(max(0,t-1.5)),l.interpolate(min(l.length,t+1.5)); m=l.interpolate(t); d=math.hypot(c.x-a.x,c.y-a.y); return m.x,m.y,(c.x-a.x)/d,(c.y-a.y)/d
def across(l,x,y): X,Y,dx,dy=way(l,x,y); px_,py_=-dy,dx; s_=1 if px_>=0 else -1; return X,Y,math.degrees(math.atan2(-py_*s_,px_*s_))
def beside(l,x,y,off_): X,Y,dx,dy=way(l,x,y); s_=1 if dx>=0 else -1; dx,dy=dx*s_,dy*s_; return X+dy*off_,Y-dx*off_,math.degrees(math.atan2(-dy,dx))   # off_ meters up the page from the middle of the path
ISL=[]
def island(x,y,yaw,L,W=3.0,m="rkc"):   # a long flower bed in the middle of a street for a sign to stand in
    n=36; a=math.radians(yaw); P_=[]
    for k in range(n): t=6.28318*k/n; c,s_=math.cos(t),math.sin(t); u,v=(L/2)*math.copysign(abs(c)**.6,c),(W/2)*math.copysign(abs(s_)**.6,s_); P_.append((u,v))
    b=B(x,y); b.T=move(0,0,0,yaw); b.prism(P_,0,.4,m,"soil2"); tube(b,[(u,v,.42) for u,v in P_+P_[:1]],.2,m,6,False); b.T=None; b.done("island"); ISL.append((x,y,yaw,L,W)); solid.append(aff.rotate(sbox(x-L/2-.2,y-W/2-.2,x+L/2+.2,y+W/2+.2),-yaw,origin=(x,y)))
# ── Liberty Square, from Noah's sketch: two thick white pillars on square bases, and one long white beam across the top with the name
M("lsw","#fbf9f3",.6,.05,.4,.1,spec=.4); M("lsd","#e9e4d8",.7,.06,.4,.1)
def libertyarch(x,y,yaw,span=20.0,h=2.05):
    b=B(x,y); b.T=move(0,0,0,yaw); bw=max(span+5.2,14*h*.80+1.8); H2=11.5+h*1.42
    for s in (-1,1):
        X=s*span/2; b.box(5.0,4.0,0,.7,"lsd","lsw",cx=X); b.box(4.3,3.3,.7,3.4,"lsw","lsw",cx=X); [b.box(3.3,.1,1.2,2.9,"lsd","lsd",cx=X,cy=q*1.68) for q in (-1,1)]; b.box(4.7,3.7,3.4,3.8,"lsw","lsw",cx=X)
        for u in (-1.12,1.12):
            for v in (-.72,.72):   # paired fluted columns with carved leaf capitals
                b.cyl(.62,3.8,4.15,"lsd","lsw",cx=X+u,cy=v,n=14); b.cyl(.48,4.15,9.6,"lsw","lsw",cx=X+u,cy=v,n=14,r1=.41); [b.box(.07,.07,4.3,9.4,"lsd","lsd",cx=X+u+.45*math.cos(a),cy=v+.45*math.sin(a)) for a in np.arange(-2.8,-.2,.5)]; b.cyl(.44,9.6,10.4,"lsw","lsw",cx=X+u,cy=v,n=10,r1=.72); [ball(b,X+u+.56*math.cos(a),v+.56*math.sin(a),10.15,.17,.17,.22,"gold2",5,4) for a in np.arange(0,6.2,.785)]
        b.box(4.4,3.1,10.4,10.8,"lsw","lsw",cx=X)
    b.box(bw-.4,2.5,10.8,11.3,"lsd","lsw"); b.box(bw-.8,2.1,11.3,H2,"lsw","lsw"); b.box(bw,2.7,H2,H2+.35,"lsw","lsw"); b.box(bw+.7,3.2,H2+.35,H2+.8,"lsw","lsw")
    for q in (-1,1): b.box(bw-1.2,.1,11.42,11.54,"gold2","gold2",cy=q*1.08); b.box(bw-1.2,.1,H2-.2,H2-.08,"gold2","gold2",cy=q*1.08)
    for s in (-1,1): X=s*span/2; b.box(2.2,1.8,H2+.8,H2+1.5,"lsw","lsw",cx=X); b.cyl(.5,H2+1.5,H2+2.0,"lsw","lsw",cx=X,n=12,r1=.72); ball(b,X,0,H2+2.5,.66,.66,.66,"gold2",10,7)
    T0=b.T; b.T=T0@move(0,0,H2+.75); ball(b,0,0,.8,.62,.42,.7,"gold2",10,7); [tube(b,[(0,0,.8),(s*1.2,0,1.6),(s*2.4,0,1.25),(s*3.0,0,.6)],[.42,.35,.25,.07],"gold2",7) for s in (-1,1)]; ball(b,0,-.2,1.75,.3,.3,.34,"gold2",8,6); b.T=T0
    b.T=None; b.done("liberty"); a=math.radians(yaw); letter("LIBERTY SQUARE",x+1.18*math.sin(a),-y-1.18*math.cos(a),11.72,h,a,"snav",d=.2,font="cinzel")
    for s,(X,Y) in zip((-1,1),post2(x,y,yaw,span)):   # clipped hedges and red, white and blue beds around both pillars
        solid.append(Point(X,Y).buffer(3.2)); LSB.append((X,Y,yaw))
    SGN.append(aff.rotate(sbox(x-span/2-3,y-3,x+span/2+3,y+9),-yaw,origin=(x,y)))
LSB=[]
libertyarch(735,297.2,0,15.6,1.62); libertyarch(*across(WW,581.2,217.6),15.6,1.5); libertyarch(*across(EW,888.8,217.6),15.6,1.5)
libertyarch(*across(LK1,666.4,333),14.6,1.4); libertyarch(*across(LK2,803.6,333),14.6,1.4)
# ── a timber sign: two log posts on stones, a carved board under a little roof
def timbersign(t,x,y,yaw,span=9,z=5.2,h=1.1,board="logd",ink="cwyel" if "cwyel" in MATS else "gold2",roof="shing",mark=None):
    b=B(x,y); b.T=move(0,0,0,yaw); w=max(span-1.0,len(t)*h*.74+1.4)
    for s in (-1,1): b.cyl(.42,0,z+2.9,"logw",cx=s*span/2,n=9); b.box(1.7,1.7,0,1.2,"rka","rkc",cx=s*span/2); stick(b,(s*span/2,0,z-1.4),(s*(span/2-1.8),0,z),.2,"logd",6)
    [stick(b,(-span/2-1.0,0,q),(span/2+1.0,0,q),.3,"logw",7) for q in (z+2.6,)]; b.box(w,.5,z,z+h+1.0,board,board); b.box(w+.3,.36,z-.16,z,"logw","logw"); b.box(w+.3,.36,z+h+1.0,z+h+1.16,"logw","logw"); [stick(b,(u,0,z+h+1),(u,0,z+2.7),.07,"iron2",4) for u in (-w/2+.6,w/2-.6)]
    b.gable(span+2.2,.9,z+3.5,.7,roof,"logd",axis="x",o=.18,th=.16)
    if mark=="leaf": b.T=b.T@move(0,-.0,z+5.0,0,0,90); [b.face(f,"mred") for f in ([(u*1.5,v*1.5,-.12) for u,v in LEAF],)] if False else None
    b.names=["logd" if q=="trim" else q for q in b.names]; b.T=None; b.done("tsign"); sletter(t,x,y,z+.5,h,yaw,ink,.16,.3,"rye"); clear_(x,y,yaw,span)
TL1,TL2,TL3=sc((660,518),(640,519),(620,523),(598,520)),sc((500,590),(512,606),(512,624),(508,641)),tring
timbersign("TUNDRA FOREST",*beside(TL1,643.5,519,7.0),12.0,4.2,1.0); timbersign("TUNDRA FOREST",*across(TL2,511.6,629),11.4,5.0,1.0); timbersign("TUNDRA FOREST",*beside(TL3,561,490.6,6.0),10.6,3.6,.95)
# Great North: the same logs, painted red with a white maple leaf on each end
def northsign(x,y,yaw,span):
    timbersign("GREAT NORTH",x,y,yaw,span,5.0,min(1.35,(span-3.4)/11/.92),"mred","icew","iroofd"); b=B(x,y); b.T=move(0,0,0,yaw)
    for s in (-1,1): T0=b.T; b.T=T0@move(s*(span/2+.5),-.62,7.5,0,0,90); b.cyl(1.15,-.1,.12,"icew","icew",n=20); P_=[(u*.95,v*.95,.16) for u,v in LEAF]; P_=P_ if PC([p[:2] for p in P_]).exterior.is_ccw else P_[::-1]; b.face(P_,"mred"); b.T=T0
    b.T=None; b.done("leafs")
NL1,NL2=sc((577,253),(592,254),(612,255)),sc((662,259),(676,270),(681,288),(678,304),(679,314))
northsign(*beside(NL1,590.6,254,6.4),10.6); northsign(*across(NL2,679.4,298),11.6); northsign(545.4,181.6,0,11.0)
# ── Paris: a wrought iron arch with a lit sign, like the old metro
def parisarch(x,y,yaw,span,h=1.3):
    b=B(x,y); b.T=move(0,0,0,yaw)
    for s in (-1,1): b.box(1.7,1.7,0,1.5,"lime","lime",cx=s*span/2); [tube(b,[(s*(span/2+q),0,1.5),(s*(span/2+q),0,5.2),(s*(span/2-1.6+q*.4),0,8.0)],.17,"green9",7) for q in (-.45,.45)]; [ring(b,s*(span/2),0,zq,.45,.09,"green9",axis="y",n=14,m=5) for zq in (2.4,3.5,4.6)]; tube(b,[(s*span/2,0,5),(s*(span/2+.9),0,6.6),(s*(span/2+.5),0,7.6)],.12,"green9",6); ball(b,s*(span/2+.5),0,8.0,.5,.5,.6,"bulbs",8,6)
    A=[(span/2*math.cos(t)*.93,0,6.0+3.3*math.sin(t)) for t in np.linspace(0,math.pi,21)]; tube(b,A,.2,"green9",7); tube(b,[(u,0,z_+1.1) for u,_,z_ in A[2:-2]],.14,"green9",6); [stick(b,A[k],(A[k][0],0,A[k][2]+1.1),.08,"green9",4) for k in range(2,19)]
    w=len("1940s PARIS")*h*.70+1.4; b.box(w,.6,6.1,6.1+h+.9,"green9","green9"); b.box(w-.3,.66,6.25,5.95+h+.9,"scrm","scrm"); b.T=None; b.done("parch"); sletter("1940s PARIS",x,y,6.5,h,yaw,"sbur",.14,.36,"limelight"); clear_(x,y,yaw,span,1.6)
PS_=beside(S1,634.4,363.6,.4); island(*PS_,11.6); parisarch(*PS_,8.6,1.0)
# ── Eldermore: a stone and timber gate with a hanging board. On the Paris side it stands right in front of the tunnel
def eldersign(x,y,yaw,span,h=1.15,stone=True):
    b=B(x,y); b.T=move(0,0,0,yaw); w=len("ELDERMORE")*h*.74+1.4
    for s in (-1,1): b.box(1.8,1.8,0,6.2,"estone","estone",cx=s*span/2); b.box(2.2,2.2,0,.9,"estoned","estone",cx=s*span/2); b.cyl(1.35,6.2,8.8,"eslate2","eslate2",cx=s*span/2,n=8,r1=.05); ball(b,s*span/2,0,9.0,.22,.22,.26,"gold2",6,4); b.cyl(.3,3.4,4.3,"lamplit" if "lamplit" in MATS else "bulbs",cx=s*(span/2),cy=-1.2,n=6)
    stick(b,(-span/2,0,7.0),(span/2,0,7.0),.3,"etim",7); b.box(w,.5,4.4,4.4+h+.95,"etim","etim"); b.box(w-.4,.56,4.58,4.2+h+.95,"pt0","pt0"); [stick(b,(u,0,5.9),(u,0,7.0),.06,"iron2",4) for u in (-w/2+.6,w/2-.6)]; b.T=None; b.done("esign"); sletter("ELDERMORE",x,y,4.86,h*.92,yaw,"winlit",.1,.32,"uncial-antiqua"); clear_(x,y,yaw,span,1.6)
eldersign(PORT[0],372.6,0,13.4)
b=B(*CGATE); w=9*1.05*.74+1.2; b.box(w,.4,8.2,10.2,"etim","etim",cy=-1.9); b.box(w-.4,.46,8.4,10.0,"pt0","pt0",cy=-1.9); b.done("gsign"); letter("ELDERMORE",CGATE[0],-CGATE[1]-2.16,8.8,.92,0,"winlit",d=.1,font="uncial-antiqua")
# ── Fiesta Plaza: a bright arch with paper flowers
def fiestaarch(x,y,yaw,span,h=1.35):
    b=B(x,y); b.T=move(0,0,0,yaw)
    for s in (-1,1): b.box(2.4,2.0,0,6.6,"fpink" if s<0 else "fturq","fcrm",cx=s*span/2); b.box(2.8,2.4,0,.9,"clayd","fcrm",cx=s*span/2); b.box(2.9,2.5,6.6,7.0,"fcrm","fcrm",cx=s*span/2); b.hip(2.9,2.5,7.0,1.1,"clay",cx=s*span/2,o=.2,th=.15); b.box(1.2,.1,2.4,4.6,"fyel","fyel",cx=s*span/2,cy=-1.04)
    n=22; A=lambda k,o:(-(span/2)*math.cos(math.pi*k/n)*(1+o*.02),0,5.6+(3.4+o)*math.sin(math.pi*k/n))
    for k in range(n):
        for q in (-.5,.5): f=[(A(k,-.2)[0],q,A(k,-.2)[2]),(A(k+1,-.2)[0],q,A(k+1,-.2)[2]),(A(k+1,1.3)[0],q,A(k+1,1.3)[2]),(A(k,1.3)[0],q,A(k,1.3)[2])]; b.face(f,FCOL[k%8]); b.face(f[::-1],FCOL[k%8])
        f=[(A(k,1.3)[0],-.5,A(k,1.3)[2]),(A(k+1,1.3)[0],-.5,A(k+1,1.3)[2]),(A(k+1,1.3)[0],.5,A(k+1,1.3)[2]),(A(k,1.3)[0],.5,A(k,1.3)[2])]; b.face(f,"fcrm"); b.face(f[::-1],"fcrm")
    for k in range(1,n,2): u,_,z_=A(k,1.5); ball(b,u,-.55,z_,.52,.4,.52,FCOL[(k*3)%8],8,5); ball(b,u,-.85,z_,.2,.18,.2,"fyel",6,4)
    w=len("FIESTA PLAZA")*h*.70+1.4; b.box(w,.5,5.3,5.3+h+.95,"fred","fred"); b.box(w+.3,.42,5.15,5.4+h+1.0,"fyel","fyel"); b.T=None; b.done("farch"); sletter("FIESTA PLAZA",x,y,5.75,h,yaw,"fcrm",.14,.3,"sancreek"); clear_(x,y,yaw,span,1.8)
FL3,FL4,FL5=sc((950,305),(947,317),(938,329),(929,338)),sc((818,263),(800,280),(793.6,302),(791,314)),sc((890,262),(868,260),(846,258))
PS_=beside(MKT,903.2,255.4,.4); island(*PS_,14.6,3.4,"fcrm"); fiestaarch(*PS_,11.4,1.0); fiestaarch(*beside(FSL,894.4,288.2,7.4),11.0,.95); fiestaarch(*across(FL3,948,313.6),12.4,1.05); fiestaarch(*across(FL4,794.4,299.4),12.8,1.05); fiestaarch(*beside(FL5,874.6,260.6,7.0),12.4,1.05)
# ── Wonder Gardens: the toy-block gate is the front door; giant flowers hold up the signs at the other two ways in
def wondersign(x,y,yaw,span,h=1.0):
    b=B(); [flower(b,p[0],p[1],8.2,2.0,m,"rb2",0) for p,m in zip(post2(x,y,yaw,span),("rb0","rb4"))]; b.done("wfl"); b=B(x,y); b.T=move(0,0,0,yaw); w=len("WONDER GARDENS")*h*.70+1.6; n=6; [b.box(w/n,.5,4.2,4.2+h+1.0,RB[k],RB[k],cx=-w/2+w/n*(k+.5)) for k in range(n)]; b.box(w-.5,.58,4.45,3.95+h+1.0,"wcr","wcr"); [tube(b,[(s*span/2,0,6.2),(s*w*.42,0,5.4+h)],.1,"stem",5) for s in (-1,1)]; b.T=None; b.done("wsign"); sletter("WONDER GARDENS",x,y,4.7,h,yaw,"rb5",.14,.33,"chewy"); clear_(x,y,yaw,span,1.6)
wondersign(*across(FL3,939.6,327),13.0,1.1); wondersign(*beside(sc((995,372),(1030,374),(1074,376)),1056,375.4,5.6),12.4)
# ── the two walkways out the back: a wave for Element Water, a flame for Element Fire
M("wv0","#1f7fb4",.4,.08,.4,.1,spec=.6); M("wv1","#5cc6de",.3,.08,.4,.1,spec=.7); M("fr0","#4a2a22",.8,.2,.8,.5); M("fr1","#ff7a1f",.4,.05,1,0,emit=.9); M("fr2","#ffd257",.4,.05,1,0,emit=1.4)
def elemgate(t,x,y,yaw,span,water,h=1.35):
    b=B(x,y); b.T=move(0,0,0,yaw); m0,m1=("wv0","wv1") if water else ("fr0","fr1"); w=len(t)*h*.70+1.6
    for s in (-1,1):
        b.box(3.0,2.6,0,1.0,"rka","rkc",cx=s*span/2)
        if water: tube(b,[(s*(span/2+.6*math.sin(q*4)),0,1+q*7) for q in np.linspace(0,1,10)],[.95-.35*q for q in np.linspace(0,1,10)],"wv0",9); tube(b,[(s*(span/2+.6*math.sin(q*4+.5)),-.75,1+q*7) for q in np.linspace(0,1,10)],.22,"wv1",6); ring(b,s*(span/2-.8),0,8.5,1.1,.42,"wv1",axis="y",n=16,m=7)
        else: b.cyl(1.25,1,7.4,"fr0","fr0",cx=s*span/2,n=8,r1=.85); [b.box(.16,.1,1.6+k*1.3,2.5+k*1.3,"fr1","fr1",cx=s*span/2+(k%2-.5)*.6,cy=-1.12+k*.05) for k in range(4)]; b.cyl(1.4,7.4,7.9,"fr0","fr0",cx=s*span/2,n=8); [ball(b,s*span/2+o,0,8.5+q,.55-.12*q,.5-.1*q,.9,("fr1","fr2","fr1")[int(q)%3],7,5) for o,q in ((0,0),(-.4,.2),(.4,.3),(0,1.1))]
    b.box(max(w,span-1),.9,5.0,5.0+h+1.1,m0,m0); b.box(max(w,span-1)+.4,.6,4.8,5.0,m1,m1); b.box(max(w,span-1)+.4,.6,5.0+h+1.1,5.3+h+1.1,m1,m1); b.T=None; b.done("egate"); sletter(t,x,y,5.55,h,yaw,"icew" if water else "fr2",.12,.5); clear_(x,y,yaw,span,2.2)
elemgate("ELEMENT WATER",*across(WGL,543.8,112),14.6,True,1.45); elemgate("ELEMENT FIRE",*across(FGL,926.2,112),14.6,False,1.45)
