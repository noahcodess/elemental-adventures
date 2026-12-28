# ═════════ Copper Harbor, on two levels: the upper plaza with Copper Climb and the clock house, wide stairs down to the harbor, the Steam Shack underneath, a locomotive turntable, and Foundry Row with Age of Industry
CQ=random.Random(22); AGEF=sbox(258,437,358,510); c_=open("coaster.py").read(); exec(c_[:c_.index("NOSUP=")]+"\nNOSUP=prep(U([CN.buffer(5),FRW.buffer(6.4),PRM,fire,U(STEPS),UPPER,sbox(394,372,424,392),ell(*TT,17,17),AGEF,Point(-999,0).buffer(1)]))\n"+c_[c_.index("def cat_"):])
M("crd","#8f1f2c",.45,.1,.4,.05,spec=.55); M("crs","#6d1722",.5,.1,.4,.05,spec=.5); M("ltc","#23292e",.6,.12,.5,.2,spec=.4); M("ltl","#39434a",.6,.12,.5,.2,spec=.4); M("bkA","#94543f",.93,.18,.8,.35,"course",1.3); M("bkB","#7f4433",.93,.18,.8,.35,"course",1.3); M("bkC","#a7654b",.93,.18,.8,.35,"course",1.3); M("frm","#6d6a66",.7,.12,.5,.2); M("saw","#5e5f61",.8,.14,.5,.4,"seam",.7); M("brnz","#7a5236",.55,.2,.5,.4,"seam",1.4,spec=.5); M("dtile","#3c4046",.85,.12,.6,.4,"course",1.2); M("panew","#c9d6d6",.2,.2,.4,0,spec=.9); M("ltw","#ffd27a",.3,.08,.8,0,emit=.8); M("sign","#2b2522",.7,.1)
BKS=("bkA","bkB","bkC","bk0","bk2","bk4")
def xframe(b,w,z0,z1,y=0,n=None,m="frm"):   # steel frame on a brick wall: posts, beams and crosses
    n=n or max(1,round(w/5)); [b.box(.34,.26,z0,z1,m,m,cx=-w/2+w*k/n,cy=y-.12) for k in range(n+1)]; [b.box(w+.3,.28,z-.17,z+.17,m,m,cy=y-.13) for z in (z0+.2,z1-.2)]
    return [(-w/2+w*k/n,-w/2+w*(k+1)/n) for k in range(n)]
def crossb(b,u0,u1,z0,z1,y,m="frm"): stick(b,(u0,y-.12,z0),(u1,y-.12,z1),.13,m,4); stick(b,(u1,y-.12,z0),(u0,y-.12,z1),.13,m,4)
def bigwin(b,cx,z0,w,h,y,lit=.35,cols=3,rows=4):   # a big factory window with many small panes
    b.box(w+.4,.16,z0-.2,z0+h+.2,"iron","iron",cx=cx,cy=y-.08); m=CQ.random()<lit
    for i in range(cols):
        for j in range(rows): u=cx-w/2+w*(i+.5)/cols; z=z0+h*(j+.5)/rows; a,c=w/cols*.43,h/rows*.41; b.face([(u-a,y-.2,z-c),(u+a,y-.2,z-c),(u+a,y-.2,z+c),(u-a,y-.2,z+c)],("ltw" if CQ.random()<.8 else "winlit") if m else ("whglass" if CQ.random()<.8 else "panew"))
def works(b,w,d,H,cx=0,cy=0,wall="bkA",roof="flat",frame=True,wz=None,lit=.35,teeth=4,back=True,win_=True):   # one factory building. cy is the middle, front faces -y
    T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(cx,cy); b.box(w,d,0,H,wall,"roof2"); b.box(w+.4,d+.4,0,.8,"bk3","bk3"); yf=-d/2; fl=max(1,round(H/6.4)); hh=H/fl
    for f in range(fl):
        z0,z1=f*hh+(.8 if f==0 else 0),(f+1)*hh; bays=xframe(b,w,z0,z1,yf)
        for k,(u0,u1) in enumerate(bays):
            if win_ and (k+f)%3!=1: bigwin(b,(u0+u1)/2,z0+hh*.2,(u1-u0)*.62,hh*.52,yf,lit)
            elif frame: crossb(b,u0+.2,u1-.2,z0+.4,z1-.4,yf)
    for s in (-1,1):   # sides, so it holds up from the corner too
        T1=b.T; b.T=T1@move(s*w/2,0,0,90*s); bays=xframe(b,d,.8,H,0); [crossb(b,u0+.2,u1-.2,1.2,H-.4,0) for u0,u1 in bays[::2]]; b.T=T1
    b.box(w+.9,d+.9,H-.1,H+.5,"iron","roof2"); b.box(w+1.1,.4,H+.1,H+.36,"brass","brass",cy=yf-.35)
    if roof=="saw":   # rows of slanted roofs with glass on the side that faces you
        td=d/teeth
        for k in range(teeth): y0=-d/2+td*k+.3; y1=y0+td-.3; h=min(4.2,td*.62); b.face([(-w/2+.3,y0+.6,H+.5),(w/2-.3,y0+.6,H+.5),(w/2-.3,y0,H+.5+h),(-w/2+.3,y0,H+.5+h)],"glassv2" if CQ.random()<.75 else "ltw"); b.face([(-w/2+.3,y0,H+.5+h),(w/2-.3,y0,H+.5+h),(w/2-.3,y1,H+.5),(-w/2+.3,y1,H+.5)],"saw"); [b.face([(s*(w/2-.3),y0+.6,H+.5),(s*(w/2-.3),y1,H+.5),(s*(w/2-.3),y0,H+.5+h)][::s],wall) for s in (-1,1)]; [stick(b,(u,y0+.5,H+.6),(u,y0-.05,H+.5+h),.1,"iron",4) for u in np.linspace(-w/2+.4,w/2-.4,max(3,int(w/2.6)))]; tube(b,[(-w/2,y0-.05,H+.55+h),(w/2,y0-.05,H+.55+h)],.17,"iron",5)
    elif roof=="barrel": vault(b,w,d,H+.4,d*.30,"brnz",wall,axis="x",n=14,over=.4,ribs="iron" if False else None); [tube(b,[(u,-(d/2+.45)*math.cos(t),H+.5+d*.305*math.sin(t)) for t in np.linspace(0,math.pi,15)],.17,"iron",5,False) for u in np.arange(-w/2,w/2+.1,2.6)]
    elif roof=="gable": b.gable(w,d,H+.4,d*.30,"slateb",wall,axis="x",o=.8,th=.3)
    else: b.rim(b.rect(w,d),H+.4,.7,1.0,wall); [b.ac(CQ.uniform(-w*.3,w*.3),CQ.uniform(-d*.25,d*.3),H+.5) for _ in range(2)]; tube(b,[(-w*.4,d*.1,H+1.1),(w*.1,d*.1,H+1.1),(w*.1,-d*.3,H+1.1)],.32,"cop",7)
    b.T=T0
def smoker(b,x,y,z,h,r=1.7,m="bkB",sm=1.0): stack(b,x,y,z,h,r,mat=m); puff(b,x,y,z+h+1,.62*sm)
def cog(b,x,y,z,R,n=16,m="brass",turn=0): gear(b,x,y,z,R,m,n,.7,turn=turn)
def duct(b,pts,r=1.0,m="brass"):   # the fat yellow pipe
    P=[Vector(p) for p in pts]; [tube(b,[tuple(a),tuple(c)],r,m,14) for a,c in zip(P,P[1:])]; [ball(b,*p,r*1.06,r*1.06,r*1.06,m,12,8) for p in P[1:-1]]
    for a,c in zip(P,P[1:]):
        L=(c-a).length; d=(c-a)/L
        for t in np.arange(.8,L-.4,2.4): q=a+d*t; tube(b,[tuple(q-d*.16),tuple(q+d*.16)],r*1.2,"cop2",14)
def tank2(b,x,y,z,r,h,m="cop"): b.cyl(r,z,z+h,m,"iron",cx=x,cy=y,n=20); [b.cyl(r+.08,z+q*h,z+q*h+.22,"brass","brass",cx=x,cy=y,n=20) for q in (.12,.5,.86)]; b.dome(r,z+h,r*.4,m,cx=x,cy=y,n=20,k=4); b.cyl(.25,z+h+r*.35,z+h+r*.35+.9,"brass",cx=x,cy=y,n=8)
def names_(b,m="iron"): b.names=[m if q=="trim" else q for q in b.names]
def lattice3(x,y,h,w,d,m="ltc",arms=True,m2="ltl"):   # the black steel tower, with arches at every level
    b=B(x,y); b.fine=False; n=max(2,round(h/7.5)); L_=[(sx*w/2,sy*d/2) for sx in (-1,1) for sy in (-1,1)]; [b.box(1.3,1.3,0,h,m,m,cx=u,cy=v) for u,v in L_]; [b.box(2.4,2.4,0,1.6,"concrete","concrete",cx=u,cy=v) for u,v in L_]
    for k in range(n):
        z0,z1=h*k/n,h*(k+1)/n; [b.box(w,.8,z1-1.2,z1-.2,m,m2,cy=s*d/2) for s in (-1,1)]; [b.box(.8,d,z1-1.2,z1-.2,m,m2,cx=s*w/2) for s in (-1,1)]
        for s in (-1,1):
            [stick(b,(-w/2,s*d/2,z0),(w/2,s*d/2,z1-1),.26,m2,5),stick(b,(w/2,s*d/2,z0),(-w/2,s*d/2,z1-1),.26,m2,5),stick(b,(s*w/2,-d/2,z0),(s*w/2,d/2,z1-1),.26,m2,5),stick(b,(s*w/2,d/2,z0),(s*w/2,-d/2,z1-1),.26,m2,5)]
            tube(b,[(-w/2*math.cos(t),s*(d/2+.1),z1-1.2-3.0+3.0*math.sin(t)) for t in np.linspace(0,math.pi,9)],.24,m,5,False)
    b.box(w+2.4,d+2.4,h-.3,h+.3,m,"timb2"); [b.box(.12,.12,h+.3,h+1.5,"brass","brass",cx=u,cy=s*(d/2+1.1)) for s in (-1,1) for u in np.arange(-w/2-1.1,w/2+1.2,1.1)]; [b.box(w+2.4,.14,h+1.4,h+1.55,"brass","brass",cy=s*(d/2+1.1)) for s in (-1,1)]
    if arms: ring(b,-w*.22,0,h+3.0,2.6,.4,"brass",axis="y",n=24,m=6); ring(b,w*.22,0,h+3.0,2.6,.4,"brass",axis="y",n=24,m=6); [stick(b,(s*w*.22,0,h),(s*w*.22,0,h+3),.4,m,6) for s in (-1,1)]; b.box(w*.7,4.4,h+5.8,h+6.4,m,"cop"); [b.cyl(.2,h,h+5.9,m,cx=u,cy=v,n=6) for u in (-w*.32,w*.32) for v in (-2,2)]
    b.done("lattice"); solid.append(sbox(x-w/2-1.4,y-d/2-1.4,x+w/2+1.4,y+d/2+1.4))
