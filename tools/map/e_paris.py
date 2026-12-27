# ═════════ 1940s Paris: one long connected street, like the screenshot. Blue-gray zinc roofs, chimney rows, red awnings
PR_=random.Random(31); PQ=[]
def sub(l,a,b_,n=24): return LineString([l.interpolate(a+(b_-a)*i/n) for i in range(n+1)])
Lp=PS.length; north=off(PS,-PHW); south=off(PS,PHW)
if north.centroid.y>south.centroid.y: north,south=south,north
def order(l): return l if l.coords[0][0]>l.coords[-1][0] else LineString(list(l.coords)[::-1])   # both start at the main walkway
north,south=order(north),order(south)
def away(l,cx,cy):   # which side of the line is away from a point
    m=l.interpolate(.5,normalized=True); q=l.interpolate(.52,normalized=True); dx,dy=q.x-m.x,q.y-m.y; s=(m.x-dy*4-cx)**2+(m.y+dx*4-cy)**2-((m.x+dy*4-cx)**2+(m.y-dx*4-cy)**2); return -1 if s>0 else 1
def rowp(l,depth,refx,refy,flip=1,**k):
    b=B(); s=away(l,refx,refy)*flip; r=paris(b,l,depth,s,PR_,**k); b.done("paris"); PQ.extend(r); solid.extend(r); return r
proj=lambda l,x,y:l.project(Point(x,y))
# north side of the street
s0=proj(north,644,352); s1=proj(north,588,340); rowp(sub(north,s0,s1),14.5,620,365,h=(11.5,13.5),uw=(8.6,11.5))
s0=proj(north,540,325); s1=proj(north,519,318.5); rowp(sub(north,s0,s1),13.5,530,340,h=(12,14),uw=(9,12),ends=(True,True))
# along the main walkway and the bend toward Great North
wl=sc((647.2,345),(647.0,330),(645.2,317)); rowp(wl,12.5,662,330,h=(12.5,14.5),uw=(8.5,11))
wn=sc((636.5,308.8),(620,303.6),(604,296.6),(594.5,290.5)); rowp(wn,11.5,622,290,h=(10.5,12.5),uw=(8,10.5))
rowp(sc((594,304),(589.5,318),(588,328)),8.5,580,316,h=(9.5,11),uw=(8,10),shops=False)
# behind the circus and around the tower
rowp(LineString([(EIF[0]+27.5*math.cos(math.radians(a)),EIF[1]+21.5*math.sin(math.radians(a))) for a in np.linspace(186,318,30)]),12.5,EIF[0],EIF[1],h=(12.5,15),uw=(9,12.5))
# south side of the street, a floor lower so you can look down the street
s0=proj(south,649,371); s1=proj(south,517,338); rowp(sub(south,s0,s1),14.5,580,340,h=(8.6,9.8),uw=(8.8,12.5),floors=1,mh=4.0)
# ── Flyin' Through Europe: a grand glass-roofed hall behind the street, with three theaters inside
x0,y0,x1,y1=FLY.bounds; w,d=x1-x0,y1-y0; cx,cy=(x0+x1)/2,(y0+y1)/2; b=B(cx,cy); H=13.4; r=b.rect(w,d); b.prism(r,0,1.1,"marbled","marbled"); b.prism(r,1.1,H,"par0","zincd"); corn(b,r,H-1.2,1.4,1.1,"parw"); balus(b,b.rect(w-.4,d-.4),H+.3,1.4,"parw",1.1); corn(b,r,5.4,.5,.35,"parw")
n=15
for j in range(n):
    x=-w/2+w/n*(j+.5); 
    if abs(j-7)<=1: continue
    win(b,x,-d/2,1.6,1.9,3.2,"glassd","parw",0); wd_=2.1; A=[(x-wd_/2,6.4)]+[(x-wd_/2*math.cos(t),9.6+wd_/2*math.sin(t)) for t in np.linspace(0,math.pi,11)]+[(x+wd_/2,6.4)]; b.face([(u+(.28 if u>x else -.28)*0,-d/2-.06,z) for u,z in [(x+(u-x)*1.28,9.6+(z-9.6)*1.28 if z>9.6 else z) for u,z in A]][::-1],"parw"); b.face([(u,-d/2-.12,z) for u,z in A][::-1],"winlit" if j%3==1 else "whglass"); b.cyl(.42,5.9,H-1.2,"parw",cx=x-w/n/2,cy=-d/2-.35,n=10); b.box(1.2,.9,5.4,5.9,"parw","parw",cx=x-w/n/2,cy=-d/2-.35)
