"""Building parts for the parks: columns, cornices, railings, Paris blocks, townhouses, statues. Everything is built from real shapes."""
from dunes import *; from arena import letter; from steam import metals
from kit4 import *
# faces added while b.fine is on go into a second object that gets much lighter ink, so thin white parts stay white
_face0=B.face; _done0=B.done
def _face(s,pts,mat,sm=False): s.__dict__.setdefault("tag",[]); _face0(s,pts,mat,sm); s.tag+= [getattr(s,"fine",False)]*(len(s.f)-len(s.tag))
def _done(s,name="o",hide=False):
    tg=getattr(s,"tag",[]); tg=tg+[False]*(len(s.f)-len(tg))
    if hide or not any(tg): return _done0(s,name,hide)
    out=None
    for fl in (False,True):
        k=[i for i,t in enumerate(tg) if t==fl]
        if not k: continue
        q=B(); q.at,q.rot,q.names=s.at,s.rot,list(s.names); mp={}
        for i in k:
            idx=[]
            for v in s.f[i]: idx.append(mp.setdefault(v,len(mp)))
            q.f.append(tuple(idx)); q.m.append(s.m[i]); q.sm.append(s.sm[i])
        q.v=[s.v[v] for v in mp]; o=_done0(q,name+("_f" if fl else ""))
        if fl: o.pass_index=1
        out=out or o
    return out
B.face=_face; B.done=_done
class Fine:
    def __init__(s,b): s.b=b
    def __enter__(s): s.o=getattr(s.b,"fine",False); s.b.fine=True
    def __exit__(s,*a): s.b.fine=s.o
def moff(p,d):   # the outline moved out by d, corner for corner
    n=len(p); V=[Vector(q) for q in p]; A=sum(V[i].x*V[(i+1)%n].y-V[(i+1)%n].x*V[i].y for i in range(n)); g=1 if A>0 else -1; o=[]
    for i in range(n):
        u,w=(V[i]-V[i-1]),(V[(i+1)%n]-V[i]); u=u.normalized() if u.length>1e-6 else w.normalized(); w=w.normalized() if w.length>1e-6 else u; n1,n2=Vector((u.y,-u.x))*g,Vector((w.y,-w.x))*g; m=(n1+n2)/max(.35,1+n1.dot(n2)); o.append(tuple(V[i]+m*d))
    return o
_gab0=B.gable
def _gable(s,w,d,z,rh,roof,wall,cx=0,cy=0,o=.9,th=.45,axis="x"):
    if axis!="y": return _gab0(s,w,d,z,rh,roof,wall,cx,cy,o,th)
    T0=getattr(s,"T",None); s.T=(T0 if T0 is not None else Matrix.Identity(4))@move(cx,cy,0,90); _gab0(s,d,w,z,rh,roof,wall,0,0,o,th); s.T=T0
B.gable=_gable
def skylt(b,cx,cy,w,d,z,h=2.2):   # a glass roof light with white ribs
    b.box(w,d,z,z+.8,"wh","wh",cx=cx,cy=cy); b.gable(w-.6,d-.6,z+.8,h,"glassv2","glassv2",cx=cx,cy=cy,axis="y" if d>w else "x",o=.05,th=.1); L=max(w,d)-.6; S_=min(w,d)-.6; n=max(2,int(L/2))
    with Fine(b):
        for j in range(n+1):
            u=-L/2+L*j/n
            for sg in (-1,1): p,q=((cx+u,cy+sg*S_/2,z+1.0),(cx+u,cy,z+1.0+h)) if w>=d else ((cx+sg*S_/2,cy+u,z+1.0),(cx,cy+u,z+1.0+h)); stick(b,p,q,.1,"wh",4)
