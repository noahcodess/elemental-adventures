"""Every real place at Elemental Harbor, one design each. Local x runs along the front, the front faces -y."""
from kit4 import *
from shapely.geometry import Polygon
R=random.Random(12)
def body(b,w,d,h,wall,roof="roof",rim="trim",rows=2,step=3,glass="glass",cx=0,cy=0,z=0,ac=0,front=None,fill=.55):
    p=b.rect(w,d,cx,cy); b.flat(p,z,z+h,wall,roof,rim=rim)
    if rows: b.wins(p,z+.5,z+h-.4,rows,step,glass,"trim",fill,.62)
    if front: q=b.rect(w*.86,.3,cx,cy-d/2-.12); b.box(w*.86,.3,z+.2,z+min(4.4,h*.55),front,front,cx=cx,cy=cy-d/2-.1); n=int(w*.86/2.2); [b.box(.18,.36,z+.2,z+min(4.4,h*.55),"white",cx=cx-w*.43+i*w*.86/n,cy=cy-d/2-.12) for i in range(n+1)]
    for i in range(ac): b.ac(cx-w*.28+i*w*.24,cy+d*.22,z+h,2.2,1.8,1.1)
    return p
def sign(b,w,z,h,mat,y,cx=0,back="white"): b.box(w,.5,z,z+h,back,cx=cx,cy=y); b.box(w*.86,.2,z+h*.24,z+h*.76,mat,cx=cx,cy=y-.32)
def parasol(b,x,y,z,c1,c2="white",s=1):
    b.cyl(.09,z,z+2.7,"white",cx=x,cy=y,n=5)
    for i in range(8): a,c=i/8*6.283,(i+1)/8*6.283; b.face([(x+1.7*s*math.cos(a),y+1.7*s*math.sin(a),z+2.3),(x+1.7*s*math.cos(c),y+1.7*s*math.sin(c),z+2.3),(x,y,z+3.1)],c1 if i%2 else c2)
    b.cyl(.6,z+.8,z+.95,"wood",cx=x,cy=y,n=8)
def planter(b,x,y,w,d,z=0): b.box(w,d,z,z+.8,"white","hedge",cx=x,cy=y)
# ── the way in
def gate(b):
    b.box(52,24,0,2,"paver","paver"); steps(b,32,9,2,6,"paver",y0=-12); steps(b,38,22,2.6,11,"paver",y0=11,sgn=1)
    for s in (-1,1): b.box(3.4,8,0,1.5,"white","hedge",cx=s*18.4,cy=-16.4); b.box(1.2,22,0,3,"white","steel",cx=s*19.6,cy=22); b.box(4,20,0,1.6,"white","hedge",cx=s*23,cy=22)
    b.box(.4,20,1.4,3.4,"steel","steel",cx=0,cy=22)
    p=rrect(46,18,4,0,0); b.prism(p,2,13,"glassb","roofw"); b.wins(p,2.2,12.8,3,2.3,"glassb","white",.9,.92); [b.box(44,17,2.1+k*3.6,2.3+k*3.6,"steel","steel") for k in (1,2)]
    for x in range(-22,23,4):
        for s in (-1,1): stick(b,(x,s*9.2,2),(x+1.4,s*12,14.2),.28,"steel")
    n=30; W=58; zf=lambda t:14.4+2.4*math.sin(t*3.1416*2.4+.2)+1.4*math.sin(t*3.1416)
    for i in range(n):   # one long rolling roof, like a swell
        x0,x1=-W/2+W*i/n,-W/2+W*(i+1)/n; z0,z1=zf(i/n),zf((i+1)/n)
        for y0,y1,m in ((-13,-4.6,"steel"),(-4.6,4.6,"glassb" if i%2 else "glasst"),(4.6,13,"steel")): b.face([(x0,y0,z0+.5),(x1,y0,z1+.5),(x1,y1,z1+.5),(x0,y1,z0+.5)],m,True)
        for y,s in ((-13,1),(13,-1)): q=[(x0,y,z0-.4),(x1,y,z1-.4),(x1,y,z1+.5),(x0,y,z0+.5)]; b.face(q if s>0 else q[::-1],"white")
        if i%3==0 and 0<i<n: tube(b,[(x0,-13,z0+.62),(x0,13,z0+.62)],.16,"white",4)
    hook(b,0,-3,14.6)
    for x in (-15,-7.5,0,7.5,15): b.box(3.4,4,2,4.4,"white","steel",cx=x,cy=10.6)
def hook(b,x,y,z,S=1.3,Z=1.72):
    """the giant harbor hook: a flat sign shaped like a crane hook, navy frame with LED panels inside (off in the daytime)"""
    from shapely.geometry import Point as P_, LineString as L_
    from shapely.ops import unary_union as U_
    from props import block, plate
    P=[(0,18),(0,16),(.3,14.2),(2.6,12.4),(5.2,10.2),(6.2,7.2),(5,4),(1.9,2.1),(-1.9,2.1),(-5,4),(-6.3,7),(-6.1,10.6)]; Q=[]
    for i in range(len(P)-1):
        g=lambda k:P[max(0,min(len(P)-1,k))]
        for t in (0,.2,.4,.6,.8): Q.append(tuple(.5*(2*g(i)[a]+(g(i+1)[a]-g(i-1)[a])*t+(2*g(i-1)[a]-5*g(i)[a]+4*g(i+1)[a]-g(i+2)[a])*t*t+(3*g(i)[a]-g(i-1)[a]-3*g(i+1)[a]+g(i+2)[a])*t**3) for a in range(2)))
    Q.append(P[-1]); m=len(Q)
    def shape(k): 
        W=[max(.12,(1.35+1.35*max(0,math.sin(3.1416*(i/m-.12)/.9))**1.2)*(1 if i<m*.8 else max(0,1-((i/m-.8)/.2)**1.3))-k) for i in range(m)]; a=U_([U_([P_(u).buffer(r),P_(v).buffer(s)]).convex_hull for u,v,r,s in zip(Q,Q[1:],W,W[1:])]+[P_(0,21.4).buffer(4-k).difference(P_(0,21.4).buffer(1.7+k))]); return Polygon([(px*S,-pz*Z) for px,pz in a.exterior.coords],[[(px*S,-pz*Z) for px,pz in h.coords] for h in a.interiors]).simplify(.05)
    b.box(13*S,5,z-1.8,z+1.4,"white","steel",cx=x,cy=y); [stick(b,(x+s*5*S,y+3,z),(x+s*1.5*S,y+1.4,z+17*Z),.3*S,"steel") for s in (-1,1)]
    b.T=move(x,y,z+.6,0,0,90); block(b,shape(0),-1.1,1.1,"navy","navy"); block(b,shape(.62),1.1,1.35,"ledoff","ledoff")
    for q in range(-9,10): 
        for r_ in range(0,46):
            c=P_(q*.95*S,-r_*1.02)
            if shape_in(shape,c): b.box(.42,.42,1.35,1.42,"ledon",cx=c.x,cy=-c.y)
    b.T=None
_SH={}
def shape_in(f,c):
    if "s" not in _SH: _SH["s"]=f(.62).buffer(-.35)
    return _SH["s"].contains(c)
