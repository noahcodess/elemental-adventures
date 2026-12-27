# ═════════ the front of the park: the big gate hall, then a plaza about everything people have done on Earth
BK={}
_s=open("e_ach.py").read().split("# ── "); BK["globe"]=_s[0]
for _t in _s[1:]: BK[next(k for k,w in (("moon","the moon: a"),("rocket","the moon rocket"),("flyer","the first airplane"),("loco","a steam loco"),("small","the light bulb"),("store","All Elements"),("gates","the gates"))if _t.startswith(w))]="# "+_t
_a,_h=BK["small"].split("x,y=HELIX"); _h,_c=_h.split("x,y=SCOPE"); BK.update(bulb=_a,helix="x,y=HELIX"+_h,scope="x,y=SCOPE"+_c)
def place(key,old,new,z=0,s=1,yaw=0,**kw):   # build one of the monuments, then lift it onto a roof
    n0=set(bpy.data.objects); keep=list(solid); globals().update(kw); exec(BK[key],globals()); solid[:]=keep
    M4=Matrix.Translation((new[0],-new[1],z))@Matrix.Rotation(math.radians(yaw),4,"Z")@Matrix.Scale(s,4)@Matrix.Translation((-old[0],old[1],0))
    for o in set(bpy.data.objects)-n0: o.matrix_basis=M4@o.matrix_basis
exec(BK["globe"])
solid.append(Point(GLOBE[:2]).buffer(11))
# ── helpers: one family of world's fair buildings, cream stone below, green iron and glass on top
def archwin(b,x,yf,w,z0,zs,lit,frame="parw",bars="green9"):
    A=[(x-w/2,z0)]+[(x-w/2*math.cos(t),zs+w/2*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(x+w/2,z0)]; G_=[(x+(u-x)*1.14,zs+(z-zs)*1.14 if z>zs else z) for u,z in A]
    b.face([(u,yf,z) for u,z in G_][::-1],frame); b.face([(u,yf-.05,z) for u,z in A][::-1],lit); [b.box(.1,.08,z0,zs+w*.42,bars,cx=x+k*w/6,cy=yf-.1) for k in (-1,1)]; b.box(w,.08,zs-.1,zs+.1,bars,cx=x,cy=yf-.1)
def fair(q,H,n,wall,doors=(),z1=5.0,roof="whroof",aw=None,pil="parw",base="marbled",up=True):   # a hall with tall arched windows across the front
    x0,y0,x1,y1=q.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); r=b.rect(w,d); b.prism(r,0,H,wall,roof); b.prism(b.rect(w+.7,d+.7),0,.9,base,base); corn(b,r,H-.4,1.0,.8,pil); balus(b,b.rect(w-.6,d-.6),H+.6,1.1,pil,1.1); st=w/n
    for j in range(n):
        x=-w/2+st*(j+.5); dr=j in doors; archwin(b,x,-d/2-.08,st*.62,.2 if dr else 1.5,z1,"winlit" if dr or j%3==0 else "glassd",pil); b.box(.7,.5,0,H-.4,pil,pil,cx=x-st/2,cy=-d/2-.2)
        if up: b.box(st*.46,.1,z1+st*.31+.8,H-1.0,"winlit" if j%2 else "glassd",cx=x,cy=-d/2-.1) if H-1.0>z1+st*.31+1.4 else None
        if aw: b.awning((x-st*.42,-d/2-.2),(x+st*.42,-d/2-.2),z1+.2 if not dr else z1+.6,2.2,1.0,*aw)
    b.wins(r,1.5,H-1.6,2,4.4,"glassd",pil,.42,.62,only=(1,2,3)); solid.append(q.buffer(1.4)); return b,w,d
def canopy_(b,x0,x1,yb,yf,z,m="green9",n=None):   # iron and glass porch roof
    n=n or max(2,int((x1-x0)/4)); b.box(x1-x0,abs(yb-yf),z,z+.25,m,"glassv2",cx=(x0+x1)/2,cy=(yb+yf)/2)
    with Fine(b): [b.box(.12,abs(yb-yf),z+.25,z+.4,m,m,cx=x0+(x1-x0)*k/(2*n),cy=(yb+yf)/2) for k in range(2*n+1)]
    [ (b.cyl(.15,0,z,m,cx=x0+.3+(x1-x0-.6)*k/n,cy=yf+.25,n=7),b.cyl(.3,0,.5,m,cx=x0+.3+(x1-x0-.6)*k/n,cy=yf+.25,n=8,r1=.18)) for k in range(n+1)]; b.box(x1-x0,.2,z-.35,z+.35,m,"gold2",cx=(x0+x1)/2,cy=yf+.1)