def ccar(b,k):
    b.box(2.4,2.0,.25,1.0,"iron","blk"); b.box(2.5,2.1,.5,.8,"brass","brass"); [(b.box(.5,.5,.9,1.95,"blk","blk",cx=-.35,cy=u),b.cyl(.2,.9,1.6,CQ.choice(("blue","white","yellow","green","orange")),cx=.05,cy=u,n=6),ball(b,.05,u,1.8,.19,.19,.22,CQ.choice(("peach","woodd","sandy")),6,4)) for u in (-.75,-.25,.25,.75)]
    if k==0: tube(b,[(1.0,0,.9),(2.4,0,.7)],[.9,.45],"cop",12); ring(b,1.3,0,.85,.92,.12,"brass",axis="x",n=14,m=5)
def bigcrane(x,y,yaw,s=1.0):
    b=B(x,y,yaw); b.T=move(0,0,0,0,0,0,s); b.cyl(3.0,0,1.6,"concrete","iron",n=20); b.cyl(2.2,1.6,7.4,"cop2","iron",n=18); [b.cyl(2.35,z,z+.3,"iron","iron",n=18) for z in (2.4,4.4,6.4)]; b.box(5.4,4.4,7.4,11.4,"bkB","iron",cx=-1.4); b.box(3,.2,8.2,10.4,"glassw","glassw",cx=0,cy=-2.25); [stick(b,(1.2,v,9.4),(19,v*.3,20),.34,"iron",6) for v in (-1.3,1.3)]; [stick(b,(1.2+17.8*k/8,-1.3+(.9*k/8),9.4+10.6*k/8),(1.2+17.8*(k+1)/8,1.3-(.9*(k+1)/8),9.4+10.6*(k+1)/8),.13,"brass",4) for k in range(8)]; stick(b,(-3,0,11.4),(-2,0,18),.3,"iron",6); stick(b,(-2,0,18),(19,0,20),.09,"iron2",4); stick(b,(19,0,20),(19,0,8),.08,"iron2",4); b.box(3,3,5,8,"plk" if "plk" in MATS else "wood","woodd",cx=19); b.T=None; b.done("bigcrane"); solid.append(Point(x,y).buffer(3.4*s))
def brow(x,y,yaw,w,d,H,wall,roof,name=None,k=0,aw=None):   # a brick shop house, every one a bit different
    b=B(x,y,yaw); T0=move(0,0); b.T=T0; b.box(w,d,0,H,wall,"roof2",cy=d/2); fl=2 if H<9.6 else 3; [win(b,-w/2+w/3*(j+.5),0,4.4+f*(H-4.2)/(fl-1),1.2,1.9,"winlit" if CQ.random()<.5 else "whglass","stonew",1 if (j+k)%2 else 0,True,None,True) for f in range(fl-1) for j in range(3)]
    b.box(w-.5,.4,.2,3.6,"sign" if k%2 else "iron","iron",cy=-.15); [b.box(w*.34,.1,.7,3.0,"ltw","ltw",cx=s*w*.26,cy=-.4) for s in (-1,1)]; b.box(1.1,.12,.2,2.8,"woodd","woodd",cy=-.4)
    if k%3!=2 or aw: b.awning((-w/2+.3,-.3),(w/2-.3,-.3),3.9,1.6 if not aw else 2.0,.7,aw or ("aw4","aw2","aw0")[k%3],"bone" if "bone" in MATS else "white")
    if roof=="flat": b.rim(b.rect(w,d,0,d/2),H,.6,1.0,wall); b.box(w+.5,.5,H+.7,H+1.2,"stonew","stonew",cy=0); tank2(b,w*.2,d*.6,H,1.5,2.6)
    elif roof=="step": b.box(w,d,H,H+.3,"roof2","roof2",cy=d/2); [b.box(w*(1-.24*q),.6,H+.9*q,H+.9*(q+1),wall,"stonew",cy=.2) for q in range(4)]; b.gable(w-.4,d-1,H,2.6,"slateb",wall,0,d/2+.4,axis="y",o=.1,th=.2)
    else: b.gable(w,d,H,w*.34,"slateb" if k%2 else "brnz",wall,0,d/2,axis="y",o=.5,th=.25)
    T1=b.T; b.T=T1@move(0,d,0,180); [win(b,-w/2+w/3*(j+.5),-.03,1.2+f*3.6,1.1,1.8,"winlit" if CQ.random()<.5 else "whglass","stonew",0,True,None,True) for f in range(fl) for j in range(3)]; b.T=T1
    b.box(1.3,1.1,H,H+4.4,"bk3","stonew",cx=-w*.3,cy=d*.7); [b.cyl(.2,H+4.4,H+5.0,"pots",cx=-w*.3+q,cy=d*.7,n=6) for q in (-.3,.3)]
    if k%2: tube(b,[(w*.42,-.25,.5),(w*.42,-.25,H-.6),(w*.42,.6,H+.6)],.16,"cop",6)
    b.T=None; names_(b,"stonew"); b.done("brow"); solid.append(aff.rotate(sbox(x-w/2-.4,y-d-.4,x+w/2+.4,y+2.0),-yaw,origin=(x,y)))
def workshop(x,y,yaw,w,d,H,wall,k):   # a small works with slanted glass roofs
    b=B(x,y,yaw); b.T=move(0,0); works(b,w,d,H,0,d/2,wall,"saw",teeth=2,lit=.8); b.box(3.4,.2,.2,4.2,"cop2","cop2",cx=w*.2,cy=-.3); smoker(b,-w*.32,d*.7,H,8,1.0,"bk3",.5); b.T=None; names_(b); b.done("brow")
def garage_(x,y,yaw,w,d,H,wall,k):   # a round-roofed engine shed with its big doors open
    b=B(x,y,yaw); b.T=move(0,0); works(b,w,d,H,0,d/2,wall,"barrel",win_=False,frame=True); b.box(w*.5,.3,.2,H*.78,"cavd","cavd",cy=-.3); b.box(w*.44,.34,.3,H*.5,"ltw","ltw",cy=-.3); [b.box(w*.24,.16,.2,H*.78,"tealw","tealw",cx=s*w*.38,cy=-.5) for s in (-1,1)]; cog(b,0,-.9,H*.98,1.7,11); b.T=None; names_(b); b.done("brow")
def domed(x,y,yaw,w,d,H,wall,k):   # a round corner tower with a green copper dome
    b=B(x,y,yaw); r=min(w,d)*.46; b.cyl(r+.3,0,1,"bk3","bk3",cy=d/2,n=24); b.cyl(r,1,H+3,wall,"roof2",cy=d/2,n=24); [b.box(1.2,.2,z,z+2.2,"winlit" if (i+j)%2 else "whglass","iron",cx=(r+.02)*math.sin(a),cy=d/2-(r+.02)*math.cos(a)) for j,z in enumerate((2,5.8,9.4)) if z<H+1 for i,a in enumerate((0,))]; [b.cyl(r+.22,z,z+.4,"stonew","stonew",cy=d/2,n=24) for z in (4.9,H+2.7)]; b.dome(r+.2,H+3.2,r*.95,"copg2",cy=d/2,n=24,k=7); b.cyl(.7,H+3.2+r*.9,H+5+r*.9,"brass","brass",cy=d/2,n=10); b.cyl(.12,H+5+r*.9,H+8+r*.9,"brass",cy=d/2,n=5); b.box(1.8,.4,.2,3.2,"woodd","woodd",cy=d/2-r-.05); b.done("brow")
def gasyard(x,y,yaw,w,d,H,wall,k):   # a copper gas holder in its iron frame
    b=B(x,y,yaw); r=min(w,d)*.44; b.cyl(r,0,H*.8,"cop","cop2",cy=d/2,n=26); b.dome(r,H*.8,1.6,"cop2",cy=d/2,n=26,k=3); [(b.box(.4,.4,0,H+1.6,"iron","iron",cx=(r+.7)*math.cos(a),cy=d/2+(r+.7)*math.sin(a))) for a in np.arange(0,6.2,.785)]; [ring(b,0,d/2,z,r+.7,.16,"iron",n=24,m=5) for z in (H*.45,H+1.5)]; tube(b,[(r*.9,d/2-r*.6,1),(r*.9,-.4,1),(r*.9,-.4,3.4),(r*1.2,-.4,3.4)],.3,"brass",7); b.done("brow")
def pipeyard(x,y,yaw,w,d,H,wall,k):   # boilers and pipes behind a low brick wall
    b=B(x,y,yaw); b.rim(b.rect(w,d,0,d/2),0,.5,1.4,wall); [tank2(b,-w*.28+q*w*.28,d*.62,0,1.5,(5,7.4,4.2)[q]) for q in range(3)]; duct(b,[(-w*.4,d*.3,1.4),(w*.36,d*.3,1.4),(w*.36,d*.3,5.4),(w*.36,d*.8,5.4)],.5,"cop"); duct(b,[(-w*.28,d*.62,6.4),(-w*.28,d*.3,6.4),(-w*.28,d*.3,1.4)],.34,"brass"); b.done("brow")
