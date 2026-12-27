# ═════════ the White House: the real house on the south and north sides, the ride hidden in between
def wing_(b,cx,cy,w,d,h,rows,out=.55,m="wh",roof="whroof",n=None,yb=True):
    r=b.rect(w,d,cx,cy); b.prism(r,0,h,m,roof); b.prism(b.rect(w+.5,d+.5,cx,cy),0,.7,"whs","whs"); corn(b,r,h-.5,.7,out); balus(b,b.rect(w-.4,d-.4,cx,cy),h+.2,1.0,"wh",1.05)
    n=n or max(2,round(w/3)); fh=(h-1.2)/rows
    for k in range(rows): [win(b,cx-w/2+w/n*(j+.5),cy-d/2,1.0+fh*k,1.3,fh*.62,"whglass","wh",1 if rows==1 or k else 0) for j in range(n)]
    if yb: b.wins(r,1,h-.9,rows,3.2,"whglass","wh",.42,.6,only=(1,3))
wx,wy,ww,wd=WHS; b=B(wx,wy); H=16.6; r=b.rect(ww,wd); b.prism(r,0,5.0,"whr","wh"); b.prism(r,5.0,H,"wh","whroof"); corn(b,r,4.8,.5,.35); corn(b,r,H-1.0,1.3,1.0); [b.box(.35,.4,H-1.35,H-.98,"wh","wh",cx=-ww/2+.5+i*.8,cy=-wd/2-.35) for i in range(int(ww/.8))]; balus(b,b.rect(ww-.2,wd-.2),H+.3,1.5,"wh",.95)
RB=11.2; BC=-wd/2+3.2   # the bowed middle
bow=[(RB*math.cos(t),BC+RB*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,25)]
b.prism(bow,0,5.0,"whr","wh"); b.prism(bow,5.0,H,"wh","whroof")
xs=[s*(13.6+4.35*j) for s in (-1,1) for j in range(4)]
for x in xs: win(b,x,-wd/2,1.3,1.5,2.4,"whglass","wh",0); win(b,x,-wd/2,6.4,1.65,3.5,"whglass","wh",2 if abs(x)%8<4.4 else 1); win(b,x,-wd/2,11.7,1.5,2.5,"whglass","wh",0)
for s in (-1,1):
    for x in (11.6,15.8,20.1,24.5,28.9,30.6): b.box(.75,.28,5.4,H-1.1,"wh","wh",cx=s*x,cy=-wd/2-.12); b.box(1.0,.36,H-1.7,H-1.1,"wh","wh",cx=s*x,cy=-wd/2-.14)
for k,t in enumerate(np.linspace(math.pi*1.09,math.pi*1.91,5)):
    b.T=move(RB*math.cos(t),BC+RB*math.sin(t),0,math.degrees(t)+90); win(b,0,0,1.3,1.5,2.4,"whglass","wh",0); win(b,0,0,6.0,1.7,4.1,"winlit" if k==2 else "whglass","wh",1); win(b,0,0,11.6,1.5,2.7,"whglass","wh",0); b.T=None
RP=RB+3.4; TT=np.linspace(math.pi,2*math.pi,31); por=[(RP*math.cos(t),BC+RP*math.sin(t)) for t in TT]
b.prism(por,4.6,5.3,"wh","marble"); b.prism([(p[0]*1.03,(p[1]-BC)*1.03+BC) for p in por],H-1.9,H-.4,"wh","wh"); b.prism([(p[0]*1.08,(p[1]-BC)*1.08+BC) for p in por],H-.4,H+.38,"wh","whroof"); balus(b,por,H+.3,1.5,"wh",.95,False); b.prism([(p[0]*.93,(p[1]-BC)*.93+BC) for p in por],10.3,10.7,"wh","marble"); balus(b,[(p[0]*.93,(p[1]-BC)*.93+BC) for p in por],10.7,.9,"iron2",.8,False)
for t in np.linspace(math.pi*1.03,math.pi*1.97,8): x,y=(RP-.75)*math.cos(t),BC+(RP-.75)*math.sin(t); b.box(1.5,1.5,0,4.6,"whr","wh",cx=x,cy=y); col(b,x,y,5.3,H-1.9,.62,"wh",14)
for a,c in zip(np.linspace(math.pi*1.03,math.pi*1.97,8),np.linspace(math.pi*1.03,math.pi*1.97,8)[1:]): m_=(a+c)/2; b.T=move((RP-.7)*math.cos(m_),BC+(RP-.7)*math.sin(m_),0,math.degrees(m_)+90); vault(b,3.4,.7,2.9,1.4,"wh","wh",axis="y",n=8,over=0) if False else b.box(3.6,.5,3.9,4.6,"wh","wh"); b.T=None
for s in (-1,1):   # the two curved staircases down to the lawn
    for k in range(18):
        t=k/17; a=math.pi*(1.5+s*(.40-.30*t)); q=RP+1.6+1.2*math.sin(t*3.14); b.T=move(q*math.cos(a),BC+q*math.sin(a),0,math.degrees(a)+90); b.box(1.5,2.9,0,5.1*(1-t)+.2,"wh","marble"); b.box(.24,.24,0,5.1*(1-t)+1.4,"wh","wh",cy=-1.5); b.T=None
