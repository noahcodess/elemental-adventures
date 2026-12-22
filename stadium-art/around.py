# ══ AROUND THE STADIUM ══ (stadium picture only)
rect('pave',96,-134,232,-56,.012);rect('pave',118,-15,300,15,.03)
for y in(-15,15): rect('redled',126,y-.12,300,y+.12,.08)
for x in np.arange(128,300,6): rect('pave2',x,-14.6,x+.9,14.6,.045)
for r0 in(70,78): strip('pave2',at(TH,r0,.045),at(TH,r0+.8,.045))
for t in even(60): p,q=at(t,64,.047)[0],at(t,84,.047)[0];beam('pave2',p,q,.7,.01)
# premium parking: fenced, with a big gate where the boulevard comes in
LX0,LX1,LY0,LY1=78,232,-232,-139;rect('road',LX0,LY0,LX1,LY1,.035);PX=[]
for y0,s in((-156.5,1),(-174.5,-1),(-193.5,1),(-211.5,-1)):
    for x in np.arange(LX0+9,LX1-6,2.9):
        rect('line',x-.06,min(y0,y0+5.4*s),x+.06,max(y0,y0+5.4*s),.055)
        if R.random()<.86: PX.append((x+1.45,y0+2.7*s,pi/2*s))
def fence(x0,y0,x1,y1):
    L=math.hypot(x1-x0,y1-y0);n=int(L/3.2);d=np.array([x1-x0,y1-y0])/L
    for i in range(n+1): p=np.array([x0,y0])+d*L*i/n;box('conw' if i%5==0 else 'clad',p[0],p[1],0,.55 if i%5==0 else .1,.55 if i%5==0 else .1,2.7 if i%5==0 else 2.3)
    for z in(.35,2.1): beam('clad',(x0,y0,z),(x1,y1,z),.08)
    for u in np.arange(0,L,.42): p=np.array([x0,y0])+d*u;box('clad',p[0],p[1],.35,.045,.045,1.75)
fence(LX0,LY1,LX1,LY1);fence(LX0,LY1,LX0,BY+11.5);fence(LX0,BY-11.5,LX0,LY0);fence(LX1,LY1,LX1,LY0)
for y in(BY-11,BY,BY+11): box('conw',LX0,y,0,1.7,1.7,7.2);box('clad',LX0,y,7.2,2,2,.4);box('redled',LX0-.9,y,.4,.1,.35,6.6)
beam('clad',(LX0,BY-11,6.1),(LX0,BY+11,6.1),1.3,1.9);beam('redled',(LX0-.68,BY-10,5.1),(LX0-.68,BY+10,5.1),.1,.14);text('PREMIUM PARKING','letterw',(LX0-.75,BY,6.15),1.5,pi,.2)
for y in(BY-5.5,BY+5.5):
    for k in range(9): box('clad',LX0,y-4.2+k*1.05,0.2,.1,.1,3.0)
    for z in(.4,3.1): beam('clad',(LX0,y-4.3,z),(LX0,y+4.3,z),.12)
for x in np.arange(LX0+20,LX1,38):
    for y in(-165.5,-202.5): bed(x,y,3.2,1.3,0,red=False);palm(x,y,10,True,.3)
for x in np.arange(LX0+38,LX1,38): slamp(x,-165.5,9,2300);slamp(x,-202.5,9,2300)
# fan zone: two courts, a small pitch, lawn games, food trucks, string lights
def hoop(x,y,s): beam('clad',(x+s*1.6,y,0),(x+s*1.6,y,3.0),.22);beam('clad',(x+s*1.6,y,3.0),(x+s*.3,y,3.3),.16);box('white',x+s*.25,y,2.85,.07,1.8,1.05);V,T=B.tube([(x-s*.22+.23*math.cos(a),y+.23*math.sin(a),3.05) for a in np.linspace(0,2*pi,13)],.025,5,False);B.obj('h',B.mesh_from('h',V,T,smooth=0),MT['redled'])
PLAY=[]
for cx in(142,177):
    flat('court',cx,-121,.07,32,19)
    for s in(-1,1): hoop(cx+s*13.4,-121,s)
    PLAY.append(np.c_[R.uniform(cx-11,cx+11,9),R.uniform(-127,-115,9),np.full(9,.08)])
    for sx in(-1,1):
        for sy in(-1,1): beam('clad',(cx+sx*15.5,-121+sy*9.2,0),(cx+sx*15.5,-121+sy*9.2,8),.16);box('whiteled',cx+sx*15.2,-121+sy*8.9,8,.9,.9,.16);
    area((cx,-121,9.5),(cx,-121,0),2600,8,(1,.95,.88))