def chim(b,x,y,z,h=3,w=1.5,m="bk1",pots=2): b.box(w,.95,z,z+h,m,"marbled",cx=x,cy=y); b.box(w+.3,1.25,z+h,z+h+.25,"marbled","marbled",cx=x,cy=y); [b.cyl(.2,z+h+.25,z+h+.9,"pots",cx=x+(k-(pots-1)/2)*.6,cy=y,n=6) for k in range(pots)]
def earthmats():
    M("wh","#f6f4ee",.7,.05,.5,.12); M("whr","#ece9df",.75,.07,.5,.3,"course",1.5); M("whs","#dedbd0",.8,.08); M("whroof","#a9aba7",.9,.16,.25,.35); M("whglass","#2f4a5f",.12,.22,.3,0,spec=.9); M("marble","#efeae0",.7,.08,.4,.2); M("marbled","#d5cfc2",.8,.1,.4,.25); M("lead","#8b9299",.7,.18,.4,.35,"seam",.45); M("copg","#5fa08c",.7,.2,.3,.35,"seam",.55); M("copg2","#6fb09b",.7,.2,.3,.25)
    for i,c in enumerate(("#a4523a","#8c4232","#b5654a","#7a3b30","#c07a58","#94503f")): M(f"bk{i}",c,.95,.16,.8,.35,"course",1.35)
    M("lime","#d9ccae",.92,.1,.5,.25,"course",.8); M("brown","#7b4e3a",.92,.14,.6,.3,"course",1.0)
    for i,c in enumerate(("#8fa3b8","#9aaec2","#8499ae","#a3b5c6")): M(f"zinc{i}",c,.55,.12,.35,.4,"seam",.9,spec=.45)
    M("zincf","#a9b9c8",.6,.1,.3,.2); M("zincd","#5f7184",.6,.14,.4,.3)
    for i,c in enumerate(("#efe3c8","#e6d6b4","#f3ead6","#dccaa6","#e9d8c0","#d8c4a8")): M(f"par{i}",c,.9,.09,.5,.2,"course",.75)
    [M(n_,c_,.9,.1,.5,.22,"course",.75) for n_,c_ in (("parA","#e2b49b"),("parC","#ecd08f"),("parD","#b8cdd0"),("parE","#f8f4e9"),("parF","#dba873"))]; M("parB","#b5604a",.92,.14,.6,.3,"course",1.1); M("slateb","#495869",.7,.16,.45,.35,"course",1.1); M("deckw","#b98d62",.85,.14,.5,.25,"seam",.9); M("parr","#b4473a",.9,.14,.7,.3,"course",1.2); M("parw","#f7f1e2",.8,.05); M("pots","#c9633f",.85,.16); M("pary","#d8ceba",.95,.1); M("shut","#5d7f8f",.75,.1); M("shutg","#4f7f63",.75,.1)
    for n,c in (("sred","#a5232b"),("sgrn","#1f5f45"),("snav","#24406b"),("sbur","#6f1f2e"),("steal","#1f7a80"),("sgld","#c99a35"),("sblk","#23262b"),("scrm","#efe2c3")): M(n,c,.55,.1)
    M("aw0","#a8242d",.8,.08); M("aw1","#f3e9d2",.8,.05); M("aw2","#1f5f45",.8,.08); M("aw3","#24406b",.8,.08); M("aw4","#c98a2a",.8,.08)
    M("iron2","#2a2e33",.55,.1); M("eif","#8a7355",.7,.16,.4,.2); M("eifl","#a58c69",.7,.14,.4,.2); M("lamplit","#ffe6a8",.3,.05,1,0,emit=1.0); M("winlit","#ffd88c",.35,.1,.5,0,emit=.55)
    M("tent","#b3202f",.8,.1,.5,.2); M("tent2","#8c1826",.8,.1,.5,.2); M("tentg","#e3b23c",.55,.1,metal=.3); M("bulbs","#fff1c2",.3,.02,1,0,emit=1.4)
    M("glassv","#bfe4e8",.08,.12,.25,0,spec=1); M("glassv2","#9fd0dc",.08,.12,.25,0,spec=1); M("green9","#1f5a49",.6,.12)
    M("moonr","#9b9a97",1,.34,.5,1.6); M("moonl","#b9b8b4",1,.26,.5,1.2); M("moond","#75747a",1,.3,.5,1.2); M("foil","#d9a63a",.32,.25,1.4,.9,metal=.5,spec=.8); M("foild","#8a5c22",.4,.25,1.4,.9,metal=.5); M("alu","#d3d8dc",.35,.1,.5,.15,metal=.45,spec=.7); M("rockw","#f3f3f0",.5,.05); M("rockb","#1d1f23",.55,.08); M("canv","#efe6cf",.9,.08,.8,.2); M("spruce","#c79a5c",.8,.15,.8,.2)
    M("gold2","#e2b23f",.28,.12,.5,.1,metal=.65,spec=.8); M("goldh","#f0c04a",.2,.08,.5,0,metal=.7,spec=1); M("silk","#d9a8d9",.35,.1,metal=.2); M("ocean","#2a83c4",.25,.14,.3,.05,spec=.7); M("land","#5fae4f",.8,.18,.6,.4); M("loco","#1f3b2f",.45,.12,.5,.1,spec=.6); M("locor","#b3262a",.5,.1); M("coal","#26262a",1,.3,1.4,1.4); M("bulbg","#ffe08a",.12,.05,.3,0,emit=.45,spec=1); M("bronze","#7d6a45",.45,.2,.5,.3,metal=.35)
    M("jetw","#f4fcff",.4,.02,1,0,emit=.35); M("poolt","#2fb4bd",.08,.16,.4,.1,spec=.9); M("poolm2","#1f98ad",.08,.16,.4,.1,spec=.9); M("poold2","#157d9b",.08,.18,.4,.1,spec=.9); M("grs","#6fb548",1,.18,1.2,.7); M("grs2","#5fa53d",1,.18,1.2,.7); M("seatst","#ece3d0",.9,.08); M("soil2","#5a4632",1,.2,1,.6)
    for n,c in (("fl0","#8f3fae"),("fl1","#de4a86"),("fl2","#f39a2f"),("fl3","#fbf7ee"),("fl4","#d42f3f"),("fl5","#3f63c4"),("fl6","#f5d23d")): M(n,c,.75,.14,2,.2)
    for i,c in enumerate(("#f2a3c4","#f8c3d8","#e07fa9","#fde0ea")): M(f"chb{i}",c,.75,.14,1.5,0,spec=.3)
    for i,c in enumerate(("#3f7a35","#4d8c3e","#33672f","#63a24a")): M(f"dkl{i}",c,.75,.2,1.5,0,spec=.3)
    for i,c in enumerate(("#a9bf3f","#c0d155","#8fa634","#d6e075")): M(f"yel{i}",c,.75,.16,1.5,0,spec=.3)
    for pre,cs in (("fir",("#2f6048","#3b7356","#254d3b","#4d8a68")),("map",("#d9542b","#ea7a2e","#b83a24","#f2a03c")),("pln",("#8fae55","#a5c169","#7a9a47","#bcd480")),("mag",("#f6eef0","#fffafa","#e6d3da","#f9dfe8")),("elm",("#5f9440","#74aa4d","#4e8036","#88bd5c")),("eld",("#4a3f7d","#6350a0","#33456b","#7d62b8")),("elg",("#2b4a47","#36594f","#223a3c","#44695a")),("jac",("#8d6fc4","#a78adb","#7457a8","#c0a8ea")),("bou",("#d8347f","#ee5a9c","#b32467","#f58dbb"))):
        for i,c in enumerate(cs): M(f"{pre}{i}",c,.75,.16,1.5,0,spec=.3)
    M("cgrn","#35b268",.4,.08,.3,.05,spec=.6); M("cwht","#ffffff",.5,.06,.3,.05,spec=.5); M("rust","#6e4632",.7,.2,.6,.25); M("rustd","#4b332a",.75,.2,.6,.25); M("cred","#d3342f",.45,.08,spec=.5)
    for i,c in enumerate(("#e8413a","#f28a2c","#f6cf38","#4fae4a","#2f9bd0","#7a52c0")): M(f"rb{i}",c,.45,.07,.3,.05,spec=.5)
    M("lakew","#2b86a6",.07,.2,.25,.1,spec=.95); M("lakes","#5db4c4",.1,.15,.3,.1,spec=.9); M("foam","#f3fbfd",.5,.04,1,0,emit=.25); M("logw","#8c5a33",.85,.2,.9,.4,"course",1.15); M("logd","#5d3b22",.85,.2,.9,.4); M("shing","#5a4636",.9,.2,.7,.5,"course",1.2); M("shingg","#3f5a45",.9,.2,.7,.5,"course",1.2); M("snow","#f5f9fc",.8,.05,.6,.3); M("rka","#7f827f",1,.3,.35,1.3); M("rkb","#6b6f6e",1,.3,.35,1.3); M("rkc","#98988f",1,.26,.35,1.2); M("moss","#6f8a4a",1,.3,.8,1.0)
    M("lav","#8a78c9",.8,.16,2,.2); M("heli","#24503a",.4,.08,spec=.6); M("asph","#53575d",.95,.12,.4,.3)
