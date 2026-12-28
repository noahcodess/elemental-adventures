# ═════════ Spin Test X: a launched spinning coaster packed into burning coal rock. It dives under the bridge, launches behind Test Kitchen 7, throws itself over a twisted hill and dives back under
c_=open("coaster.py").read(); exec(c_[c_.index("def cat_"):]); SQ_=random.Random(77)
NOSUP=prep(U([sbox(112,494,152,528),labs.buffer(.6),TK7 and sbox(TK7[0]-1,TK7[1]-1,TK7[2]+1,TK7[3])]))
P_=[(120,504,1.8),(135,504,1.8),(148,504,1.8),(164,503.5,2.3),(178,501,5.5),(190,495,9.5),(198,486,10.5),(197,475,8),(188,468,5),(177,470,3.4),(169,478,4.4),(161,485,6.8),(151,485,7.5),(145,478,5.6),(147,469,3.6),(154,461,3),(152,453,1.5),(142,449.4,-.6),(128,452,-2.8),(112,456,-3.6),(96,459,-3.8),(80,460,-3.6),(70,459,-1.9),(61,456.6,.5),(54,454.6,.8),(42,452.4,1.0),(29,450.8,1.5),
(18,449.4,5.2),(9,447,10.2),(3.4,442.6,13.0),(3.6,436.6,13.8),(10,432.8,12.4),(19,433,8.6),(28,435.4,4.6),(38,438.8,1.9),(50,442.6,1.0),(60,445.6,.5),(69,447.6,-2.0),(78,449,-3.7),(92,449.4,-3.8),(108,447,-3.0),(121,443.4,-.2),(135,440.6,3),(149,442.4,7),(161,449,10.2),(171,456.4,11),(181,456.6,9.4),(191,455,7.4),(201,459.6,8.4),(208,470.4,10),(209,484,8),(204,497,5),(207,509,4.4),(204,520,6.4),(194,527.6,7.6),(182,526.4,6.6),(171,519.6,6.9),(165,511,7.3),(161.4,502,7.4),(155,494.6,6),(145,492.2,4.4),(133,491.4,3.2),(122,491.6,2.5),(113.4,494,2.1),(110.6,499.2,1.9),(114,503.6,1.8)]
C_=np.array(cat_(P_)); W,T,Up,S_=track(C_,True,"trkx","trks","tri","pdk",13,7.6,fins=((.045,.115),(.445,.505)),gauge=.72,scale=1.0); n_=len(W); XY=np.stack([W[:,0],-W[:,1],W[:,2]],1)
def tight():   # how close does the track come to itself
    best=99
    for i in range(0,n_,3):
        d=np.linalg.norm(XY-XY[i],axis=1); j=np.arange(n_); k=np.minimum(abs(j-i),n_-abs(j-i))>26
        if d[k].min()<best: best=d[k].min(); at=tuple(np.round(XY[i],1))
    return round(float(best),1),at
print("coaster",round(n_*.9),"m, closest pass",tight(),"top",round(float(XY[:,2].max()),1))
def spinc(b,k):   # round cars that spin
    b.cyl(1.35,.2,.55,"pdk","pdk",n=18); b.cyl(1.35,.55,1.35,"steelg" if k%2 else "trkx","pdk",n=18,r1=1.5); ring(b,0,0,1.38,1.5,.12,"ltcy" if k%2 else "orl",n=18,m=5); [(ball(b,.7*math.cos(a+k),.7*math.sin(a+k),1.55,.32,.32,.42,("red","blue","yellow","green")[int(a)%4],7,5),ball(b,.7*math.cos(a+k),.7*math.sin(a+k),2.05,.2,.2,.22,"peach",6,4)) for a in (.8,2.35,3.9,5.5)]