b.wins(r,1.6,5,1,4.2,"glassd","parw",.46,.8,only=(1,2,3)); b.wins(r,6.4,H-1.6,1,4.2,"whglass","parw",.46,.8,only=(1,2,3))
# glass vaults that cross under a dome, all iron ribs
def gvault(b,L,W,z,h,axis,cx=0,cy=0):
    vault(b,*((L,W) if axis=="x" else (W,L)),z,h,"glassv","glassv2",cx=cx,cy=cy,axis=axis,n=18,over=.25); a=W/2+.35
    for k in range(int(L/3.2)+1):
        u=-L/2+L*k/int(L/3.2); P2=[(-a*math.cos(t),z+.12+(h+.1)*math.sin(t)) for t in np.linspace(0,math.pi,17)]; tube(b,[((cx+u,cy+v,zz) if axis=="x" else (cx+v,cy+u,zz)) for v,zz in P2],.17,"zincf",5,False)
    for t in np.linspace(.35,math.pi-.35,7): v,zz=-a*math.cos(t),z+.12+(h+.1)*math.sin(t); tube(b,[((cx-L/2,cy+v,zz),(cx+L/2,cy+v,zz)) if axis=="x" else ((cx+v,cy-L/2,zz),(cx+v,cy+L/2,zz))][0],.11,"zincf",4,False)
zb=H+1.6; b.prism(b.rect(w-9,18.5),H,zb,"parw","zincd"); b.prism(b.rect(18.5,d-7),H,zb,"parw","zincd"); gvault(b,w-10,17,zb,7.2,"x"); gvault(b,d-8,17,zb,7.2,"y")
b.cyl(11.6,H,zb+6.4,"parw","zincf",n=48); b.wins(b.circ(11.6,28),zb+2.4,zb+5.8,1,2.6,"winlit","parw",.6,.85); b.cyl(12.2,zb+6.2,zb+7.0,"parw","parw",n=48); b.dome(11.2,zb+7,8.4,"glassv",n=48,k=10)
for i in range(16): a=6.28318*i/16; tube(b,[(11.35*math.cos(t)*math.cos(a),11.35*math.cos(t)*math.sin(a),zb+7+8.55*math.sin(t)) for t in np.linspace(0,1.42,10)],.2,"zincf",5,False)
[ring(b,0,0,zb+7+8.5*math.sin(t),11.35*math.cos(t),.13,"zincf",n=44,m=4) for t in (.4,.8,1.15)]; b.cyl(1.8,zb+15,zb+16.4,"parw","zincf",n=16); b.dome(1.7,zb+16.4,1.3,"gold2",n=16,k=4); b.cyl(.1,zb+17.6,zb+20.6,"gold2",n=5)
for sx in (-1,1):
    for sy in (-1,1): x,y=sx*(w/2-8.5),sy*(d/2-7); b.box(13,10,H,H+2.6,"parw","zincd",cx=x,cy=y); b.hip(13,10,H+2.6,2.3,"zinc1",cx=x,cy=y,o=.4,flat=.3); [chim(b,x+sx*4,y+q,H+2.8,3.4,2.4,"pary",3) for q in (-2.6,2.6)]