def boxcar2(x,y,yaw,m): b=B(x,y,yaw); b.box(9,2.9,1.0,1.4,"iron","iron"); b.box(8.6,2.7,1.4,4.2,m,"roof2"); vault(b,8.6,2.7,4.2,.7,"roof2",m,axis="x",n=8,over=.12); [b.box(.16,.1,1.4,4.2,"iron","iron",cx=u,cy=-1.4) for u in np.linspace(-4.2,4.2,7)]; [ring(b,u,-1.2,.72,.58,.15,"iron2",axis="y",n=12,m=5) for u in (-3,-1.6,1.6,3)]; [b.box(10.6,.16,0,.2,"iron2","raily" if "raily" in MATS else "alu",cy=v) for v in (-1,1)]; b.done("boxcar2"); solid.append(Point(x,y).buffer(4.6))

M("coalr","#23211f",.85,.3,1.6,.9); M("vlt","#a9927c",.35,.12,.5,.15,spec=.8); M("cobs","#b5aa9a",.9,.2,1.0,.4); M("cobs2","#9d9284",.9,.2,1.0,.4); M("shkin","#f0b058",.5,.2,.7,.2,emit=.55); M("steelg","#8b8f93",.5,.14,.5,.25,spec=.6,metal=.3)
# ── the upper level: brick walls, the same painted stone on top, five meters up
def rais(poly,z,wall="bkA",z0=-.3):
    b=B(); block(b,poly,z0,z,wall,"roof2"); b.names=["stonew" if q=="trim" else q for q in b.names]; b.done("raised"); c=list(poly.exterior.coords)[:-1]; me=bpy.data.meshes.new("rais"); me.from_pydata([(x,-y,z+.03) for x,y in c],[],[list(range(len(c)))[::(1 if poly.exterior.is_ccw else 1)]]); uv=me.uv_layers.new()
    for l in me.loops: x,y=c[l.vertex_index]; uv.data[l.index].uv=((x-G0[0])/(G0[2]-G0[0]),1-(y-G0[1])/(G0[3]-G0[1]))
    me.materials.append(bpy.data.materials["ground"]); me.update()
    if me.polygons[0].normal.z<0: me.flip_normals()
    ob=bpy.data.objects.new("rais",me); bpy.context.scene.collection.objects.link(ob)
rais(UPPER,UZ)
b=B()
for k in range(NST-1,-1,-1): z=UZ*(NST-k)/(NST+1); block(b,STEPS[k].difference(sbox(392.9,300,394,316)),-.2,z,"cobs2","cobs" if k%2 else "cobs2")
for k in range(NST):   # a dark line at the front of every step
    l=SEDGE.parallel_offset(.86*(k+1),"right" if SEDGE.parallel_offset(3,"right").centroid.x<SEDGE.centroid.x else "left"); z=UZ*(NST-k)/(NST+1); q=[c for c in l.coords]; tube(b,[(x,-y,z+.02) for x,y in q],.07,"iron",4,False)
b.done("stairs")
sn=lambda t:(lambda p,a,c:(p.x,p.y,-(c.y-a.y)/max(1e-3,math.hypot(c.x-a.x,c.y-a.y)),(c.x-a.x)/max(1e-3,math.hypot(c.x-a.x,c.y-a.y))))(SEDGE.interpolate(t),SEDGE.interpolate(max(0,t-.5)),SEDGE.interpolate(min(SEDGE.length,t+.5)))
def stairrail(t,m="iron2"):   # a black iron handrail running down the steps
    x,y,nx,ny=sn(t); s=1 if nx<0 else -1; L=.86*NST; b=B(); P=lambda d,h:(x+nx*s*d,-(y+ny*s*d),UZ*(1-d/L)+h); [tube(b,[P(0,h),P(L,h)],.075,m,5) for h in (.6,1.1)]; [tube(b,[P(d,0),P(d,1.2)],.085,m,5) for d in np.linspace(0,L,7)]; [ball(b,*P(d,1.32),.17,.17,.19,m,7,5) for d in np.linspace(0,L,7)]; b.done("srail")
for t in (.6,SEDGE.length*.34,SEDGE.length*.67,SEDGE.length-.6): stairrail(t)
def iron_rail(P_,z,step=2.0,m="iron2"):   # railing with a ball on every post, like in the pictures
    l=LineString(P_); n=max(1,round(l.length/step)); q=[l.interpolate(k/n,normalized=True) for k in range(n+1)]; b=B()
    for k,p in enumerate(q): b.cyl(.13,z,z+1.25,m,cx=p.x,cy=-p.y,n=7); ball(b,p.x,-p.y,z+1.45,.24,.24,.26,m,8,6)
    [tube(b,[(p.x,-p.y,z+h) for p in q],.07,m,5,False) for h in (.45,1.05)]; [b.cyl(.04,z,z+1.05,m,cx=l.interpolate(t).x,cy=-l.interpolate(t).y,n=4) for t in np.arange(.4,l.length,.5)]; b.done("irail")
SE_=[(393.8,364.0),(396.4,367.0),(399.6,369.2),(403.2,370.9),(407,372.0),(411.5,372.6),(416,372.6)]; iron_rail(SE_,UZ); b=B(); tube(b,[(x,-y,UZ+.05) for x,y in SE_+[(424,371.2)]],.42,"stonew",6,False); b.done("coping")
# ── the Steam Shack, tucked under the upper plaza: warm arches in the curved wall, the big sign, tables all over the terrace
def arch_(x,y,yaw,w=5.6,h=4.5):
    b=B(x,y,yaw); r=w/2; zc=h-r*.86; P=[(-r,0)]+[(-r*math.cos(t),zc+r*.86*math.sin(t)) for t in np.linspace(0,math.pi,17)]+[(r,0)]; b.box(w+1.6,1.4,-.2,UZ-.1,"bkA","bkA",cy=.62); b.face([(u,-.12,z) for u,z in P][::1],"shkin"); b.face([(u,-.12,z) for u,z in P][::-1],"shkin")
    for k in range(13): t=math.pi*(k+.5)/13; T0=getattr(b,"T",None); b.T=(T0 or Matrix.Identity(4))@move(-(r+.32)*math.cos(t),-.2,zc+(r*.86+.32)*math.sin(t),0,math.degrees(t)-90); b.box(.86,.5,-.32,.32,"stonew" if k%2 else "bk4","stonew"); b.T=T0
    [b.box(.62,.5,z,z+.72,"stonew","stonew",cx=s*(r+.32),cy=-.2) for s in (-1,1) for z in np.arange(0,zc-.2,.8)]
    b.box(w*.7,.2,.1,1.05,"woodd","wood",cy=-.2,cx=w*.08); [b.box(.5,.12,1.05,1.6,m,m,cx=u,cy=-.2) for u,m in ((-.9,"redc"),(.1,"grass" if "grass" in MATS else "leaf0"),(1.1,"orange"))]; [ball(b,u,-.3,z,.2,.12,.28,"lamplit",7,5) for u,z in ((-1.5,3.2),(1.5,3.2))]; b.done("arch")
arch_(402.4,371.2,-24); arch_(410.4,373.0,-5)
sx_,sy_=417.6,375.2; b=B(sx_,sy_); b.box(8.0,7.0,0,1.0,"stonew","stonew",cy=1.0); b.box(7.2,6.2,1.0,8.4,"bkA","iron",cy=1.0); [b.box(.7,.7,1.0,8.7,"brnz","brnz",cx=s*3.45,cy=-2.0) for s in (-1,1)]; [b.box(7.6,.6,z,z+.7,"brnz","brnz",cy=-2.05) for z in (1.0,7.9)]; [stick(b,(s*3.3,-2.25,z0),(s*2.0,-2.25,z1),.2,"brnz",4) for s in (-1,1) for z0,z1 in ((2.9,1.6),(6.6,7.9))]; b.box(8.0,7.0,8.4,8.9,"brnz","coalr",cy=1.0); [tank2(b,s*1.75,1.2,8.8,1.55,2.8) for s in (-1,1)]; tube(b,[(-1.75,1.2,12.4),(-1.75,1.2,13.4),(1.75,1.2,13.4),(1.75,1.2,12.4)],.22,"brass",7); b.names=["brnz" if q=="trim" else q for q in b.names]; b.done("shacksign")
[letter(t,sx_+u,-sy_-2.2,z,h,0,"bone",d=.12,font="limelight") for t,u,z,h in (("THE",-1.5,6.5,.95),("STEAM",0,4.6,1.35),("SHACK",.35,2.6,1.35))]; b=B(sx_,sy_); stick(b,(-3.0,-2.3,3.2),(-2.1,-2.3,3.2),.13,"bone",4); stick(b,(-3.0,-2.3,3.2),(-2.6,-2.3,3.55),.12,"bone",4); stick(b,(-3.0,-2.3,3.2),(-2.6,-2.3,2.85),.12,"bone",4); b.done("arrow"); solid.append(sbox(sx_-4.4,sy_-5,sx_+4.4,sy_+2.8))
def dtable(b,x,y,yaw=0):   # a square wooden table with four chairs, set for lunch
    b.T=move(x,-y,0,yaw); b.box(1.5,1.5,.78,.9,"woodd","brnz"); b.cyl(.2,0,.8,"wood",n=6); [b.cyl(.27,.9,.94,"white","white",cx=u,cy=v,n=10) for u,v in ((-.4,-.4),(.4,-.4),(-.4,.4),(.4,.4))]; b.box(.18,.1,.9,1.25,"white","white")
    for a in range(4): u,v=1.22*math.cos(a*1.5708),1.22*math.sin(a*1.5708); b.box(.55,.55,.42,.52,"wood","wood",cx=u,cy=v); b.box(.12 if a%2==0 else .55,.55 if a%2==0 else .12,.5,1.15,"wood","wood",cx=u*1.2,cy=v*1.2)
    b.T=None