# ── classical parts, in the current frame of b (local x along the front, front faces -y)
def col(b,*a,**k):
    with Fine(b): col_(b,*a,**k)
def col_(b,x,y,z0,z1,r=.5,mat="wh",n=12):
    b.box(r*2.7,r*2.7,z0,z0+.35,mat,cx=x,cy=y); b.cyl(r*1.12,z0+.35,z0+.65,mat,cx=x,cy=y,n=n); b.cyl(r,z0+.65,z1-.75,mat,cx=x,cy=y,n=n,r1=r*.86); b.cyl(r*.9,z1-.75,z1-.35,mat,cx=x,cy=y,n=n,r1=r*1.3); b.box(r*2.8,r*2.8,z1-.35,z1,mat,cx=x,cy=y)
def corn(b,p,z,h=.7,out=.7,mat="wh",inn=.9):   # a cornice in two steps around any outline; the roof inside stays open
    p=[tuple(q) for q in p]; A=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))); p=p if A>0 else p[::-1]; I=moff(p,-inn); n=len(p); prev=p
    for o,a,c in ((out*.5,0,.5),(out,.5,1)):
        q=moff(p,o)
        for i in range(n):
            j=(i+1)%n; b.face([(*prev[j],z+a*h),(*prev[i],z+a*h),(*q[i],z+a*h),(*q[j],z+a*h)][::-1],mat); b.face([(*q[i],z+a*h),(*q[j],z+a*h),(*q[j],z+c*h),(*q[i],z+c*h)],mat)
        prev=q
    [(b.face([(*prev[i],z+h),(*prev[(i+1)%n],z+h),(*I[(i+1)%n],z+h),(*I[i],z+h)],mat),b.face([(*I[(i+1)%n],z-.6),(*I[i],z-.6),(*I[i],z+h),(*I[(i+1)%n],z+h)],mat)) for i in range(n)]