# the entrance with the three flying birds from the poster
b.box(13,3.4,0,1.0,"marbled","marble",cy=-d/2-1.7); steps(b,12,2.2,1.0,4,"marble",0,-d/2-3.4); b.box(13.4,3.0,H-1.2,H+3.8,"parw","zincf",cy=-d/2+.1); A=[(-4.6,1)]+[(-4.6*math.cos(t),7+4.6*math.sin(t)) for t in np.linspace(0,math.pi,19)]+[(4.6,1)]; b.face([(u*1.1,-d/2-1.46,(z if z<=7 else 7+(z-7)*1.1)) for u,z in A][::-1],"parw"); b.face([(u,-d/2-1.52,z) for u,z in A][::-1],"winlit"); b.box(13,1.5,1,H-1.2,"parw","parw",cy=-d/2-.7); [b.box(.16,.1,1,11.2,"iron2","iron2",cx=k*1.5,cy=-d/2-1.6) for k in (-2,-1,0,1,2)]; b.box(9,.12,6.8,7.1,"iron2","iron2",cy=-d/2-1.6); [(col(b,s*5.7,-d/2-2.4,1,H-1.4,.62,"parw",12)) for s in (-1,1)]
def bird(x,y,z,s,yaw,m1,m2,roll=0):   # a great bird with spread wings and its rider
    b.T=move(x,y,z,yaw,8,roll,s); tube(b,[(-2.6,0,-.3),(-1.4,0,0),(0,0,.25),(1.1,0,.55),(1.7,0,.95),(2.1,0,1.1)],[.1,.5,.72,.5,.34,.3],m1,10); tube(b,[(2.2,0,1.1),(2.85,0,.95)],[.2,.02],"gold2",6); [ball(b,2.25,k*.25,1.2,.07,.07,.07,"sblk",5,4) for k in (-1,1)]
    for k in (-1,1):
        for i in range(9): t=i/8; a=math.radians(100-66*t); L=4.7-3.0*t; bx_=(.9-.7*t,k*(4.4-4.1*t),1.1-.6*t); tip=(bx_[0]-L*math.cos(a)+(.5 if i<2 else 0),bx_[1]+k*L*math.sin(a)*.8,1.5-.9*t); n_=.75; q=[(bx_[0]+.3,bx_[1],bx_[2]),(tip[0]+n_*.6,tip[1],tip[2]),(tip[0]-n_*.4,tip[1]-k*.2,tip[2]-.05),(bx_[0]-.4,bx_[1],bx_[2]-.08)]; b.face(q,m1 if i%2 else m2); b.face(q[::-1],m1 if i%2 else m2)
    [ (lambda q:(b.face(q,m2),b.face(q[::-1],m2)))([(-2.4,j*.15,-.25),(-4.6,j*.7+.3,-.7),(-4.8,j*.7-.3,-.75)]) for j in (-1,0,1)]; b.box(.4,.4,.75,1.45,"sblk","sblk",cx=-.1); ball(b,-.02,0,1.72,.22,.22,.25,"peach",7,5); b.T=None
bird(0,-d/2-2.8,H+7.6,1.3,-90,"fl4","fl2",0); bird(-9.6,-d/2-.6,H+6.6,.95,-70,"ocean","sprayw",12); bird(9.6,-d/2-.6,H+6.6,.95,-110,"sgld","fl6",-12); [stick(b,(x,-d/2-(1.6 if x==0 else .2),H+2.5),(x,-d/2-(2.4 if x==0 else .6),z),.14,"gold2",6) for x,z in ((0,H+8),(-9.6,H+6.4),(9.6,H+6.4))]
b.done("flyin"); letter("FLYIN' THROUGH EUROPE",cx,-y1-1.5,H+.4,1.5,0,"sred",d=.2); solid.append(FLY.buffer(1.5)); solid.append(sbox(cx-7,y1,cx+7,y1+6)); PQ.append(FLY)
# ── the tower: four curved iron legs, three platforms, all lattice
tx,ty=EIF; b=B(tx,ty-1); HT=66.; wt=lambda z:1.15+12.4*math.exp(-z/16.5)
def tw(z): return wt(z)
lev=[0]+list(np.linspace(3.2,HT-6,25))
for sx in (-1,1):
    for sy in (-1,1):
        for z0,z1 in zip(lev,lev[1:]):
            def leg(z): o=tw(z); t=max(.55,min(o*.42,.55+3.8*math.exp(-z/18))); return o,max(0,o-2*t) if z<26 else -o
            (o0,i0),(o1,i1)=leg(z0),leg(z1); rr=.24 if z0<26 else .19
            if z0<26:
                c0=[(sx*o0,sy*o0),(sx*i0,sy*o0),(sx*i0,sy*i0),(sx*o0,sy*i0)]; c1=[(sx*o1,sy*o1),(sx*i1,sy*o1),(sx*i1,sy*i1),(sx*o1,sy*i1)]
                for k in range(4): j=(k+1)%4; stick(b,(*c0[k],z0),(*c1[k],z1),rr+.06,"eif",4); stick(b,(*c0[k],z0),(*c1[j],z1),rr*.55,"eifl",3); stick(b,(*c0[j],z0),(*c1[k],z1),rr*.55,"eifl",3); stick(b,(*c1[k],z1),(*c1[j],z1),rr*.6,"eif",3)
            else:
                stick(b,(sx*o0,sy*o0,z0),(sx*o1,sy*o1,z1),rr+.05,"eif",4)
                if sx>0: stick(b,(-o0,sy*o0,z0),(o1,sy*o1,z1),rr*.6,"eifl",3); stick(b,(o0,sy*o0,z0),(-o1,sy*o1,z1),rr*.6,"eifl",3); stick(b,(-o1,sy*o1,z1),(o1,sy*o1,z1),rr*.6,"eif",3)
                if sy>0: stick(b,(sx*o0,-o0,z0),(sx*o1,o1,z1),rr*.6,"eifl",3); stick(b,(sx*o0,o0,z0),(sx*o1,-o1,z1),rr*.6,"eifl",3); stick(b,(sx*o1,-o1,z1),(sx*o1,o1,z1),rr*.6,"eif",3)
        b.box(6.6,6.6,-.1,1.4,"marbled","marble",cx=sx*(tw(0)-3.3),cy=sy*(tw(0)-3.3))
