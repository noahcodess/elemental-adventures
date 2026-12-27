"""ESPN Stadium and the Sports Resort tower, built to match their renderings."""
from azure import *; from steam import edge_pts, wall_at; from shapely.geometry import box as sbox
import numpy as np, os
from espn_plan import sup, SX, SY, SA, SB, HX, HL, HD, HY, HR, hm, STAD, GARE, NLEV, TG
CROWD=("#f4efe6","#2d3a5e","#e9b04a","#4d7fb0","#1f2129","#d9764a","#b9c4cc","#6b4a3a")
def sports():
    M("ered","#cf2832",.45,.08,.3,.05,spec=.5); M("ereddk","#8e1a24",.55,.1); M("ledr","#ff4a42",.4,0,1,0,emit=1.0); M("ledw2","#ffffff",.4,0,1,0,emit=1.3); M("eblk","#1c1e25",.42,.1,.3,.05,spec=.5); M("eblk2","#2d3038",.55,.12,.3,.1); M("epanel","#25272f",.5,.1,.4,.1,"seam",.5)
    M("conc","#d8d5cd",.8,.08,.3,.15); M("concd","#bdb9b1",.85,.1,.3,.2); M("silv","#8c96a3",.42,.1,.2,.08,spec=.6); M("silvl","#b4bdc8",.42,.08,.2,.08,spec=.6); M("silvd","#5d6672",.45,.1,.3,.08,spec=.6); M("deckt","#b9a68c",.85,.1,.6,.3,"row",.9); M("roofk","#4a4d55",.8,.14,.3,.3)
    M("seatr","#c62d36",.6,.12,1.2,.1); M("seatr2","#a8222c",.6,.12,1.2,.1); M("seatn","#24324f",.6,.12,1.2,.1); M("seatw","#eceae4",.6,.08,1.2,.1); M("seatk","#33373f",.6,.12,1.2,.1); M("tread","#c9c6bf",.8,.08)
    M("wcream","#ffedc4",.3,.08,.5,0,emit=.32); M("wtan","#e2bd88",.3,.1,.5,0,emit=.2); M("wdk","#1d2230",.12,.2,.4,0,spec=1); M("wblue","#34506e",.08,.2,.4,0,spec=1); M("warmin","#ffd9a0",.4,.12,.5,0,emit=.35); M("glassc","#5f93ad",.06,.2,.2,0,spec=1); M("glasslt","#a9d4e2",.08,.12,.2,0,spec=1)
    [M(f"cr{i}",c,.7,.05,1.2,0) for i,c in enumerate(CROWD)]; M("fcor","#e8474a",.5,.06); M("fred","#d8323c",.6,.1); M("fwhite","#f6f3ee",.6,.06); M("fyel","#f3c53d",.6,.08); M("turf","#4aa33c",.95,.08,.4,.2); M("trackr","#b4433a",.9,.1); M("soil","#5b4636",.95,.2)
_T={}
def decal(name,p,em=.3):
    """a picture on four corners: bottom left, bottom right, top right, top left"""
    if name not in _T:
        m=bpy.data.materials.new("t_"+name); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(os.path.abspath(f"tex/{name}.png")); K.new(t.outputs[0],b.inputs["Base Color"]); K.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=em; b.inputs["Roughness"].default_value=.5; _T[name]=m
    me=bpy.data.meshes.new("d"); me.from_pydata([tuple(q) for q in p],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],"uv",u) for i,u in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(_T[name]); o=bpy.data.objects.new("d",me); bpy.context.scene.collection.objects.link(o); return o
def flatsign(name,x,y,w,z0,z1,em=.3): return decal(name,[(x-w/2,-y,z0),(x+w/2,-y,z0),(x+w/2,-y,z1),(x-w/2,-y,z1)],em)   # faces south, y is a plan y
_F=[None]
_FN={}
def letter(t,x,y,z,h,yaw=0,mat="ledw2",flat=False,d=.35,font=None):
    """one 3D word or letter, standing up and facing south (B coordinates: y up)"""
    if _F[0] is None: _F[0]=bpy.data.fonts.load("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf")
    c=bpy.data.curves.new("t","FONT"); c.body=t; c.font=_F[0] if not font else _FN.setdefault(font,None) or _FN.__setitem__(font,bpy.data.fonts.load(os.path.abspath(f"tex/{font}.ttf"))) or _FN[font]; c.size=h*1.42; c.extrude=d/2; c.align_x="CENTER"; c.align_y="BOTTOM_BASELINE"; c.resolution_u=3; c.materials.append(MATS[mat]); o=bpy.data.objects.new("t",c); o.location=(x,y,z); o.rotation_euler=(0 if flat else math.pi/2,0,yaw); bpy.context.scene.collection.objects.link(o); return o
