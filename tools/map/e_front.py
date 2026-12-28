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
# ── the ring: every shop and café on the plaza connects, but it grew over the years. Some fronts come out farther than others, the roofs are different heights and shapes, and newer parts stick out of the back
M("mosb","#1f6f86",.4,.1,.5,.1,spec=.6); M("mosg","#d8a63c",.35,.1,.5,.1,metal=.5,spec=.7); M("tanr","#b8986c",.9,.22,.7,.5); M("tanr2","#a98a62",.9,.22,.7,.5); M("fwA","#ecdcb8",.8,.12,.9,.3); M("fwB","#dfc598",.8,.12,.9,.3); M("fwC","#f2e8d2",.8,.12,.9,.3); M("rock0","#a58d70",.9,.3,1.2,.8)
UBC=[umbrella("aw4","aw1"),umbrella("sgrn","aw1"),umbrella("aw0","aw1")]
from shapely.ops import linemerge
def curve(s):   # the inside line of the ring, from the fountain walkway around to the gate hall, with how deep the ring is at every step
    half=sbox(600,600,735,740) if s<0 else sbox(735,600,870,740); q=LineString(RIN.exterior.coords).intersection(half.difference(sbox(672.6,680,797.4,740)).difference(WAY))
    q=linemerge(q) if q.geom_type!="LineString" else q; q=max(getattr(q,"geoms",[q]),key=lambda z:z.length); c=list(q.coords); c=c if abs(c[0][0]-735)<abs(c[-1][0]-735) else c[::-1]; F=LineString(c); L=F.length; n=int(L/1.5); P,N,D=[],[],[]
    hit=lambda p,v:min([math.hypot(g_.x-p[0],g_.y-p[1]) for g_ in (lambda ray:getattr(ray,"geoms",[ray]))(LineString([p,(p[0]+v[0]*40,p[1]+v[1]*40)]).intersection(ROUT.exterior)) if g_.geom_type=="Point"] or [18])
    for k in range(n+1):
        t=L*k/n; p,a_,b_=F.interpolate(t),F.interpolate(max(0,t-.5)),F.interpolate(min(L,t+.5)); tx,ty=b_.x-a_.x,b_.y-a_.y; l=math.hypot(tx,ty); v=(-ty/l,tx/l)
        if RIN.contains(Point(p.x+v[0]*2,p.y+v[1]*2)): v=(-v[0],-v[1])
        P.append((p.x,p.y)); N.append(v); D.append(min(hit((p.x,p.y),v),23.5))
    a0=math.atan2(N[-1][1],N[-1][0]); a1=math.pi/2
    for i in range(1,10): a=a0+(a1-a0)*i/9; v=(math.cos(a),math.sin(a)); P.append(P[n]); N.append(v); D.append(hit(P[n],v))   # it closes against the side of the gate hall
    return P,N,D,n