def balus(b,*a,**k):
    with Fine(b): balus_(b,*a,**k)
def balus_(b,p,z,h=1.2,mat="wh",step=1.0,close=True):
    n=len(p)
    for i in range(n if close else n-1):
        u,v=Vector(p[i]),Vector(p[(i+1)%n]); L=(v-u).length
        if L<.3: continue
        k=max(1,int(L/step)); d=(v-u)/L; a=math.degrees(math.atan2(d.y,d.x)); T0=getattr(b,"T",None); T1=(T0 if T0 is not None else Matrix.Identity(4))@move(*(u+(v-u)/2),0,a); b.T=T1
        b.box(L,.34,z+h-.28,z+h,mat); b.box(L,.3,z,z+.22,mat); [b.box(.26,.24,z+.2,z+h-.26,mat,cx=-L/2+L*(j+.5)/k) for j in range(k)]; b.box(.6,.6,z,z+h+.15,mat,cx=-L/2); b.T=T0
def pedi(b,x0,x1,y0,y1,z,h,mat="wh",roof="whroof",face_="whs"):   # pediment with its little gable roof, front at y0
    m_=(x0+x1)/2; e=.7; b.prism([(x0-e,y0-e),(x1+e,y0-e),(x1+e,y1),(x0-e,y1)],z,z+.5,mat,mat); z+=.5
    b.face([(x0-e,y0-e,z),(x1+e,y0-e,z),(m_,y0-e,z+h)],mat); b.face([(x0+.9,y0-e-.04,z+.25),(x1-.9,y0-e-.04,z+.25),(m_,y0-e-.04,z+h-.55)],face_)
    b.face([(x0-e,y0-e,z),(m_,y0-e,z+h),(m_,y1,z+h),(x0-e,y1,z)],roof); b.face([(m_,y0-e,z+h),(x1+e,y0-e,z),(x1+e,y1,z),(m_,y1,z+h)],roof); b.face([(x1+e,y1,z),(x0-e,y1,z),(m_,y1,z+h)],mat)
def win(b,*a,**k):
    with Fine(b): win_(b,*a,**k)
def win_(b,x,y,z,w,h,mat="whglass",frame="wh",cap=0,sill=True,shut=None,bars=True):   # one window on a front wall at local y
    y-=.06; b.face([(x-w/2-.2,y,z-.2),(x+w/2+.2,y,z-.2),(x+w/2+.2,y,z+h+.2),(x-w/2-.2,y,z+h+.2)],frame); y-=.05; b.face([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],mat)
    if bars: b.box(.09,.05,z,z+h,frame,cx=x,cy=y-.02); b.box(w,.05,z+h*.52,z+h*.52+.09,frame,cx=x,cy=y-.02)
    if sill: b.box(w+.7,.32,z-.4,z-.18,frame,cx=x,cy=y-.12)
    if cap: b.box(w+.8,.42,z+h+.2,z+h+.42,frame,cx=x,cy=y-.15)
    if cap==2: b.face([(x-w/2-.5,y-.3,z+h+.42),(x+w/2+.5,y-.3,z+h+.42),(x,y-.3,z+h+1.05)],frame); b.face([(x-w/2-.5,y-.3,z+h+.42),(x,y-.3,z+h+1.05),(x,y+.05,z+h+1.05),(x-w/2-.5,y+.05,z+h+.42)],frame); b.face([(x,y-.3,z+h+1.05),(x+w/2+.5,y-.3,z+h+.42),(x+w/2+.5,y+.05,z+h+.42),(x,y+.05,z+h+1.05)],frame)
    if shut: [b.box(w*.42,.12,z,z+h,shut,cx=x+s*(w/2+.2+w*.21),cy=y-.04) for s in (-1,1)]
def usflag(b,*a,**k):
    with Fine(b): usflag_(b,*a,**k)
def usflag_(b,x,y,z,h=7,w=4.4,yaw=12):
    b.cyl(.12,z,z+h,"metal",cx=x,cy=y,n=6); ball(b,x,y,z+h+.15,.24,.24,.24,"gold2",6,4); c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); H=w*.55; P=lambda u,v:(x+u*w*c,y+u*w*s-.35*math.sin(u*5),z+h-v*H-.12*math.sin(u*5+1))
    for i in range(7):
        for j in range(6):
            u0,u1=j/6,(j+1)/6; v0,v1=i/7,(i+1)/7; m="snav" if (j<3 and i<4) else ("fl4" if i%2==0 else "fl3"); b.face([P(u0,v1),P(u1,v1),P(u1,v0),P(u0,v0)],m); b.face([P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)],m)