flat('pitch',186,-88,.07,38,25);PLAY.append(np.c_[R.uniform(170,202,12),R.uniform(-98,-78,12),np.full(12,.08)]);area((186,-88,10),(186,-88,0),3000,10,(1,.95,.88))
for s in(-1,1):
    x=186+s*18.2;[beam('white',(x,-88+a_,0),(x,-88+a_,2.4),.12) for a_ in(-3,3)];beam('white',(x,-91,2.4),(x,-85,2.4),.12);quads('gl',[[(x+s*1.4,-91,0),(x+s*1.4,-85,0),(x,-85,2.4),(x,-91,2.4)]])
for x0,y0,x1,y1 in((166,-101.5,206,-101.5),(166,-74.5,206,-74.5),(206,-101.5,206,-74.5),(166,-101.5,166,-74.5)): beam('conw',(x0,y0,.45),(x1,y1,.45),.18,.9)
for i in range(6):   # bean bag toss
    x=214+(i%2)*7;y=-126+(i//2)*7
    for s in(-1,1): prism('redp' if i%2 else 'white',[(x-.35,y+s*2.9-.6,0),(x+.35,y+s*2.9-.6,0),(x+.35,y+s*2.9+.6,0),(x-.35,y+s*2.9+.6,0),(x-.35,y+s*2.9-.6,.1 if s>0 else .45),(x+.35,y+s*2.9-.6,.1 if s>0 else .45),(x+.35,y+s*2.9+.6,.45 if s>0 else .1),(x-.35,y+s*2.9+.6,.45 if s>0 else .1)]);PLAY.append([(x+.9,y+s*2.9,.05)])
for i in range(5):   # football toss targets
    x=211+i*4.2;y=-70;box('clad',x,y,0,3.4,.25,4.2);V,T=B.tube([(x+1.05*math.cos(a),y-.2,2.4+1.05*math.sin(a)) for a in np.linspace(0,2*pi,21)],.13,6,False);B.obj('t',B.mesh_from('t',V,T,smooth=0),MT['redled']);PLAY.append([(x,y-7-R.uniform(0,2),.05)])
for i in range(4): x,y=150-6+i*4.6,-92;box('clad',x,y,.7,1.5,2.7,.08);box('white',x,y,.78,1.6,.05,.16);PLAY+= [[(x,y-2.2,.05)],[(x,y+2.2,.05)]]
for i,(x,y,r) in enumerate(((132,-104,.1),(141,-105,0),(150,-105.5,0),(159,-104.5,-.1))):   # food trucks
    c=[(.5,.012,.02),(.75,.74,.72),(.04,.045,.055),(.55,.3,.04)][i];box('col',x,y,.5,7,2.5,2.7,r,c);box('clad',x,y,.15,6.6,2.3,.4,r);box('glow',x-.4,y+1.28,1.5,3.8,.06,1.15,r,(1,.68,.38));box('redp',x-.4,y+1.95,2.8,4.2,1.4,.08,r);lamp(x-.4,y+2.6,2.5,420,WARM,.4);PLAY.append(np.c_[R.uniform(x-3,x+3,7),R.uniform(y+2.4,y+5.5,7),np.full(7,.05)])
sl=[(126,-98),(140,-98),(154,-98),(163,-98),(163,-108),(150,-109.5),(136,-109.5),(124,-108),(126,-98)]
for (xa,ya),(xb,yb) in zip(sl[:-1],sl[1:]):
    beam('clad',(xa,ya,0),(xa,ya,5.2),.12)
    for k in range(int(math.hypot(xb-xa,yb-ya)/.9)): f=k*.9/math.hypot(xb-xa,yb-ya);box('warmled',xa+(xb-xa)*f,ya+(yb-ya)*f,5.0-1.6*f*(1-f)*4*.35,.13,.13,.16)
for x in np.arange(136,296,16):   # east walk: palms, flags and lamps
    for s in(-1,1):
        palm(x,s*19,11);b_='flagA' if int(x/16)%2 else 'flagB';fx,fy_=x+7.5,s*17.4;beam('clad',(fx,fy_,0),(fx,fy_,7.2),.14);panel(b_,(fx,fy_+.1),(fx,fy_+2.1),3.4,6.8);panel(b_,(fx-.04,fy_+2.1),(fx-.04,fy_+.1),3.4,6.8)
for x in(144,176,208,240): slamp(x,16.6,7.5,1500);slamp(x,-16.6,7.5,1500)
for x,y in((128,-68),(150,-66),(172,-66),(196,-66),(112,-128),(160,-103.5),(196,-104),(124,-130),(160,-131),(196,-131),(228,-100)): slamp(x,y,7,1300)
for x,y,n_ in((114,-126,1),(208,-104,1),(236,-134,1)): bed(x,y,4.2,3.4,n_,11)
# street trees with warm uplights on the lawn edges
for x,y in((104,-131),(160,34),(178,40),(198,34),(222,40),(248,34)):
    o=B.obj('t',TR[R.integers(3)]);k=R.uniform(1.5,1.9);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@Matrix.Diagonal((k,k,k,1));lamp(x+1.6,y-1.6,.3,520,(1,.72,.42),.3,((x,y,7),1.3))
# main guest parking past the big scoreboard, then the other resorts
rect('road',176,52,420,250,.03)
for y0,s in((66,1),(84,-1),(104,1),(122,-1),(142,1),(160,-1),(180,1),(198,-1)):
    for x in np.arange(182,410,2.9):
        rect('line',x-.06,min(y0,y0+5.4*s),x+.06,max(y0,y0+5.4*s),.05)
        if R.random()<.8: PX.append((x+1.45,y0+2.7*s,pi/2*s))
for x in np.arange(196,410,44):
    for y in(75,113,151): slamp(x,y,9,2600)
def resort(x,y,w,d,h,rot,led,ph=0):
    ca,sa=math.cos(rot),math.sin(rot);T_=lambda u,v,z:(x+u*ca-v*sa,y+u*sa+v*ca,z);mat('rb',(.17,.16,.155),.75);mat('rl',(.40,.385,.37),.7);box('rb',x,y,0,w,d,h,rot);box('rb',x,y,h,w*.4,d*.7,h*.12,rot);nm='led%d'%len(MT);mat(nm,(.1,.1,.1),.5,em=led,es=2.6);box(nm,x,y,h+.1,w+.8,d+.8,.7,rot);box('glow',x,y,.5,w*.7,d+5,5.5,rot,(1,.62,.34))
    fl=int(h/3.4)-2
    for f in range(fl+1): box('rl',x,y,6.6+f*3.4,w+1.1,d+1.1,.32,rot)
    for face,L_,o in((0,w,-d/2-.1),(1,w,d/2+.1),(2,d,-w/2-.1),(3,d,w/2+.1)):
        m=int(L_/3.7)
        for i in range(m):
            u=-L_/2+(i+.5)*L_/m;lit=R.random(fl)<.36
            for f in np.where(lit)[0]:
                z=7.35+f*3.4;c=np.array([(1,.6,.3),(1,.72,.45),(1,.5,.22)][R.integers(3)])*R.uniform(.12,.62);q=[(u-1.05,o),(u+1.05,o)] if face<2 else [(o,u-1.05),(o,u+1.05)];quads('glow',[[T_(*q[0],z),T_(*q[1],z),T_(*q[1],z+2.1),T_(*q[0],z+2.1)]],c)
resort(-150,300,130,26,46,.12,(.1,.75,1));resort(30,365,110,24,62,-.1,(1,.55,.12));resort(-420,250,150,28,38,.3,(.55,.25,1));resort(210,400,150,26,42,-.25,(.1,1,.62));resort(-640,90,120,26,52,.5,(1,.75,.3));resort(-300,470,170,30,56,.05,(.2,.5,1));resort(-820,330,150,30,60,.4,(1,.3,.5))
mat('lake',(.008,.018,.03),.03);poly('lake',np.c_[-190+np.cos(np.linspace(0,2*pi,60)[:-1])*210,205+np.sin(np.linspace(0,2*pi,60)[:-1])*46],.03)
strip('conw',np.c_[-190+np.cos(np.linspace(0,2*pi,60))*210,205+np.sin(np.linspace(0,2*pi,60))*46,np.full(60,.2)],np.c_[-190+np.cos(np.linspace(0,2*pi,60))*213,205+np.sin(np.linspace(0,2*pi,60))*49,np.full(60,.2)])
for a in np.linspace(0,2*pi,34): x,y=-190+math.cos(a)*217,205+math.sin(a)*53;palm(x,y,10,False);box('warmled',x+3,y,3.6,.6,.6,.4)

# ── everything that used to be empty: an entertainment hub ──
mat('turf',(.05,.15,.035),.9);B.noise_mix(MT['turf'].node_tree,next(q for q in MT['turf'].node_tree.nodes if q.type=='BSDF_PRINCIPLED'),(.040,.125,.026),(.075,.19,.045),.9,7,.6,40)
mat('canvasr',(.42,.012,.02),.8);mat('canvasw',(.72,.70,.66),.8);mat('bulb',(1,.8,.5),.5,em=(1,.60,.24),es=9)
BL=[]
def rope(p,q,sag=1.0,gap=.62):
    p,q=np.array(p,float),np.array(q,float);n=max(3,int(np.linalg.norm(q-p)/gap));f=np.linspace(0,1,n);P=p+(q-p)*f[:,None];P[:,2]-=sag*4*f*(1-f);BL.append(P);V,T=B.tube(list(P[::2]) if n>8 else list(P),.022,4,False);B.obj('rp',B.mesh_from('rp',V,T,smooth=0),MT['dark'])
def ropes(x0,y0,x1,y1,nx,h=6.2,cross=True):     # posts down both sides with rope lights strung back and forth
    xs=np.linspace(x0,x1,nx)
    for x in xs:
        for y in(y0,y1): beam('wood',(x,y,0),(x,y,h+.2),.2);box('conw',x,y,0,.7,.7,.5)
    for i in range(nx):
        rope((xs[i],y0,h),(xs[i],y1,h),1.1)
        if i<nx-1:
            rope((xs[i],y0,h),(xs[i+1],y0,h),.5);rope((xs[i],y1,h),(xs[i+1],y1,h),.5)
            if cross: rope((xs[i],y0,h),(xs[i+1],y1,h),1.2);rope((xs[i+1],y0,h),(xs[i],y1,h),1.2)
def turf(x0,y0,x1,y1): rect('turf',x0,y0,x1,y1,.06);[beam('conw',a_,b_,.35,.3) for a_,b_ in(((x0,y0,.12),(x1,y0,.12)),((x1,y0,.12),(x1,y1,.12)),((x1,y1,.12),(x0,y1,.12)),((x0,y1,.12),(x0,y0,.12)))]
def lounge(x,y,r=0):    # two low sofas and a fire table
    ca,sa=math.cos(r),math.sin(r);g=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca)
    for s in(-1,1): c=g(0,s*1.7);box('canvasw',*c,.12,2.6,.9,.38,r);c=g(0,s*2.1);box('canvasr',*c,.12,2.6,.28,.85,r);PLAY.append([(*g(-.7,s*1.55),-.32),(*g(.6,s*1.55),-.32)])
    box('conw',x,y,.0,1.3,.8,.45,r);box('bulb',x,y,.46,.8,.3,.12,r);lamp(x,y,1.1,150,(1,.42,.14),.2)