# ═════════ the stadium. Local coordinates: x right, y north, middle of the field at 0,0
class Bowl:
    def __init__(s,N=192):
        t=np.linspace(0,2*np.pi,7201); a=sup(SA,SB,2.35,t); b=sup(37.5,64,4.2,t); x,y=(a[0]+b[0])/2,(a[1]+b[1])/2; d=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; s.N=N; s.t=np.interp(np.arange(N+1)/N*d[-1],d,t)
        s.ox,s.oy=sup(SA,SB,2.35,s.t); s.ix,s.iy=sup(37.5,64,4.2,s.t)
    def p(s,i,w,z): i%=s.N; return (s.ix[i]+(s.ox[i]-s.ix[i])*w,s.iy[i]+(s.oy[i]-s.iy[i])*w,z)
def stadium():
    b=B(SX,SY); R=random.Random(12); G=Bowl(); N=G.N; south=lambda i:G.oy[i%N]<0 and abs(G.ox[i%N])<47; sth=[south(i) and south(i+1) for i in range(N)]
    q=lambda i,w0,z0,w1,z1,m:b.face([G.p(i+1,w0,z0),G.p(i,w0,z0),G.p(i,w1,z1),G.p(i+1,w1,z1)],m)
    # the wall around the field, then rows of seats, step by step. Every section is 8 parts wide with a light aisle beside it
    def tier(w0,w1,z0,z1,rows,pat,skip=None):
        for r in range(rows):
            u,v=w0+(w1-w0)*r/rows,w0+(w1-w0)*(r+1)/rows; za,zb=z0+(z1-z0)*r/rows,z0+(z1-z0)*(r+1)/rows
            for i in range(N):
                if skip and skip[i]: continue
                m="tread" if i%8==0 else pat(i,r/rows); q(i,u,za,u,zb,m); q(i,u,zb,v,zb,m)
                if i%8:   # the crowd: four people wide, most of them in red
                    A,C,D_,E=(np.array(G.p(i,u+(v-u)*.12,zb+.5)),np.array(G.p(i+1,u+(v-u)*.12,zb+.5)),np.array(G.p(i+1,u+(v-u)*.86,zb+.85)),np.array(G.p(i,u+(v-u)*.86,zb+.85)))
                    for k in range(4):
                        if R.random()<.12: continue
                        t0,t1=(k+.1)/4,(k+.9)/4; b.face([tuple(A+(C-A)*t0),tuple(A+(C-A)*t1),tuple(E+(D_-E)*t1),tuple(E+(D_-E)*t0)][::-1],"seatr" if R.random()<.36 else f"cr{R.randrange(8)}")
    for i in range(N): q(i,0,0,0,1.5,"ered" if i%8 else "eblk")
    mix=lambda a,c,p:a if R.random()>p else c
    low=lambda i,u:mix("seatr" if (i//8+int(u*3))%2 else "seatr2","seatw",.07) if u<.86 else "seatw"
    def up(i,u):   # diagonal stripes in the seats, like the banners
        k=(i*.5+u*14)%16; return mix("seatr" if k<6 else ("seatn" if k<12 else "seatw" if k<13.4 else "seatk"),"seatw",.05)
    tier(.02,.35,1.5,10.4,17,low)
    for i in range(N):
        q(i,.35,10.4,.37,10.4,"conc")
        for (w,za,zb) in ((.37,10.4,13.2),(.39,13.8,16.6)):   # two rings of suites
            if sth[i]: continue
            q(i,w,za,w,zb,"eblk2" if i%4==0 else ("warmin" if R.random()<.55 else "glassc")); q(i,w-.012,zb,w-.012,zb+.6,"ledr" if za<12 else "eblk"); q(i,w-.012,zb+.6,w+.03,zb+.6,"conc")
        if sth[i]: q(i,.37,10.4,.95,10.8,"concd" if i%3 else "conc")
    tier(.42,.9,17.4,33.5,25,up,sth)
    for i in range(N):
        if sth[i]!=sth[(i+1)%N]:   # the ends of the upper deck, by the open end
            j=i+1; f=[G.p(j,.37,10.4),G.p(j,.98,10.4),G.p(j,.98,34),G.p(j,.42,17.4)]; b.face(f,"conc"); b.face(f[::-1],"conc")
        if not sth[i]: q(i,.9,33.5,.9,35,"eblk2"); q(i,.9,34.9,1.0,34.9,"concd")
    # outside: five floors. The first three are behind glass, the top two are open balconies with food stands
    O=Polygon(np.stack(sup(SA,SB,2.35,np.linspace(0,2*np.pi,361)[:-1]),1)); FH=6.9; OUT=Polygon([(x,-y) for x,y in O.exterior.coords])   # helpers want y down
    cut=sbox(-49,60,49,140); rng=OUT.difference(OUT.buffer(-9)).difference(cut)
    for k in range(1,6): block(b,rng.buffer(.5),k*FH-.8,k*FH,"conc","concd")
    for i,(x,y,ux,uy) in enumerate(edge_pts(OUT.buffer(-1.0),2.1)):
        if cut.contains(Point(x,-y)): continue
        for k in range(3):
            z=k*FH; wall_at(b,x,y,ux,uy,2.2,z,z+FH-.8,"warmin" if (i*7+k*5)%11<4 else "glassc",0); wall_at(b,x,y,ux,uy,2.2,z+2.9,z+3.15,"conc",.08); wall_at(b,x-ux*1.05,y-uy*1.05,ux,uy,.22,z,z+FH-.8,"fwhite",.12)
    for i,(x,y,ux,uy) in enumerate(edge_pts(OUT.buffer(-6.4),2.6)):
        if cut.contains(Point(x,-y)): continue
        for k in (3,4):
            z=k*FH; c=("fwhite","warmin","fwhite","ered","warmin","fwhite","glassc","fwhite")[(i+k*3)%8]; wall_at(b,x,y,ux,uy,2.75,z,z+FH-.8,"concd",0); wall_at(b,x,y,ux,uy,2.2,z+.2,z+3.6,c,.1); wall_at(b,x,y,ux,uy,2.4,z+3.8,z+4.7,"ered" if (i+k)%3 else "eblk",.5)
    for i,(x,y,ux,uy) in enumerate(edge_pts(OUT.buffer(.3),2.4)):
        if cut.contains(Point(x,-y)): continue
        for k in (3,4): wall_at(b,x,y,ux,uy,2.45,k*FH,k*FH+1.1,"glasslt",0)
        wall_at(b,x,y,ux,uy,2.45,2*FH-.9,2*FH+.25,"ered",.35); [wall_at(b,x,y,ux,uy,2.45,k*FH-.28,k*FH-.02,"ledr",.3) for k in (1,3,4,5)]
    for i,(x,y,ux,uy) in enumerate(edge_pts(OUT.buffer(.4),7.7)):   # the tall red pillars
        if cut.buffer(3).contains(Point(x,-y)): continue
        ox,oy=uy,-ux; w=.62; b.prism([(x-ux*w-ox*.6,y-uy*w-oy*.6),(x-ux*w+ox*3,y-uy*w+oy*3),(x+ux*w+ox*3,y+uy*w+oy*3),(x+ux*w-ox*.6,y+uy*w-oy*.6)],0,38.4,"ered","ered"); wall_at(b,x,y,ux,uy,.36,.6,38,"ledr",3.1)
    # the roof: a ring of metal, open at the entrance end, with a bright line of lights around the inside
    x,y=sup(SA,SB,2.35,np.linspace(0,2*np.pi,361)); ln=LineString(np.stack([x,y],1)); K=288; pt=[ln.interpolate(i/K*ln.length) for i in range(K)]; nrm=[]
    for i in range(K): a,c=pt[i-2],pt[(i+2)%K]; ddx,ddy=c.x-a.x,c.y-a.y; l=math.hypot(ddx,ddy); nrm.append((ddy/l,-ddx/l))
    pr=lambda i,o,z:(pt[i%K].x+nrm[i%K][0]*o,pt[i%K].y+nrm[i%K][1]*o,z); op=[pt[i].y<0 and abs(pt[i].x)<49.5 for i in range(K)]; prof=[(4.2,38.6),(1,40.4),(-8,41.8),(-19,41.4),(-21.5,40.6)]
    for i in range(K):
        if op[i] or op[(i+1)%K]: continue
        for a,c in zip(prof,prof[1:]): b.face([pr(i,*a),pr(i+1,*a),pr(i+1,*c),pr(i,*c)],"silv",False)
        if i%4==0:   # ribs
            for a,c in zip(prof,prof[1:]):
                A,C_=pr(i,*a),pr(i,*c); n_=(-nrm[i][1]*.2,nrm[i][0]*.2); b.face([(A[0]-n_[0],A[1]-n_[1],A[2]+.3),(A[0]+n_[0],A[1]+n_[1],A[2]+.3),(C_[0]+n_[0],C_[1]+n_[1],C_[2]+.3),(C_[0]-n_[0],C_[1]-n_[1],C_[2]+.3)],"silvd")
        if i%12 in (5,6): b.face([pr(i,-11,42.0),pr(i+1,-11,42.0),pr(i+1,-17,41.9),pr(i,-17,41.9)],"glassc")
        b.face([pr(i,4.2,36.9),pr(i+1,4.2,36.9),pr(i+1,4.2,38.6),pr(i,4.2,38.6)],"silvd"); b.face([pr(i,4.25,37.2),pr(i+1,4.25,37.2),pr(i+1,4.25,37.7),pr(i,4.25,37.7)],"ledr")
        b.face([pr(i+1,-21.5,38.8),pr(i,-21.5,38.8),pr(i,-21.5,40.6),pr(i+1,-21.5,40.6)],"ledw2"); b.face([pr(i,-20.4,41.12),pr(i+1,-20.4,41.12),pr(i+1,-22,40.7),pr(i,-22,40.7)],"ledw2")
        b.face([pr(i+1,4.2,36.9),pr(i,4.2,36.9),pr(i,-21.5,38.8),pr(i+1,-21.5,38.8)],"silvd")
    # the small scoreboard at the closed end
    b.box(68,2,18.6,39.6,"eblk","eblk",cy=86.4); [b.box(1.2,5,16,39,"eblk","eblk",cx=s*28,cy=89) for s in (-1,1)]; b.box(68.6,2.2,39.4,40,"ledr","ledr",cy=86.4); b.box(68.6,2.2,18.4,18.9,"ledr","ledr",cy=86.4)
    # the big curved scoreboard around the open end. We see its back: a black wall that says ESPN STADIUM
    RR=150; cy=-98+RR; am=math.asin(50/RR); arc=lambda a,r,z:(r*math.sin(a),cy-r*math.cos(a),z); n=40; Z0,Z1=20,43
    for i in range(n):
        a0,a1=-am+2*am*i/n,-am+2*am*(i+1)/n; F_=lambda r,za,zb,m:b.face([arc(a0,r,za),arc(a1,r,za),arc(a1,r,zb),arc(a0,r,zb)],m); T_=lambda r1,r0,z,m:b.face([arc(a0,r1,z),arc(a1,r1,z),arc(a1,r0,z),arc(a0,r0,z)],m)
        F_(RR+2,Z0,Z1,"epanel" if i%5==0 else "eblk"); T_(RR+2,RR-1.6,Z1,"eblk2"); F_(RR+2.2,Z1-.1,Z1+.45,"ledr"); T_(RR+2.2,RR+1.6,Z1+.45,"ledr"); F_(RR+2.2,Z0,Z0+.5,"ledr"); b.face([arc(a1,RR-1.6,Z0),arc(a0,RR-1.6,Z0),arc(a0,RR-1.6,Z1),arc(a1,RR-1.6,Z1)],"ered")
    for s in (-1,1): b.box(1.2,5,14,43.4,"eblk2","ledr",cx=s*50,cy=-91)
    T="ESPN STADIUM"; wd={"E":.72,"S":.76,"P":.76,"N":.86,"T":.72,"A":.88,"D":.84,"I":.36,"U":.82,"M":1.04," ":.5}; h=10; u=-sum(wd[c] for c in T)/2
    for c in T:
        m=u+wd[c]/2; u+=wd[c]; a=m*h*.98/RR
        if c!=" ": X_,Y_,_=arc(a,RR+2.5,0); letter(c,SX+X_,-SY+Y_,29,h,a)
    # the entrance: pale towers, huge windows, red canopies over the doors
    y0=-131; b.box(98,34,0,24.5,"concd","deckt",cy=y0+18.5); [b.box(10,3.4,24.5,25.5,"eblk2","hedge",cx=cx,cy=-104.6) for cx in (-36,-12,12,36)]; [b.box(11,.3,24.5,25.6,"glasslt","glasslt",cx=cx,cy=-126) for cx in (-36.7,-17,17,36.7)]
    for i,cx in enumerate((-40,-31,-20,-6,6,20,31,40)): b.cyl(.09,24.5,27.2,"fwhite",cx=cx,cy=-115+(i%2)*4,n=5); [b.face([(cx+1.9*math.cos(a),-115+(i%2)*4+1.9*math.sin(a),26.8),(cx+1.9*math.cos(a+.785),-115+(i%2)*4+1.9*math.sin(a+.785),26.8),(cx,-115+(i%2)*4,27.6)],"ered" if k%2 else "fwhite") for k,a in enumerate([j*.785 for j in range(8)])]
    for cx,w,hh in ((-49,10,44),(-24.5,7,30),(24.5,7,30),(49,10,36),(-9.6,4.4,28),(9.6,4.4,28)):
        b.box(w,9,0,hh,"conc","roofk",cx=cx,cy=y0+3); b.rim(b.rect(w,9,cx,y0+3),hh,.6,.7,"eblk"); [b.box(w+.06,9.06,z,z+.16,"concd",cx=cx,cy=y0+3) for z in range(5,int(hh),5)]
        for s in (-1,1): b.box(.34,.34,.3,hh,"ledr","ledr",cx=cx+s*w/2,cy=y0-1.6)
    for cx,w in ((-36.7,14.6),(-17,8.4),(0,14.8),(17,8.4),(36.7,14.6)):   # windows between the towers
        yf=y0+1.2; b.box(w,1,5.6,24,"eblk","eblk",cx=cx,cy=yf+.5); nx=max(3,round(w/2.1)); st=w/nx
        for i in range(nx):
            for k in range(6): z=8.2+k*2.55; m=("warmin","glassc","warmin","fred","glassc")[(i*3+k*2+int(cx))%5] if k<5 else "glassc"; X=cx-w/2+(i+.5)*st; b.face([(X-st*.43,yf-.06,z),(X+st*.43,yf-.06,z),(X+st*.43,yf-.06,z+2.3),(X-st*.43,yf-.06,z+2.3)],m)
        b.face([(cx-w/2,yf-.1,.2),(cx+w/2,yf-.1,.2),(cx+w/2,yf-.1,5.4),(cx-w/2,yf-.1,5.4)],"warmin"); [b.box(.25,.3,0,5.5,"fwhite",cx=cx-w/2+i*st,cy=yf-.2) for i in range(nx+1)]
        b.prism([(cx-w/2+.2,yf-6.2),(cx+w/2-.2,yf-6.2),(cx+w/2-.2,yf),(cx-w/2+.2,yf)],6,6.8,"ered","ered"); b.box(w-.4,.3,5.9,6.9,"ledr","ledr",cx=cx,cy=yf-6.4)
    b.done("stadium"); flatsign("board",SX,SY-85.35,66,19.2,39.2,.55); flatsign("vert",SX-49,SY-y0+1.7,7.6,6,42,.12); flatsign("gate",SX,SY-y0+.1,15,24.6,28.4,.5)
    b=B(SX,SY)   # the two side gates, white frames around red
    for gx,gy in ((-SA*.93,-62),(SA*.93,-62),(88,42)):
        i=min(range(K),key=lambda j:(pt[j].x-gx)**2+(pt[j].y-gy)**2); x_,y_=pt[i].x,pt[i].y; ux,uy=nrm[i]; b.T=move(x_+ux*5,y_+uy*5,0,math.degrees(math.atan2(uy,ux))+90); b.box(24,8,0,10,"fwhite","fwhite"); b.box(17,8.4,0,7.2,"ered","ered"); b.face([(-8,-4.4,.2),(8,-4.4,.2),(8,-4.4,6.6),(-8,-4.4,6.6)],"warmin"); [b.box(.3,.4,0,6.8,"eblk",cx=x,cy=-4.4) for x in range(-8,9,2)]; b.box(20,5,7.6,8.6,"ered","ered",cy=-5.6); b.box(24.2,.3,9.4,9.9,"ledr","ledr",cy=-4.1); b.T=None
    b.done("side gates")
# ═════════ the hotel tower
def hotel():
    b=B(); R=random.Random(23); F=14; Z0=9.4; FH=3.3; ZT=Z0+F*FH+1.6; W=48
    def hf(u,d=0): a=(u-.5)*2*hm; return HX+(HR+d)*math.sin(a),-(HY-((HR+d)*math.cos(a)-HR*math.cos(hm)))
    n=48
    for i in range(n):
        u,v=i/n,(i+1)/n; A,C,D_,E=hf(u),hf(v),hf(v,HD),hf(u,HD)
        b.face([(*A,0),(*C,0),(*C,ZT),(*A,ZT)],"eblk"); b.face([(*D_,0),(*E,0),(*E,ZT),(*D_,ZT)],"epanel"); b.face([(*A,ZT),(*C,ZT),(*D_,ZT),(*E,ZT)],"roofk")
        for d0,d1 in ((-.3,.5),(HD-.5,HD+.3)): p=[hf(u,d0),hf(v,d0),hf(v,d1),hf(u,d1)]; b.face([(*q,ZT+1.2) for q in p],"ledr"); b.face([(*p[0],ZT-.1),(*p[1],ZT-.1),(*p[1],ZT+1.2),(*p[0],ZT+1.2)],"ledr"); b.face([(*p[2],ZT-.1),(*p[3],ZT-.1),(*p[3],ZT+1.2),(*p[2],ZT+1.2)],"eblk")
    for f in range(F):   # every window is a pair of tall panes; lights come on in little groups
        z=Z0+f*FH; m="wdk"
        for i in range(W):
            if R.random()<.72: c=R.random(); m="wcream" if c<.32 else "wtan" if c<.48 else "wdk" if c<.86 else "wblue"
            for h_ in (0,1): a,c=(i+.1+h_*.42)/W,(i+.48+h_*.42)/W; p,q=hf(a,-.12),hf(c,-.12); b.face([(*p,z+.35),(*q,z+.35),(*q,z+FH-.3),(*p,z+FH-.3)],m)
        p=[hf(i/12,-.2) for i in range(13)]; [b.face([(*x,z-.1),(*y,z-.1),(*y,z+.12),(*x,z+.12)],"eblk2") for x,y in zip(p,p[1:])]
    for k in range(1,6): p=hf(k/6,-.35); tube(b,[(*p,Z0-.4),(*p,ZT)],.2,"ledr",5)
    p=[hf(i/24,-.4) for i in range(25)]; [b.face([(*x,Z0-1),(*y,Z0-1),(*y,Z0-.45),(*x,Z0-.45)],"ledr") for x,y in zip(p,p[1:])]
    for i in range(60):   # the lobby, glass from end to end
        a,c=(i+.06)/60,(i+.94)/60; x,y=hf(a,-.1),hf(c,-.1); b.face([(*x,.3),(*y,.3),(*y,7.6),(*x,7.6)],("warmin","glassc","warmin","glasslt")[i%4]); q=hf(i/60,-.3); b.box(.3,.4,0,8,"fwhite",cx=q[0],cy=q[1])
    for i in range(30): u,v=i/30,(i+1)/30; p=[hf(u,-3.4),hf(v,-3.4),hf(v,0),hf(u,0)]; b.face([(*q,8.1) for q in p],"eblk2"); b.face([(*p[0],7.4),(*p[1],7.4),(*p[1],8.1),(*p[0],8.1)],"ered")
    # the giant slab at the left end, and the pylon at the right
    b.box(23,28,0,68,"eblk","roofk",cx=HX+85.5,cy=-936); b.box(17,16,68,72.5,"eblk2","roofk",cx=HX+85.5,cy=-932); b.rim(b.rect(23,28,HX+85.5,-936),68,.9,.9,"ledr"); [b.box(.5,.5,0,68,"ledr","ledr",cx=x,cy=-950.1) for x in (HX+74,HX+97)]
    b.box(13,29,0,61,"eblk","roofk",cx=HX-80.5,cy=-934.5); b.rim(b.rect(13,29,HX-80.5,-934.5),61,.8,.9,"ledr"); [b.box(13.3,.4,z,z+.4,"ledr","ledr",cx=HX-80.5,cy=-949.1) for z in range(5,60,5)]; [b.box(.45,.45,0,61,"ledr","ledr",cx=x,cy=-949.1) for x in (HX-87,HX-74)]
    # on the roof: the sign, machines, a row of skylights
    b.box(48,3,ZT-13,ZT+8,"eblk","eblk2",cx=HX+44,cy=-945.6); b.box(48.5,3.3,ZT+7.8,ZT+8.5,"ledr","ledr",cx=HX+44,cy=-945.6); [stick(b,(HX+44+s*18,-944,ZT+5),(HX+44+s*18,-934,ZT),.3,"eblk2") for s in (-1,1)]
    for i in range(9): u=.64-i*.066; x,y=hf(u,10); b.box(7,5.4,ZT,ZT+(2.6 if i%3==1 else .7),"eblk2","silv" if i%3==1 else "glassb",cx=x,cy=y); (b.ac(x,y,ZT+2.6,4,3.4,1.1) if i%3==1 else None)
    for i in range(11): u=.06+i*.085; x,y=hf(u,17.4); b.ac(x,y,ZT,3,2.4,1.5)
    # the red folded canopy on its V legs
    cx,cz=HX,10.6; X0,X1=cx-36,cx+36; Yb,Yf=-946,-977; fold=[(X0,Yb,cz+1),(cx-19,Yb,cz+3.2),(cx,Yb,cz+1.4),(cx+19,Yb,cz+3.2),(X1,Yb,cz+1)]; fr=[(X0+7,Yf+9,cz+1.8),(cx-17,Yf+3,cz-.4),(cx,Yf,cz+3.4),(cx+17,Yf+3,cz-.4),(X1-7,Yf+9,cz+1.8)]
    for i in range(4):
        A,C,D_,E=fr[i],fr[i+1],fold[i+1],fold[i]
        for tri,m in (((A,C,D_),("ered","ereddk","fcor","ered")[i]),((A,D_,E),("fcor","ered","ereddk","fcor")[i])): b.face(tri,m); b.face([(p[0],p[1],p[2]-1) for p in tri][::-1],"ereddk")
        b.face([(A[0],A[1],A[2]-1.2),(C[0],C[1],C[2]-1.2),C,A],"ered"); tube(b,[(A[0],A[1]-.1,A[2]+.1),(C[0],C[1]-.1,C[2]+.1)],.24,"ledr",5)
    for i in range(1,4): A,C=fold[i],fr[i]; tube(b,[(A[0],A[1],A[2]+.15),(C[0],C[1],C[2]+.15)],.2,"ledr",5)
    for x in (cx-25,cx-10,cx+10,cx+25):
        for s in (-1,1): stick(b,(x,-970 if abs(x-cx)>12 else -973,0),(x+s*5,-967.5,cz),.75,"ered",6)
    b.box(38.6,.8,cz-.3,cz+3.4,"ered","ered",cx=cx,cy=Yf-.45); b.done("hotel"); flatsign("tall",HX+85.5,950.35,21.6,6,66.6,.3); flatsign("roof",HX+44,947.3,47,ZT-12.4,ZT+7.4,.45); flatsign("play",cx,-Yf+.9,38,cz-.2,cz+3.3,.35)
    for u,k in ((.13,5),(.20,4),(.33,3),(.40,2),(.51,1),(.58,0)):
        a,c=hf(u-.028,-.6),hf(u+.028,-.6); z0,z1=Z0+2,Z0+21.5; decal(f"p{k}",[(*a,z0),(*c,z0),(*c,z1),(*a,z1)],.3)
def garage():
    """the stadium garage: low and wide, curved to follow the stadium, with the same red blades. Returns places for cars on the roof"""
    b=B(); H=3.2; T=NLEV*H; top=[]; cc=lambda o:LineString(STAD.buffer(o).exterior.coords)
    for f in range(NLEV): block(b,GARE.buffer(-1.3),f*H,f*H+2.5,"dark","dark"); block(b,GARE.buffer(.35),f*H+2.45,f*H+3.2,"conc","concd")
    block(b,GARE.buffer(.35).difference(GARE.buffer(-.4)),T,T+1.05,"eblk","eblk2"); block(b,GARE.buffer(.55).difference(GARE.buffer(.1)),T+1.0,T+1.3,"ledr","ledr")
    for i,(x,y,ux,uy) in enumerate(edge_pts(GARE.buffer(.4),3.4)):   # blades all the way around, and dark panels between some of them
        ox,oy=uy,-ux; w=.26; h=T+(1.9 if i%3 else 3.1); b.prism([(x-ux*w-ox*.4,y-uy*w-oy*.4),(x-ux*w+ox*1.5,y-uy*w+oy*1.5),(x+ux*w+ox*1.5,y+uy*w+oy*1.5),(x+ux*w-ox*.4,y+uy*w-oy*.4)],0,h,"ered","ered"); wall_at(b,x,y,ux,uy,.16,.4,h-.3,"ledr",1.56)
        for f in range(NLEV): wall_at(b,x+ux*1.7,y+uy*1.7,ux,uy,2.7,f*H+.0,f*H+1.05,"epanel" if (i*5+f*3)%4 else "eblk2",.5)
    in_=GARE.buffer(-5.5); mid=cc(55).intersection(GARE.buffer(-9)); hd=mid.buffer(1.7)   # a garden down the middle of the roof
    block(b,hd,T,T+.9,"conc","hedge")
    for o in (40.5,69.5):   # shades with solar panels, in two rows
        l=cc(o).intersection(in_); l=max(l.geoms,key=lambda z:z.length) if hasattr(l,"geoms") else l; n=int(l.length/17); s_=l.length/n
        for i in range(n):
            q=LineString([l.interpolate(i*s_+1.2+k*(s_-2.4)/5).coords[0] for k in range(6)]); sh=q.buffer(5.2,cap_style=2); block(b,sh,T+3.3,T+3.6,"eblk","pvn"); block(b,sh.buffer(.25).difference(sh.buffer(-.25)),T+3.25,T+3.75,"ered","ered")
            for k in (1,3,5,7,9): p,u=l.interpolate(i*s_+1.2+k*(s_-2.4)/10),l.interpolate(i*s_+1.4+k*(s_-2.4)/10); d=math.hypot(u.x-p.x,u.y-p.y); n_=(-(u.y-p.y)/d,(u.x-p.x)/d); b.face([(p.x+n_[0]*4.8-n_[1]*.12,-p.y-n_[1]*4.8-n_[0]*.12,T+3.66),(p.x+n_[0]*4.8+n_[1]*.12,-p.y-n_[1]*4.8+n_[0]*.12,T+3.66),(p.x-n_[0]*4.8+n_[1]*.12,-p.y+n_[1]*4.8+n_[0]*.12,T+3.66),(p.x-n_[0]*4.8-n_[1]*.12,-p.y+n_[1]*4.8-n_[0]*.12,T+3.66)],"fwhite")
    for o in (49.6,60.4):
        l=cc(o).intersection(in_); l=max(l.geoms,key=lambda z:z.length) if hasattr(l,"geoms") else l
        for t in np.arange(3,l.length-3,2.95): p,u=l.interpolate(t),l.interpolate(t+.3); top.append((p.x,p.y,math.atan2(-(u.y-p.y),u.x-p.x)))
    x0,y0,x1,y1=GARE.bounds
    for x,y in ((x1-6,y1-6),(SX+112,SY-46)): b.box(6,6,0,T+4.6,"glassc","eblk",cx=x,cy=-y); b.box(6.6,6.6,T+4.4,T+5,"ered","ered",cx=x,cy=-y); [b.box(6.2,6.2,z,z+.3,"fwhite","fwhite",cx=x,cy=-y) for z in np.arange(3.2,T+4,3.2)]
    b.done("garage"); w=x1-6-(SX+SA+31); flatsign("garage",SX+SA+31+w/2-3,y1+2.3,26,6.4,12.6,.5); flatsign("p1",SX+SA+31+w-6.6,y1+2.3,5.4,1.4,12.6,.3)
    return top,T,mid
def link(p,q,w=7,z=4.4):
    """a covered walk from the garage to the gate"""
    b=B(); l=LineString([p,q]); block(b,l.buffer(w/2,cap_style=2),z,z+.6,"ered","fred"); block(b,l.buffer(w/2+.15,cap_style=2).difference(l.buffer(w/2-.25,cap_style=2)),z+.1,z+.75,"ledr","ledr"); dx,dy=(q[0]-p[0])/l.length,(q[1]-p[1])/l.length
    for t in np.arange(2,l.length,6): c=l.interpolate(t); [b.cyl(.2,0,z,"fwhite",cx=c.x-dy*s*(w/2-.5),cy=-(c.y+dx*s*(w/2-.5)),n=7) for s in (-1,1)]
    b.done("link")
def trophy(x,y):
    """the trophy fountain: a gold football on a black stand, in a round pool"""
    b=B(); b.cyl(9.4,0,1,"conc","fwhite",cx=x,cy=-y,n=48); b.cyl(8.5,1,1.05,"pool","pool",cx=x,cy=-y,n=48); ring(b,x,-y,1.02,9.4,.2,"ledr",n=48,m=5); b.cyl(3.6,1,2,"eblk","eblk2",cx=x,cy=-y,n=32); b.cyl(2.5,2,3.4,"eblk","gold",cx=x,cy=-y,n=32); b.cyl(1.3,3.4,8.2,"gold","gold",cx=x,cy=-y,n=24,r1=.55); ring(b,x,-y,3.4,2.5,.16,"gold",n=32,m=5)
    b.T=move(x,-y,10.6,28,-24); ball(b,0,0,0,4.3,2.5,2.5,"gold",26,16); [ring(b,s*2.5,0,0,2.06,.13,"fwhite","x",24,5) for s in (-1,1)]; b.box(2.6,.18,2.46,2.62,"fwhite","fwhite"); [b.box(.16,.9,2.4,2.66,"fwhite","fwhite",cx=u) for u in (-1,-.5,0,.5,1)]; b.T=None
    for i in range(18): a=i*.349; tube(b,[(x+(7.8-3.6*k/6)*math.cos(a),-y+(7.8-3.6*k/6)*math.sin(a),1.1+3.2*math.sin(k/6*3.1416)) for k in range(7)],.14,"sprayw",4,False)
    b.done("trophy")
def globe(x,y,r=8.5):
    """the glowing red globe fountain"""
    b=B(); b.cyl(12,0,1.2,"conc","fwhite",cx=x,cy=-y,n=44); b.cyl(11.2,1.2,1.25,"pool","pool",cx=x,cy=-y,n=44); b.cyl(5.4,1.2,2.6,"eblk","eblk2",cx=x,cy=-y,n=28); ring(b,x,-y,2.65,5.4,.22,"ledr",n=36,m=5); z=r+3.4
    for a in range(0,180,30): b.T=move(x,-y,z,a,0,0); ring(b,0,0,0,r,.34,"ledr","y",40,6); b.T=None
    for k in (-.62,-.3,0,.3,.62): ring(b,x,-y,z+r*k,r*math.sqrt(1-k*k),.3 if k else .5,"ledr" if k else "ered",n=40,m=6)
    for i in range(20): a=i*.314; tube(b,[(x+(10.6-4.4*k/6)*math.cos(a),-y+(10.6-4.4*k/6)*math.sin(a),1.4+3*math.sin(k/6*3.1416)) for k in range(7)],.13,"sprayw",4,False)
    b.done("globe")