def retint(me,pre):   # the same tree with other leaves
    q=me.copy()
    for i,m in enumerate(q.materials):
        if m and m.name.startswith('leaf'): q.materials[i]=MATS[pre+m.name[4]]
    return q
def fir(seed,h=None):   # a tall northern spruce: tiers of drooping branches around a straight trunk
    R=random.Random(seed); b=B(); h=h or R.uniform(12,15); rb=R.uniform(2.7,3.3); b.cyl(.34,0,h*.9,"bark",n=6,r1=.08); T_=12
    for t in range(T_):
        f=t/T_; z=1.5+(h-1.7)*f; r=rb*(1-f)**.85+.18; n=max(6,int(13*(1-f*.5))); a0=R.uniform(0,6)
        for i in range(n):
            a=a0+6.2832*i/n+R.uniform(-.1,.1); L=r*R.uniform(.82,1.12); w=.62*r*2.6/n+.24; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-d.y,d.x,0)); c=Vector((0,0,z+.95)); tip=d*L+Vector((0,0,z-.5*r*.42)); mid=d*L*.55+Vector((0,0,z+.42)); m=f"fir{R.choice((0,0,1,1,2,3) if t>2 else (0,2,2,1))}"
            b.face([c,mid-s*w,tip,mid+s*w],m); [b.face([d*L*q+Vector((0,0,z+.42*(1-q)+.1)),d*L*(q+.24)+s*g*w*1.35+Vector((0,0,z-.25)),d*L*(q+.3)+Vector((0,0,z+.0))][::g],m) for q in (.3,.55) for g in (-1,1)]
        b.cyl(r*.62,z-.3,z+.9,"fir2",n=9,r1=.1)
    return b.done("fir",True)
def lampost(b,x,y,h=4.2,globes=1,mat="iron2"):
    b.cyl(.34,0,.5,mat,cx=x,cy=y,n=8,r1=.2); b.cyl(.11,.5,h,mat,cx=x,cy=y,n=6)
    if globes==1: ball(b,x,y,h+.35,.38,.38,.42,"lamplit",9,6); b.cyl(.3,h+.72,h+.95,mat,cx=x,cy=y,n=8,r1=.05)
    else: b.box(1.7,.1,h-.35,h-.22,mat,cx=x,cy=y); [ball(b,x+s*.8,y,h+.05,.3,.3,.34,"lamplit",8,5) for s in (-1,0,1)]
def lantern_(b,x,y,h=3.8,mat="iron2"):   # old Paris street lantern
    b.cyl(.3,0,.6,mat,cx=x,cy=y,n=8,r1=.17); b.cyl(.1,.6,h,mat,cx=x,cy=y,n=6); b.cyl(.2,h,h+.75,"lamplit",cx=x,cy=y,n=4,r1=.36); b.cyl(.42,h+.75,h+1.1,mat,cx=x,cy=y,n=4,r1=.06)
def bench(b,x,y,yaw=0,mat="wood"):
    T0=getattr(b,"T",None); b.T=move(x,y,0,yaw); b.box(2.1,.55,.42,.52,mat); b.box(2.1,.1,.55,1.0,mat,cy=.3); [b.box(.12,.6,0,.45,"iron2",cx=s*.85) for s in (-1,1)]; b.T=T0