# upper floor set back, sunroom, four chimneys, flag
b.prism(b.rect(ww-9,wd-6.4),H,H+2.6,"wh","whroof"); [win(b,-24+j*4,-(wd-6.4)/2,H+.5,1.1,1.5,"whglass","wh") for j in range(13) if abs(-24+j*4)>9.5]; b.hip(ww-9,wd-6.4,H+2.6,2.2,"lead",o=.7,th=.35,flat=.45); b.box(15,6.6,H+.2,H+4.6,"wh","whroof",cy=-3.2); b.wins(b.rect(15,6.6,0,-3.2),H+1.2,H+4.2,1,1.7,"glassv","wh",.76,.86); balus(b,b.rect(14.6,6.2,0,-3.2),H+4.6,.8,"wh",.9)
for x in (-22,-12.5,12.5,22): b.box(3.2,1.5,H+2.6,H+7.2,"wh","wh",cx=x,cy=2.6); b.box(3.6,1.9,H+7.2,H+7.6,"whs","whs",cx=x,cy=2.6); [b.cyl(.26,H+7.6,H+8.3,"pots",cx=x+k*.85,cy=2.6,n=7) for k in (-1,0,1)]
usflag(b,0,-1.2,H+5.2,10.5,6.2,6)
b.done("house"); solid+=[sbox(wx-ww/2-1,wy-wd/2-1,wx+ww/2+1,wy+wd/2+1),Point(wx,wy+6).buffer(16)]
b=B()
for s,(cx,cy,w,d) in zip((-1,1),COL):   # the low columned walks to each wing
    b.box(w,d,0,.5,"marbled","marbled",cx=cx,cy=-cy); b.box(w,d*.45,.5,5.4,"wh","wh",cx=cx,cy=-cy+d*.27); b.box(w+.5,d+.9,5.4,6.2,"wh","whroof",cx=cx,cy=-cy); balus(b,b.rect(w,d+.3,cx,-cy),6.2,.9,"wh",1); [col(b,cx-w/2+w/8*(j+.5),-cy-d/2+.3,.5,5.4,.36,"wh",9) for j in range(8)]; [win(b,cx-w/2+w/5*(j+.5),-cy+d*.045,1.1,1.5,3.0,"whglass","wh") for j in range(5)]
for s,(cx,cy,w,d) in zip((-1,1),PAV):
    wing_(b,cx,-cy,w,d,8.4,2); b.hip(w-3,d-3,8.4,1.9,"lead",cx=cx,cy=-cy,o=0,flat=.4); solid.append(sbox(cx-w/2-1,cy-d/2-1,cx+w/2+1,cy+d/2+1)); 
    if s<0: pp=[(cx+3.6*math.cos(t),-cy-d/2+.6+3.6*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,15)]; b.prism(pp,0,5.2,"wh","whroof"); b.prism([(cx+(p[0]-cx)*1.1,-cy-d/2+.6+(p[1]+cy+d/2-.6)*1.1) for p in pp],5.0,5.5,"wh","whroof"); [ (lambda t:(setattr(b,"T",move(cx+3.6*math.cos(t),-cy-d/2+.6+3.6*math.sin(t),0,math.degrees(t)+90)),win(b,0,0,.9,1.3,3.3,"whglass","wh",1),setattr(b,"T",None)))(t) for t in (math.pi*1.2,math.pi*1.4,math.pi*1.6,math.pi*1.8)]
