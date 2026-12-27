# ═════════ more kinds of trees, so no two parts of the woods look the same: birch, poplar, willow, pine, larch, blue spruce, maples in three colors
for pre,cs in (("bir",("#a9c64f","#bdd566","#93b23f","#d3e384")),("pop",("#5b8f3f","#6fa34c","#497a33","#85b75f")),("wil",("#8fb552","#a5c866","#7ba043","#bcd97f")),("mpg",("#e8ae2c","#f3c447","#cf9220","#f9d970")),("mpr",("#b4302b","#cb4238","#92231f","#df6250")),("lin",("#6ea347","#82b657","#5b8d39","#9bca6e")),("pin",("#3f6f3f","#4d8049","#335c35","#649a5c")),("pch",("#f3a9b8","#f8c3cd","#e68ea2","#fde0e4")),("oli",("#7a9d4c","#8eb35e","#66873e","#a6c878"))):
    for i,c in enumerate(cs): M(f"{pre}{i}",c,.75,.2,1.5,0,spec=.3)
for pre,cs in (("lar",("#9aa043","#b0ab4d","#7d8a38","#c7bd66")),("bsp",("#5c8794","#74a0ab","#496f7c","#92bac2"))):
    for i,c in enumerate(cs): M(f"{pre}{i}",c,.8,.2,1.5,0,spec=.3)
M("birchb","#efece2",.8,.3,2.2,.2,col2=None); M("pineb","#a06a45",.95,.25,1.6,.4)
def leafy(seed,blobs,trunk,pre,dens=105,k0=(.42,.78),name="t"):   # leaves on a set of soft blobs (x, y, z, across, up)
    R_=random.Random(seed); b=B(); trunk(b)
    for cx,cy,cz,r,h in blobs:
        for _ in range(int(dens*r*r/6*max(1,h/r)**.7)):
            u=R_.uniform(-.6,1); t=R_.uniform(0,6.283); q=math.sqrt(1-u*u); n=Vector((q*math.cos(t),q*math.sin(t),u)); c=Vector((cx+n.x*r*R_.uniform(.82,1.1),cy+n.y*r*R_.uniform(.82,1.1),cz+n.z*h*R_.uniform(.85,1.08))); k=R_.uniform(*k0)
            nn=(n+Vector((R_.uniform(-1,1),R_.uniform(-1,1),R_.uniform(-1,1)))*.55).normalized(); e=nn.orthogonal().normalized(); e2=nn.cross(e); ph=R_.uniform(0,6.28); e,e2=e*math.cos(ph)+e2*math.sin(ph),e2*math.cos(ph)-e*math.sin(ph); b.face([c-e*k,c+e2*k*.55,c+e*k,c-e2*k*.55],f"{pre}{min(3,max(0,int(1.3+u*1.6+R_.uniform(-.9,.9))))}")
        ball(b,cx,cy,cz-.1,r*.8,r*.8,h*.82,pre+"2",8,5)
    return b.done(name,True)
def birch(s,pre="bir"):
    Q=random.Random(s); T_=[(Q.uniform(-.9,.9),Q.uniform(-.9,.9)) for _ in range(Q.choice((2,3)))]; H=Q.uniform(8.6,10.6); tr=lambda b:[tube(b,[(x*.3,y*.3,0),(x*.7,y*.7,H*.5),(x*1.2,y*1.2,H*.94)],[.2,.15,.06],"birchb",6) for x,y in T_]
    return leafy(s,[(x*1.2+Q.uniform(-.8,.8),y*1.2+Q.uniform(-.8,.8),H*q,Q.uniform(1.0,1.5),Q.uniform(1.1,1.6)) for x,y in T_ for q in (.58,.76,.95)],tr,pre,95,(.3,.52))
def poplar(s): Q=random.Random(s); H=Q.uniform(12,15); return leafy(s,[(Q.uniform(-.2,.2),Q.uniform(-.2,.2),2.4+H*.82*q,1.75*math.sin(.5+q*2.35)+.35,1.9) for q in np.linspace(0,1,7)],lambda b:b.cyl(.35,0,4,"bark",n=6),"pop",80,(.32,.56))
def willow(s):
    Q=random.Random(s); b=B(); b.cyl(.6,0,4.6,"bark",n=8,r1=.4); [ball(b,Q.uniform(-1.6,1.6),Q.uniform(-1.6,1.6),6.2+Q.uniform(-.4,.8),2.3,2.3,1.5,"wil2",9,6) for _ in range(4)]
    for _ in range(190):   # long strands that hang to the water
        a=Q.uniform(0,6.283); r=3.9*math.sqrt(Q.uniform(.12,1)); z=7.9-1.5*(r/3.9)**2; L=Q.uniform(2.2,4.6)*(.35+.65*r/3.9); x,y=r*math.cos(a),r*math.sin(a); o=Q.uniform(.12,.5); w=Q.uniform(.24,.42); sx,sy=-math.sin(a)*w,math.cos(a)*w; m=f"wil{Q.choice((0,0,1,1,3))}"; p=[(x*.82-sx,y*.82-sy,z),(x*.82+sx,y*.82+sy,z),(x*(1+o*.2)+sx,y*(1+o*.2)+sy,z-L*.5),(x*(1+o*.24),y*(1+o*.24),max(.5,z-L)),(x*(1+o*.2)-sx,y*(1+o*.2)-sy,z-L*.5)]; b.face(p,m)
    return b.done("w",True)
def pinet(s): Q=random.Random(s); H=Q.uniform(11,13.6); return leafy(s,[(0,0,H,1.6,1.0)]+[(Q.uniform(.8,2.3)*math.cos(k*2.4+s),Q.uniform(.8,2.3)*math.sin(k*2.4+s),H*(.60+.075*k),Q.uniform(1.3,1.9),.85) for k in range(5)],lambda b:b.cyl(.34,0,H*.96,"pineb",n=7,r1=.12),"pin",120,(.28,.5))
def linden(s,pre="lin"): Q=random.Random(s); return leafy(s,[(0,0,5.4,2.7,2.5),(0,0,7.6,2.1,2.0),(0,0,9.2,1.2,1.4)]+[(1.4*math.cos(k*1.57+s),1.4*math.sin(k*1.57+s),5.9,1.7,1.7) for k in range(4)],lambda b:b.cyl(.42,0,3.6,"bark",n=7,r1=.3),pre,85,(.36,.62))
def refir(me,pre):
    q=me.copy()
    for i,m in enumerate(q.materials):
        if m and m.name.startswith("fir") and m.name[3:].isdigit(): q.materials[i]=MATS[pre+m.name[3]]
    return q
BIR=[birch(200+i) for i in range(5)]; BIG=[birch(230+i,"mpg") for i in range(3)]; POP=[poplar(240+i) for i in range(3)]; WIL=[willow(250+i) for i in range(3)]; PNE=[pinet(260+i) for i in range(5)]; LIN=[linden(270+i) for i in range(4)]; PCH=[linden(280+i,"pch") for i in range(3)]; OLI=[linden(290+i,"oli") for i in range(2)]