b=B(); DT=[(397.4,377.2),(401.2,381.6),(405.8,378.4),(410.4,382.2),(414.6,378.6),(396.8,384.4),(402.6,387.2),(408,388.6),(413.6,386.6),(424.6,383.6),(429.4,387.6),(391,379.6)]; [dtable(b,x,y,(x*37)%40-20) for x,y in DT]; b.done("dtables")
def dlamp(x,y,z=0,h=4.6):   # black lamp post with two yellow lanterns
    b=B(); b.cyl(.45,z,z+.5,"iron2",cx=x,cy=-y,n=9,r1=.25); b.cyl(.13,z+.5,z+h,"iron2",cx=x,cy=-y,n=6); b.box(1.9,.12,z+h-.1,z+h+.05,"iron2","iron2",cx=x,cy=-y)
    for s in (-1,1): b.cyl(.2,z+h+.05,z+h+.75,"lamplit",cx=x+s*.85,cy=-y,n=6,r1=.36); b.cyl(.46,z+h+.75,z+h+1.05,"iron2",cx=x+s*.85,cy=-y,n=6,r1=.08)
    b.done("dlamp")
# ── Copper Climb, along the back of the upper plaza: the engine house, the tunnel, the boiler hall station and the tall vent tower
def on(b,z): b.T=move(0,0,z); return b
b=B(418,303.6); works(b,20.5,18.6,19.5,0,0,"bkA","flat",lit=.4); [ (b.cyl(2.5,20,24.5,"brnz","iron",cx=u,cy=3.4,n=20,r1=1.9),b.cyl(1.9,24.5,33,"brnz","iron",cx=u,cy=3.4,n=20,r1=1.6),b.cyl(2.2,32.6,33.4,"iron","blk",cx=u,cy=3.4,n=20),[b.cyl(2.0,z,z+.3,"brass","brass",cx=u,cy=3.4,n=20) for z in (26,29.4)]) for u in (-5.2,1.6)]; puff(b,-5.2,3.4,34.6,.6); puff(b,1.6,3.4,34.6,.5)
cog(b,-1.6,-3.6,21.4,5.6,20); ring(b,-1.6,-3.9,21.4,4.4,.42,"brass",axis="y",n=34,m=6); [stick(b,(-1.6,-3.9,21.4),(-1.6+4.4*math.cos(a),-3.9,21.4+4.4*math.sin(a)),.3,"brass",5) for a in np.arange(0,6.2,1.0472)]; ball(b,-1.6,-4.1,21.4,1.0,.5,1.0,"cop2",12,8); b.box(6.4,3.4,20,21.4,"bkB","iron",cx=-1.6,cy=-3.8)
duct(b,[(-8.6,-10.2,7.2),(7.6,-10.2,7.2),(7.6,-10.2,10.4)],.5,"steelg"); b.box(4.4,.3,9.6,14.6,"sign","sign",cx=4.6,cy=-9.7); cog(b,4.6,-10.0,12.1,1.6,12); [b.box(4.8,.4,z,z+.24,"brass","brass",cx=4.6,cy=-9.7) for z in (9.4,14.6)]; names_(b); b.done("gearhouse"); solid.append(sbox(407,293,429,313.4))
b=B(435.6,306.6); works(b,14.4,12.8,13.0,0,0,"bk4","flat",win_=False,frame=False); b.rim(b.rect(14.4,12.8),13.0,.6,1.2,"bk4")
for _ in range(64): u,v=CQ.uniform(-6.2,6.2),CQ.uniform(-5.4,5.4); r_=CQ.uniform(.5,1.1); ball(b,u,v,13.5+CQ.uniform(0,.8),r_,r_*.9,r_*.7,"coalr",6,4)   # heaps of coal on the roof
yf=-6.5; R_=3.3; zc=UZ+2.2; P_=[(-R_,UZ)]+[(-R_*math.cos(t),zc+R_*.95*math.sin(t)) for t in np.linspace(0,math.pi,17)]+[(R_,UZ)]; b.face([(u,yf,z) for u,z in P_],"cavd"); b.face([(u,yf,z) for u,z in P_][::-1],"cavd"); [b.box(.3,.2,zc+1.0,zc+1.5,"lamplit","lamplit",cx=s*1.6,cy=yf-.1) for s in (-1,1)]
for k in range(13): t=math.pi*(k+.5)/13; b.T=move(-(R_+.5)*math.cos(t),yf-.15,zc+(R_*.95+.5)*math.sin(t),0,math.degrees(t)-90); b.box(1.05,.8,-.5,.5,"stonew","stonew"); b.T=None
[b.box(1.0,.8,UZ+z,UZ+z+.95,"stonew","stonew",cx=s*(R_+.5),cy=yf-.15) for s in (-1,1) for z in (0,1.05)]; b.box(12.2,.55,11.3,13.9,"sign","sign",cy=yf-.35); [b.box(12.5,.7,z,z+.24,"cop","cop",cy=yf-.35) for z in (11.1,13.9)]; barrels_=[(5.6,yf-1.0),(6.6,yf-.8),(6.0,yf-1.8)]; [b.cyl(.5,UZ,UZ+1.2,"woodd","wood",cx=u,cy=v,n=10) for u,v in barrels_]; names_(b); b.done("tunnelhouse"); letter("COPPER CLIMB",435.6,-306.6+yf-.72,11.85,1.35,0,"bulbg",d=.16,font="limelight"); solid.append(sbox(428,300,443,314))
stx,sty,stw,std_=457.6,331,27,46; b=B(stx,sty); works(b,stw,std_,13.4,0,0,"bkA","flat",lit=.75); vault(b,stw-1.4,std_-1.0,13.7,9.4,"vlt","vlt",axis="y",n=22,over=.2)
VP=lambda v,t,o=0:(-(stw/2-.7+o)*math.cos(t),v,13.7+(9.4+o)*math.sin(t))
for v in np.arange(-std_/2+.6,std_/2,4.95): tube(b,[VP(v,t,.12) for t in np.linspace(0,math.pi,23)],.34,"brnz",6,False); [ball(b,*VP(v,t,.35),.17,.17,.17,"brass",5,4) for t in np.linspace(.12,3.02,11)]
for k in range(9):   # the gold lattice that weaves across the glass
    v0=-std_/2+.6+k*4.95
    for s in (-1,1): 
        for ph in (0,1): tube(b,[VP(v0+2.47+s*1.9*math.cos(t*4+ph*0),t,.2) for t in np.linspace(.04,3.10,34)],.10,"brass",4,False) if ph==0 else None
tube(b,[VP(v,math.pi/2,.4) for v in np.linspace(-std_/2+.4,std_/2-.4,5)],.3,"brnz",6); yf=-std_/2; [tube(b,[(-(stw/2-.7)*r_*math.cos(t),yf+.3,13.7+9.4*r_*math.sin(t)) for t in np.linspace(0,math.pi,21)],.2,"iron",5,False) for r_ in (1,.62,.3)]; [stick(b,(0,yf+.2,13.7),(-(stw/2-.7)*math.cos(t),yf+.2,13.7+9.4*math.sin(t)),.16,"iron",5) for t in np.linspace(.4,2.74,6)]
[tank2(b,-stw/2-1.4,yf+5+q*3.4,UZ,1.1,2.8-.4*q,"steelg") for q in range(2)]; duct(b,[(-stw/2-.7,-2,UZ+.4),(-stw/2-.7,-2,UZ+3.4),(-stw/2-.7,9,UZ+3.4)],.42,"steelg"); names_(b); b.done("station"); solid.append(sbox(stx-stw/2-.6,sty-std_/2-.6,stx+stw/2+.8,sty+std_/2+.8))
b=B(462,299.4); works(b,11.4,10,21,0,0,"bkB","flat",win_=False); b.box(10.6,9.4,21,27.6,"brnz","iron"); [b.box(10.9,9.7,z,z+.24,"iron","iron") for z in np.arange(21.8,27.6,1.15)]; b.box(5.6,.3,22.4,26.6,"whglass","whglass",cy=-4.9); [b.box(.16,.4,22.4,26.6,"iron","iron",cx=u,cy=-4.95) for u in np.linspace(-2.8,2.8,6)]; vault(b,10.6,9.4,27.6,3.4,"brnz","brnz",axis="x",n=14,over=.9); duct(b,[(-6.4,-2,14),(-6.4,-2,20.6),(-5.0,-2,22)],.5,"cop"); names_(b); b.done("venttower"); solid.append(sbox(455.6,293.6,468.4,305))
# the machine works on the lower level, left of the stairs: gray steel, pipes and a bottle-shaped smokestack
b=B(381.6,303.6); works(b,21,17,11.5,0,0,"bkB","flat",lit=.7); b.box(9,8,11.9,16.6,"steelg","roof2",cx=4.4,cy=2); [b.box(9.2,8.2,z,z+.2,"iron","iron",cx=4.4,cy=2) for z in (13.2,14.9)]; b.cyl(3.1,11.9,15.4,"brnz","iron",cx=-5,cy=2.4,n=22,r1=2.7); b.cyl(2.7,15.4,17.6,"brnz","iron",cx=-5,cy=2.4,n=22,r1=1.25); b.cyl(1.25,17.6,24.6,"steelg","blk",cx=-5,cy=2.4,n=16); b.cyl(1.5,24.2,24.9,"iron","blk",cx=-5,cy=2.4,n=16); puff(b,-5,2.4,26,.5); duct(b,[(-10.4,-9.2,2.2),(-3,-9.2,2.2),(-3,-9.2,7.4),(4,-9.2,7.4)],.7,"steelg"); [tank2(b,8.0-q*3.2,-6.8,11.9,1.2,2.2,"cop") for q in range(2)]; cog(b,-7.4,-8.9,8.4,2.2,13); names_(b); b.done("machineworks"); solid.append(sbox(370.4,294.4,392.6,313.4))
# ── the clock house: Copper Harbor Supply Co. It stands on both levels, with a giant brass clock on the corner over the plaza
kx,ky,kw,kd=SUPPLY; b=B(kx,ky); works(b,kw,kd,15.5,0,0,"bkA","flat",lit=.8); b.box(kw+2.6,2.4,10.0,10.4,"iron","iron",cy=-kd/2-1.1); b.box(2.4,kd+2.6,10.0,10.4,"iron","iron",cx=-kw/2-1.1); [stick(b,(u,-kd/2-.1,7.6),(u,-kd/2-2.1,10.0),.15,"iron",5) for u in np.linspace(-kw/2+1,kw/2-1,7)]
for a_ in (0,1):   # its iron balcony
    pts=[(u,-kd/2-2.2) for u in np.arange(-kw/2-2.2,kw/2+.9,.62)] if a_==0 else [(-kw/2-2.2,v) for v in np.arange(-kd/2-2.2,kd/2,.62)]; [b.cyl(.05,10.4,11.5,"iron2",cx=u,cy=v,n=4) for u,v in pts]; tube(b,[(*pts[0],11.5),(*pts[-1],11.5)],.08,"iron2",5)