def glasslink(b,w,d): b.box(w,d,0,8,"glassb","glassb"); b.wins(b.rect(w,d),.3,7.8,2,2.2,"glassb","white",.9,.92); b.rim(b.rect(w,d),8,.5,.5,"white"); [b.box(.3,d,8,8.4,"white",cx=-w/2+i*w/4) for i in range(1,4)]
def restroom(b):
    b.flat(b.rect(9,9),0,4.8,"whitet","roofw",rim="tinteal",t=1,h=1); b.box(9.2,.5,3.5,4.7,"tinteal",cy=-4.6)
    for s,c in ((-1,"navy"),(1,"navy")): b.box(1.9,.3,0,3,"dark",cx=s*2.6,cy=-4.55); b.box(1.3,.3,3.7,4.5,"white",cx=s*2.6,cy=-4.9)
    b.cyl(1.9,5.8,6.2,"navy","navy",n=20); [b.cyl(.34,6.2,6.35,"white","white",cx=s*.7,cy=.75,n=10) for s in (-1,1)]; [b.box(.62,1.25,6.2,6.35,"white","white",cx=s*.7,cy=-.35) for s in (-1,1)]; b.box(.12,2.4,6.2,6.35,"white","white"); b.ac(-2.8,2.6,4.8,1.6,1.4,.9); b.ac(2.8,2.6,4.8,1.6,1.4,.9)
def ferry(b):   # the boat terminal roof out on the pier
    n=14; zf=lambda t:4.6+1.1*math.sin(t*6.283)
    for i in range(n): x0,x1=-14+28*i/n,-14+28*(i+1)/n; b.face([(x0,-3.4,zf(i/n)),(x1,-3.4,zf((i+1)/n)),(x1,3.4,zf((i+1)/n)),(x0,3.4,zf(i/n))],"steel" if i%4 else "tinteal",True); b.face([(x0,-3.4,zf(i/n)-.4),(x1,-3.4,zf((i+1)/n)-.4),(x1,-3.4,zf((i+1)/n)),(x0,-3.4,zf(i/n))],"white")
    [b.cyl(.2,0,4.4,"steel",cx=x,cy=y,n=6) for x in (-12,-4,4,12) for y in (-2.6,2.6)]; [b.box(5,.7,.5,.8,"wood","wood",cx=x) for x in (-8,8)]; b.box(2.6,1.6,0,2.4,"white","tinteal")
# ── Harbor Gate
def coffee(b):
    body(b,15,14,6.4,"brown","roof2",rows=1,step=2.6,glass="glassw",front="glassd"); b.box(16.6,15.6,6.4,7,"sbux","sbux"); b.box(8,7,7,9.2,"slat","roof2",cx=2,cy=2.4); b.box(5,4,7,7.5,"white","hedge",cx=-4.4,cy=-3); sign(b,7,4.7,1.5,"sbux",-7.3); [parasol(b,x,-9.6,0,"sbux") for x in (-5.6,0,5.6)]; b.ac(4,3,9.2)
def burgers2(b):   # two storeys, red and yellow, terrace upstairs
    body(b,34,20,5.6,"white","roof",rows=0,cy=3,front="glassd"); b.box(34.6,20.6,4.9,5.7,"mcyel","roof",cy=3); p=b.rect(23,17,5,4.4); b.flat(p,5.7,11.4,"mcred","roof",rim="mcyel",t=1,h=1); b.wins(p,6,11,1,2.2,"glasst","white",.84,.74); b.wins(b.rect(34,20,0,3),.6,4.8,1,2.6,"glass","white",.8,.8)
    for k in range(3): b.box(1.1,1.4,0,13.6+k*1.4,"mcyel","mcyel",cx=-9.4+k*2.1,cy=-6.6)
    b.rim(b.rect(11,19,-11.4,3),5.7,.4,1.1,"glassb"); [parasol(b,x,y,5.7,c) for x,y,c in ((-14,-3,"mcyel"),(-10,1,"mcred"),(-14,5,"mcred"),(-10,9,"mcyel"))]; b.box(12,3.4,3.9,4.4,"mcyel","mcred",cx=6,cy=-8.6)
    [parasol(b,x,-11.6,0,c) for x,c in ((-13,"mcred"),(-8,"mcyel"),(-3,"mcred"),(4,"mcyel"),(9,"mcred"),(14,"mcyel"))]; [b.ac(x,8,11.4,3,2.4,1.5) for x in (0,5,10)]; b.box(5,4,11.4,13,"roofw","roof2",cx=11,cy=2)
def fingers(b):
    body(b,18,19,5.6,"white","tinred",rows=1,step=2.6,cy=1,front="glassd"); b.gable(18,19,5.6,3.4,"tinred","maroon",cy=1); b.box(9,1,5,8.6,"red","red",cx=-3,cy=-8.7); b.box(7.6,.3,6,7.6,"white",cx=-3,cy=-9.3); b.awning((2,-8.5),(8.6,-8.5),4.6,2.4,1.2,"red"); [parasol(b,x,-12,0,"red") for x in (-5,1,7)]; b.ac(4,5,7.6)
def cargo(b):   # three-level cargo terminal
    p=b.rect(50,28); b.prism(p,0,15,"navy","roof"); b.wins(p,.6,14.6,3,3.4,"glassw","trim",.7,.66); n=5; e=50/n
    for i in range(n): a=-25+i*e; b.face([(a,-14,15),(a+e*.72,-14,19.4),(a+e*.72,14,19.4),(a,14,15)],"tin"); b.face([(a+e*.72,-14,19.4),(a+e,-14,15),(a+e,14,15),(a+e*.72,14,19.4)],"glasst"); b.face([(a,-14,15),(a+e,-14,15),(a+e*.72,-14,19.4)],"navy"); b.box(.5,28.6,15,19.6,"white",cx=a+e*.72)
    cs=("orange","teal","red","yellow","blue","green","white")
    for i in range(7): b.box(5.6,2.6,0,2.7,cs[i],cs[i],cx=-21+i*7 if i<3 else -21+i*7,cy=-16.2) if i not in(3,) else None
    for i,(x,z,c) in enumerate(((-18,2.7,"yellow"),(-11,2.7,"blue"),(14,2.7,"red"),(20,2.7,"teal"),(17,5.4,"orange"))): b.box(5.6,2.6,z,z+2.7,c,c,cx=x,cy=-16.2)
    for x in (-3,3): b.box(.9,.9,0,9,"orange",cx=x*1.7,cy=-17.6); b.box(.9,.9,0,9,"orange",cx=x*1.7,cy=-14.2)
    b.box(13,1,8.6,9.8,"orange",cy=-17.6); b.box(9,.4,6,8.2,"navy",cy=-17.8); b.box(7.6,.2,6.6,7.6,"gold",cy=-18.1); b.door((-4,-14),(4,-14),0,6,6,"glassw")
    # gantry crane over the roof
    for y in (-6,8): [stick(b,(x,y,15),(x,y,25),.45,"yellow") for x in (12,22)]; b.box(12,1,24.6,25.8,"yellow",cx=17,cy=y)
    b.box(2,24,25.8,27,"yellow",cx=17,cy=-3); b.box(3,3,23.4,25.8,"white","roof2",cx=17,cy=-6); stick(b,(17,-12,25.8),(17,-12,21),.12,"dark"); b.box(5.4,2.5,18.4,21,"red","red",cx=17,cy=-12)