def tent(x,y,w=3.6,c='canvasr',lit=True):
    for sx in(-1,1):
        for sy in(-1,1): beam('white',(x+sx*w/2,y+sy*w/2,0),(x+sx*w/2,y+sy*w/2,2.7),.1)
    q=[np.array([x+a_*w*.56,y+b_*w*.56,2.65]) for a_,b_ in((-1,-1),(1,-1),(1,1),(-1,1))];t_=np.array([x,y,4.2])
    for i in range(4): quads(c,[[q[i],q[(i+1)%4],t_,t_]]);quads(c,[[q[i]-[0,0,.35],q[(i+1)%4]-[0,0,.35],q[(i+1)%4],q[i]]])
    box('wood',x,y-w*.36,0,w*.9,.7,1.0);[box('col',x+R.uniform(-w*.4,w*.4),y-w*.36,1.0,.35,.4,R.uniform(.12,.4),0,pal[R.integers(len(pal))]) for _ in range(6)];box('bulb',x,y,2.75,.3,.3,.14)
    if lit: lamp(x,y,2.3,170,(1,.74,.46),.4)
def hammock(x,y,r):
    d=np.array([math.cos(r),math.sin(r)]);n=np.array([-d[1],d[0]]);a_,b_=np.array([x,y])-d*2.1,np.array([x,y])+d*2.1
    for p in(a_,b_): beam('wood',(*p,0),(*p,2.1),.14)
    f=np.linspace(0,1,9);c=[a_+(b_-a_)*q for q in f];z=1.75-1.15*4*f*(1-f)*.75;w=.62*np.sin(np.pi*f)+.03;strip('canvasr' if R.random()<.5 else 'canvasw',np.c_[np.array(c)-n*w[:,None],z],np.c_[np.array(c)+n*w[:,None],z])