def shop(s,cv,k0,k1,fo,bo,H,roof,wall,front,flat=True,sign=None,gal=False,wing=0,cols=("aw4","aw1")):
    """one building of the ring, from step k0 to k1. fo: how far its front comes out into the plaza. bo: how far its back sticks out. flat: a straight front, not a curved one. wing: how much of the depth is a lower part at the back"""
    P,N,D,n0=cv; up=s<0; ks=list(range(k0,k1+1)); m=len(ks)-1; f=[(P[k][0]-N[k][0]*fo,P[k][1]-N[k][1]*fo) for k in ks]; bk=[(P[k][0]+N[k][0]*(D[k]+bo),P[k][1]+N[k][1]*(D[k]+bo)) for k in ks]
    if flat: f=[(f[0][0]+(f[-1][0]-f[0][0])*i/m,f[0][1]+(f[-1][1]-f[0][1])*i/m) for i in range(m+1)]; bk=[(bk[0][0]+(bk[-1][0]-bk[0][0])*i/m,bk[0][1]+(bk[-1][1]-bk[0][1])*i/m) for i in range(m+1)] if bo>0 else bk
    d=[math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(f,bk)]; u=[((q[0]-p[0])/l,(q[1]-p[1])/l) for p,q,l in zip(f,bk,d)]; Dm=min(d)
    X=lambda i,w,z:(f[i][0]+u[i][0]*w,-(f[i][1]+u[i][1]*w),z); Y=lambda i,w,z:X(i,d[i]*(1-wing)-w,z); Z=lambda i,w,z:X(i,d[i]-w,z); b=B()
    def st(fa,fb,mt,sm=False):
        for i in range(m): q=[fa(i),fa(i+1),fb(i+1),fb(i)]; b.face(q if up else q[::-1],mt,sm)
    def end(pts,mt):
        for i in (0,m): q=[g(i) for g in pts]; b.face(q if (i==0)==up else q[::-1],mt)
    st(lambda i:X(i,0,0),lambda i:X(i,0,H),wall); st(lambda i:Y(i,0,H),lambda i:Y(i,0,0),wall); st(lambda i:X(i,-.35,0),lambda i:X(i,-.35,.9),"marbled"); st(lambda i:X(i,-.35,.9),lambda i:X(i,0,.9),"marbled"); end([lambda i:X(i,0,0),lambda i:X(i,0,H),lambda i:Y(i,0,H),lambda i:Y(i,0,0)],wall)
    for z0,z1,o in ((5.6,6.0,.3),(H-.5,H-.05,.45),(H-.05,H+.45,.85)): st(lambda i:X(i,-o,z0),lambda i:X(i,-o,z1),"parw"); st(lambda i:X(i,-o,z1),lambda i:X(i,.3,z1),"parw"); st(lambda i:Y(i,-o,z1),lambda i:Y(i,-o,z0),"parw"); st(lambda i:Y(i,.3,z1),lambda i:Y(i,-o,z1),"parw"); end([lambda i:X(i,-o,z0),lambda i:X(i,-o,z1),lambda i:Y(i,-o,z1),lambda i:Y(i,-o,z0)],"parw") if z0>H-1 else None
    def tanflat(A0,A1,z,mt,hp=1.15):   # a flat tan roof inside a cream parapet
        st(lambda i:A0(i,0,z),lambda i:A0(i,0,z+hp),"parw"); st(lambda i:A0(i,0,z+hp),lambda i:A0(i,.75,z+hp),"parw"); st(lambda i:A0(i,.75,z+hp),lambda i:A0(i,.75,z+.15),"parw"); st(lambda i:A0(i,.75,z+.15),lambda i:A1(i,.75,z+.15),mt); st(lambda i:A1(i,.75,z+.15),lambda i:A1(i,.75,z+hp),"parw"); st(lambda i:A1(i,.75,z+hp),lambda i:A1(i,0,z+hp),"parw"); st(lambda i:A1(i,0,z+hp),lambda i:A1(i,0,z),"parw")
        for i in (0,m):   # parapets across the two ends
            p0,p1=Vector(A0(i,0,0)),Vector(A1(i,0,0)); q0,q1=Vector(A0(1 if i==0 else m-1,0,0)),Vector(A1(1 if i==0 else m-1,0,0)); v0=(q0-p0).normalized()*.75; v1=(q1-p1).normalized()*.75; h_=lambda p,z_:(p.x,p.y,z_)
            for q in ([h_(p0,z),h_(p1,z),h_(p1,z+hp),h_(p0,z+hp)],[h_(p0+v0,z),h_(p1+v1,z),h_(p1+v1,z+hp),h_(p0+v0,z+hp)],[h_(p0,z+hp),h_(p1,z+hp),h_(p1+v1,z+hp),h_(p0+v0,z+hp)]):
                nz=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1])).z; b.face(q if nz>=-1e-6 else q[::-1],"parw")
    G=lambda i,q,z:X(i,d[i]*(1-wing)*q,z); mid=m//2; W_=Dm*(1-wing)
    if roof=="hip":
        r_=min(3.4,W_*.24); st(lambda i:X(i,-.5,H+.4),lambda i:X(i,r_,H+3.6),"copg"); st(lambda i:X(i,r_,H+3.6),lambda i:X(i,r_+.7,H+3.7),"mosg"); st(lambda i:X(i,r_+.7,H+3.3),lambda i:Y(i,r_+.4,H+3.3),"tanr2"); st(lambda i:Y(i,r_,H+3.6),lambda i:Y(i,-.5,H+.4),"copg"); st(lambda i:Y(i,r_+.4,H+3.7),lambda i:Y(i,r_,H+3.6),"copg2"); end([lambda i:X(i,-.5,H+.4),lambda i:X(i,r_,H+3.6),lambda i:Y(i,r_,H+3.6),lambda i:Y(i,-.5,H+.4)],wall); zt=H+3.3
    elif roof=="mans":
        st(lambda i:X(i,-.2,H+.45),lambda i:X(i,1.5,H+4.6),"copg2"); st(lambda i:X(i,1.5,H+4.6),lambda i:X(i,2.1,H+4.8),"mosg"); st(lambda i:X(i,2.1,H+4.4),lambda i:Y(i,2.1,H+4.4),"tanr"); st(lambda i:Y(i,2.1,H+4.8),lambda i:Y(i,1.5,H+4.6),"mosg"); st(lambda i:Y(i,1.5,H+4.6),lambda i:Y(i,-.2,H+.45),"copg2"); end([lambda i:X(i,-.2,H+.45),lambda i:X(i,1.5,H+4.6),lambda i:Y(i,1.5,H+4.6),lambda i:Y(i,-.2,H+.45)],"copg"); zt=H+4.4
    elif roof=="glass":
        st(lambda i:X(i,-.3,H+.4),lambda i:G(i,.5,H+5.2),"glassv"); st(lambda i:G(i,.5,H+5.2),lambda i:Y(i,-.3,H+.4),"glassv2"); end([lambda i:X(i,-.3,H+.4),lambda i:G(i,.5,H+5.2),lambda i:Y(i,-.3,H+.4)],"glassv"); zt=H+5.2
    else: tanflat(X,Y,H+.2,roof); zt=H+.35
    if wing:
        hw=min(6.4,H-1.6); st(lambda i:Z(i,0,hw),lambda i:Z(i,0,0),"par0"); end([lambda i:Y(i,0,0),lambda i:Y(i,0,hw),lambda i:Z(i,0,hw),lambda i:Z(i,0,0)],"par0"); tanflat(lambda i,w,z:Y(i,-w,z),Z,hw,"tanr2",.8)
    b.done("shop"); b=B(); b.fine=True
    if roof in("hip","mans"): r_=min(3.4,W_*.24); [(stick(b,X(i,-.45,H+.5),X(i,r_-.05,H+3.62),.08,"copg2",4),stick(b,Y(i,-.45,H+.5),Y(i,r_-.05,H+3.62),.08,"copg2",4)) for i in range(m+1)] if roof=="hip" else [ball(b,*X(i,1.8,H+5.2),.24,.24,.34,"gold2",6,4) for i in range(m+1)]
    if roof=="glass": [(stick(b,X(i,-.3,H+.45),G(i,.5,H+5.25),.12,"green9",5),stick(b,G(i,.5,H+5.25),Y(i,-.3,H+.45),.12,"green9",5)) for i in range(0,m+1)]; tube(b,[G(i,.5,H+5.3) for i in range(m+1)],.24,"green9",6); [tube(b,[(lambda p,q:tuple(p[k]*(1-t)+q[k]*t for k in range(3)))(X(i,-.3,H+.45),G(i,.5,H+5.25)) for i in range(m+1)],.09,"green9",4,False) for t in (.33,.66)]
    if gal:   # a stretch of the glass gallery on the roof
        gw=2.9; ga=[(-gw*math.cos(t),zt+.9+2.4*math.sin(t)) for t in np.linspace(0,math.pi,11)]; C=lambda i,o,z:X(i,d[i]*(1-wing)*.55+o,z); ia,ib=1,m-1
        for (a0,z0),(a1,z1) in zip(ga,ga[1:]):
            for i in range(ia,ib): q=[C(i,a0,z0),C(i+1,a0,z0),C(i+1,a1,z1),C(i,a1,z1)]; b.face(q if up else q[::-1],"glassv" if z0<zt+2.6 else "glassv2",True)
        for o in (-gw-.1,gw+.1): [(b.face(q_,"green9"),b.face(q_[::-1],"green9")) for i in range(ia,ib) for q_ in [[C(i,o,zt),C(i+1,o,zt),C(i+1,o,zt+1),C(i,o,zt+1)]]]
        for i in (ia,ib): b.face([C(i,o,z) for o,z in ga],"glassv"); b.face([C(i,o,z) for o,z in ga][::-1],"glassv")
        [tube(b,[C(i,o*1.02,z+.08) for o,z in ga],.14,"green9",5,False) for i in range(ia,ib+1,2)]; [tube(b,[C(i,o*1.02,z+.06) for i in range(ia,ib+1)],.09,"green9",4,False) for o,z in ga[2:-2:2]]
    b.done("shoproof"); b=B()
    if not gal and roof!="glass":   # the things you find on real roofs
        for q in range(max(1,m//5)):
            i=min(m-1,2+q*5); p=G(i,.6,0); yw=math.degrees(math.atan2(-u[i][1],u[i][0]))-90; b.T=move(p[0],p[1],0,yw); b.box(3.0,2.0,zt,zt+1.3,"alu" if q%2 else "parw","glassv2" if q%2==0 else "alu"); b.box(1.2,1.2,zt,zt+1.0,"alu","sblk",cx=2.9,cy=.6) if q%2 else None; b.T=None
    if wing:
        for q in range(max(1,m//4)): i=min(m-1,1+q*4); p=Y(i,-d[i]*wing*.5,0); yw=math.degrees(math.atan2(-u[i][1],u[i][0]))-90; b.T=move(p[0],p[1],0,yw); b.box(2.0,1.7,hw,hw+1.4,"alu","alu"); b.cyl(.6,hw+1.4,hw+1.55,"sblk","sblk",n=14); b.T=None
    # the front: arched windows between stone piers, and this building's own kind of roof over the doors
    lf=LineString(f); Lf=lf.length; nb=max(1,round(Lf/4.6)); wb=Lf/nb
    for j in range(nb):
        p=lf.interpolate(Lf*(j+.5)/nb); i=min(m,int((j+.5)/nb*m)); yaw=math.degrees(math.atan2(-u[i][1],u[i][0]))-90; b.T=move(p.x,-p.y,0,yaw); dr=j%2==1 or nb==1; w=min(2.9,wb*.64); hub=j==nb//2
        archwin(b,0,-.12,w,.2 if dr else 1.4,4.0,"winlit" if (dr or j%3==0) else "glassd"); (b.box(2.0,.1,6.6,min(H-1.0,8.6),"winlit" if j%3==1 else "glassd","parw",cy=-.12),b.box(2.5,.12,6.35,6.6,"parw","parw",cy=-.14)) if H>8 else None; [b.box(.6,.5,0,H-.5,"parw","parw",cx=q*wb/2,cy=-.25) for q in (-1,1)]
        if roof=="mans": b.box(1.9,1.6,H+.6,H+3.0,"parw","parw",cy=1.0); b.box(1.2,.1,H+1.0,H+2.7,"winlit" if j%2 else "glassd","parw",cy=.16); b.gable(2.3,1.9,H+3.0,1.0,"copg","parw",0,1.0,axis="y",o=.15,th=.14)
        if front=="iron": b.box(wb,3.0,4.7,4.9,"green9","glassv2",cy=-1.7); b.box(wb,.22,4.3,5.0,"green9","gold2",cy=-3.15); [b.box(.12,3.0,4.9,5.05,"green9","green9",cx=q,cy=-1.7) for q in (-1.5,0,1.5)]; b.cyl(.15,0,4.5,"green9",cx=-wb/2,cy=-3.1,n=7)
        elif front=="awn": b.awning((-wb*.44,-.3),(wb*.44,-.3),5.6,2.9,1.2,*cols)
        elif front=="deep":   # a copper roof that comes out much farther, on pairs of posts
            b.face([(-wb/2,0,6.2),(wb/2,0,6.2),(wb/2,-5.0,4.9),(-wb/2,-5.0,4.9)][::-1],"copg"); b.face([(-wb/2,0,6.2),(wb/2,0,6.2),(wb/2,-5.0,4.9),(-wb/2,-5.0,4.9)],"copg"); b.box(wb,.35,4.4,5.0,"green9","gold2",cy=-5.0); [stick(b,(q,-.1,6.25),(q,-5.0,4.95),.07,"copg2",4) for q in np.linspace(-wb/2,wb/2,6)]; [b.cyl(.16,0,4.5,"green9",cx=-wb/2+q,cy=-4.8,n=7) for q in (-.35,.35)]
        elif front=="marq":
            if hub: b.cyl(wb*.92,5.0,5.25,"green9","glassv2",n=34); ring(b,0,0,5.15,wb*.92,.2,"gold2",n=34,m=5); [stick(b,(0,0,5.35),(wb*.9*math.cos(a),wb*.9*math.sin(a),5.35),.08,"green9",4) for a in np.linspace(math.pi,2*math.pi,9)]; [b.cyl(.15,0,5.0,"green9",cx=wb*.8*math.cos(a),cy=wb*.8*math.sin(a),n=7) for a in (3.9,5.5)]
            elif abs(j-nb//2)>1 or nb<4: b.awning((-wb*.4,-.3),(wb*.4,-.3),5.3,1.7,.8,*cols)
        elif front=="box": b.box(wb*.8,1.0,1.0,1.4,"brown" if "brown" in MATS else "wood","leaf0",cy=-.7) if not dr else b.awning((-wb*.36,-.3),(wb*.36,-.3),5.3,1.9,.9,*cols); [ball(b,q,-.8,1.6,.32,.3,.3,("fl1","fl3","fl5")[(j+int(q*2))%3],6,4) for q in (-1.2,-.4,.4,1.2)] if not dr else None
        b.T=None
    b.done("bays"); fp=PC([X(i,-.2,0)[:2] for i in range(m+1)]+[Z(i,-.4,0)[:2] for i in range(m,-1,-1)]).buffer(0); solid.append(aff.scale(fp,1,-1,origin=(0,0)).buffer(1.2))
    if sign:
        t_,lh,m_,wd=sign; i=mid; p=f[i] if m%2==0 else ((f[i][0]+f[i+1][0])/2,(f[i][1]+f[i+1][1])/2); yaw=math.degrees(math.atan2(-u[i][1],u[i][0]))-90; b=B(); b.T=move(p[0],-p[1],0,yaw); b.box(wd,.45,H+.5,H+3.4,"parw","parw",cy=-.35); b.box(wd+.4,.55,H+3.3,H+3.65,"gold2","gold2",cy=-.35); b.box(wd*.4,.45,H+3.6,H+4.4,"parw","parw",cy=-.35); b.T=None; b.done("board"); letter(t_,p[0]-u[i][0]*.65,-(p[1]-u[i][1]*.65),H+1.05,lh,math.radians(yaw),m_,d=.25)
    return f,u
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
import shapely.affinity as aff
SG=[]; UK={}
def at(cv,t,out,r,h):   # a copper-domed tower, out meters behind the inside line
    P,N,D,n=cv; k=min(n,int(t*n)); rotunda(P[k][0]+N[k][0]*out,P[k][1]+N[k][1]*out,r,h)
CV={s:curve(s) for s in (-1,1)}
def lay_(s,rows):
    cv=CV[s]; n=cv[3]; k=0
    for i,(u1,a,kw) in enumerate(rows): k1=n+9 if u1>1 else round(u1*n); shop(s,cv,k,k1,*a,**kw); k=k1
# the café side
lay_(-1,[(.10,(0,0,9.4,"hip","par2","box"),dict(flat=False)),
 (.30,(2.4,0,8.6,"tanr","fwC","iron"),dict(sign=("STARBUCKS",1.75,"sgrn",16),gal=True)),
 (.50,(5.2,3.4,6.9,"hip","fwB","awn"),dict(sign=("BRIGHT IDEA CAFÉ",1.5,"brown",18),wing=.40)),
 (.63,(.6,1.2,11.6,"mans","fwA","marq"),dict(wing=.30,cols=("aw3","aw1"))),
 (.76,(3.4,5.6,8.2,"hip","fwC","box"),dict(wing=.34)),
 (.90,(1.2,2.0,9.6,"glass","par2","iron"),dict(wing=.42)),
 (2,(0,0,9.4,"hip","par2","box"),dict(flat=False))])
# the All Elements side
lay_(1,[(.09,(0,0,9.4,"hip","par2","box"),dict(flat=False)),
 (.35,(4.6,0,10.8,"hip","fwC","deep"),dict(sign=("ALL ELEMENTS",1.9,"sgrn",20),gal=True)),
 (.45,(.4,2.4,7.4,"tanr","fwB","awn"),dict(cols=("sgrn","aw1"))),
 (.62,(3.0,6.2,9.0,"hip","fwA","marq"),dict(wing=.34,gal=True)),
 (.80,(5.6,2.6,8.4,"mans","fwC","iron"),dict(wing=.30)),
 (.91,(1.0,4.4,7.2,"glass","fwB","awn"),dict(wing=.30,cols=("aw4","aw1"))),
 (2,(0,0,9.4,"hip","par2","box"),dict(flat=False))])
for a in ((-1,.03,4.1,6.6,14.0),(1,.03,4.1,6.9,15.4),(-1,.695,5.0,4.3,12.2),(1,.71,1.6,6.3,14.8),(-1,.965,4.0,6.4,13.4),(1,.965,3.6,5.3,12.0)): at(CV[a[0]],*a[1:])
solid.append(RINGB.buffer(1.0))
for q in getattr(RINGB,"geoms",[RINGB]):   # what you see down between two buildings: a low roof, not a dark gap
    c=list(q.buffer(-.5).simplify(.2).exterior.coords)[:-1]; b=B(); b.prism([(x,-y) for x,y in (c if not PC(c).exterior.is_ccw else c[::-1])],0,5.0,"fwB","tanr"); b.done("gapfill")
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