def customs(b):   # Elemental Harbor Emporium
    p=b.rect(33,20,0,2); b.prism(b.rect(35,22,0,2),0,1.2,"stone","stone"); b.prism(p,1.2,10.6,"cream","roof"); b.wins(p,1.8,10.4,2,2.9,"glass","white",.5,.68); b.box(34.4,21.4,10.2,11,"white",cy=2); b.hip(33,20,11,5,"copper",cy=2,flat=.45)
    b.box(13,4,1.2,10,"white","white",cy=-9.6); [b.cyl(.55,1.2,9.4,"white",cx=x,cy=-12.6,n=10) for x in (-6,-3.6,-1.2,1.2,3.6,6)]; b.box(14,3,9.4,10.2,"white",cy=-11.6); b.gable(14,6.4,10.2,3.2,"copper","white",cy=-10,axis="y"); steps(b,13,3.4,1.2,4,"stone",y0=-13.2)
    b.cyl(3.6,14.6,18.4,"white","white",cy=2,n=16); [b.cyl(.3,14.6,18.4,"cream",cx=3.7*math.cos(i*.785),cy=2+3.7*math.sin(i*.785),n=6) for i in range(8)]; b.dome(3.9,18.4,3.6,"copper",cy=2); b.cyl(.5,21.8,24,"gold",cy=2,n=8,r1=.05)
    for x in (-15,15): b.box(.4,.4,11,17,"white",cx=x,cy=-7); b.face([(x,-7,17),(x+3.4,-7,16.4),(x+3.4,-7,14.6),(x,-7,15)],"navy")