near=lambda x,y:int(np.argmin((XY[:,0]-x)**2+(XY[:,1]-y)**2))
for x_,y_ in ((126,504),(6,439),(196,482),(168,455),(190,527),(154,461)): cars_(W,T,Up,S_,max(0,near(x_,y_)-6),4,3.5,spinc)
# the twisted hill, with its nets and black ribs
M("netr","#1f2226",.6,.1); clear_("net",(.62,.65,.70),(.02,.02,.03),.02); b=B(); i0,i1=near(22,450),near(24,434); I=list(range(min(i0,i1),max(i0,i1)+1,3)); cxy=np.array([12,-441.5]); prev=None
for i in I:
    p=Vector(W[i]); u=Vector(Up[i]); s=Vector(S_[i]); out=Vector((p.x-cxy[0],p.y-cxy[1],0)); out=out.normalized() if out.length>.1 else s; s=s if s.dot(out)>0 else -s
    f=[p-u*1.6+s*1.7,p+s*2.7-u*.2,p+s*3.3+u*1.9,p+s*2.9+u*3.9]; tube(b,[tuple(q) for q in f],.14,"netr",5)
    if prev: [b.face([tuple(prev[k]),tuple(f[k]),tuple(f[k+1]),tuple(prev[k+1])],"net") for k in range(3)]; [stick(b,tuple(prev[k]),tuple(f[k]),.07 if k in(1,2) else .13,"netr",4) for k in range(4)]
    prev=f
b.done("nets")
# the station and the line in front of it
x0,y0,x1,y1=STN; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; [ibeam(b,(u,v,0),(u,v,8),.34) for u in np.linspace(-w/2,w/2,5) for v in (0,d)]; b.box(w+1.4,d+1.4,7.8,8.5,"pdk","lbd",cy=d/2); [b.box(w/4-1.6,d-3,8.5,9.7,"pdk","whglass" if k%2 else "wfire",cx=-w/2+w*(k+.5)/4,cy=d/2) for k in range(4)]; b.box(w,.4,6.6,7.0,"orl","orl",cy=-.4); b.box(w-1,2.6,.3,1.2,"cnc","cnc2",cy=1.0); [b.box(.12,.12,1.2,2.4,"hzy","hzy",cx=u,cy=2.2) for u in np.linspace(-w/2+1,w/2-1,12)]
[ftank(b,s*(w/2-2.4),d/2,9.0,1.0,4.6,cap="steelg",n=12,fl=1,col=c) for s,c in ((-1,"V"),(1,"B"))]; b.names=["pdk" if q=="trim" else q for q in b.names]; b.done("station"); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+.8))
b=B()   # queue rails, back and forth, with two shade sails
bx=QUE.bounds; ys=np.arange(bx[1]+1.6,bx[3]-1,1.75)
for i,v in enumerate(ys):
    l=LineString([(bx[0]-2,v),(bx[2]+2,v)]).intersection(QUE.buffer(-1.0))
    if l.is_empty or l.length<6: continue
    (xa,_),(xb,_)=l.coords[0],l.coords[-1]; xa,xb=(xa+1.8,xb) if i%2 else (xa,xb-1.8); [stick(b,(xa,-v,z),(xb,-v,z),.055,"steelg",4) for z in (.6,1.1)]; [stick(b,(u,-v,0),(u,-v,1.1),.05,"steelg",4) for u in np.arange(xa,xb+.1,2.2)]
    for _ in range(int((xb-xa)/2.1)): u=SQ_.uniform(xa,xb); b.cyl(.22,0,1.15,SQ_.choice(("blue","red","white","yellow","green","orange","teal")),cx=u,cy=-v-.85,n=6); ball(b,u,-v-.85,1.36,.19,.19,.22,"peach",6,4)
for (u0,v0),(u1,v1),(u2,v2),(u3,v3),m in (((110,513),(124,512.6),(122,521.6),(111,521)," "),((128,512.4),(143,512.4),(142,520),(129,522),"")):
    Z=(5.4,4.4,5.6,4.2); q=[(u0,-v0,Z[0]),(u1,-v1,Z[1]),(u2,-v2,Z[2]),(u3,-v3,Z[3])]; mid=tuple(np.mean(q,0)-np.array([0,0,.5])); [b.face([q[i],q[(i+1)%4],mid][::-1],"trkx" if m else "lbg") for i in range(4)]; [b.cyl(.12,0,p[2]+.2,"pdk",cx=p[0],cy=p[1],n=6) for p in q]
b.done("queue"); solid.append(QUE)
# coal rock everywhere the track isn't: every blade is placed as close as it can get without touching a train
def room(x,y,h):   # how much space there is around x,y up to height h
    d=np.hypot(XY[:,0]-x,XY[:,1]-y); k=XY[:,2]<h+3.0; return float(d[k].min()) if k.any() else 99