for z,e,h in ((13.2,1.5,1.5),(27,1.0,1.2),(HT-6,1.3,1.4)):
    o=tw(z)+e; q=b.rect(2*o,2*o); b.prism(q,z,z+h,"eifl","eif"); b.rim(q,z+h,.35,.9,"eif")
    if z<30: n=int(2*o/1.5); [b.box(.9,.12,z+.25,z+h-.2,"eif","eif",cx=-o+2*o*(k+.5)/n,cy=s*(o+.04)) for k in range(n) for s in (-1,1)]
o=tw(13.2)-1.2; b.box(2*o,2*o,14.7,17.6,"glassd","zincf"); b.rim(b.rect(2*o,2*o),17.6,.4,.5,"eif"); o=tw(27)-.8; b.box(2*o,2*o,28.2,30.2,"glassd","zincf")
for s in (-1,1):   # the big arches between the legs
    for ax in (0,1):
        o=tw(5); A=[(-t_*(tw(0)-6.2),2.2+9.2*math.sqrt(max(0,1-t_*t_))) for t_ in np.linspace(-1,1,23)]
        for k_,rr in ((0,.34),(1.1,.2)): tube(b,[((u,s*(tw(z)-.1),z+k_) if ax==0 else (s*(tw(z)-.1),u,z+k_)) for u,z in A],rr,"eif",5,False)
        for (u,z) in A[1:-1]: p=(u,s*(tw(z)-.1),z) if ax==0 else (s*(tw(z)-.1),u,z); q=(u,s*(tw(z)-.1),z+1.1) if ax==0 else (s*(tw(z)-.1),u,z+1.1); stick(b,p,q,.09,"eifl",3)
