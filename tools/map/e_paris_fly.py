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
b.done("flyin"); letter("FLYIN' THROUGH EUROPE",cx,-y1-1.5,H+.4,1.5,0,"sred",d=.2); 