for k in range(3): b.gable(4.6,9,16.0,3.0,"coalr","bkB",-7+k*4.8,5.0,axis="y",o=.4,th=.2); b.box(1.9,.2,16.3,18.1,"glassv2","iron",cx=-7+k*4.8,cy=.35)
b.box(6.4,6,16,20.4,"frm","iron",cx=7.6,cy=6); ring(b,7.6,2.8,18.2,1.7,.2,"iron",axis="y",n=22,m=5); [stick(b,(7.6-1.6*math.cos(a),2.75,18.2-1.6*math.sin(a)),(7.6+1.6*math.cos(a),2.75,18.2+1.6*math.sin(a)),.1,"iron",4) for a in (0,.785,1.57,2.356)]
duct(b,[(9.0,-9.6,5.6),(9.0,-9.6,19.2),(9.0,-2,19.2),(3.6,-2,19.2),(3.6,-2,16)],1.05); smoker(b,10.2,9.6,15.5,9,1.0,"brass",.4)
b.T=move(-kw/2+4.6,-kd/2+3.6,0,-34); T1=b.T; tube(b,[(0,2.6,16.6),(0,-4.4,16.6)],4.7,"brass",34); ring(b,0,-4.4,16.6,4.7,.55,"brass",axis="y",n=44,m=8); ring(b,0,1.4,16.6,4.8,.3,"cop2",axis="y",n=40,m=6); ring(b,0,-1.8,16.6,4.8,.26,"cop2",axis="y",n=40,m=6)
disc=[(4.1*math.cos(a),-4.62,16.6+4.1*math.sin(a)) for a in np.linspace(0,6.2832,41)[:-1]]; b.face(disc,"clkf" if "clkf" in MATS else "blk"); b.face(disc[::-1],"clkf" if "clkf" in MATS else "blk"); [stick(b,(r0*math.cos(a),-4.75,16.6+r0*math.sin(a)),(3.8*math.cos(a),-4.75,16.6+3.8*math.sin(a)),.13,"bone",4) for k,a in enumerate(np.arange(0,6.2,.5236)) for r0 in ((2.7 if k%3==0 else 3.2),)]; stick(b,(0,-4.85,16.6),(1.3,-4.85,18.3),.2,"bone",4); stick(b,(0,-4.85,16.6),(-1.2,-4.85,19.8),.15,"bone",4); ball(b,0,-4.9,16.6,.4,.2,.4,"brass",9,6); [stick(b,(s*3.0,-3.6,12.6),(s*2.2,-1,10.4),.35,"iron",6) for s in (-1,1)]; b.box(7.4,5.6,11.0,12.6,"iron","iron",cy=-1.2); b.T=None
b.box(16.4,.4,10.0,12.4,"sign","sign",cx=4.6,cy=-kd/2-2.5); [b.box(16.8,.55,z,z+.24,"cop","cop",cx=4.6,cy=-kd/2-2.5) for z in (9.8,12.4)]; names_(b); b.done("clockhouse"); letter("COPPER HARBOR SUPPLY CO.",kx+4.6,-ky-kd/2-2.8,10.75,.92,0,"bulbg",d=.13,font="limelight"); solid.append(sbox(kx-kw/2-2.4,ky-kd/2-.6,kx+kw/2+.8,ky+kd/2+2.6))
b=B(kx-kw/2,ky-6,-90,UZ); b.box(8.4,.4,3.6,5.0,"sign","sign",cy=-.4); [ (b.box(2.4,.3,0,3.2,"woodd","woodd",cx=s*2.0,cy=-.3),b.box(1.8,.34,.2,2.9,"ltw","ltw",cx=s*2.0,cy=-.32)) for s in (-1,1)]; b.done("clockdoor")
# ── the round sunken plaza: an old steam engine on a working turntable
tx,ty=TT; b=B(tx,ty); ring(b,0,0,.12,14.6,.34,"stonew",n=60,m=6); ring(b,0,0,.16,12.9,.13,"steelg",n=60,m=4); b.cyl(1.7,0,.5,"iron","iron",n=20); TY=24; b.T=move(0,0,0,TY); b.box(27.4,3.9,.15,.55,"iron","timb2"); [b.box(27.4,.3,.55,.85,"steelg","steelg",cy=s*.9) for s in (-1,1)]; [b.box(27.4,.16,1.5,1.62,"brass","brass",cy=s*1.95) for s in (-1,1)]; [b.cyl(.07,.55,1.6,"brass",cx=u,cy=s*1.95,n=5) for u in np.arange(-13.5,13.6,2.25) for s in (-1,1)]; [b.box(3.2,2.0,.55,2.2,"cop2","iron",cx=11.6)]; b.T=None; b.done("turntable")
b=B(); engine(b,tx-1.4*math.cos(math.radians(TY)),-ty-1.4*math.sin(math.radians(TY)),.62,TY); b.done("engine"); solid.append(Point(tx,ty).buffer(15.4))
def eprail(r0,r1,a0,a1,z=0,m="cop"):   # copper handrails on the curved steps
    n=max(3,int((a1-a0)*r0/2.2)); P=[(tx+r0*math.cos(t),-(ty+r1*math.sin(t))) for t in np.linspace(a0,a1,n)]; b=B(); [tube(b,[(u,v,z+h) for u,v in P],.09,m,5,False) for h in (.6,1.15)]; [b.cyl(.09,z,z+1.25,m,cx=u,cy=v,n=5) for u,v in P]; b.done("crail")
for a0,a1 in ((.15,1.25),(1.75,2.95),(3.5,4.35),(5.1,6.0)): eprail(21.2,18.7,a0,a1); eprail(17.0,16.0,a0+.05,a1-.05)
# ── the two black towers and the track
lattice3(403.4,288.4,40,13,10); lattice3(498,378,42,12,12); lattice3(489,336,17,7,6,arms=False)
TRP=[(457.6,352,7.4),(457.6,340,7.4),(457.6,318,7.4),(457.4,300,8.4),(454,286.5,14),(444,279.5,24),(430,277.5,34.5),(415,281,42.5),(404,289.5,45.2),(397,302,41),(392.5,316,27),(388,331,16.5),(381.5,349,10.6),(374.5,369,8.8),(370,390,10.4),(371,412,15.5),(379,434,20.5),(394,452,20),(414,462,14.5),(436,466,9.6),(458,463,10.5),(475,451,17),(487,433,27),(494,412,38),(498,392,43.8),(500.5,374,43),(503,356,33),(505.5,337,20),(505,318,10.4),(498,300,10),(486,289,16),(478,295,21.5),(477,311,19.5),(484,327,12),(497,341,8.4),(511,357,9),(521,377,15),(523,400,20.5),(516,421,17),(502,437,9.6),(486,443,7.4),(472,434,7.4),(464,416,8.8),(460,396,9.4),(457.8,374,7.8)]
Pcc=cat_(TRP); inC=lambda x,y,z:(stx-stw/2<x<stx+stw/2 and sty-std_/2<y<sty+std_/2 and z<13) or (z<14 and 443<x<455 and 459<y<470) or (z<20 and 456<x<468.4 and 294<y<304.6)
Wc,Tc,Uc,Sc=track(Pcc,True,"crd","crs","bm","ltc",v0=17,every=11.0,hide=inC,skip=[(403.4,288.4,10),(498,378,10),(457.6,331,24),(418,303,13),(489,336,7),(381.6,303.6,13),(435.6,306,9),(tx,ty,16)],gauge=.80,scale=1.22); TRACKW.append(LineString([(p[0],p[1]) for p in Pcc]))
_d=np.hypot(Pcc[:,None,0]-Pcc[None,:,0],Pcc[:,None,1]-Pcc[None,:,1]); _i=np.arange(len(Pcc)); _g=np.abs(_i[:,None]-_i[None,:]); _g=np.minimum(_g,len(Pcc)-_g); print("copper climb",len(Pcc)*.9,"m, closest crossing",round(float(np.abs(Pcc[:,None,2]-Pcc[None,:,2])[(_g>30)&(_d<3)].min()) if ((_g>30)&(_d<3)).any() else 99,1),"lowest over the plaza",round(float(min(p[2] for p in Pcc if copper.contains(Point(p[0],p[1])) and not inC(*p))),1))
b=B()
for x,y in ((377.6,361.0),(367.4,398.0)):   # the track's big steel legs in the plaza, on brick footings full of coal
    i=int(np.argmin(np.hypot(Pcc[:,0]-x,Pcc[:,1]-y))); px_,py_,pz_=Pcc[i]; b.box(4.4,3.6,0,1.9,"bkA","coalr",cx=px_,cy=-py_); b.box(4.8,4.0,1.7,2.0,"stonew","coalr",cx=px_,cy=-py_); [ball(b,px_+CQ.uniform(-1.7,1.7),-py_+CQ.uniform(-1.3,1.3),2.1,.5,.5,.4,"coalr",6,4) for _ in range(12)]; tube(b,[(px_,-py_,1.8),(px_,-py_,pz_-1.7)],.62,"ltc",10); solid.append(Point(px_,py_).buffer(2.6))