def launch(b):
    p=rrect(56,40,6); b.flat(p,0,15,"purple","roof2",rim="neonc",t=1,h=1); b.wins(p,1,5.4,1,3,"glassd","white",.86,.82)
    for i in range(3): q=rrect(56.5,40.5,6.2); zz=7.2+i*2.5; b.rim(q,zz,.5,.5,("neonc","neono","neonp")[i])
    for x in range(-16,9,6): [b.box(4.6,4.6,15,15.5,"white",("neonc","neonp","neono")[(x//6+y//6)%3],cx=x,cy=y) for y in (-9,-3,3)]   # trampoline-field skylights
    b.box(16,13,15,20,"orange","roof",cx=16,cy=9); b.rim(b.rect(16,13,16,9),20,.6,.8,"white"); [b.ac(x,14,15,3,2.4,1.6) for x in (-20,-14,-8,-2)]
    b.cyl(6,0,22,"steel","roofw",cx=23,cy=-15,n=24); [ring(b,23,-15,z,6.2,.35,m,n=24,m=5) for z,m in ((6,"neono"),(11,"neonc"),(16,"neonp"),(21,"neonc"))]; b.dome(6,22,3.4,"glasst",cx=23,cy=-15)
    sp=lambda x,y,r,z0,z1,t,c,ph=0: tube(b,[(x+r*math.cos(ph+6.283*t*i/40),y+r*math.sin(ph+6.283*t*i/40),z0+(z1-z0)*i/40) for i in range(41)],1.35,c,9,alt="white",every=8)
    sp(10,-22.4,4,14,1.6,1.6,"neono"); sp(-3,-22.4,3.6,14,1.6,1.4,"teal",2); tube(b,[(-22,-18,15),(-24,-23,13),(-20,-25.5,9),(-14,-25,5),(-10,-24.6,1.6)],1.35,"yellow",9,alt="orange",every=2)
    b.box(15,4,0,6,"glassb","steel",cx=-15.5,cy=-21.6) if False else None; sign(b,20,8.4,3.6,"neono",-20.4,cx=-4,back="black")
# ── small shops and stands
def bay(b,x,y,w,d,h,wall,roof,front,kind,c1="white",back=False):
    s=1 if back else -1; q=b.rect(w,d,x,y); b.flat(q,0,h,wall,"roof",rim=roof); f=y+s*d/2
    b.box(w*.82,.3,.2,3.5,"glass","glass",cx=x,cy=f+s*.12); b.box(w*.86,.4,3.6,5,front,cx=x,cy=f+s*.2); b.box(w*.5,.2,4,4.6,c1,cx=x,cy=f+s*.45)
    if kind=="gable": b.gable(w,d,h,3,roof,wall,x,y,axis="y")
    elif kind=="vault": vault(b,w,d,h,2.6,roof,wall,x,y,"y")
    elif kind=="hip": b.hip(w,d,h,2.6,roof,x,y,flat=.3)
    elif kind=="awn": (b.awning((x-w*.45,f),(x+w*.45,f),3.8,2,1,front) if s<0 else b.awning((x+w*.45,f),(x-w*.45,f),3.8,2,1,front)); b.ac(x,y,h,2,1.6,1)
def row(b):   # Harbor Row: eight shops back to back, each with its own front
    for i,(h,wl,rf,fr,k) in enumerate(((6,"pinkl","tileb","navy","gable"),(5.4,"slat","slate","brown","hip"),(6.8,"black","red","red","awn"),(5.6,"white","roofw","pinkl","vault"))): bay(b,-16.5+i*11,-5.6,10.6,10.8,h,wl,rf,fr,k)
    for i,(h,wl,rf,fr,k) in enumerate(((6.2,"timber","tinteal","teal","gable"),(5.6,"white","roof","maroon","awn"),(6.8,"black","white","black","awn"),(6,"cream","slate","navy","hip"))): bay(b,-16.5+i*11,5.6,10.6,10.8,h,wl,rf,fr,k,back=True)
def shake(b):
    body(b,15,10,4.6,"slat","roof2",rows=1,step=2.4,glass="glassw",cy=2,front="glassw"); slab(b,[(-10,-9),(10,-9),(9,8.4),(-9,8.4)],4.6,.5,"black","roof2"); b.rim([(-10,-9),(10,-9),(9,8.4),(-9,8.4)],4.7,.3,.45,"lime"); [stick(b,(x,-8,0),(x,-8,4.6),.16,"black") for x in (-9,-3,3,9)]; b.box(7,3,5.1,6,"white","hedge",cx=-3,cy=3); b.ac(4,4,5.1); [parasol(b,x,-11.4,0,"green") for x in (-7,-1,5)]
def glassstore(b):
    b.box(17,15,0,.5,"concrete","concrete"); b.box(15,13,.5,6.4,"glassb","roofw"); b.wins(b.rect(15,13),.6,6.3,1,3.7,"glassb","steel",.95,.96); slab(b,rrect(20,18,1.4),6.4,.55,"steel","roofw"); b.box(9,8,6.95,7.2,"glassb","glassb"); [planter(b,x,-10,3,1.4) for x in (-6.4,6.4)]
def sneakers(b):
    body(b,17,14,7.6,"black","roof2",rows=0,front="glassd"); b.box(17.4,4,7.6,9.4,"white","roof",cy=-4.8); [b.face([(x,-7.3,2+k),(x+4,-7.3,6+k),(x+4,-7.3,6.8+k),(x,-7.3,2.8+k)],"orange") for k,x in ((0,-7),(0,-2),(0,3))]; b.box(9,6,7.6,8,"orange","orange",cx=1,cy=3); b.rim(b.rect(9,6,1,3),8,.3,.8,"white"); b.ac(-6,4,7.6)
def bricks(b):
    cs=("red","yellow","blue"); 
    for i,(w,z0,z1) in enumerate(((16,0,3.4),(16,3.4,6.8),(12,6.8,9.6))): b.box(w,13 if i<2 else 9,z0,z1,cs[i],cs[i])
    b.box(12,.3,.3,3,"glass","glass",cy=-6.6); [b.cyl(1.05,9.6,10.4,"blue","blue",cx=-4.2+i*2.8,cy=-2.8+j*2.8,n=12) for i in range(4) for j in range(3)]; [b.cyl(.9,6.8,7.4,"yellow","yellow",cx=sx*7,cy=-4.6+j*2.9,n=10) for sx in (-1,1) for j in range(4)]
def candy(b):
    b.flat(b.rect(14,13),0,9.6,"pink","roofw",rim="white"); b.wins(b.rect(14,13),.6,9.2,3,2.4,"glasst","white",.66,.66); cs=("yellow","teal","orange","lime","red","neonp")
    for i in range(16): a=i*2.4; r=1.2+i*.32; ball(b,r*math.cos(a),r*math.sin(a)*.9,10.2,1.05,1.05,.9,cs[i%6],8,5)
    for s in (-1,1): stick(b,(s*6,-6.7,0),(s*6,-6.7,9.5),.3,"white"); ring(b,s*6,-6.8,11,1.5,.55,"red",axis="y",n=16,m=6,alt="white",every=2); ball(b,s*6,-6.8,11,1.1,.4,1.1,"yellow",10,6)
    b.awning((-6.4,-6.5),(6.4,-6.5),3.8,2,1,"pink")
def trunkshop(b): body(b,15,13,8.4,"goldm","roof2",rim="gold",rows=0,front="glassw"); b.box(15.4,.6,5.2,5.8,"brown",cy=-6.6); [b.box(.5,13.6,8.5,9.2,"gold",cx=x) for x in (-5,0,5)]; b.box(5,4,8.4,9.6,"brown","brown",cx=3,cy=3)
def giftbox(b): b.box(14,12,0,7,"robin","robin"); b.box(14.8,12.8,7,8.6,"robin","robin"); b.box(2,13.1,8.6,8.8,"white",); b.box(15.1,2,8.6,8.8,"white"); b.box(2,.3,0,8.6,"white",cy=-6.5); b.box(4.6,.3,.3,3.4,"glassw",cx=-4,cy=-6.1); b.box(4.6,.3,.3,3.4,"glassw",cx=4,cy=-6.1); [ball(b,s*2.4,0,9.8,2.3,1.1,1,"white",10,6) for s in (-1,1)]; ball(b,0,0,9.6,.9,.9,.8,"white",8,5)
def watch(b):
    b.flat(b.rect(12,12),0,8,"deepgreen","roof2",rim="gold"); b.box(9,.3,.4,5,"glassw",cy=-6.1); [b.box(.4,.5,.2,8,"gold",cx=x,cy=-6.2) for x in (-5,-2.5,0,2.5,5)]; b.cyl(4.2,8,8.8,"gold","white",n=30); b.cyl(3.7,8.8,8.86,"deepgreen","deepgreen",n=30); [b.box(.35,.9,8.86,8.96,"gold",cx=3*math.cos(i*.5236),cy=3*math.sin(i*.5236)) for i in range(12)]; stick(b,(0,0,9),(1.5,1.6,9),.14,"white"); stick(b,(0,0,9),(-.8,2.6,9),.12,"white")
def cinnabon(b): b.cyl(5,0,4,"white","dough",n=24); b.wins(b.circ(5,12),.8,3.4,1,2.4,"glassw","trim",.8,.8); b.cyl(5.6,4,4.6,"wood","dough",n=24); tube(b,[((5-4.6*i/60)*math.cos(i*.32),(5-4.6*i/60)*math.sin(i*.32),5+1.4*i/60) for i in range(61)],.72,"dough",7); tube(b,[((4.6-4.2*i/60)*math.cos(i*.32+.3),(4.6-4.2*i/60)*math.sin(i*.32+.3),5.7+1.4*i/60) for i in range(61)],.34,"white",6)
def boba(b): b.cyl(5.4,0,4.4,"tealg","white",n=22); b.wins(b.circ(5.4,11),.8,3.8,1,2.4,"glassw","trim",.8,.8); b.cyl(6,4.4,5,"white","white",n=22); b.cyl(2.6,5,10,"tealg","tealg",n=18,r1=3.3); [ball(b,1.7*math.cos(i),1.7*math.sin(i),6+i%2*.5,.6,.6,.6,"black",7,5) for i in range(6)]; b.cyl(3.5,10,10.7,"white","white",n=18); stick(b,(0,0,9),(1.4,.8,14.4),.36,"orange",8)
def cookies(b): body(b,11,11,5.4,"pinkl","roofw",rim="pink",rows=0,front="glass"); b.box(11.4,.5,3.9,5.3,"pink",cy=-5.7); b.cyl(3.4,5.4,6.4,"dough","dough",n=20); [ball(b,2.4*math.cos(i*1.9)*(.4+.15*(i%4)),2.4*math.sin(i*1.9)*(.4+.15*(i%4)),6.5,.42,.42,.3,"brown",6,4) for i in range(9)]
def bears(b):
    body(b,14,12,6,"yellow","roof",rim="blue",rows=1,step=2.4,front="glass"); b.box(4.6,1,0,8.4,"red","red",cx=0,cy=-6); ball(b,0,0,9,3.1,2.8,2.8,"dough",16,10); [ball(b,s*2.3,.3,11.2,1.1,.8,1.1,"dough",10,7) for s in (-1,1)]; ball(b,0,-2.5,8.5,1.3,.9,1,"cream",10,6); ball(b,0,-3.3,8.8,.42,.3,.32,"black",6,4); [ball(b,s*1.05,-2.6,9.8,.28,.2,.3,"black",6,4) for s in (-1,1)]; b.cyl(1.6,11.4,12.6,"white","white",n=12); b.cyl(2,11.3,11.6,"navy","navy",n=12)
def donuts(b): body(b,12,11,5.4,"pink","roof2",rim="yellow",rows=0,front="glassw"); b.awning((-5.6,-5.5),(5.6,-5.5),3.8,2.2,1,"yellow","pink"); ring(b,0,.6,6.9,2.9,1.45,"dough",n=26,m=10); ring(b,0,.6,7.5,2.9,1.2,"pink",n=26,m=10); [b.box(.7,.25,8.6,8.85,("white","yellow","teal","red")[i%4],cx=2.9*math.cos(i*.62),cy=.6+2.9*math.sin(i*.62)) for i in range(10)]
def scoops(b): body(b,12,11,5.4,"skyb","lawnm",rim="white",rows=0,front="glassw"); b.awning((-5.6,-5.5),(5.6,-5.5),3.8,2.2,1,"skyb"); [ball(b,x,y,5.9,1.3,.9,.6,"white",8,5) for x,y in ((-4,2.8),(-2.6,3.2),(3.8,-2.6),(4.6,-2))]; b.cyl(.2,5.4,9.4,"dough","dough",n=12,r1=1.9); [ball(b,x,y,z,1.8,1.8,1.6,c,12,8) for x,y,z,c in ((-1,0,10.2,"pinkl"),(1.1,.2,10.2,"cream"),(0,0,12.2,"brown"))]
def pretzel(b):
    body(b,12,11,5.2,"white","tileb",rim="blue",rows=0,front="glassw"); b.hip(12,11,5.2,2.6,"tileb",flat=.4); b.awning((-5.6,-5.5),(5.6,-5.5),3.8,2.2,1,"blue"); k0=[(-1.8,-2.4),(.2,-.4),(1.5,1.6),(2.9,2.5),(3.9,1.2),(3.3,-1.2),(1.7,-2.9),(0,-3.3),(-1.7,-2.9),(-3.3,-1.2),(-3.9,1.2),(-2.9,2.5),(-1.5,1.6),(-.2,-.4),(1.8,-2.4)]; g=lambda n:k0[max(0,min(14,n))]
    pts=[(*[.5*(2*g(n)[a]+(g(n+1)[a]-g(n-1)[a])*t+(2*g(n-1)[a]-5*g(n)[a]+4*g(n+1)[a]-g(n+2)[a])*t*t+(3*g(n)[a]-g(n-1)[a]-3*g(n+1)[a]+g(n+2)[a])*t**3)*1.12 for a in (0,1)],9.1+(.5 if n in(0,13) else 0)) for n in range(14) for t in (0,.25,.5,.75)]; tube(b,pts,.68,"dough",8); [b.box(.3,.3,9.7,9.95,"white",cx=pts[q][0],cy=pts[q][1]) for q in range(3,54,4)]
def seaglass(b):
    for i,(x,y,r,h,c) in enumerate(((0,0,5,6,"tealg"),(-4,2.4,3,8.4,"glasst"),(4,-1,3,4.6,"glassb"),(3.2,3.2,2.6,7.4,"green"))): b.cyl(r,0,h,c,c,cx=x,cy=y,n=6); b.cyl(r,h,h+2.2,c,c,cx=x,cy=y,n=6,r1=r*.35)
    b.box(4,.4,.2,3.4,"glassw",cx=-.5,cy=-4.4)
def bottle(b):
    b.box(13,9,0,4.4,"wood","deck"); b.wins(b.rect(13,9),.8,3.8,1,2.6,"glassw","trim",.7,.8); b.rim(b.rect(13,9),4.4,.4,.5,"rope"); tube(b,[(-6.6,0,7.2),(-6.2,0,7.2),(3,0,7.2),(4.6,0,7.2),(5.6,0,7.2),(8.4,0,7.2)],[1.8,2.7,2.7,2.1,1,1],"glasst",16); b.cyl(.01,0,.01,"white"); stick(b,(8.4,0,7.2),(9.8,0,7.2),.85,"dough",10); tube(b,[(-4.4,0,7.4),(1.6,0,7.6)],1.1,"cream",9); [b.box(.5,5.6,4.4,5.2,"woodd",cx=x) for x in (-4,2)]
# ── the big restaurants
def steelship(b):   # Hard Rock Cafe: in the hull of an old steel freighter
    b.T=move(z=8.4); hull(b,22,8.6,8.2,(("rust",0,.5),("black",.5,.93),("white",.93,1)),"roof2",stern=.85,sheer=.16); b.T=None
    b.wins(b.rect(34,16.9,-3),1.2,7.6,2,2.8,"glassw","trim",.62,.66); b.box(10,13,8.2,16.4,"white","roofw",cx=-14); b.wins(b.rect(10,13,-14),8.4,16,3,2.1,"glass","trim",.62,.6); b.box(12,15,16.4,17,"white","deck",cx=-14); b.cyl(1.9,17,21.4,"black","red",cx=-16,n=16); b.cyl(1.95,18.4,19.8,"gold","gold",cx=-16,n=16)
    for i,(x,y,c) in enumerate(((-5,-3.4,"red"),(-5,0,"yellow"),(-5,3.4,"blue"),(1,3.4,"orange"),(1,0,"teal"))): b.box(5.6,2.8,8.2,10.8,c,c,cx=x,cy=y)
    b.box(8,10,8.2,9.2,"black","deck",cx=9); [stick(b,(9+sx*4,sy*5,9),(9+sx*4,sy*5,14),.2,"dark") for sx in (-1,1) for sy in (-1,1)]; b.rim(b.rect(8,10,9),13.8,.5,.6,"dark"); [b.cyl(.5,13,13.9,"neonp" if k%2 else "neono",cx=5.4+k*1.8,cy=-5,n=8) for k in range(5)]
    b.box(9,2,0,4.6,"glassw","deck",cx=-3,cy=-9.2); sign(b,13,4.8,2.2,"gold",-9.4,cx=-3,back="black"); b.cyl(.3,8.6,13,"white",cx=18,n=6)
def cheesecake(b):
    p=rrect(27,19,3,0,2); b.prism(p,0,10.4,"cream","roof"); b.wins(p,.6,10,2,2.6,"glassw","trim",.6,.7); b.rim(p,10.4,1,1,"dough"); slab(b,rrect(31,24,4,0,0),4.7,.4,"trim","deck"); q=rrect(31,24,4,0,0); b.rim(q,5.1,.3,1,"gold"); [b.cyl(.5,0,4.8,"dough","dough",cx=x,cy=-10.6,n=10) for x in (-13,-8,-3,3,8,13)]; [parasol(b,x,-9.6,5.1,"orange") for x in (-10.4,-5,1,6,11)]
    b.cyl(5.4,10.4,12.6,"cream","dough",cy=2,n=28); b.dome(5.2,12.6,4.4,"goldm",cy=2); ball(b,0,2,17.4,.9,.9,.9,"red",10,6); [b.cyl(2,10.4,13,"dough","goldm",cx=s*10,cy=6,n=16) or b.dome(2.1,13,2.2,"goldm",cx=s*10,cy=6) for s in (-1,1)]; sign(b,11,8,1.9,"brown",-7.8)
def cantina(b):
    b.flat(b.rect(25,8,0,6),0,6.4,"peach","tile",rim="orange"); b.gable(25,8,6.4,2.8,"tile","peach",cy=6); b.wins(b.rect(25,8,0,6),1,6,1,3,"glassw","teal",.5,.6)
    for s in (-1,1): b.box(7,11,0,5.6,"orange" if s<0 else "yellow","tile",cx=s*9,cy=-3.6); b.gable(7,11,5.6,2.4,"tile","orange" if s<0 else "yellow",cx=s*9,cy=-3.6,axis="y")
    b.box(5,5,0,11.4,"peach","tile",cx=-9.4,cy=6.6); b.hip(5,5,11.4,2.8,"tile",cx=-9.4,cy=6.6,o=.7); b.box(2,5.2,8.2,10.6,"dark",cx=-9.4,cy=6.6); b.cyl(1.5,0,1,"teal","pool",cy=-3.4,n=14); [parasol(b,x,y,0,c) for x,y,c in ((-3,-6.6,"pink"),(3,-6.6,"teal"),(-3.4,-.4,"yellow"),(3.4,-.4,"orange"),(-8,-11.4,"teal"),(0,-11.4,"pink"),(8,-11.4,"yellow"))]
    for j,y in enumerate((-7.6,-4.4,-1.2)): [b.face([(-5.4+i*1.2,y,5.4-.5*math.sin(i/8*3.14)),(-4.4+i*1.2,y,5.4-.5*math.sin(i/8*3.14)),(-4.4+i*1.2,y-1,5.3-.5*math.sin(i/8*3.14)),(-5.4+i*1.2,y-1,5.3-.5*math.sin(i/8*3.14))],("pink","yellow","teal","orange","lime")[(i+j)%5]) for i in range(9)]
def island(b):   # Margaritaville: three levels and a volcano
    body(b,32,24,5.4,"peach","deck",rows=1,step=3,glass="glassw",cy=2); b.rim(b.rect(32,24,0,2),5.4,.4,1,"teal"); p=b.rect(22,17,-4,4); b.prism(p,5.4,10.4,"yellow","deck"); b.wins(p,5.8,10,1,2.4,"glasst","white",.7,.74); b.rim(p,10.4,.4,1,"teal"); b.box(11,9,10.4,13.6,"skyb","tinteal",cx=-8,cy=6); b.gable(11,9,13.6,3,"tinteal","skyb",cx=-8,cy=6)
    for i in range(6): r=lambda k:7.4*(1-k/6.6)**.8; b.cyl(r(i),5.4+i*2.2,5.4+(i+1)*2.2,"volc","volc",cx=10,cy=5,n=11,r1=r(i+1))
    b.cyl(1.9,18.4,18.8,"lava","lava",cx=10,cy=5,n=12); [tube(b,[(10+1.6*math.cos(a),5+1.6*math.sin(a),18.6),(10+3.4*math.cos(a+.2),5+3.4*math.sin(a+.2),14.6),(10+5*math.cos(a),5+5*math.sin(a),10.4),(10+6.6*math.cos(a+.15),5+6.6*math.sin(a+.15),6.4)],[.7,.6,.5,.7],"lava",7) for a in (-2.4,-1.5,-.5,2.6)]; [ball(b,10+k*.5,5+k*.7,20.4+k*1.9,1.4+k*.5,1.3+k*.5,1+k*.3,"white",10,6) for k in range(3)]
    b.cyl(3.6,5.4,8,"wood","wood",cx=-11,cy=-6,n=12); b.cyl(4.8,8,11,"thatch","thatch",cx=-11,cy=-6,n=16,r1=.4); [parasol(b,x,-7,5.4,c) for x,c in ((-4,"lime"),(0,"orange"),(4,"teal"))]; [parasol(b,x,-13.4,0,c) for x,c in ((-13,"teal"),(-7,"lime"),(-1,"orange"),(6,"teal"),(12,"lime"))]; b.awning((-15,-10),(15,-10),4.4,2.2,1,"teal","yellow"); [parasol(b,x,1,10.4,"orange") for x in (-1,3)]
def piano(b):   # The Brass Anchor: the roof is a grand piano
    out=[(-9,-8),(9,-8),(9,-3)]+[(9-1.6*math.sin(i/8*1.6),-3+8*i/8) for i in range(1,9)]+[(6,7.4),(3.6,9),(-1,9.4),(-6,9.2),(-9,8)]; b.prism(out,0,6.2,"maroon","black"); b.wins(out,.8,5.6,1,2.4,"glassw","gold",.6,.7); big=[(x*1.06,y*1.06) for x,y in out]; slab(b,big,6.2,1.1,"black","black"); b.rim(big,7.2,.35,.35,"gold")
    b.box(18.6,3.2,7.3,7.7,"white","white",cy=-6.8); [b.box(.12,3.2,7.7,7.74,"dark",cx=-9.2+i*.95,cy=-6.8) for i in range(1,20)]; [b.box(.55,1.9,7.7,8.2,"black","black",cx=-9.2+(i+1)*.95,cy=-6.1) for i in range(19) if i%7 not in(2,6)]
    b.face([(-8.4,-3.6,7.5),(-8.4,8.2,7.5),(-5.4,8.4,13.6),(-5.4,-3.2,13.6)][::-1],"black"); b.face([(-8.2,-3.6,7.6),(-8.2,8.2,7.6),(-5.2,8.4,13.7),(-5.2,-3.2,13.7)],"goldm"); [stick(b,(-7.6+i*1.3,-3.4,7.8),(-7+i*1.2,7.4-i*.5,7.8),.07,"gold",4) for i in range(12)]; stick(b,(4,2,7.4),(-5.4,3,13.4),.16,"gold"); tube(b,[(12,-8,0),(12,-8,5)],.4,"gold",8); ring(b,12,-8,6,.9,.3,"gold",axis="y",n=14,m=6); tube(b,arcpts(12,-8,3.6,2.4,200,340,10,"y"),.36,"gold",7)
def churras(b):   # Fogo de Chao: stone and timber lodge around a fire
    p=b.rect(24,20,0,3); b.prism(p,0,6.6,"stonew","roof"); b.wins(p,1,6.2,1,3,"glassw","woodd",.6,.7); b.gable(24,20,6.6,6.4,"slate","timber",cy=3,o=1.8); b.gable(9,14,6.6,4.4,"slate","timber",cy=-4,axis="y",o=1.4); b.box(9,3,0,6.6,"glassw","roof",cy=-9.4); b.box(4,4,0,18,"stonew","dark",cx=7,cy=5); b.rim(b.rect(4,4,7,5),18,.6,.7,"dark"); b.cyl(1.2,18,18.5,"ember","ember",cx=7,cy=5,n=8)
    b.cyl(2.6,0,1.1,"stonew","ember",cx=-8,cy=-11.4,n=14); [b.cyl(.35,1,3.2-i%2,"ember","neono",cx=-8+.8*math.cos(i*1.3),cy=-11.4+.8*math.sin(i*1.3),n=6,r1=.03) for i in range(5)]; [b.box(1.2,1.2,0,.8,"woodd",cx=-8+4.2*math.cos(i*.785),cy=-11.4+4.2*math.sin(i*.785)) for i in range(8)]; sign(b,8,4.4,1.6,"gold",-11.1,back="maroon")
def sails(b):   # Mainsail: a sail-shaped nightclub
    b.prism(rrect(38,28,8),0,5,"black","roof2"); b.wins(rrect(38,28,8),.6,4.6,1,2.6,"neonp","dark",.72,.5); b.rim(rrect(38.4,28.4,8.2),4.8,.5,.6,"neonp")
    def sail(x,y,w,h,yaw,m,glow):
        b.T=move(x,y,5,yaw); n=12
        g=lambda i,j,o=0:(lambda u,v:(w*(u-.5)*(1-v**1.9*.93)+w*.16*v*v,-w*.42*math.sin(3.1416*u)*(1-v*.55)+h*.2*v+o,h*v))(i/n,j/n)
        for i in range(n):
            for j in range(n): q=[g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)]; mm="steel" if j%4==3 else m; b.face(q,mm,True); b.face([g(i,j,.3),g(i,j+1,.3),g(i+1,j+1,.3),g(i+1,j,.3)],mm,True)
        tube(b,[g(0,j) for j in range(n+1)],.3,glow,6); tube(b,[g(n,j) for j in range(n+1)],.3,glow,6); b.T=None
    sail(-11,-3,15,21,8,"sail","neonp"); sail(1.5,-5,18,28,0,"sail","neonc"); sail(13,-3,14,20,-8,"sail","neonp"); b.prism(b.rect(30,11,0,7),5,9.4,"glassd","roofw"); b.wins(b.rect(30,11,0,7),5.3,9.2,1,2.4,"neonp","dark",.6,.6)
    b.cyl(.3,5,31,"steel","steel",cx=1,cy=10,n=6); b.box(12,3,0,5.6,"glassd","neonp",cy=-14.6); [b.box(3.4,1.8,5,5.9,"white","neonc",cx=x,cy=11.6) for x in (-10,-5,8,13)]
def nobu(b):
    b.box(28,20,0,.7,"deck","deck"); b.box(24,15,.7,5.4,"glassd","roof",cy=1); b.wins(b.rect(24,15,0,1),.9,5.2,1,2,"glassw","black",.86,.84); slab(b,b.rect(28,19),5.4,.8,"black","slate"); b.rim(b.rect(28,19),6.2,.5,.4,"wood"); b.box(16,8,6.2,9,"timber","slate",cy=2); slab(b,b.rect(19,11,0,2),9,.6,"black","slate"); b.box(5,4,6.2,6.4,"white","sandy",cx=10,cy=-5); [ball(b,10+dx,-5+dy,6.6,.6,.5,.5,"rock",7,5) for dx,dy in ((-1.2,.6),(.9,-.4))]; [parasol(b,x,-8.2,.7,"black","wood") for x in (-10,-4,2)]; [b.box(1.1,1.1,.7,2.2,"glassw","black",cx=x,cy=-9) for x in (-13,-7,-1,5,11)]; b.box(15,.4,7,8.2,"glassw",cy=-2.2); [b.box(.5,8.4,9.6,10.1,"wood",cx=-8+i*2) for i in range(9)]; b.box(6,3,.7,1.2,"pool","pool",cx=10,cy=-8)
def shed(b):   # The Galley Food Hall: old ship-repair shed
    p=b.rect(42,26); b.prism(p,0,7,"brick","roof"); b.wins(p,1,6.4,1,3.4,"glassw","dark",.66,.7); vault(b,42,26,7,8.4,"tin","rust",ribs="glasst",every=3); b.box(32,4.6,15,16.8,"steel","glassb"); [b.box(.6,27,6.6,7.4,"rust",cx=x) for x in (-21,-7,7,21)]; b.box(11,.5,0,6.4,"glassw","dark",cy=-13.3); sign(b,16,7.4,2.2,"orange",-13.9,back="dark"); [b.cyl(.8,15,19.4,"metal","dark",cx=x,cy=5.4,n=10) for x in (-16,-9,9,16)]; [parasol(b,-17+i*4.4,-16.4,0,("orange","teal","yellow")[i%3]) for i in range(9)]
def kraken(b):
    b.box(34,20,0,3,"rock","rock"); b.T=move(0,1,9.6,0,-5,7); hull(b,18,8.6,9,(("oldwood",0,.55),("woodd",.55,.8),("oldwood",.8,.94),("gold",.94,1)),"oldwood",sheer=.34); b.box(8,11,0,4.6,"oldwood","slate",cx=-12); b.wins(b.rect(8,11,-12),.6,4.2,1,2.2,"neonc","woodd",.6,.7); stick(b,(-2,0,0),(-2,0,15),.55); stick(b,(-2,-6,9),(-2,6,9),.3); [b.face([(-1.8,y,8.8),(-1.4,y+2.7,8.8),(-1,y+2.4,2.4+(y%3)),(-1.4,y+.4,3)],"sail") for y in (-5.8,-2.6,.8,3)]; stick(b,(7,0,0),(8,1,9),.5); b.box(5,5,-.4,.1,"glasst","glasst",cx=2.4); b.T=None
    b.box(9,3,0,4.4,"oldwood","deck",cx=2,cy=-9.4); b.wins(b.rect(9,3,2,-9.4),.4,4,1,2.8,"neonc","woodd",.7,.8)
    def ten(p,r0): n=len(p)*5; P=[]; [P.append(tuple(sum(c*w for c,w in zip([p[max(0,min(len(p)-1,k+o))][ax] for o in (-1,0,1,2)],[(-t**3+2*t*t-t)/2,(3*t**3-5*t*t+2)/2,(-3*t**3+4*t*t+t)/2,(t**3-t*t)/2])) for ax in range(3))) for k in range(len(p)-1) for t in [i/6 for i in range(6)]]; P.append(p[-1]); m=len(P); tube(b,P,[r0*(1-i/m)**.75+.18 for i in range(m)],"kraken",10,alt="krakend",every=4); [ball(b,P[i][0],P[i][1]-r0*(1-i/m)**.75*.8,P[i][2]+r0*.35*(1-i/m),.42*(1-i/m)+.16,.3,.42*(1-i/m)+.14,"sucker",6,4) for i in range(2,m-3,2)]
    ten([(-15,-9,0),(-12,-10.4,9),(-7,-3,15.6),(-6,6,12),(-9,10,5)],2.1); ten([(15,-10,0),(13,-11,8),(8,-3.4,14),(6,5,12.6),(9,11,8),(13,9,11.6),(11,6.6,14)],2.1); ten([(4,12,0),(1,13,10),(-1,5,17.6),(1,-3,14.6),(4,-8,11.4),(2,-10.4,8.4)],1.9); ten([(-17,8,0),(-18,9,8),(-15.6,4,14.6),(-13,1,18),(-15,-1.6,20.4),(-17.6,-.6,19)],1.8); ten([(17,6,0),(19,7,7),(16.6,2,13),(18.4,-1.6,17.6),(15.6,-3.4,19)],1.7)
    ball(b,17,-1,2.6,4.4,4,4,"kraken",16,10) if False else None
def shrimper(b):
    b.box(28,20,0,1.4,"deck","deck"); body(b,20,13,6,"bluewood","tinred",rows=1,step=2.8,glass="glassw",cy=2,z=1.4); b.gable(20,13,7.4,4.6,"tin","bluewood",cy=2); b.box(8,8,1.4,5.6,"red","tinred",cx=-9.6,cy=-3); b.gable(8,8,5.6,2.6,"tinred","red",cx=-9.6,cy=-3,axis="y")
    for s in range(4): stick(b,(10+1.7*math.cos(s*1.57+.8),6+1.7*math.sin(s*1.57+.8),1.4),(10+1.2*math.cos(s*1.57+.8),6+1.2*math.sin(s*1.57+.8),12),.2)
    b.cyl(2.5,12,15.6,"timber","timber",cx=10,cy=6,n=16); b.cyl(2.9,15.6,17.4,"tinred","tinred",cx=10,cy=6,n=16,r1=.1)
    b.T=move(3,-12,1.6); hull(b,8,2.6,2.4,(("red",0,.4),("white",.4,.8),("blue",.8,1)),"deck",stern=.86); b.box(4,3,0,3,"white","roofw",cx=-3); b.wins(b.rect(4,3,-3),.8,2.6,1,1.4,"glass",None,.7,.7); stick(b,(0,0,0),(0,0,8),.18,"white"); [stick(b,(0,0,1),(.5,s*6,7),.13,"white") for s in (-1,1)]; [b.face([(.5,s*6,6.6),(.2,s*2.6,3.4),(2.4,s*4,2)],"tealg") for s in (-1,1)]; b.T=None
    [parasol(b,x,-7.6,1.4,"blue") for x in (-3,2,7,12)]; [b.box(.3,.3,0,2.6,"woodd",cx=x,cy=-10) for x in range(-14,15,4)]
def captains(b):   # The Captain's Table: ships upside down, on end and passing through portals
    p=[(-23,-9),(-14,-15),(6,-15),(20,-9),(23,4),(14,14),(-8,15),(-21,9)]; b.prism(p,0,4.6,"glassd","roof2"); b.wins(p,.4,4.3,1,2.2,"glassb","steel",.88,.8); b.rim(p,4.6,.7,.6,"neonc"); b.box(46,30,0,.01,"dark") if False else None
    b.T=move(-1,3,5,4,3,0)@Matrix.Rotation(math.pi,4,"X"); hull(b,20,7.6,10.4,(("copper",0,.5),("oldwood",.5,.78),("gold",.78,.84),("oldwood",.84,1)),None,keel=True,sheer=.12,m=18); b.T=None   # the big one, keel up
    b.T=move(-17,-4,7,150,-58,10); hull(b,14,4.8,6.4,(("red",0,.4),("navy",.4,.86),("white",.86,1)),"deck",stern=.8); b.box(4,4,-.4,2.4,"white","deck",cx=-3); stick(b,(1,0,0),(1,0,11),.35); stick(b,(1,-4,7),(1,4,7),.2); b.T=None   # bow in the air
    b.T=move(14,-6,9.6,-38,-10,180); hull(b,11,4.2,5.6,(("maroon",0,.45),("white",.45,.6),("teal",.6,1)),"deck",sheer=.14); b.T=None   # a second one, upside down
    b.T=move(15,8,8,64,18,84); hull(b,10,3.6,5,(("copper",0,.5),("woodd",.5,1)),"deck"); stick(b,(1,0,0),(1,0,9),.3); b.face([(1.2,-3,3),(1.2,3,3),(1.2,2.2,8),(1.2,-2.2,8)],"sail"); b.T=None   # on her side
    for i,(x,r,m) in enumerate(((-6,5.6,"neonp"),(-2.6,6.4,"neonc"),(.8,5.8,"neonp"),(4.2,5,"neonc"))): ring(b,x*1.5-1,-15.6+i*.3,4.2,r*.86,.5,m,axis="y",n=30,m=7)
    [b.box(9-i,1.2,0,.5+i*.5,"steel","steel",cx=-1,cy=-18.4+i*1.2) for i in range(3)]
    tube(b,[(22*math.cos(a)*(1-.006*i),13.4*math.sin(a)*(1-.006*i),5+.22*i+1.4*math.sin(i*.4)) for i in range(64) for a in [i*.13-2.2]],[.25+.75*math.sin(i/63*3.14) for i in range(64)],"glasst",9)   # a ribbon of water climbing around it
    b.cyl(.25,15,24,"gold","gold",cx=-2,cy=3,n=6); [stick(b,(-2,3,23),(-2+5*math.cos(i*1.57+.4),3+5*math.sin(i*1.57+.4),20.4),.14,"gold") for i in range(4)]; sign(b,10,4.9,1.9,"gold",-15.3,cx=-1,back="navy")
def boathouse(b):
    b.box(30,22,0,1.2,"deck","deck")
    for s,c in ((-1,"tinred"),(1,"tinred")): b.box(13,16,1.2,6.6,"timber","roof",cx=s*7,cy=2); b.gable(13,16,6.6,5,c,"timber",cx=s*7,cy=2,axis="y"); b.box(7,.4,1.3,6.2,"glassw","glassw",cx=s*7,cy=-6.2); b.box(2.4,2.4,6,14.6,"brick","dark",cx=s*7+3,cy=5); b.cyl(.85,14.6,15.2,"ember","ember",cx=s*7+3,cy=5,n=8)
    [parasol(b,x,-9,1.2,"red") for x in (-12,-7,-2,3,8,13)]; b.box(7,.4,6.6,8.2,"dark",cy=-6.4); b.box(6,.2,7,7.8,"neono",cy=-6.7)
def oyster(b): body(b,18,13,5.6,"whitet","tin",rows=1,step=2.4,glass="glasst",cy=1); b.gable(18,13,5.6,4.4,"slate","whitet",cy=1); b.box(3.6,3.6,9,13,"whitet","slate",cy=1); b.hip(3.6,3.6,13,2,"slate",cy=1,o=.4); b.awning((-8.6,-5.5),(8.6,-5.5),4.4,2.8,1.2,"teal"); [b.box(2.6,1.5,0,1.1,"wood","white",cx=x,cy=-8.4) for x in (-6,-2,2,6)]
def chart(b): pass
# ── the hotel: a slim resort tower with the lines of a ship
def mariner(b):
    """a slim, brand new tower: white ribbons, blue glass, the outline of a bow, no old decking"""
    def plan(L,W,n=30):
        r=[]
        for i in range(n+1): t=i/n*2-1; r.append((L*t,W*max(0,1-abs(t)**(2.6 if t<0 else 1.9))**(.62 if t<0 else .95)))
        return [(x,-y) for x,y in r]+[(x,y) for x,y in r[::-1][1:-1]]
    q=plan(44,17); b.prism(q,0,6.4,"glassb","roofw"); b.wins(q,.3,6.2,1,3,"glassb","white",.9,.92); slab(b,plan(45.4,18.2),6.4,.8,"white","roofw"); z=7.2
    for x,w in ((-30,9),(-14,12),(4,12),(21,9)): b.box(w,2,z,z+.7,"white","hedge",cx=x,cy=-14.6+abs(x)*.09)
    F=13
    for i in range(F):
        k=1+.0014*i*i; b.prism(plan(37*k,10.6),z,z+3.3,"glassd","roofw"); b.wins(plan(37*k,10.6),z+.2,z+3.2,1,2.6,"glassb" if (i*7)%5 else "glassw","steel",.86,.86); slab(b,plan(39*k,12.8+.5*math.sin(i*.62)),z+3.1,.75,"white","white"); z+=3.75
    q=plan(46.6,14.2); slab(b,q,z,.9,"white","paver"); b.rim(q,z+.9,.3,1.2,"glassb"); z+=.9; tube(b,[(x*.995,y*.985,z-1.1) for x,y in plan(47,14.5)]+[(-46.8,0,z-1.1)],.24,"ledoff",5)
    b.cyl(7.6,z,z+4.6,"glassb","roofw",cx=22,n=36); b.wins(b.circ(7.6,24,22),z+.2,z+4.4,1,2,"glassb","white",.9,.9); b.cyl(9,z+4.6,z+5.2,"white","navy",cx=22,n=36); [b.face([(22,0,z+5.3),(22+2*math.cos(a-.6),2*math.sin(a-.6),z+5.3),(22+rr*math.cos(a),rr*math.sin(a),z+5.3),(22+2*math.cos(a+.6),2*math.sin(a+.6),z+5.3)],"white" if i%2 else "tealg") for i in range(8) for a in [i*.7854] for rr in [7.4 if i%2==0 else 4.8]]
    for x,y,c in ((34,-2.8,"teal"),(34,2.8,"navy"),(38.5,0,"teal")): parasol(b,x,y,z,c)
    for x,w in ((6,9),(-34,8)): b.box(w,3,z,z+.9,"white","hedge",cx=x,cy=-7.4 if x>0 else -4.4); b.box(w,3,z,z+.9,"white","hedge",cx=x,cy=7.4 if x>0 else 4.4)
    b.box(18,9,z,z+3.4,"white","roofw",cx=-17); [b.box(3.1,3.6,z+3.7,z+3.9,"navy","glassd",cx=-23.6+i*3.4,cy=s*2.1) for i in range(5) for s in (-1,1)]
    # one clean white fin where an old liner would have a funnel
    out=[(-9,0),(1.6,0),(-1.2,8.6),(-6.6,13)]; [b.face([(x-2,s*1.5*(1-v/20),z+v) for x,v in (out if s<0 else out[::-1])],"white") for s in (-1,1)]
    for (x0,v0),(x1,v1) in zip(out,out[1:]+out[:1]): b.face([(x0-2,-1.5*(1-v0/20),z+v0),(x0-2,1.5*(1-v0/20),z+v0),(x1-2,1.5*(1-v1/20),z+v1),(x1-2,-1.5*(1-v1/20),z+v1)][::-1],"white")
    b.face([(-9.6,-1.36,z+4.4),(-1.9,-1.36,z+4.4),(-2.7,-1.2,z+7),(-9.2,-1.2,z+7)],"tealg"); [b.ac(x,0,z,2.6,2.6,1.4) for x in (-38,)]
    b.box(16,13,5.4,6.2,"white","glassb",cx=53); b.rim(b.rect(16,13,53),6.2,.8,.6,"white"); [b.box(.3,13,6.2,6.6,"white",cx=46+i*3.5) for i in range(5)]; [b.cyl(.4,0,5.4,"steel","steel",cx=53+sx*6.4,cy=sy*5,n=8) for sx in (-1,1) for sy in (-1,1)]