def pavil(b,x,y,w,d,z,m="copg"): b.box(w,d,z,z+1.6,"parw","parw",cx=x,cy=y); b.wins(b.rect(w,d,x,y),z+.2,z+1.5,1,1.3,"winlit",None,.6,.8); b.hip(w,d,z+1.6,w*.32,m,cx=x,cy=y,o=.6,flat=.2); b.cyl(.09,z+1.6+w*.3,z+3.4+w*.3,"gold2",cx=x,cy=y,n=5); ball(b,x,y,z+3.5+w*.3,.26,.26,.26,"gold2",6,4)
# ── the ring: every shop and café on the plaza is one long building that curves around it, copper green roofs over cream stone
M("mosb","#1f6f86",.4,.1,.5,.1,spec=.6); M("mosg","#d8a63c",.35,.1,.5,.1,metal=.5,spec=.7)
UBC=[umbrella("aw4","aw1"),umbrella("sgrn","aw1"),umbrella("aw0","aw1")]
def ringside(s):   # s=-1 is the café side, s=1 the All Elements side
    half=sbox(600,600,735,740) if s<0 else sbox(735,600,870,740); ex=RIN.exterior; q=LineString(ex.coords).intersection(half.difference(sbox(672.6,680,797.4,740)).difference(WAY)); from shapely.ops import linemerge
    q=linemerge(q) if q.geom_type!="LineString" else q; q=max(getattr(q,"geoms",[q]),key=lambda z:z.length); c=list(q.coords); c=c if abs(c[0][0]-735)<abs(c[-1][0]-735) else c[::-1]; F=LineString(c); L=F.length; n=int(L/1.5); H=9.2
    P,N,D=[],[],[]
    for k in range(n+1):
        t=L*k/n; p,a_,b_=F.interpolate(t),F.interpolate(max(0,t-.5)),F.interpolate(min(L,t+.5)); tx,ty=b_.x-a_.x,b_.y-a_.y; l=math.hypot(tx,ty); nx_,ny_=(-ty/l,tx/l); 
        if RIN.contains(Point(p.x+nx_*2,p.y+ny_*2)): nx_,ny_=-nx_,-ny_          # outward, away from the plaza
        ray=LineString([(p.x,p.y),(p.x+nx_*40,p.y+ny_*40)]).intersection(ROUT.exterior); r_=min([math.hypot(g_.x-p.x,g_.y-p.y) for g_ in getattr(ray,"geoms",[ray]) if g_.geom_type=="Point"] or [18]); P.append((p.x,p.y)); N.append((nx_,ny_)); D.append(min(r_,23.5))
    a0=math.atan2(N[-1][1],N[-1][0]); a1=math.pi/2; m_=9     # the curve closes against the side of the gate hall
    for i in range(1,m_+1):
        a=a0+(a1-a0)*i/m_; ray=LineString([P[n],(P[n][0]+math.cos(a)*40,P[n][1]+math.sin(a)*40)]).intersection(ROUT.exterior); P.append(P[n]); N.append((math.cos(a),math.sin(a))); D.append(min(math.hypot(q_.x-P[n][0],q_.y-P[n][1]) for q_ in getattr(ray,"geoms",[ray])))
    n0_=n; n+=m_
    A=lambda k,f,z,o=0:(P[k][0]+N[k][0]*(D[k]*f+o),-(P[k][1]+N[k][1]*(D[k]*f+o)),z); b=B(); up=s<0
    def strip(fa,fb,m,sm=False):   # one band that follows the whole curve
        for k in range(n):
            f=[fa(k),fa(k+1),fb(k+1),fb(k)]; b.face(f if up else f[::-1],m,sm)
    strip(lambda k:A(k,0,0),lambda k:A(k,0,H),"par2"); strip(lambda k:A(k,1,H),lambda k:A(k,1,0),"par0"); strip(lambda k:A(k,0,0,-.35),lambda k:A(k,0,.9,-.35),"marbled")
    for z0,z1,o in ((5.6,6.0,-.3),(H-.5,H-.05,-.45),(H-.05,H+.45,-.9)): strip(lambda k:A(k,0,z0,o),lambda k:A(k,0,z1,o),"parw"); strip(lambda k:A(k,0,z1,o),lambda k:A(k,0,z1,.3),"parw"); strip(lambda k:A(k,1,z1,-o),lambda k:A(k,1,z0,-o),"parw"); strip(lambda k:A(k,1,z1,-.3),lambda k:A(k,1,z1,-o),"parw")
    strip(lambda k:A(k,0,H+.4,-.5),lambda k:A(k,0,H+3.4,2.7),"copg"); strip(lambda k:A(k,0,H+3.4,2.7),lambda k:A(k,0,H+3.75,3.0),"mosg"); strip(lambda k:A(k,0,H+3.75,3.0),lambda k:A(k,0,H+3.75,3.5),"mosg"); strip(lambda k:A(k,0,H+3.2,3.5),lambda k:A(k,1,H+3.2,-2.9),"whroof"); strip(lambda k:A(k,1,H+3.4,-2.6),lambda k:A(k,1,H+.4,.5),"copg"); strip(lambda k:A(k,1,H+3.6,-2.9),lambda k:A(k,1,H+3.4,-2.6),"copg2")
    # the glass gallery that runs along the top of the roof
    gw=3.1; ga=[(-gw*math.cos(t),H+4.2+2.5*math.sin(t)) for t in np.linspace(0,math.pi,11)]; ka,kb=5,n0_-4
    for (u0,z0),(u1,z1) in zip(ga,ga[1:]):
        for k in range(ka,kb): f=[A(k,.52,z0,u0),A(k+1,.52,z0,u0),A(k+1,.52,z1,u1),A(k,.52,z1,u1)]; b.face(f if up else f[::-1],"glassv" if z0<H+6 else "glassv2",True)
    for u in (-gw-.1,gw+.1): [b.face([A(k,.52,H+3.2,u),A(k+1,.52,H+3.2,u),A(k+1,.52,H+4.3,u),A(k,.52,H+4.3,u)][::(1 if (u<0)==up else -1)],"green9") for k in range(ka,kb)]
    for k in (ka,kb): b.face([A(k,.52,z,u) for u,z in ga],"glassv"); b.face([A(k,.52,z,u) for u,z in ga][::-1],"glassv")
    for k in (0,n): pr=[A(k,0,0),A(k,0,H+.4,-.5),A(k,0,H+3.4,2.7),A(k,1,H+3.4,-2.6),A(k,1,H+.4,.5),A(k,1,0)]; b.face(pr,"par2"); b.face(pr[::-1],"par2")
    for o0,o1 in ((4.3,5.5),): strip(lambda k:A(k,0,H+3.2,o0),lambda k:A(k,0,H+4.0,o0),"parw"); strip(lambda k:A(k,0,H+4.0,o0),lambda k:A(k,0,H+4.0,o1),"hedge"); strip(lambda k:A(k,0,H+4.0,o1),lambda k:A(k,0,H+3.2,o1),"parw"); strip(lambda k:A(k,1,H+3.2,-o1-.2),lambda k:A(k,1,H+4.0,-o1-.2),"parw"); strip(lambda k:A(k,1,H+4.0,-o1-.2),lambda k:A(k,1,H+4.0,-o0),"hedge"); strip(lambda k:A(k,1,H+4.0,-o0),lambda k:A(k,1,H+3.2,-o0),"parw")
    b.done("ring"); b=B(); b.fine=True
    [tube(b,[A(k,.52,z+.08,u*1.02) for u,z in ga],.14,"green9",5,False) for k in range(ka,kb+1,2)]; [tube(b,[A(k,.52,z+.06,u*1.02) for k in range(ka,kb+1)],.09,"green9",4,False) for u,z in ga[2:-2:2]]
    [stick(b,A(k,0,H+.5,-.45),A(k,0,H+3.45,2.65),.08,"copg2",4) for k in range(0,n+1)]; [stick(b,A(k,1,H+.5,.45),A(k,1,H+3.45,-2.55),.08,"copg2",4) for k in range(0,n+1)]
    b.done("ringribs")
    # front bays: arched windows, stone piers, awnings and a green iron porch
    b=B(); nb=round(L/4.5); zones=[(0,.27,None,"sgrn"),(.27,.70,("aw4","aw1"),"brown"),(.70,1,("sgrn","aw1"),"snav")] if s<0 else [(0,.72,None,"snav"),(.72,1,("aw3","aw1"),"snav")]
    for j in range(nb):
        t=L*(j+.5)/nb; k=min(n0_,int(round(t/L*n0_))); p=F.interpolate(t); nx_,ny_=N[min(k,n0_)]; yaw=math.degrees(math.atan2(-ny_,nx_))-90   # local +y points into the building
        b.T=move(p.x,-p.y,0,yaw); zn=next(z for z in zones if z[0]<=(j+.5)/nb<z[1]+.001); dr=j%2==1; w=2.9; archwin(b,0,-.12,w,.2 if dr else 1.4,4.0,"winlit" if (dr or j%3==0) else "glassd"); b.box(2.0,.1,6.6,8.2,"winlit" if j%3==1 else "glassd","parw",cy=-.12); b.box(2.5,.12,6.35,6.6,"parw","parw",cy=-.14)
        [b.box(.55,.5,0,H-.5,"parw","parw",cx=u,cy=-.25) for u in (-2.2,2.2)]; b.cyl(.5,6.1,6.1,"mosg") if False else None
        if zn[2]: b.awning((-1.9,-.3),(1.9,-.3),5.5,2.1,.9,*zn[2])
        else: b.box(4.6,3.0,4.7,4.9,"green9","glassv2",cy=-1.7); b.box(4.6,.22,4.3,5.0,"green9","gold2",cy=-3.15); [b.box(.12,3.0,4.9,5.05,"green9","green9",cx=u,cy=-1.7) for u in (-1.5,0,1.5)]
        b.cyl(.15,0,4.5,"green9",cx=-2.25,cy=-3.1,n=7) if not zn[2] else None; b.T=None
    b.done("bays")
    return F,N,A,n0_