b.done("tracklegs")
b=B(449,464.6); works(b,11,9,9.0,0,0,"bkA","flat",win_=False); [ball(b,CQ.uniform(-4.6,4.6),CQ.uniform(-3.6,3.6),9.7+CQ.uniform(0,.8),CQ.uniform(.6,1.2),CQ.uniform(.6,1.0),.7,"coalr",6,4) for _ in range(46)]; b.rim(b.rect(11,9),9.0,.6,4.8,"bkA") if False else None; names_(b); b.done("coaltunnel"); solid.append(sbox(443,459.6,455,470))
nc=lambda x,y,z:int(np.argmin(np.hypot(Pcc[:,0]-x,Pcc[:,1]-y)+abs(Pcc[:,2]-z)*.6)); cars_(Wc,Tc,Uc,Sc,nc(389,328,18),8,2.9,ccar); cars_(Wc,Tc,Uc,Sc,nc(517,368,12),8,2.9,ccar)
# ── Foundry Row. Age of Industry: A Ride Through Time stands in the middle of it, on the forest side of the street, with its show building stretching back into the trees
ax,ay=AGE; b=B(308,480); works(b,94,56,13.5,0,0,"bkC","saw",teeth=7,lit=.6); smoker(b,-39,12,13.5,14,1.8); smoker(b,-33.6,12,13.5,11.5,1.6); smoker(b,39,-12,13.5,13,1.7); smoker(b,33.6,-12,13.5,10.5,1.5); duct(b,[(42.4,20,13.6),(42.4,20,18.4),(42.4,-2,18.4),(42.4,-2,13.6)],.9); duct(b,[(-42.2,-2,13.6),(-42.2,-2,18.0),(-42.2,-22,18.0),(-42.2,-22,13.6)],.8,"cop"); [tank2(b,-6+q*4.6,-15.5,16.0,1.6,2.6,"cop") for q in range(3)]; names_(b); b.done("agehall"); b=B(246.6,486); works(b,28,38,10.5,0,0,"bkB","saw",teeth=3,lit=.6); names_(b); b.done("agehall2")
b=B(ax,ay,180); works(b,30,14,12.2,0,0,"bkA","flat",win_=False,frame=False); vault(b,27,13,12.4,7.6,"vlt","bkA",axis="y",n=22,over=.5); [tube(b,[(-(13.6)*math.cos(t),v,12.5+7.8*math.sin(t)) for t in np.linspace(0,math.pi,23)],.36,"brnz",6,False) for v in (-6.9,-2.3,2.3,6.6)]; yf=-7.25
P_=[(-10.6*math.cos(t),yf,11.6+7.0*math.sin(t)) for t in np.linspace(0,math.pi,25)]; b.face(P_,"ltw"); b.face(P_[::-1],"ltw"); [tube(b,[(-10.6*r_*math.cos(t),yf-.15,11.6+7.0*r_*math.sin(t)) for t in np.linspace(0,math.pi,25)],q_,"iron",6,False) for r_,q_ in ((1.04,.42),(.68,.18),(.36,.18))]; [stick(b,(0,yf-.15,11.6),(-10.6*math.cos(t),yf-.15,11.6+7.0*math.sin(t)),.16,"iron",5) for t in np.linspace(.3,2.84,8)]; b.box(22,.5,11.9,12.3,"brass","brass",cy=yf-.1)
for u in (-7.4,0,7.4): b.box(5.2,.4,.1,7.6,"iron","iron",cx=u,cy=yf); b.box(4.5,.46,.3,7.2,"ltw","ltw",cx=u,cy=yf-.03); [b.box(.16,.6,.3,7.2,"iron","iron",cx=u+q,cy=yf-.06) for q in (-1.1,0,1.1)]; b.box(4.5,.6,4.9,5.1,"iron","iron",cx=u,cy=yf-.06)
b.box(26,.6,8.5,11.7,"sign","sign",cy=yf-.35); [b.box(26.4,.75,z,z+.28,"brass","brass",cy=yf-.35) for z in (8.2,11.7)]; yb=7.5   # the same fan window at the back end of the vault, so it glows over the roofs
P_=[(-11.6*math.cos(t),yb,12.6+6.4*math.sin(t)) for t in np.linspace(0,math.pi,25)]; b.face(P_,"ltw"); b.face(P_[::-1],"ltw"); [tube(b,[(-11.6*r_*math.cos(t),yb+.15,12.6+6.4*r_*math.sin(t)) for t in np.linspace(0,math.pi,25)],q_,"iron",6,False) for r_,q_ in ((1.05,.45),(.68,.18),(.36,.18))]; [stick(b,(0,yb+.15,12.6),(-11.6*math.cos(t),yb+.15,12.6+6.4*math.sin(t)),.17,"iron",5) for t in np.linspace(.3,2.84,8)]
for s in (-1,1):   # twin brick towers with green copper domes
    u=s*18.6; b.box(7.6,8.4,0,20,"bkA","roof2",cx=u,cy=-2.4); b.box(8.0,8.8,0,1.1,"bk3","bk3",cx=u,cy=-2.4); [b.box(8.1,8.9,z,z+.45,"stonew","stonew",cx=u,cy=-2.4) for z in (7.8,14.2,19.7)]; [win(b,u,-6.65,z,2.0,3.4,"winlit","stonew",1,True,None,True) for z in (2.2,9.2)]; ring(b,u,-6.8,17.1,1.5,.2,"brass",axis="y",n=22,m=5); f=[(u+1.4*math.cos(a),-6.72,17.1+1.4*math.sin(a)) for a in np.linspace(0,6.28,25)[:-1]]; b.face(f,"bone"); b.face(f[::-1],"bone"); stick(b,(u,-6.85,17.1),(u+.5,-6.85,17.9),.08,"iron2",4); stick(b,(u,-6.85,17.1),(u-.3,-6.85,16.2),.08,"iron2",4)
    b.cyl(3.5,20.2,22.4,"stonew","iron",cx=u,cy=-2.4,n=20); b.dome(3.9,22.4,3.7,"copg2",cx=u,cy=-2.4,n=24,k=7); b.cyl(.5,25.9,27.4,"brass","brass",cx=u,cy=-2.4,n=9); b.cyl(.1,27.4,30,"brass",cx=u,cy=-2.4,n=5)
names_(b); b.done("agefront")
# the big rooftop sign on its iron frame, with gears on both ends
b=B(ax,456.5); b.box(33,.7,17.6,22.6,"sign","sign"); [b.box(33.6,.9,z,z+.32,"brass","brass") for z in (17.3,22.6)]; [b.box(.34,.9,17.3,22.9,"brass","brass",cx=q*16.7) for q in (-1,1)]; [(stick(b,(u,0,13.4),(u,0,17.4),.3,"iron",5),stick(b,(u,2.6,13.6),(u,.2,21),.2,"iron",4)) for u in (-14,-7,0,7,14)]; cog(b,-18.6,.2,20,3.4,17); cog(b,18.6,.2,20,3.4,17); [ball(b,u,-.5,22.95,.22,.22,.22,"lamplit",6,4) for u in np.arange(-16,16.1,1.6)]; b.done("agesign")
letter("AGE OF INDUSTRY",ax,-456.5-.5,19.75,2.2,0,"bulbg",d=.2,font="limelight"); letter("A RIDE THROUGH TIME",ax,-456.5-.5,18.05,1.12,0,"bone",d=.12,font="limelight")
# its forecourt off Foundry Row: an iron gateway with a gear, lamps, hedged planters
b=B(ax,421.6); [ (b.box(1.9,1.9,0,5.6,"bkA","stonew",cx=q*8.4),b.box(2.3,2.3,0,.7,"stonew","stonew",cx=q*8.4),b.box(2.3,2.3,5.5,6.0,"stonew","brnz",cx=q*8.4),ball(b,q*8.4,0,6.7,.7,.7,.75,"lamplit",10,7)) for q in (-1,1)]; [tube(b,[(-7.6*math.cos(t),0,5.0+h*math.sin(t)) for t in np.linspace(0,math.pi,19)],.17,"iron2",5,False) for h in (2.0,3.1)]; [stick(b,(-7.6*math.cos(t),0,5.0+2.0*math.sin(t)),(-7.6*math.cos(t),0,5.0+3.1*math.sin(t)),.1,"iron2",4) for t in np.linspace(.3,2.84,12)]; cog(b,0,0,8.0,1.8,14); b.done("agegate"); solid+=[Point(ax+q*8.4,421.6).buffer(1.6) for q in (-1,1)]
b=B()
for q in (-1,1):
    for y in (425.4,433.0): u=ax+q*16.4; b.box(5.0,3.4,0,.8,"stonew","leaf0",cx=u,cy=-y); [ball(b,u+k*1.3,-y,1.1,.9,1.0,.75,"leaf0",8,6) for k in (-1,0,1)]; solid.append(sbox(u-2.6,y-1.8,u+2.6,y+1.8))
b.done("ageplanters")
solid+=[sbox(260,451,356,509.5),sbox(282,437,330,453),sbox(231.6,466,262,506)]
ROWY=397.4
def bigsign(x,y,w,name,z,h,yaw=0):   # one long name board for a whole shop
    b=B(x,y,yaw); b.box(w,.42,z,z+h*1.75,"sign","sign",cy=-.45); [b.box(w+.4,.55,q,q+.2,"brass","brass",cy=-.45) for q in (z-.1,z+h*1.75)]; b.done("rowsign"); a_=math.radians(yaw); letter(name,x+.72*math.sin(a_),-y-.72*math.cos(a_),z+h*.38,h,a_,"bulbg",d=.12,font="limelight")