def picnic(x,y,r=0): box('wood',x,y,.72,1.9,.8,.07,r);[box('wood',x-s*.75*math.sin(r),y+s*.75*math.cos(r),.42,1.9,.3,.06,r) for s in(-1,1)];box('dark',x,y,0,1.2,.1,.72,r);PLAY.append([(x+R.uniform(-.6,.6),y+s*.95,-.25) for s in(-1,1)])
def treeat(x,y,k=1.6,lit=True):
    o=B.obj('t',TR[R.integers(3)]);k*=R.uniform(.88,1.12);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@Matrix.Diagonal((k,k,k*1.05,1))
    if lit: lamp(x+1.5,y-1.5,.3,430,(1,.70,.40),.3,((x,y,7),1.25))
# the play lawn beside the east walk
turf(150,-57,268,-20);ropes(153,-55,266,-22,9)
area((218,-38,13),(218,-38,0),5200,26,(1,.76,.48))
for x,y in((176,-46),(188,-28),(258,-48),(246,-29)): lounge(x,y,R.uniform(-.4,.4))
for i in range(5): hammock(199+i*5.4,-26,.25+R.uniform(-.3,.3))
for i in range(4):     # giant checkers, connect-the-discs and ring toss
    x=202+i*9;y=-42
    if i%2==0:
        for a_ in range(6):
            for b_ in range(6): box('white' if (a_+b_)%2 else 'redp',x-2+a_*.8,y-2+b_*.8,.07,.78,.78,.03)
        for k in range(9): V,T=B.sphere((x-2+R.integers(6)*.8,y-2+R.integers(6)*.8,.2),(.3,.3,.12),10,6);B.obj('ck',B.mesh_from('ck',V,T),MT['dark' if k%2 else 'canvasr'])
    else:
        box('redp',x,y,.5,3.4,.25,2.9);[[box('dark' if R.random()<.35 else ('glowhi'),x-1.35+a_*.45,y-.14,.75+b_*.45,.3,.06,.3,0,(1,.75,.2) if R.random()<.5 else (.9,.9,.9)) for a_ in range(7)] for b_ in range(6)]
    PLAY.append([(x-2.9,y+.3,.06),(x+2.9,y-.5,.06),(x+.4,y-3.0,.06)])