solid+=[sbox(cx-w/2,cy-d/2-1,cx+w/2,cy+d/2+1) for cx,cy,w,d in COL]
# the ride building: more white stone wings, so nothing gives it away
cx,cy,w,d=WHM; H2=13.4; r=b.rect(w,d,cx,-cy); b.prism(r,0,H2,"wh","whroof"); b.prism(b.rect(w+.6,d+.6,cx,-cy),0,1.0,"whs","whs"); corn(b,r,H2-.9,1.1,.9); corn(b,r,5.0,.45,.3); balus(b,b.rect(w-.3,d-.3,cx,-cy),H2+.2,1.3,"wh",1.1); b.wins(r,1.2,H2-1.4,2,4.3,"whglass","wh",.36,.6,only=(1,3)); [ [win(b,cx+s*(33.2),-cy-d/2,z,1.5,2.6,"whglass","wh",1)] for s in (-1,1) for z in (1.4,7.2)]
for s in (-1,1):   # side bays with columns and a pediment facing the walkways
    b.box(3.2,18,0,H2-1,"wh","whroof",cx=cx+s*(w/2+1.4),cy=-cy); [col(b,cx+s*(w/2+3.4),-cy-7.5+k*3,.4,H2-2.2,.5,"wh",10) for k in range(6)]; b.box(2.6,18.4,H2-2.2,H2-1.2,"wh","whroof",cx=cx+s*(w/2+3.2),cy=-cy)
for s in (-1,1): skylt(b,cx+s*26,-cy+4,9,26,H2); [b.box(5,3.2,H2,H2+1.8,"wh","lead",cx=cx+s*26,cy=-cy+q) for q in (-17,)]; [b.box(1.2,1.2,H2,H2+4.4,"wh","wh",cx=cx+s*15.5,cy=-cy+q) for q in (-19,19)]
b.box(26,26,H2,H2+.7,"wh","asph",cx=cx,cy=-cy+2); balus(b,b.rect(26.4,26.4,cx,-cy+2),H2+.7,.7,"iron2",1.6)
ring(b,cx,-cy+2,H2+.78,9.6,.22,"fl3",n=48,m=4); [b.box(1.1,7,H2+.72,H2+.82,"fl3","fl3",cx=cx+s*2.6,cy=-cy+2) for s in (-1,1)]; b.box(4.4,1.1,H2+.72,H2+.82,"fl3","fl3",cx=cx,cy=-cy+2); [b.cyl(.22,H2+.7,H2+1.0,"bulbs","bulbs",cx=cx+11.8*math.cos(a),cy=-cy+2+11.8*math.sin(a),n=6) for a in np.arange(0,6.2,.5236)]
def helicopter(b,x,y,z,yaw):   # the President's green and white helicopter
    b.T=move(x,y,z,yaw,0,0,1.05); prof=[(-7.6,.2,2.2),(-6.6,.95,1.95),(-4.6,1.35,1.8),(0,1.4,1.8),(3.4,1.25,1.95),(5.4,.75,2.25),(9.2,.38,2.6),(10.6,.25,2.9)]; tube(b,[(p[0],0,p[2]) for p in prof],[p[1] for p in prof],"heli",16); prof2=[(-6.2,.6,2.75),(-4.4,1.12,2.62),(0,1.2,2.62),(3.2,1.02,2.7),(5.2,.5,2.8)]; tube(b,[(p[0],0,p[2]) for p in prof2],[p[1] for p in prof2],"rockw",14)
    b.box(3.8,1.5,3.5,4.3,"rockw","rockw",cx=-.9); b.cyl(.28,4.3,5.0,"sblk","sblk",cx=-.9,n=8); [stick(b,(-.9,0,5.0),(-.9+8.6*math.cos(a),8.6*math.sin(a),4.85),.13,"sblk",4) for a in np.arange(.35,6.3,1.2566)]; b.face([(-7.25,-.75,2.35),(-7.25,.75,2.35),(-6.1,.95,3.15),(-6.1,-.95,3.15)],"glassd"); [b.box(.9,.05,2.3,3.0,"glassd","glassd",cx=-4.6+k*1.5,cy=s*1.38) for k in range(6) for s in (-1,1)]
    b.prism([(9.4,-.12),(10.8,-.12),(10.8,.12),(9.4,.12)],2.8,5.6,"rockw","rockw"); [stick(b,(10.4,.35,5.1),(10.4+1.5*math.cos(a),.35,5.1+1.5*math.sin(a)),.07,"sblk",4) for a in np.arange(0,6.2,1.57)]; b.box(.9,3.6,2.9,3.0,"heli","heli",cx=9.4); [(b.cyl(.36,0,.72,"rubber","rubber",cx=x_,cy=y_,n=10),stick(b,(x_,y_,.6),(x_,y_*.5,1.5),.1,"alu",5)) for x_,y_ in ((-4.8,0),(1.6,1.7),(1.6,-1.7))]; b.T=None