# Copper Chippy fills this side of Foundry Row: three brick houses joined into one shop, with a giant cone of chips on the roof
brow(290.6,ROWY,0,12.2,9.4,11.4,"bkB","step",None,4,"teal"); brow(304.0,ROWY,0,14.0,9.4,9.8,"bk2","gable",None,7,"teal"); brow(317.8,ROWY,0,12.6,9.4,10.6,"bk4","flat",None,6,"teal"); bigsign(304,ROWY,17.6,"COPPER CHIPPY",5.0,1.5)
b=B(314.6,393.6); K_=1.75; b.cyl(.35*K_,10.6,10.6+4*K_,"bone",n=22,r1=1.9*K_); [b.cyl((.36+1.55*q)*K_,10.6+4*q*K_,10.6+4*q*K_+.6,"teal",n=22,r1=(.36+1.55*q)*K_+.25) for q in (.3,.6)]
for _ in range(30): a_=CQ.uniform(0,6.28); q=CQ.uniform(0,1.4)*K_; stick(b,(q*.6*math.cos(a_),q*.6*math.sin(a_),16.4),(q*1.2*math.cos(a_),q*1.2*math.sin(a_),CQ.uniform(19.4,22)),.46,"goldh" if "goldh" in MATS else "brass",4)
b.done("chipcone")
# Brass & Bellows is the long shop on the lower plaza, all in one brick arcade, with its name on the end wall
for k,(y_,w_,H_,wl_,rf_) in enumerate(((349.6,8.6,8.4,"bk2","gable"),(368,9.2,8.2,"bk4","gable"),(377.4,9.0,10.0,"bkC","flat"),(386.6,8.8,9.4,"bkB","step"))): brow(351.6,y_,90,w_,7.6,H_,wl_,rf_,None,k*3+1,"aw2")
bigsign(347.8,391.0,7.4,"BELLOWS",4.2,1.1); bigsign(347.8,391.0,7.4,"BRASS +",6.1,1.1); b=B(347.8,391.2); cog(b,0,-.3,10.2,1.5,13); b.done("bellgear")
b=B(); q_=sbox(351.4,344.6,354.4,391.4); block(b,q_,3.7,4.0,"iron","brnz"); [b.cyl(.17,0,3.7,"iron2",cx=354.2,cy=-y,n=6) for y in np.arange(345,391.6,4.6)]; b.done("arcade")
def cart(x,y,yaw,m,z=0):   # a little market cart with a striped roof
    b=B(x,y,yaw,z); b.box(2.6,1.4,.7,1.3,"woodd","wood"); [b.cyl(.06,1.3,2.7,"brass",cx=sx*1.2,cy=sy*.6,n=5) for sx in (-1,1) for sy in (-1,1)]; n=6; [b.face([(-1.6+3.2*i/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,0,3.2),(-1.6+3.2*i/n,0,3.2)],m if i%2 else "white") or b.face([(-1.6+3.2*(i+1)/n,1.1,2.6),(-1.6+3.2*i/n,1.1,2.6),(-1.6+3.2*i/n,0,3.2),(-1.6+3.2*(i+1)/n,0,3.2)],m if i%2 else "white") for i in range(n)]; [ring(b,s*.8,v*.8,.55,.5,.07,"iron2",axis="y",n=12,m=4) for s in (-1,1) for v in (-1,1)]; b.done("cart"); solid.append(Point(x,y).buffer(1.7))
for q in ((365,336,10,"redc"),(362,372,-14,"teal"),(372,357,70,"orange"),(436,404,30,"redc"),(280,413,0,"teal"),(336,418,0,"redc"),(288,366,90,"orange")): cart(*q)
# dark rock and pines around the far side of the turntable
b=B()
for t in np.linspace(-.15,2.75,46):
    for k in range(3): r_=1.0+.055*k+CQ.uniform(-.02,.03); x,y=tx+34*r_*math.cos(t),ty+31.5*r_*math.sin(t); p=Point(x,y); (boulder(b,x,y,CQ.uniform(1.3,2.9)*(1.15-.2*k),0,"slat2") if not copper.buffer(1.4).contains(p) and CQ.random()<.8 else None)
b.done("harborrock")
CTREES=[]
def obj_tree(x,y,s): CTREES.append((x,y,s))
BP=[]; TRC=TRACKW[-1].buffer(3.6); SG=-1 if stand(FRW,60,5)[1]>FRW.interpolate(60).y else 1; t=26.0; kk=0
for kd_,w,d_,H,wl,rf in (("g",13,12,6.6,"bkC",None),("h",9.4,11,11.4,"bkA","step"),("d",10,10,8.6,"bkB",None),("h",10.6,12,9.0,"bk2","gable"),("w",14.5,12.6,7.4,"bkA",None),("h",8.8,10.4,12.2,"bkC","flat"),("h",10,11,9.4,"bk4","step"),("t",10.4,10.4,9.4,"bkA",None),("p",12,9.6,1,"bkB",None)):   # shops and small works along the same side, all of them facing the street, no two alike
    while t<FRW.length-18:
        x,y,yw=(stand(FRW,t+w/2,SG*8.6) if t+w/2<FRW.length-1 else (FRW.coords[-1][0]+t+w/2-FRW.length,400,0)); fp=aff.rotate(sbox(x-w/2-.1,y-d_,x+w/2+.1,y+1.0),-yw,origin=(x,y))
        if fp.buffer(-.5).intersects(U([copper,PRM,ent])) or fp.intersects(TRC) or any(fp.buffer(-1.6).intersects(q) for q in BP) or any(fp.buffer(-.4).intersects(q) for q in solid if q.area<9000): t+=.8; continue
        a=(x,y,yw,w,d_)
        if kd_=="h": brow(*a,H,wl,rf,None,kk)
        else: dict(d=domed,g=garage_,w=workshop,p=pipeyard,t=gasyard)[kd_](*a,H,wl,kk); solid.append(aff.rotate(sbox(x-w/2-.4,y-d_-.4,x+w/2+.4,y+2.0),-yw,origin=(x,y)))
        BP.append(fp); kk+=1; t+=w+.5; break
print("foundry row",kk)
# the shopping courtyard behind Foundry Row. The Clockmaker is the whole row at the back of it, with a clock as tall as a person over the door
for x_,w_,d_,H_,wl_,rf_ in ((290.2,12,10,9.4,"bkA","gable"),(301.7,11,11,11.4,"bkC","step"),(313.7,13,11.4,13.0,"bk4","flat"),(325.9,11.4,10,11.0,"bk2","gable"),(337.2,11.2,11,9.6,"bkB","step")): brow(x_,350.4,0,w_,d_,H_,wl_,rf_,None,int(x_)%7,"aw4")
bigsign(313.7,350.4,16.6,"THE CLOCKMAKER",5.0,1.5)
b=B(313.7,350.4); b.box(6.4,1.2,12.6,18.4,"bk4","stonew",cy=.4); b.gable(6.8,1.6,18.4,1.9,"slateb","bk4",0,.4,axis="y",o=.2,th=.2); ring(b,0,-.35,15.4,2.35,.26,"brass",axis="y",n=34,m=6); f=[(2.2*math.cos(a),-.32,15.4+2.2*math.sin(a)) for a in np.linspace(0,6.28,33)[:-1]]; b.face(f,"ltw"); b.face(f[::-1],"ltw"); [stick(b,(1.65*math.cos(a),-.42,15.4+1.65*math.sin(a)),(2.0*math.cos(a),-.42,15.4+2.0*math.sin(a)),.09,"iron2",4) for a in np.arange(0,6.2,.5236)]; stick(b,(0,-.46,15.4),(.9,-.46,16.2),.13,"iron2",4); stick(b,(0,-.46,15.4),(-.5,-.46,17.1),.1,"iron2",4); b.done("shopclock")
b=B()
for x_,y_ in ((294,358),(332,358),(294,373),(332,372.6)): b.cyl(2.1,0,.7,"stonew","leaf0",cx=x_,cy=-y_,n=20); solid.append(Point(x_,y_).buffer(2.2))
PO=[(287.4,354.2),(313,354.2),(338.6,354.2),(287.4,377.4),(313,378),(338.6,376)]; [(b.cyl(.14,0,6.2,"iron2",cx=x_,cy=-y_,n=6),b.cyl(.34,0,.6,"iron2",cx=x_,cy=-y_,n=8)) for x_,y_ in PO]
for i_,j_ in ((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5),(0,4),(2,4)):
    (xa,ya),(xb,yb_)=PO[i_],PO[j_]; q=[(xa+(xb-xa)*t,-(ya+(yb_-ya)*t),6.2-1.5*4*t*(1-t)) for t in np.linspace(0,1,10)]; tube(b,q,.03,"iron2",4,False); [ball(b,*p,.38,.38,.42,"lamplit",6,4) for p in q[1:-1]]