z=HT-6; b.cyl(1.5,z+1.4,z+3.6,"glassd","eifl",n=10); b.dome(1.5,z+3.6,1.1,"eif",n=10,k=4); b.cyl(.35,z+4.6,z+8,"eif","eif",n=6,r1=.2); b.cyl(.1,z+8,z+12,"eif",n=5); ball(b,0,0,z+4.9,.6,.6,.35,"bulbs",8,5); b.done("tower"); solid.append(sbox(tx-14,ty-14,tx+14,ty+13))
# La Tour Brasserie, tucked under the arches in front
b=B(tx,ty+7.6); w,d=17,8; r=b.rect(w,d); b.prism(r,0,5.2,"par1","zincd"); b.box(w,.5,.2,4.2,"sgrn","sgrn",cy=-d/2-.1); [b.box(1.9,.1,.8,3.4,"winlit","winlit",cx=-w/2+w/7*(j+.5),cy=-d/2-.4) for j in range(7)]; corn(b,r,4.8,.7,.6,"parw"); b.awning((-w/2+.4,-d/2-.4),(w/2-.4,-d/2-.4),4.1,2.4,1.0,"aw0","sgld"); q=b.rect(w-3.4,d-3); [b.face([(*r[i],5.5),(*r[(i+1)%4],5.5),(*q[(i+1)%4],8.6),(*q[i],8.6)],"zinc0") for i in range(4)]; b.face([(*p,8.6) for p in q],"zinc2"); b.rim(q,8.6,.3,.7,"iron2"); [(b.box(1.6,2,5.9,8.0,"parw","zincf",cx=-w/2+w/5*(j+.5),cy=-d/2+1.5),win(b,-w/2+w/5*(j+.5),-d/2+.5,6.1,1,1.6,"winlit","parw",0,False,None,False)) for j in range(5)]; b.box(8.4,.3,5.3,6.6,"sgrn","sgrn",cy=-d/2-.5); b.done("brasserie"); letter("LA TOUR BRASSERIE",tx,-(ty+7.6+d/2+.75),5.5,.82,0,"sgld",d=.15); solid.append(sbox(tx-9,ty+3,tx+9,ty+12.4))
# ── Le Cirque Fantastique: the red tent with gold ropes, lights and flags
tx,ty,tr=CIR; b=B(tx,ty); N=48; prof=[(tr+1.3,6.2),(tr*.80,9.0),(tr*.56,12.2),(tr*.36,15.8),(5.4,18.6)]
b.cyl(tr,0,1.1,"marbled","marbled",n=N)
for i in range(N):
    a0,a1=6.28318*i/N,6.28318*(i+1)/N; g_=lambda r_,a,z:(r_*math.cos(a),r_*math.sin(a),z); m_="tent" if (i//2)%2 else "tent2"; rr=tr-.3*(i%2); b.face([g_(tr,a0,1.1),g_(tr,a1,1.1),g_(tr,a1,6.6),g_(tr,a0,6.6)],m_)
    for (r0,z0),(r1,z1) in zip(prof,prof[1:]): b.face([g_(r0,a0,z0),g_(r0,a1,z0),g_(r1,a1,z1),g_(r1,a0,z1)],m_)
    am=(a0+a1)/2; b.face([g_(tr+1.35,a0,6.2),g_(tr+1.35,am,4.9),g_(tr+1.35,a1,6.2)],"tentg"); b.face([g_(tr+1.35,a1,6.2),g_(tr+1.35,am,4.9),g_(tr+1.35,a0,6.2)],"tentg")
ring(b,0,0,6.25,tr+1.35,.26,"tentg",n=N,m=6); ring(b,0,0,18.6,5.4,.3,"tentg",n=28,m=6); b.cyl(5.2,18.4,21.4,"tentg","tent",n=24); b.wins(b.circ(5.2,16),18.9,21.1,1,1.9,"winlit",None,.6,.8)
for i in range(24): a0,a1=6.28318*i/24,6.28318*(i+1)/24; b.face([(6.1*math.cos(a0),6.1*math.sin(a0),21.2),(6.1*math.cos(a1),6.1*math.sin(a1),21.2),(1.2*math.cos(a1),1.2*math.sin(a1),25.6),(1.2*math.cos(a0),1.2*math.sin(a0),25.6)],"tentg" if i%2 else "tent")
ring(b,0,0,21.2,6.1,.2,"tentg",n=24,m=5); b.cyl(1.2,25.5,26.4,"tentg","tentg",n=12); ball(b,0,0,27.4,.9,.9,1.0,"gold2",12,8); b.cyl(.09,28.2,32,"gold2",n=5); b.face([(0,0,32),(3.4,-.4,31.3),(0,0,30.4)],"tent"); b.face([(0,0,30.4),(3.4,-.4,31.3),(0,0,32)],"tent")
for i in range(12):   # gold ropes with lights, and a pennant on each pole around the edge
    a=6.28318*(i+.5)/12; tube(b,[(r_*1.005*math.cos(a),r_*1.005*math.sin(a),z+.14) for r_,z in prof],.13,"tentg",5,False); [ball(b,(r0+(r1-r0)*t)*math.cos(a),(r0+(r1-r0)*t)*math.sin(a),z0+(z1-z0)*t+.35,.18,.18,.18,"bulbs",5,4) for (r0,z0),(r1,z1) in zip(prof,prof[1:]) for t in (.2,.7)]; x,y=(tr+1.4)*math.cos(a),(tr+1.4)*math.sin(a); b.cyl(.13,0,9.4,"tentg",cx=x,cy=y,n=6); m_=("fl6","fl4","fl3")[i%3]; b.face([(x,y,9.4),(x+1.9,y-.2,9.0),(x,y,8.5)],m_); b.face([(x,y,8.5),(x+1.9,y-.2,9.0),(x,y,9.4)],m_)
b.done("tent"); solid.append(Point(tx,ty).buffer(tr+1.5))
p=PS.interpolate(PS.project(Point(566,343))); b=B(565.5,325.6,-14); b.box(16,7,0,7.4,"tent2","tent2"); [b.box(.7,.6,.6,8.4,"tentg","tentg",cx=x,cy=-3.6) for x in (-7.8,-3.4,3.4,7.8)]; b.box(17,1.2,7.0,8.6,"tentg","tentg",cy=-3.5); b.face([(-8.6,-4.15,8.6),(8.6,-4.15,8.6),(6.4,-4.15,11.2),(0,-4.15,13.2),(-6.4,-4.15,11.2)],"tent"); b.face([(-8.6,-3.5,8.6),(-6.4,-3.5,11.2),(0,-3.5,13.2),(6.4,-3.5,11.2),(8.6,-3.5,8.6)],"tent2"); [b.box(2.9,.1,.4,4.8,"winlit","winlit",cx=x,cy=-3.55) for x in (-5.6,0,5.6)]; b.awning((-8,-3.7),(8,-3.7),6.8,2.6,1.4,"tent","aw1"); [ball(b,-8.4+k*.84,-4.3,8.75,.2,.2,.2,"bulbs",5,4) for k in range(21)]; ring(b,0,-4.2,12.0,.9,.14,"gold2",axis="y",n=18,m=5); b.prism(b.rect(17.6,7.6),7.4,7.9,"tentg","tent"); b.done("marquee")
import math as _m
t14=_m.radians(-14); mx_,my_=565.5+(-(4.4))*_m.sin(-t14),325.6+4.4*_m.cos(t14); letter("LE CIRQUE FANTASTIQUE",mx_-.0,-my_,9.0,1.25,-14,"bulbs",d=.16); solid.append(aff.rotate(sbox(557,321,574,330),14,origin=(565.5,325.6)))
# ── the street itself: red tent kiosk, poster columns, metro arch, newsstand, flower cart, old cars, a bandstand by the tower
b=B()
def kiosk(x,y,r=2.4,m="aw0",m2="tent"):
    b.cyl(r*.8,0,2.6,"sgrn","sgrn",cx=x,cy=-y,n=8); b.wins(b.circ(r*.8,8,x,-y),.9,2.4,1,1,"winlit","sgld",.7,.8); [b.face([(x+r*1.45*math.cos(a),-y+r*1.45*math.sin(a),2.6),(x+r*1.45*math.cos(a+.785),-y+r*1.45*math.sin(a+.785),2.6),(x,-y,4.9)],m if i%2 else m2) for i,a in enumerate(np.arange(.39,6.4,.7854))]; ball(b,x,-y,5.1,.25,.25,.3,"gold2",6,5); solid.append(Point(x,y).buffer(r*1.3))
kiosk(523,331.5,2.9); kiosk(612,356.5,1.9,"aw0","aw1"); kiosk(476,331,1.8,"aw2","aw1"); kiosk(652,376,1.9,"aw0","aw1") if False else None
def morris(x,y): b.cyl(.85,0,.6,"sgrn",cx=x,cy=-y,n=14); b.cyl(.72,.6,3.2,"scrm",cx=x,cy=-y,n=14); [b.face([(x+.74*math.cos(a),-y+.74*math.sin(a),z),(x+.74*math.cos(a+.75),-y+.74*math.sin(a+.75),z),(x+.74*math.cos(a+.75),-y+.74*math.sin(a+.75),z+1.7),(x+.74*math.cos(a),-y+.74*math.sin(a),z+1.7)],m_) for a,z,m_ in ((3.9,1.0,"fl4"),(4.75,1.1,"fl6"),(5.6,1.0,"steal"))]; b.cyl(1.0,3.2,3.6,"sgrn","sgrn",cx=x,cy=-y,n=14); b.dome(.95,3.6,1.0,"sgrn",cx=x,cy=-y,n=14,k=5); ball(b,x,-y,4.8,.18,.18,.24,"gold2",6,4); solid.append(Point(x,y).buffer(1.3))
morris(585,344.5); morris(638,366.5); morris(508,338.5)
def oldcar(x,y,yaw,m): b.T=move(x,-y,0,yaw); b.box(4.2,1.35,.45,1.15,m,m); b.box(2.0,1.4,1.1,1.75,m,m,cx=-.75); b.box(1.8,1.44,1.2,1.62,"glassd",m,cx=-.75); b.box(1.5,.95,1.1,1.3,m,m,cx=1.2); [ (ring(b,sx*1.35,sy*.78,.42,.3,.14,"rubber",axis="y",n=14,m=5),b.box(1.3,.35,.75,.95,m,m,cx=sx*1.35,cy=sy*.82)) for sx in (-1,1) for sy in (-1,1)]; [ball(b,2.1,s*.5,.95,.17,.17,.17,"bulbs",6,4) for s in (-1,1)]; b.T=None; solid.append(Point(x,y).buffer(2.6))
oldcar(551,335.5,-18,"sblk"); oldcar(600,357,-18,"sbur"); oldcar(631,358.5,-4,"steal")
def metro(x,y,yaw=0):   # curling green iron arch over a stairway
    b.T=move(x,-y,0,yaw); b.box(3.2,5.4,0,.08,"sblk","sblk"); [b.box(3.0,.5,.08,.12+.0*k,"marbled","marbled",cy=-2.3+k*.9) for k in range(3)]; [b.box(.16,5.4,0,1.1,"green9","copg",cx=s*1.7) for s in (-1,1)]; b.box(3.5,.16,0,1.1,"green9","copg",cy=2.7); [tube(b,[(s*1.7,-2.6,0),(s*1.75,-2.6,2.2),(s*1.5,-2.75,3.2),(s*.9,-3.0,3.5)],[.14,.11,.09,.05],"copg",6) for s in (-1,1)]; [ball(b,s*.85,-3.05,3.3,.24,.24,.34,"neono",7,5) for s in (-1,1)]; b.box(2.6,.12,2.3,3.0,"sgld","sgld",cy=-2.6); b.T=None; solid.append(Point(x,y).buffer(3.2))
metro(505,325.5,20)
for x,y,m1,m2 in ((556,342,"fl1","fl6"),(619,366,"fl4","fl3")):   # flower carts
    b.box(3.0,1.5,.5,1.0,"sgrn","soil2",cx=x,cy=-y); [ball(b,x-1.2+.4*(k%7),-y-.5+.5*(k//7),1.25,.28,.28,.26,(m1,m2,"fl0","fl3")[k%4],6,4) for k in range(21)]; [ring(b,x+s,-y-.85,.5,.42,.07,"woodd",axis="y",n=14,m=4) for s in (-1,1)]; solid.append(Point(x,y).buffer(2.1))
b.done("streetlife")
# strings of lights zigzag down the street
b=B(); b.fine=True
for i,t in enumerate(np.arange(14,Lp-14,9)):
    p=PS.interpolate(t); q=PS.interpolate(t+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy); nx_,ny_=-dy/l,dx/l; A_=(p.x+nx_*PHW,-(p.y+ny_*PHW)); C_=(p.x-nx_*PHW+dx/l*4,-(p.y-ny_*PHW+dy/l*4)); P2=[(A_[0]+(C_[0]-A_[0])*u,A_[1]+(C_[1]-A_[1])*u,7.6-1.7*4*u*(1-u)) for u in np.linspace(0,1,19)]; tube(b,P2,.03,"iron2",3,False); [ball(b,*w_[:2],w_[2]-.18,.15,.15,.18,"bulbs",5,4) for w_ in P2[1:-1]]
b.done("strings")