def rotunda(x,y,r,h,big=False):   # a round copper-domed tower where two parts of the ring meet
    b=B(x,y); b.cyl(r,0,h,"par2","whroof",n=36); b.cyl(r+.4,0,1,"marbled","marbled",n=36); [b.cyl(r+o,z,z+q,"parw","parw",n=36) for o,z,q in ((.35,5.6,.45),(.5,h-1,.45),(.95,h-.55,.75))]; m=round(r*2.3)
    for i in range(m):
        a=6.28318*(i+.5)/m; T=move(r*math.cos(a),r*math.sin(a),0,math.degrees(a)+90); b.T=T; win(b,0,0,1.5,1.35,3.0,"winlit" if i%3 else "glassd","parw",1,False); win(b,0,0,6.8,1.25,h-9.0,"winlit" if i%2 else "glassd","parw",0,False); b.T=move((r+.2)*math.cos(a+3.14159/m),(r+.2)*math.sin(a+3.14159/m),0,math.degrees(a)+90+180/m); b.box(.55,.45,1,h-1,"parw","parw"); b.T=None
    b.cyl(r*.94,h+.2,h+1.7,"mosb","mosb",n=36); ring(b,0,0,h+1.7,r*.95,.2,"gold2",n=36,m=5); dr=r*.9
    for j in range(9):
        for i in range(32):
            a0,a1=6.28318*i/32,6.28318*(i+1)/32; e0,e1=j/9*1.45,(j+1)/9*1.45; g_=lambda e,a:(dr*math.cos(e)**.9*math.cos(a),dr*math.cos(e)**.9*math.sin(a),h+1.7+dr*.98*math.sin(e)); b.face([g_(e0,a0),g_(e0,a1),g_(e1,a1),g_(e1,a0)],"copg" if (i//2)%2 else "copg2",True)
    for i in range(16): a=6.28318*i/16; tube(b,[(dr*1.01*math.cos(e)**.9*math.cos(a),dr*1.01*math.cos(e)**.9*math.sin(a),h+1.75+dr*.98*math.sin(e)) for e in np.linspace(0,1.45,9)],.11,"gold2",4,False)
    z=h+1.7+dr*.97; q=r*.26; b.cyl(q*1.25,z-.3,z+.3,"parw","parw",n=16); b.cyl(q,z+.3,z+2.2,"winlit","parw",n=12); b.cyl(q*1.2,z+2.2,z+2.6,"parw","parw",n=16); b.dome(q*1.05,z+2.6,q*.95,"copg2",n=16,k=4); b.cyl(.1,z+2.6+q*.9,z+5+q,"gold2",n=5); ball(b,0,0,z+4.2+q*.9,.42,.42,.42,"gold2",8,6); b.done("rotunda"); solid.append(Point(x,y).buffer(r+.8))
SG=[]
for s in (-1,1):
    F,N,A,n=ringside(s); rq=RINGB.intersection(sbox(600,600,735,740) if s<0 else sbox(735,600,870,740)); solid.append(rq.buffer(1.0)); L=F.length
    for t,r,h in ((3.2,6.6,14.0),(L*.72,5.2,12.6),(L-3.4,6.4,13.4)): k=min(n,int(t/L*n)); p=F.interpolate(t); rotunda(p.x+N[k][0]*(r*.62),p.y+N[k][1]*(r*.62),r,h)
    def sign(tx_,t,h_,m_,wd):   # a name board that stands on the edge of the roof and turns with the curve
        k=min(n,int(t/L*n)); p=F.interpolate(t); yaw=math.degrees(math.atan2(-N[k][1],N[k][0]))-90; b=B(); b.T=move(p.x,-p.y,0,yaw); b.box(wd,.45,9.6,12.5,"parw","parw",cy=-.2); b.box(wd+.4,.55,12.4,12.75,"gold2","gold2",cy=-.2); b.box(wd*.4,.45,12.7,13.5,"parw","parw",cy=-.2); b.T=None; b.done("board"); letter(tx_,p.x-N[k][0]*.5,-(p.y-N[k][1]*.5),10.15,h_,math.radians(yaw),m_,d=.25)
    if s<0: sign("STARBUCKS",L*.165,1.75,"sgrn",16); sign("BRIGHT IDEA CAFÉ",L*.375,1.6,"brown",19)
    else: sign("ALL ELEMENTS",L*.22,1.9,"sgrn",20)
# an open iron arch over the way to the fountain, with a gold sun in the middle
b=B(735,624.5); 
for y in (-1.4,1.4):
    for rr,rz,q_ in ((14.6,9.4,.34),(13.4,8.0,.22)): tube(b,[(-rr*math.cos(t),y,2.6+rz*math.sin(t)) for t in np.linspace(0,math.pi,33)],q_,"green9",7)
    for t in np.linspace(.12,3.02,25): stick(b,(-14.6*math.cos(t),y,2.6+9.4*math.sin(t)),(-13.4*math.cos(t),y,2.6+8.0*math.sin(t)),.12,"green9",5)
    [ball(b,-14.1*math.cos(t),y*1.25,2.6+8.7*math.sin(t),.2,.2,.2,"bulbs",6,4) for t in np.linspace(.2,2.94,19)]; [(b.box(1.5,1.5,0,2.8,"par2","marble",cx=q*14.1,cy=y)) for q in (-1,1)]
[stick(b,(-14.6*math.cos(t),-1.4,2.6+9.4*math.sin(t)),(-14.6*math.cos(t),1.4,2.6+9.4*math.sin(t)),.14,"green9",5) for t in np.linspace(.1,3.04,17)]
b.T=move(0,-1.7,12.2,0,0,90); b.cyl(1.7,-.15,.3,"gold2","gold2",n=28); b.cyl(1.2,.3,.42,"bulbs","bulbs",n=24); [b.prism([(1.7*math.cos(a-.12),1.7*math.sin(a-.12)),(2.9*math.cos(a),2.9*math.sin(a)),(1.7*math.cos(a+.12),1.7*math.sin(a+.12))],-.05,.2,"gold2","gold2") for a in np.arange(0,6.28,.3927)]; b.T=None; b.done("arch"); solid+=[sbox(719.6,622,722.2,627),sbox(747.8,622,750.4,627)]
# ── the gate hall: one long green roof over the ticket gates
hx0,hy0,hx1,hy1=HALL.bounds; w,d=hx1-hx0,hy1-hy0; hx,hy=(hx0+hx1)/2,(hy0+hy1)/2; b=B(hx,hy); ZE=6.8
for x in np.linspace(-w/2+1.2,w/2-1.2,19):
    for y in (-d/2+.6,0,d/2-.6): b.cyl(.36,0,.8,"marble",cx=x,cy=y,n=8,r1=.24); b.cyl(.2,.8,ZE,"green9",cx=x,cy=y,n=8)
    if abs(x)>14: [stick(b,(x,-d/2+.6,ZE-1.6),(x+k*1.5,-d/2+.6,ZE-.15),.09,"green9",5) for k in (-1,1)]
b.box(w+1.6,.4,ZE-.35,ZE+.5,"green9","gold2",cy=-d/2-.3); b.box(w,d,ZE-.1,ZE+.1,"green9","green9"); b.hip(w,d,ZE,5.0,"copg",o=1.3,flat=.34)
b.box(w*.72,9.2,ZE+3.4,ZE+6.6,"parw","parw"); b.wins(b.rect(w*.72,9.2),ZE+4.6,ZE+6.4,1,2.0,"winlit","green9",.72,.84); b.hip(w*.72,9.2,ZE+6.6,2.2,"copg2",o=.8,flat=.3); [pavil(b,x,0,3.4,3.4,ZE+8.0,"copg") for x in (-32,32)]
with Fine(b): [stick(b,(x,-d/2-1.2,ZE+.2),(x*.985,-d/2*.36,ZE+3.45),.1,"copg2",4) for x in np.linspace(-w/2,w/2,31)]
def gvlt(c,wd,h,y0,y1,rise):   # a glass barrel over a wide opening
    vault(b,wd,y1-y0,h,rise,"glassv","glassv2",cx=c,cy=(y0+y1)/2,axis="y",n=16,over=.3); ys=np.linspace(y0,y1,8)
    for y in ys: tube(b,[(c-(wd/2+.35)*math.cos(t),y,h+(rise+.1)*math.sin(t)) for t in np.linspace(0,math.pi,19)],.2,"green9",6,False)
    [tube(b,[(c-(wd/2+.3)*math.cos(t),y0,h+(rise+.05)*math.sin(t)),(c-(wd/2+.3)*math.cos(t),y1,h+(rise+.05)*math.sin(t))],.1,"green9",4,False) for t in np.linspace(.35,2.79,8)]; b.box(wd+1,.4,h-.5,h+.05,"green9","green9",cx=c,cy=y0); [b.box(.5,y1-y0,ZE-.4,h+.1,"green9","copg2",cx=c+s*(wd/2+.3),cy=(y0+y1)/2) for s in (-1,1)]
    R0=rise-.55; tube(b,[(c-(wd/2-.3)*math.cos(t),y0-.1,h+R0*math.sin(t)) for t in np.linspace(0,math.pi,19)],.15,"gold2",5,False); [stick(b,(c,y0-.1,h+.1),(c-(wd/2-.2)*math.cos(t),y0-.1,h+(rise-.2)*math.sin(t)),.09,"gold2",4) for t in np.linspace(.26,2.88,11)]; b.face([(c-(wd/2-.1)*math.cos(t),y0+.1,h+(rise-.1)*math.sin(t)) for t in np.linspace(0,math.pi,19)][::-1],"glassv")
gvlt(0,25,10.4,-d/2-2.6,d/2+1.4,7.0); [gvlt(s*31,15,ZE+.6,-d/2-1.6,d/2+.6,4.0) for s in (-1,1)]
for x in (-12.6,12.6): [ (b.box(1.3,1.3,0,1.2,"marble","marble",cx=x,cy=y),b.cyl(.4,1.2,10.0,"green9","green9",cx=x,cy=y,n=10),b.box(1.1,1.1,9.6,10.2,"gold2","gold2",cx=x,cy=y)) for y in (-d/2-2.4,d/2+1.2)]
for s in (-1,1):   # clock towers: two beside the middle arch, two at the ends
    for x in (s*17.4,s*(w/2+1.4)):
        y=-d/2+1.8; b.box(5.6,5.6,0,1,"marbled","marbled",cx=x,cy=y); b.box(4.9,4.9,1,15.2,"par2","par2",cx=x,cy=y); q=b.rect(4.9,4.9,x,y); corn(b,q,6.2,.6,.45,"parw"); corn(b,q,15,.9,.8,"parw"); [win(b,x,y-2.45,z,1.4,2.6,"winlit","parw",1,True) for z in (1.8,7.8)]
        b.T=move(x,y-2.5,13.0,0,0,90); b.cyl(1.45,-.05,.18,"gold2","gold2",n=24); b.cyl(1.2,.18,.24,"fl3","fl3",n=24); b.box(.13,.95,.24,.3,"sblk","sblk",cy=.38); b.box(.7,.13,.24,.3,"sblk","sblk",cx=.27); b.T=None
        b.hip(5.2,5.2,15.9,2.6,"copg",cx=x,cy=y,o=.6,flat=.35); b.cyl(1.25,18.2,20.2,"parw","parw",cx=x,cy=y,n=12); b.box(.6,.12,18.5,19.8,"winlit","winlit",cx=x,cy=y-1.24); b.dome(1.5,20.2,1.6,"copg2",cx=x,cy=y,n=16,k=5); b.cyl(.09,21.7,24,"gold2",cx=x,cy=y,n=5); ball(b,x,y,22,.3,.3,.3,"gold2",7,5)
b.box(24,.7,17.6,20.6,"green9","green9",cy=-d/2-3.0); b.box(23.2,.1,17.85,20.35,"sgrn","sgrn",cy=-d/2-3.38); [b.box(24.3,.8,z,z+.24,"gold2","gold2",cy=-d/2-3.0) for z in (17.5,20.5)]; [stick(b,(x,-d/2-3,14),(x,-d/2-3,17.7),.2,"green9",5) for x in (-9,9)]
b.done("hall"); letter("ELEMENT EARTH",hx,-hy-d/2-3.5,18.2,2.15,0,"bulbs",d=.25)
b=B(hx,hy); earthball(b,0,-d/2-2.8,23.0,2.5,0,18); ring(b,0,-d/2-2.8,23.0,3.1,.17,"gold2",axis="x",n=28,m=5); [tube(b,[(s*.5,-d/2-2.8,20.6),(s*3.4,-d/2-2.8,21.6),(s*6.6,-d/2-2.8,20.8)],[.4,.75,.1],"land",7) for s in (-1,1)]; b.done("emblem")
solid.append(HALL.buffer(1.8))
b=B(hx,hy)   # thirty-two gates, with a light on each
for i in range(33):
    x=-w/2+4+i*(w-8)/32
    if abs(abs(x)-17.4)<3.4: continue
    y=-d/2-2.9; b.box(.65,3.0,0,1.15,"alu","green9",cx=x,cy=y); b.box(.3,.3,1.15,1.8,"sblk","fl6" if i%6==0 else "neonc",cx=x,cy=y-1.0)
    if i<32 and abs(abs(x+1.8)-17.4)>3.4: stick(b,(x+.35,y+.3,.9),(x+1.75,y+.3,.9),.07,"alu",4)
b.done("gates_"); solid.append(sbox(hx0,713,hx1,718.4))
for t_ in tix:   # ticket windows and guest help out front
    x0,y0,x1,y1=t_.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); b.box(w-1.4,d-1.6,0,3.6,"par2","whroof"); b.box(w-1,d-1.2,0,.7,"marbled","marbled"); n=10
    for j in range(n): x=-w/2+1+(w-2)/n*(j+.5); b.box(w/n*.7,.12,1.15,3.0,"winlit" if j%3 else "glassd","sblk",cx=x,cy=-d/2+.74); b.box(w/n*.8,.6,.95,1.12,"parw","parw",cx=x,cy=-d/2+.6)
    [b.cyl(.18,0,4.0,"green9",cx=-w/2+w/6*j,cy=s*(d/2+.4),n=8) for j in range(7) for s in (-1,1)]; b.hip(w+.6,d+1.2,4.0,2.4,"copg",o=.6,flat=.2); pavil(b,0,0,3,3,5.4,"copg2"); b.done("tickets"); solid.append(t_.buffer(1.0))