b.done("courtlights"); [obj_tree(x_,y_,.62) for x_,y_ in ((294,358),(332,358),(294,373),(332,372.6))]; b=B(); [dtable(b,x_,y_,(x_*37)%40-20) for x_,y_ in ((302,359),(306,363.4),(319.4,359.2),(323.6,364),(303,370.6),(320.6,370.6),(325.4,375),(300,376))]; b.done("courttables")
b=B(313,367.4); b.box(3.4,3.4,0,1.1,"stonew","stonew"); b.cyl(1.25,1.1,3.0,"brnz","brnz",n=16); b.cyl(1.7,3.0,3.3,"brass","brass",n=16); b.box(1.7,1.7,3.3,7.0,"cop2","brnz"); [ring(b,0,q*.9,5.6,.66,.1,"brass",axis="y",n=16,m=4) for q in (-1,1)]; f=[(.6*math.cos(a),-.92,5.6+.6*math.sin(a)) for a in np.linspace(0,6.28,19)[:-1]]; b.face(f,"bone"); b.face(f[::-1],"bone"); stick(b,(0,-.98,5.6),(.3,-.98,5.95),.06,"iron2",4); stick(b,(0,-.98,5.6),(-.1,-.98,5.15),.05,"iron2",4); b.box(2.2,2.2,7.0,7.3,"brass","brass"); [b.cyl(.16,7.3,8.3+.4*k,"brass",cx=-.6+.4*k,n=6) for k in range(4)]; puff(b,0,0,9.6,.3); b.done("steamclock"); solid.append(Point(313,367.4).buffer(2.6))
b=B(331.9,389); [b.box(1.3,1.6,0,5.4,"bkA","stonew",cx=q*5.0) for q in (-1,1)]; [tube(b,[(-4.6*math.cos(t),0,4.6+h*math.sin(t)) for t in np.linspace(0,math.pi,15)],.15,"iron2",5,False) for h in (1.5,2.4)]; cog(b,0,0,7.0,1.4,12); b.done("courtgate"); solid+=[Point(331.9+q*5,389).buffer(1.2) for q in (-1,1)]
# the way in from the lagoon: the Gatehouse. One brick and copper building joined onto the machine works, with an iron gate that spans the street
GX,GY,GA=369.2,280.6,-71; b=B(GX,GY,GA); works(b,28,15,10.6,0,0,"bkA","flat",lit=.8); vault(b,19,9,11.0,4.0,"brnz","bkA",cx=2.6,axis="x",n=14,over=.4); [tube(b,[(u,-(4.7)*math.cos(t),11.05+4.15*math.sin(t)) for t in np.linspace(0,math.pi,15)],.2,"brass",5,False) for u in np.linspace(-6.4,11.6,6)]
[tank2(b,-9.4+q*3.2,4.6,10.9,1.25,3.0,"cop") for q in range(2)]; smoker(b,11.6,5.6,10.9,8,1.0,"brnz",.4)
for u in (-7.2,-1.6,4.0,9.6): b.awning((u-2.1,-7.9),(u+2.1,-7.9),4.4,2.2,.8,"aw2","bone" if "bone" in MATS else "white"); b.box(2.0,.3,.2,3.2,"woodd","woodd",cx=u,cy=-7.75); b.box(1.5,.34,.5,2.9,"ltw","ltw",cx=u,cy=-7.77)
duct(b,[(-12.4,-8.8,.4),(-12.4,-8.8,7.0),(12.6,-8.8,7.0),(12.6,-8.8,3.4)],.42,"cop"); names_(b); b.done("gatehouse")
b=B(); duct(b,[(374,-291,11.0),(374,-291,16.4),(378.5,-300,16.4),(378.5,-300,11.6)],1.0); b.done("gatepipe"); solid.append(aff.rotate(sbox(GX-14.6,GY-8,GX+14.6,GY+9.6),-GA,origin=(GX,GY))); solid.append(sbox(370,288,384,300))
def way(l,x,y): t=l.project(Point(x,y)); a,c=l.interpolate(max(0,t-1.5)),l.interpolate(min(l.length,t+1.5)); m=l.interpolate(t); d=math.hypot(c.x-a.x,c.y-a.y); return m.x,m.y,(c.x-a.x)/d,(c.y-a.y)/d
def across(l,x,y): X,Y,dx,dy=way(l,x,y); px_,py_=-dy,dx; s_=1 if px_>=0 else -1; return X,Y,math.degrees(math.atan2(-py_*s_,px_*s_))
gx_,gy_,ga_=across(CN,346,257); gc=math.cos(math.radians(ga_)); gs=math.sin(math.radians(ga_)); b=B(gx_,gy_,ga_)   # local x runs across the street
for q,w_,h_ in ((1,6.4,15.0),(-1,5.2,11.6)):   # a tall brick tower on the building's side, a shorter one on the other
    u=q*(7.5+w_/2); b.box(w_,w_,0,h_,"bkA","roof2",cx=u); b.box(w_+.6,w_+.6,0,1.2,"stonew","stonew",cx=u); [b.box(w_+.3,w_+.3,z,z+.4,"stonew","stonew",cx=u) for z in (5.6,h_-.5)]; [b.box(.5,w_+.24,1.2,h_-.5,"iron","iron",cx=u+k*(w_/2-.3)) for k in (-1,1)]; win(b,u,-w_/2-.06,1.8,1.8,2.9,"winlit","stonew",1,True,None,True); win(b,u,-w_/2-.06,7.2,1.6,2.6,"winlit","stonew",1,True,None,True)
    [b.box(w_*(1.12-.2*k),w_*(1.12-.2*k),h_+k*1.1,h_+(k+1)*1.1,"copg2" if k%2 else "copg","copg2",cx=u) for k in range(4)]; b.cyl(.5,h_+4.4,h_+6.0,"brass",cx=u,n=10); ball(b,u,0,h_+6.4,.75,.75,.75,"lamplit",10,7)
for y_ in (-1.0,1.0):   # the iron span
    tube(b,[(-7.8*math.cos(t),y_,5.6+4.4*math.sin(t)) for t in np.linspace(0,math.pi,23)],.26,"iron2",7,False); tube(b,[(-7.8,y_,10.6),(7.8,y_,10.6)],.26,"iron2",7); [stick(b,(-7.8*math.cos(t),y_,5.6+4.4*math.sin(t)),(-7.8*math.cos(t),y_,10.6),.13,"iron2",5) for t in np.linspace(.35,2.8,11)]
b.box(15.8,1.9,10.6,10.9,"iron","brnz"); b.box(14.2,.5,11.0,14.0,"sign","sign",cy=-1.3); [b.box(14.5,.65,z,z+.26,"brass","brass",cy=-1.3) for z in (10.9,14.0)]; cog(b,0,-.4,16.0,3.0,18); cog(b,3.9,-.3,14.9,1.7,11,"cop2",.2); cog(b,-3.9,-.3,14.9,1.7,11,"cop2",.1); tube(b,[(-7.6,.7,13.0),(-7.6,.7,15.0),(7.6,.7,15.0),(7.6,.7,13.0)],.34,"cop",7)
[(stick(b,(u,0,6.0+3.6*math.sqrt(max(0,1-(u/7.8)**2))),(u,0,7.0),.06,"iron2",4),b.cyl(.42,6.0,7.0,"lamplit",cx=u,n=8,r1=.3),b.cyl(.55,7.0,7.25,"iron2",cx=u,n=8,r1=.12)) for u in (-4.6,0,4.6)]; names_(b); b.done("gatespan")
a_=math.radians(ga_); letter("COPPER HARBOR",gx_+1.64*math.sin(a_),-gy_-1.64*math.cos(a_),11.75,1.32,a_,"bulbg",d=.16,font="limelight")
solid+=[Point(gx_+q*9.4*gc,gy_-q*9.4*gs).buffer(4.2) for q in (-1,1)]; print("gate",round(gx_,1),round(gy_,1),round(ga_,1))
bigcrane(253,374,140,.95)
# ── lamps, benches, crates, small things
UD=[(396,319),(408,318),(424,318),(438,318),(396.4,356),(406,365.6),(415,360),(422,350)]; LD=[(366,326),(356,336),(371,346),(356,360),(383,372),(366,384),(357,404),(376,400),(392,392),(444,394),(446.6,420),(392,430),(430,391.6),(412,374.6)]+[stand(FRW,t,o)[:2] for t,o in ((14,6.4),(30,-6.4),(46,6.4),(62,-6.4),(92,-6.4),(106,6.4),(120,-6.4))]+[stand(CN,t,o)[:2] for t,o in ((16,5.4),(34,-5.4),(52,5.4))]
[dlamp(x,y,UZ) for x,y in UD if UPPER.buffer(-.6).contains(Point(x,y))]; [dlamp(x,y) for x,y in LD if copper.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid)]
b=B()
def cbench(b,x,y,yaw,z=0): b.T=move(x,-y,z,yaw); b.box(2.6,.8,.42,.56,"wood","wood"); b.box(2.6,.14,.5,1.2,"wood","wood",cy=.42); [b.box(.12,.8,0,.5,"iron2","iron2",cx=s*1.1) for s in (-1,1)]; b.T=None
for x,y,yw,z in ((401,316,0,UZ),(429,316,0,UZ),(410,352,0,UZ),(432,346,-90,UZ),(353,330,90,0),(353,352,90,0),(354,386,90,0),(376,424,20,0),(440,437,-30,0),(395,438,30,0),(286,416,0,0),(322,417.5,0,0)): cbench(b,x,y,yw,z)
[cbench(b,x,y,0) for x,y in ((294,362.4),(332,362.4),(313,373.4))]
for x,y,z in ((398.6,315.6,UZ),(371,316.6,0),(352.4,343,0),(388,388,0),(446.4,430,0)): b.box(1.5,1.2,z,z+1.0,"wood","woodd",cx=x,cy=-y); b.box(1.0,.9,z+1.0,z+1.8,"wood","woodd",cx=x+.1,cy=-y); b.cyl(.45,z,z+1.1,"woodd","wood",cx=x+1.6,cy=-y-.2,n=9)
for x,y,z in ((411,333,UZ),(361,346,0)): b.cyl(3.0,z,z+.55,"stonew","soil2" if "soil2" in MATS else "leaf0",cx=x,cy=-y,n=26); b.cyl(2.5,z+.5,z+.75,"leaf0","leaf0",cx=x,cy=-y,n=22)
[ (b.box(4.2,4.2,UZ,UZ+.8,"stonew","leaf0",cx=x,cy=-y),solid.append(sbox(x-2.2,y-2.2,x+2.2,y+2.2)),CTREES.append((x,y,.55,UZ+.6))) for x,y in ((400.4,327),(424.6,326),(424.6,341.4),(401.6,344.6))]
b.done("copperbits"); cart(415.4,324,0,"redc",UZ); cart(436.6,322.6,90,"teal",UZ); cart(409.6,358,20,"orange",UZ); b=B(411,333); b.box(2.0,2.0,UZ+.6,UZ+2.8,"stonew","stonew"); b.T=move(0,0,UZ+5.2,0,0,0); ring(b,0,0,0,2.2,.16,"brass",axis="y",n=28,m=6); ring(b,0,0,0,2.0,.14,"cop2",axis="x",n=28,m=6); ball(b,0,0,0,.95,.95,.95,"copg2",16,10); b.T=None; b.cyl(.2,UZ+2.8,UZ+3.2,"brass",n=8); b.done("orrery"); solid.append(Point(411,333).buffer(3.2)); solid.append(Point(361,346).buffer(3.1)); b=B(361,346); cog(b,0,0,3.4,2.6,16); b.box(1.0,1.0,.6,1.4,"stonew","iron"); b.done("gearplanter")
for _x,_y,_z,_n in ((313,365,0,52),(416,340,UZ,58),(364,352,0,64),(410,383,0,26),(310,411,0,64)):   # people
    b=B()
    for _ in range(_n):
        x,y=_x+CQ.gauss(0,(17 if _y==411 else 13 if _y==365 else 7)),_y+CQ.gauss(0,(3 if _x in(310,410,313) and _y!=365 else 6 if _y==365 else 12)); p=Point(x,y); ok=UPPER.buffer(-1).contains(p) if _z else (copper.difference(U([UPPER,U(STEPS)]).buffer(1)).contains(p))
        if ok and not any(q.contains(p) for q in solid): b.cyl(.22,_z,_z+1.15,CQ.choice(("blue","red","white","yellow","green","orange","teal")),cx=x,cy=-y,n=6); ball(b,x,-y,_z+1.36,.19,.19,.22,CQ.choice(("peach","woodd","sandy")),6,4)
    b.done("people")
solid.append(UPPER); solid.append(U(STEPS))