bl=prep(U([labs.buffer(1.0),QUE.buffer(1.5),sbox(*STN).buffer(2.5),sbox(*SPL).buffer(2),sbox(*TK7).buffer(1.5),city.buffer(2)])); nc=0; PLC=[]
def put_crag(x,y,r,h,z=0,hot=None):
    global nc; crag(x,y,r,h,nc*13+5,z,hot); PLC.append((x,y,r)); nc+=1
for tries,(ra,rb,ha,hb) in ((900,(4.2,7.0,11,19)),(1500,(2.6,4.4,7,13)),(2600,(1.3,2.7,3,8)),(3200,(.7,1.5,1.4,4))):
    for _ in range(tries):
        zn=SQ_.random(); q=ZONE if zn<.66 else HILLZ if zn<.84 else RAV.buffer(2.5); bx=q.bounds; x,y=SQ_.uniform(bx[0],bx[2]),SQ_.uniform(bx[1],bx[3]); p=Point(x,y)
        if not q.contains(p) or bl.contains(p): continue
        r=SQ_.uniform(ra,rb); h=SQ_.uniform(ha,hb); inr=RAV.contains(p); z=-5.2 if inr and RAV.buffer(-2.4).contains(p) else -2.4 if inr else 0
        if q is not ZONE: h=min(h,8.5 if not inr else 6.4); r=min(r,3.4)
        dl=labs.distance(p)
        if dl<r*1.15+.6 or sbox(*TK7).distance(p)<r+1 or QUE.distance(p)<r+.6 or sbox(*STN).distance(p)<r+1.2: continue
        if room(x,y,z+h)<r*1.12+1.9 or any((x-a)**2+(y-c)**2<(.72*(r+e))**2 for a,c,e in PLC): continue
        if y>TK7[1]-14 and x<46 and h*.67>y-TK7[1]+16 and False: continue
        put_crag(x,y,r,h,z)
print("coal",nc)
# two short tunnels where the rock closes over the track
def tunnel(i0,i1,seed):
    q_=random.Random(seed); b=B(); I=list(range(i0,i1,3)); prev=None
    for i in I:
        p=Vector(W[i]); s=Vector(S_[i]); s=Vector((s.x,s.y,0)).normalized(); g_=[]
        for t in np.linspace(0,math.pi,8): R_=(4.1+q_.uniform(-.3,.9)); g_.append(p+s*(-R_*math.cos(t))+Vector((0,0,-1.6+(6.0+q_.uniform(-.4,1.6))*math.sin(t))))
        g_[0].z=g_[-1].z=min(-.4,p.z-3)
        if prev:
            for k in range(7): m=("cl0","cl1","cl2")[q_.randrange(3)]; b.face([tuple(prev[k]),tuple(g_[k]),tuple(g_[k+1])],m); b.face([tuple(prev[k]),tuple(g_[k+1]),tuple(prev[k+1])],("cl1","cl2","cl0")[q_.randrange(3)]); b.face([tuple(prev[k]),tuple(g_[k+1]),tuple(g_[k])],m); b.face([tuple(prev[k]),tuple(prev[k+1]),tuple(g_[k+1])],m)
        else: tube(b,[tuple(v) for v in g_],.3,"clh",5,False)
        prev=g_
    tube(b,[tuple(v) for v in prev],.3,"clh",5,False); b.done("tunnel")
k1=near(150,503.9); 
i_=near(188,468); tunnel(i_-6,i_+10,5); i_=near(200,459); tunnel(i_-4,i_+8,9)
# burners the trains fly past
b=B(); [burner(b,x_,-y_,z_,s_,c) for x_,y_,z_,s_,c in ((30,441,0,1.3,"B"),(18,441.6,0,1.5,"V"),(54,449,0,.9,"G"),(172,490,0,1.7,None),(158,474,0,1.4,"B"),(186,482,0,1.5,"P"),(196,512,0,1.6,"G"),(176,512,0,1.2,"V"),(140,458,0,1.2,None)) if room(x_,y_,3)>2.6]; b.done("spinburners")
for q in (ZONE,HILLZ,RAV): solid.append(q.difference(labs.buffer(.5)))