# ── a stretch of connected Paris buildings: line = the street front, side = which way the building goes back
def lin2(l,a,b_): p,q=l.interpolate(a),l.interpolate(b_); return p,q
def paris(b,line,depth,side,R,h=(12,14),uw=(8.5,13),cols=None,floors=3,shops=True,ends=(True,True),mh=4.4,rearw=True,solid=None,lit=.2,dorm=True):
    L=line.length; cut=[0]
    while L-cut[-1]>uw[1]*1.35: cut.append(cut[-1]+R.uniform(*uw))
    rest=L-cut[-1]; cut+= [cut[-1]+rest/2,L] if rest>uw[1]*1.2 else [L]
    f=line if True else None; back=line.parallel_offset(depth,"right" if side>0 else "left"); back=back if back.geom_type=="LineString" else max(back.geoms,key=lambda z:z.length)
    if Point(back.coords[0]).distance(Point(line.coords[0]))>Point(back.coords[-1]).distance(Point(line.coords[0])): back=LineString(list(back.coords)[::-1])
    P=lambda l,t:(lambda p:(p.x,-p.y))(l.interpolate(t)); K=back.length/L; prev=None; quads=[]
    R2=random.Random(int(line.coords[0][0]*13+line.coords[0][1]*7+L)); seq=[]
    while len(seq)<len(cut):   # no two neighbors alike
        k_=R2.choice((0,0,1,1,2,2,3,3,4,4,5,5)); seq+=[k_] if not seq or (k_!=seq[-1] and (len(seq)<2 or k_!=seq[-2])) else []
    for i,(s0,s1) in enumerate(zip(cut,cut[1:])):
        H=R.uniform(*h); wall=R.choice(cols or ["par0","par1","par2","par3","par4","par5"]); zc=f"zinc{R.randrange(4)}"; kd=seq[i]; H+=(0,.5,1.5,-.9,-.3,1.1)[kd]+R2.uniform(-.3,.3); wall=(wall,R2.choice(("parA","parF")),"parB",R2.choice(("parC","parE")),R2.choice(("parE","parD")),R2.choice(("parD","parC","parA")))[kd]; zc=(zc,zc,"slateb",zc,zc,"copg" if R2.random()<.4 else zc)[kd]; zd={2:"zincd"}.get(kd,"copg2" if zc=="copg" else "zincf"); shf=(None,"shut",None,"shutg",None,None)[kd]; F0,F1,B1,B0=P(line,s0),P(line,s1),P(back,s1*K),P(back,s0*K)
        if side<0: F0,F1,B0,B1=F1,F0,B1,B0     # keep the outside on the right
        q=Polygon([F0,F1,B1,B0]); q=q.buffer(0); quads.append(Polygon([(x,-y) for x,y in (F0,F1,B1,B0)]))
        w=math.dist(F0,F1); a=math.degrees(math.atan2(F1[1]-F0[1],F1[0]-F0[0])); T=move((F0[0]+F1[0])/2,(F0[1]+F1[1])/2,0,a); Ti=T.inverted(); loc=lambda p:(lambda v:(v.x,v.y))(Ti@Vector((p[0],p[1],0))); f0,f1,b1,b0=map(loc,(F0,F1,B1,B0)); b.T=T; D=(b0[1]+b1[1])/2; wb=math.dist(b0,b1)
        lerp=lambda p,r,t:(p[0]+(r[0]-p[0])*t,p[1]+(r[1]-p[1])*t); zg=4.2
        # walls
        def V(p,r,z0,z1,m): b.face([(*p,z0),(*r,z0),(*r,z1),(*p,z1)],m)
        V(f0,f1,0,H,wall); V(f1,b1,0,H+.2,"pary"); V(b1,b0,0,H,wall if rearw else "pary"); V(b0,f0,0,H+.2,"pary")
        nw=max(2,round(w/2.7)); st=w/nw; fh=(H-zg-.5)/floors
        if shops:
            sm=R.choice(["sred","sgrn","snav","sbur","steal","sblk","scrm","sred"]); b.box(w-.5,.45,.1,zg-.3,sm,cy=-.15); b.box(w-.2,.75,zg-.95,zg-.25,sm,cy=-.25); b.box(w*.62,.05,zg-.8,zg-.4,"sgld" if sm!="scrm" else "sblk",cy=-.66); dx=R.uniform(-.2,.2)*w; [b.box(st*.78,.1,.7,zg-1.15,"winlit" if R.random()<.6 else "glassd",cx=-w/2+st*(j+.5),cy=-.4) for j in range(nw)]; b.box(1.2,.12,.1,zg-1.1,"woodd",cx=dx,cy=-.46)
            if R.random()<.78: am=R.choice(["aw0","aw0","aw0","aw2","aw3","aw4"]); T0=b.T; b.awning((-w/2+.5,-.6),(w/2-.5,-.6),zg-.55,1.9,.95,am,am if R.random()<.5 else "aw1")
        for r in range(floors):
            z=zg+.45+fh*r; tall=r==0
            for j in range(nw):
                x=-w/2+st*(j+.5); win(b,x,0,z,min(1.25,st*.5),fh*(.72 if tall else .62),"winlit" if R.random()<lit else "whglass","parw",1 if tall else 0,False,shf,True)
            if tall or (r==floors-1 and R.random()<.5): b.box(w-.5,.8,z-.32,z-.14,"parw",cy=-.4); b.box(w-.5,.07,z+.72,z+.82,"iron2",cy=-.76); [b.box(.06,.06,z-.1,z+.75,"iron2",cx=-w/2+.4+k*.55,cy=-.76) for k in range(int((w-.8)/.55)+1)]
            b.box(w,.22,z+fh-.5,z+fh-.3,"parw",cy=-.08)
        if rearw:
            nb=max(1,round(wb/3)); T0=b.T; ab=math.degrees(math.atan2(b0[1]-b1[1],b0[0]-b1[0])); b.T=T0@move((b0[0]+b1[0])/2,(b0[1]+b1[1])/2,0,ab)
            for r in range(floors+1): [win(b,-wb/2+wb/nb*(j+.5),0,.9+(H-1)/(floors+1)*r,1.15,1.75,"winlit" if R.random()<lit*.6 else "whglass","parw",0,True,shf,False) for j in range(nb)]
            b.T=T0
        # cornices, the steep front and back slopes, and the flatter roof between them
        for (p,r,s) in ((f0,f1,-1),(b1,b0,1)): dd=Vector((r[0]-p[0],r[1]-p[1])).normalized(); o=Vector((dd.y,-dd.x))*.55; b.prism([(p[0]+o.x,p[1]+o.y),(r[0]+o.x,r[1]+o.y),(r[0]-o.x*.3,r[1]-o.y*.3),(p[0]-o.x*.3,p[1]-o.y*.3)],H-.35,H+.25,"parw","parw")
        t1,t2=2.3/D,1-2.3/D; g0,g1,k1,k0=lerp(f0,b0,t1),lerp(f1,b1,t1),lerp(f1,b1,t2),lerp(f0,b0,t2); m0,m1=lerp(f0,b0,.5),lerp(f1,b1,.5); z1=H+mh; z2=z1+1.7
        b.face([(*f0,H+.25),(*f1,H+.25),(*g1,z1),(*g0,z1)],zc); b.face([(*b1,H+.25),(*b0,H+.25),(*k0,z1),(*k1,z1)],zc); b.face([(*g0,z1),(*g1,z1),(*m1,z2),(*m0,z2)],zc); b.face([(*k1,z1),(*k0,z1),(*m0,z2),(*m1,z2)],zc)
        for p,r in ((g0,g1),(k1,k0)): dd=Vector((r[0]-p[0],r[1]-p[1])).normalized(); o=Vector((dd.y,-dd.x))*.22; b.prism([(p[0]+o.x,p[1]+o.y),(r[0]+o.x,r[1]+o.y),(r[0]-o.x,r[1]-o.y),(p[0]-o.x,p[1]-o.y)],z1-.12,z1+.22,"zincf","zincf")
        for p,g_,m_,k_,bk in ((f0,g0,m0,k0,b0),(f1,g1,m1,k1,b1)): b.face([(*p,H),(*g_,z1),(*m_,z2),(*k_,z1),(*bk,H)][::(1 if p is f1 else -1)],"pary")
        if dorm:
            for (p,r,sg,nn) in ((f0,f1,-1,nw),(b1,b0,1,max(1,round(wb/3.4)))):
                T0=b.T; aa=math.degrees(math.atan2(r[1]-p[1],r[0]-p[0])); b.T=T0@move((p[0]+r[0])/2,(p[1]+r[1])/2,0,aa); W=math.dist(p,r); rnd=R.random()<.35; rnd=kd in (4,5) or (rnd and kd!=2)
                for j in range(nn):
                    x=-W/2+W/nn*(j+.5); y=.55; z=H+.75; b.box(1.5,1.9,z,z+2.1,"parw",zd,cx=x,cy=y+.95); win(b,x,y,z+.25,.95,1.5,"winlit" if R.random()<lit else "whglass","parw",0,False,None,False)
                    if rnd: vault(b,1.9,2.1,z+2.1,.75,zd,"parw",cx=x,cy=y+1,axis="y",n=6,over=.05)
                    else: b.T,Tq=b.T@move(x,y+1,0),b.T; b.gable(1.7,2.1,z+2.1,1.5 if kd==2 else .8,zd,"parw",axis="y",o=.18,th=.12); b.T=Tq
                b.T=T0
        south=(T.to_3x3()@Vector((0,-1,0))).y<0; cm=((m0[0]+m1[0])/2,(m0[1]+m1[1])/2); sy_=1 if south else -1
        if kd==3:     # a garden on the roof
            dw,dd_=w*.74,D*.4; b.box(dw,dd_,z1-.2,z2+.35,"parw","deckw",cx=cm[0],cy=cm[1]); [b.box(dw,.3,z2+.35,z2+.95,"hedge","hedge",cx=cm[0],cy=cm[1]+q*(dd_/2-.2)) for q in (-1,1)]; [b.box(.3,dd_,z2+.35,z2+.95,"hedge","hedge",cx=cm[0]+q*(dw/2-.2),cy=cm[1]) for q in (-1,1)]
            b.box(dw*.3,dd_*.6,z2+.35,z2+.5,"grs","grs",cx=cm[0]-dw*.24,cy=cm[1]); [ball(b,cm[0]-dw*.24+R2.uniform(-.13,.13)*dw,cm[1]+R2.uniform(-.22,.22)*dd_,z2+.95,.55,.55,.55,R2.choice(("fl1","fl4","fl6","leaf0")),7,5) for _ in range(6)]; ux=cm[0]+dw*.2; b.cyl(.07,z2+.35,z2+2.4,"parw",cx=ux,cy=cm[1],n=6); b.cyl(1.55,z2+2.2,z2+2.95,R2.choice(("aw0","aw2","aw4")),cx=ux,cy=cm[1],n=8,r1=.05); b.cyl(.7,z2+.95,z2+1.05,"parw","parw",cx=ux,cy=cm[1],n=10)
        elif kd==4:   # a painter's studio under glass
            skylt(b,cm[0],cm[1],w*.66,D*.34,z1+.4,2.0)
        elif kd==5:   # a round corner tower with a copper dome
            tx,ty=(f0[0]+1.5,f0[1]+.7) if south else (b0[0]+1.5,b0[1]-.7); b.cyl(2.0,3.9,4.7,"parw","parw",cx=tx,cy=ty,n=18,r1=2.2); b.cyl(1.9,0 if not shops else 4.3,H+2.0,wall,cx=tx,cy=ty,n=18); b.cyl(2.25,H+1.9,H+2.4,"parw","parw",cx=tx,cy=ty,n=18); b.dome(2.05,H+2.4,2.7,"copg2",cx=tx,cy=ty,n=18,k=6); b.cyl(.35,H+5.0,H+5.9,"parw",cx=tx,cy=ty,n=8); ball(b,tx,ty,H+6.2,.36,.36,.42,"gold2",8,6)
            for lv in range(floors+1):
                zz=(4.9 if shops else 1.6)+(H-3.4)/(floors+1)*lv; [(lambda a_:b.box(.75,.12,zz,zz+1.7,"winlit" if R2.random()<.4 else "whglass",cx=tx+1.93*math.cos(a_),cy=ty+1.93*math.sin(a_)))((-1 if south else 1)*math.pi/2+o_) for o_ in (0,)]
        if R.random()<.5 and kd in (0,1,2): c_=lerp(m0,m1,R.uniform(.3,.7)); b.box(2.6,1.7,z1+.2,z2+.35,"iron2","glassv2",cx=c_[0],cy=c_[1]-1.2)
        # a stone wall between houses, with chimney stacks and clay pots
        for e,(p,bk,m_) in enumerate(((f0,b0,m0),)+(((f1,b1,m1),) if (i==0 if side<0 else i==len(cut)-2) else ())):
            T0=b.T; dd=Vector((bk[0]-p[0],bk[1]-p[1])); LL=dd.length; b.T=T0@move((p[0]+bk[0])/2,(p[1]+bk[1])/2,0,math.degrees(math.atan2(dd.y,dd.x))); s_=.22; pr=[(-LL/2+.3,H+.3),(-LL/2+2.3,z1+.75),(0,z2+.75),(LL/2-2.3,z1+.75),(LL/2-.3,H+.3)]
            for (u0,h0),(u1,h1) in zip(pr,pr[1:]): b.face([(u0,-s_,H),(u1,-s_,H),(u1,-s_,h1),(u0,-s_,h0)],"pary"); b.face([(u1,s_,H),(u0,s_,H),(u0,s_,h0),(u1,s_,h1)],"pary"); b.face([(u0,-s_,h0),(u1,-s_,h1),(u1,s_,h1),(u0,s_,h0)],"parw")
            for u in (-LL*.24,LL*.22):
                ln=R.uniform(2.6,4.2); b.box(ln,.95,z1,z2+2.0,"pary" if R.random()<.6 else "bk4","parw",cx=u); n=int(ln/.62); [b.cyl(.2,z2+2.0,z2+2.65,"pots",cx=u-ln/2+.4+j*(ln-.8)/max(1,n-1),n=7,r1=.15) for j in range(n)]
            b.T=T0
        # windows on the end walls of the row
        first,last=(i==0),(i==len(cut)-2)
        for flag_,(p,r) in (((last if side<0 else first) and ends[0],(b0,f0)),((first if side<0 else last) and ends[1],(f1,b1))):
            if not flag_: continue
            T0=b.T; W=math.dist(p,r); b.T=T0@move((p[0]+r[0])/2,(p[1]+r[1])/2,0,math.degrees(math.atan2(r[1]-p[1],r[0]-p[0]))); b.face([(-W/2,-.04,0),(W/2,-.04,0),(W/2,-.04,H),(-W/2,-.04,H)],wall); n=max(2,round(W/3.2))
            if shops: b.box(W-1,.5,.1,3.9,sm,cy=-.1); [b.box(W/n*.7,.1,.7,3.1,"winlit" if R.random()<.5 else "glassd",cx=-W/2+W/n*(j+.5),cy=-.38) for j in range(n)]; b.awning((-W/2+.8,-.5),(W/2-.8,-.5),3.8,1.7,.9,"aw0","aw1")
            for r_ in range(floors): [win(b,-W/2+W/n*(j+.5),0,zg+.45+fh*r_,1.15,fh*.64,"winlit" if R.random()<lit else "whglass","parw",0,False,None,False) for j in range(n)]
            b.T=T0
        b.T=None
    if solid is not None: solid+=quads
    return quads