[ (b.box(9.4,8,H2,H2+.9,"wh","grs",cx=cx+s*26,cy=-cy+q),[ball(b,cx+s*26+u*2.6,-cy+q+v*2,H2+1.4,.8,.8,.7,"hedge",8,5) for u in (-1,0,1) for v in (-1,1)]) for s in (-1,1) for q in (22.0-3.2,)]; [(b.box(7,2.4,H2,H2+.8,"wh","grs",cx=cx+s*7.6,cy=-cy+q),[ball(b,cx+s*7.6+u*1.7,-cy+q,H2+1.2,.7,.7,.6,"hedge" if u%2 else ("fl1" if s>0 else "fl4"),7,5) for u in (-1.5,-.5,.5,1.5)]) for s in (-1,1) for q in (18.6,-14.4)]; [b.box(74-3,.16,H2,H2+.14,"whs","whs",cx=cx,cy=-cy-d/2+1.5+k*(d-3)/14) for k in range(15)]; [b.ac(cx+s*u,-cy-21,H2,2.4,1.8,1.2) for s in (-1,1) for u in (4,8)]
helicopter(b,cx-.6,-cy+2,H2+.7,-24); solid.append(sbox(cx-w/2-5.5,cy-d/2-1,cx+w/2+5.5,cy+d/2+1)); b.done("ride")
# north front, facing Liberty Square
wx,wy,ww,wd=WHN; b=B(wx,wy); H=16.2; r=b.rect(ww,wd); b.prism(r,0,H,"wh","whroof"); corn(b,r,H-1.0,1.3,1.0); balus(b,b.rect(ww-.2,wd-.2),H+.3,1.4,"wh",.95); b.prism(b.rect(ww-9,wd-6),H,H+2.2,"wh","whroof"); b.hip(ww-9,wd-6,H+2.2,2.0,"lead",o=.6,th=.35,flat=.45); [ (b.box(3,1.4,H+2,H+6.6,"wh","wh",cx=x,cy=-1.5),[b.cyl(.25,H+6.6,H+7.3,"pots",cx=x+k*.8,cy=-1.5,n=7) for k in (-1,0,1)]) for x in (-21,-12,12,21)]; b.wins(r,1,H-1.4,3,4.4,"whglass","wh",.36,.6)
T0=move(0,0,0,180); b.T=T0; y0=-wd/2-8.4; b.box(20,9.2,0,.9,"marbled","marble",cy=-wd/2-4.4); steps(b,15,3.2,.9,5,"marble",0,y0,-1); [col(b,x,y,.9,H-1.9,.72,"wh",14) for x in (-8.7,-2.9,2.9,8.7) for y in (y0+.7,)]; [col(b,x,y0+4.6,.9,H-1.9,.72,"wh",14) for x in (-8.7,8.7)]; b.box(20.6,9.6,H-1.9,H-.2,"wh","wh",cy=-wd/2-4.3); pedi(b,-9.7,9.7,y0-.4,-wd/2+1.4,H-.2,4.2,"wh","lead"); b.box(.1,.1,7,H-2,"iron2",cy=-wd/2-4.4); b.cyl(.8,5.6,7.6,"lamplit","iron2",cy=-wd/2-4.4,n=8); b.T=None
for s in (-1,1): cx=s*42; r2=b.rect(22,7.6,cx,0); b.prism(r2,0,6.2,"wh","whroof"); corn(b,r2,5.6,.7,.5); balus(b,b.rect(21.6,7.2,cx,0),6.3,.9,"wh",1); [win(b,cx-11+22/7*(j+.5),-3.8,1.2,1.4,3.0,"whglass","wh",1) for j in range(7)]
usflag(b,0,1,H+4.2,8.5,5.2,-8); b.done("north"); solid+=[sbox(wx-ww/2-1,wy-wd/2-9.6,wx+ww/2+1,wy+wd/2+1)]+[sbox(wx+s*42-12,wy-5,wx+s*42+12,wy+5) for s in (-1,1)]
# the round fountain on the south lawn
x,y=LAWNF; b=B(x,y); b.cyl(5.6,0,.8,"marble","marble",n=36); b.cyl(4.9,.8,.86,"poolt","poolt",n=36); [plume(0,0,1) for _ in ()]; Z7=.8
b.fine=True
for a in np.arange(0,6.28,.5236): tube(b,[((4.4-3.9*t)*math.cos(a),(4.4-3.9*t)*math.sin(a),.9+3.2*4*t*(1-t)*.6) for t in np.linspace(0,1,8)],.09,"jetw",4,False)
tube(b,[(0,0,.8),(0,0,5),(0,0,7.4)],[.34,.22,.04],"jetw",7); b.done("lawnf"); solid.append(Point(x,y).buffer(6))