for i in range(3):     # climbing dome for the kids
    x,y=236+i*7,-41 if i%2 else -46
for lon in np.linspace(0,pi,6)[:-1]: q=np.linspace(0,pi,13);V,T=B.tube([(242+4.2*math.cos(a_)*math.cos(lon),-43+4.2*math.cos(a_)*math.sin(lon),4.0*math.sin(a_)) for a_ in q],.09,6,False);B.obj('d',B.mesh_from('d',V,T,smooth=60),MT['redp'])
for z_ in(1.2,2.5,3.5): q=np.linspace(0,2*pi,25);r_=4.2*math.sqrt(1-(z_/4.0)**2);V,T=B.tube([(242+r_*math.cos(a_),-43+r_*math.sin(a_),z_) for a_ in q],.08,6,False);B.obj('d',B.mesh_from('d',V,T,smooth=60),MT['whitelo'])
for i in range(4): lounge(158+(i%2)*9,-49+(i//2)*17,R.uniform(-.5,.5))
for i in range(6): picnic(180+i*4.2,-37.5+R.uniform(-1,1),R.uniform(-.3,.3))
PLAY.append(np.c_[R.uniform(152,265,150),R.uniform(-54,-23,150),np.full(150,.07)])
for x in np.arange(172,270,13.5): treeat(x,-58.5,1.35);
# second lawn past the walk: beer garden and market
turf(150,21,214,49);ropes(152,23,212,47,6);area((182,35,12),(182,35,0),3600,20,(1,.76,.48))
for i in range(7): picnic(157+i*7.4,30+R.uniform(-1.5,1.5),R.uniform(-.4,.4));picnic(160+i*7.2,40+R.uniform(-1.5,1.5),R.uniform(-.4,.4))
for i in range(6): tent(156+i*10.4,45.5,3.8,'canvasw' if i%2 else 'canvasr')
PLAY.append(np.c_[R.uniform(152,212,70),R.uniform(23,47,70),np.full(70,.07)])
# watch party lawn in front of the premium lot, with a stage and screen
turf(84,-135,113,-112);box('clad',86.5,-123.5,0,1.2,17,8.6);panel('screenW',(87.2,-131.4),(87.2,-115.6),2.6,8.1);box('wood',90.5,-123.5,0,6,16,1.0);box('redled',93.55,-123.5,.2,.08,16,.3);ropes(97,-133,111,-114,3,5.6,False);area((103,-123,10),(103,-123,0),1500,12,(1,.8,.6));PLAY.append(np.c_[R.uniform(96,112,70),R.uniform(-133,-114,70),np.full(70,.07)]);PLAY.append([(90.5,-121,1.02),(90.8,-125,1.02)])
# merchandise tents and small kiosks along the promenade
for x,y,c in((118,-66,'canvasr'),(124,-59,'canvasw'),(131,-52,'canvasr'),(76,-112,'canvasw'),(30,-128,'canvasr'),(24,-122,'canvasw'),(84,-106,'canvasr'),(228,-112,'canvasw'),(228,-122,'canvasr'),(228,-90,'canvasw'),(228,-78,'canvasr')): tent(x,y,3.6,c)
for x,y in((214,-66),(222,-104),(163,-66),(140,-72),(120,-88)): lounge(x,y,R.uniform(0,3))
ropes(120,-73,162,-60,5,5.4,False)
# gardens: trees and lit paths everywhere the lawn showed, thickest between the resort and the stadium
rect('pave',-205,-128,28,-124,.028);rect('pave',-172,-134,-168,30,.02);rect('pave',-150,-112,-146,-60,.02)
def clearspot(x,y):
    r_=(abs(x)/(A0+99))**NN+(abs(y)/(B0+99))**NN
    if r_<1 or abs(y+126)<4 or abs(x+170)<4 or abs(x+148)<3.6 and y<-58: return False
    if -178<x<-116 and -80<y<-32: return False
    if x>66 or abs(x-gp[0])<19 or y<BY+16: return False
    return not(x<-190 and y<20)
n_=0;PT=[]
for _ in range(9000):
    if len(PT)>=215: break
    x,y=(R.uniform(-206,-112),R.uniform(-140,70)) if len(PT)<150 else (R.uniform(-150,64),R.uniform(-142,-100))
    if not clearspot(x,y) or any((x-a_)**2+(y-b_)**2<15 for a_,b_ in PT): continue
    PT.append((x,y));(palm(x,y,R.uniform(9,12.5),len(PT)%7==0) if R.random()<.38 else treeat(x,y,R.uniform(1.25,2.0),len(PT)%5==0))
print('garden trees',len(PT))
for x in np.arange(-200,26,19): slamp(x,-121.5,4.6,620)
for y in np.arange(-118,28,18): slamp(-165.8,y,4.6,620)
for x,y in((-128,-119),(-96,-129),(-60,-129),(-20,-130),(10,-118),(-185,-104),(-185,-70),(-190,10),(-150,24)): bed(x,y,3.6,2.4,0)
for x in np.arange(74,114,8): treeat(x,-137 if x>84 else -104,1.3,x%16==2)
for x,y in((236,-128),(238,-112),(238,-96),(237,-78),(236,-64),(272,-54),(276,-38),(274,-24),(216,22),(222,34),(230,46),(246,24),(262,36),(280,24),(150,54),(168,55),(186,54),(204,55),(290,-60),(286,-84),(262,-74),(250,-90),(266,-104),(284,-112),(252,-120)): treeat(x,y,1.55,R.random()<.55)
turf(243,-134,300,-62);ropes(246,-130,296,-66,5,6);[lounge(252+i*13,-82-(i%2)*24,R.uniform(0,3)) for i in range(4)];PLAY.append(np.c_[R.uniform(245,298,50),R.uniform(-132,-64,50),np.full(50,.07)]);area((270,-98,14),(270,-98,0),3800,30,(1,.76,.48))
P=np.concatenate(BL);print('rope light bulbs',len(P))
b_=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*.068;quads('bulb',(P[:,None]+b_[None]-[0,0,.1])[:,BF].reshape(-1,4,3))

# hedges and flower beds along the boulevard so no plain grass is left
for x in np.arange(-196,40,3.2):
    if abs(x-gp[0])>20 and abs(x-RC[0])>14: box('col',x,BY+25,0,3.0,1.3,1.0,0,(.03,.085,.018));
k=700;xx_=R.uniform(-196,36,k);shrubs(np.c_[xx_,BY+22.6+R.normal(0,.7,k),np.zeros(k)],.75)
for x in np.arange(-190,36,11): box('warmled',x,BY+16.2,0,.16,.16,.75)

# streets and paths between the other resorts, so the distance isn't a black field
for k in range(420):
    t=k/420;c_=[(-700+1300*t,250+26*math.sin(t*9)),(-600+1100*t,560+40*math.sin(t*7)),(330+60*math.sin(t*5),260+900*t),(-520+30*math.sin(t*6),120+900*t)][k%4];box('bulb',c_[0]+R.normal(0,1),c_[1]+R.normal(0,1),5.5,.55,.55,.4)
# woods past the resorts, thick enough to read as a forest, fading into the evening haze (only what this camera can see)
RS=[(-150,300,95),(30,365,85),(-420,250,105),(210,400,105),(-640,90,95),(-300,470,120),(-820,330,110)];RF=np.random.default_rng(5);nf=0
cam_=np.array([326.,-176.]);dr=np.array([-283.,145.]);dr/=np.linalg.norm(dr)
for gx in np.arange(-1500,760,13.):
    for gy in np.arange(-560,1500,13.):
        x,y=gx+RF.uniform(-5.5,5.5),gy+RF.uniform(-5.5,5.5);v=np.array([x,y])-cam_;r_=np.linalg.norm(v)
        if r_>1500 or v@dr<r_*.885: continue
        if y<230 and x>-345: continue                                   # the stadium, hotel, lake and parking
        if -190<y<-125 and x<-300: continue                               # the boulevard
        if y<300 and 150<x<450: continue
        if ((x+190)/232)**2+((y-205)/68)**2<1: continue
        if any((x-a_)**2+(y-b_)**2<c_**2 for a_,b_,c_ in RS): continue
        if math.sin(x*.011+1.3)*math.sin(y*.013)+.25*math.sin(x*.031+y*.027)<-.62: continue   # clearings
        if r_>900 and RF.random()<.25: continue
        o=B.obj('t',TR[int(RF.integers(3))]);k=RF.uniform(1.7,2.7);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(RF.uniform(0,6.28),4,'Z')@Matrix.Diagonal((k*1.15,k*1.15,k,1));nf+=1
print('woods',nf)
