# ═════════ the front of the park: the big gate hall, then a plaza about everything people have done on Earth
BK={}
_s=open("e_ach.py").read().split("# ── "); BK["globe"]=_s[0]
for _t in _s[1:]: BK[next(k for k,w in (("moon","the moon: a"),("rocket","the moon rocket"),("flyer","the first airplane"),("loco","a steam loco"),("small","the light bulb"),("store","All Elements"),("gates","the gates"))if _t.startswith(w))]="# "+_t
_a,_h=BK["small"].split("x,y=HELIX"); _h,_c=_h.split("x,y=SCOPE"); BK.update(bulb=_a,helix="x,y=HELIX"+_h,scope="x,y=SCOPE"+_c)
def place(key,old,new,z=0,s=1,yaw=0,**kw):   # build one of the monuments, then lift it onto a roof
    n0=set(bpy.data.objects); keep=list(solid); globals().update(kw); exec(BK[key],globals()); solid[:]=keep
    M4=Matrix.Translation((new[0],-new[1],z))@Matrix.Rotation(math.radians(yaw),4,"Z")@Matrix.Scale(s,4)@Matrix.Translation((-old[0],old[1],0))
    for o in set(bpy.data.objects)-n0: o.matrix_basis=M4@o.matrix_basis
exec(BK["globe"])
SV=(MOON,PAD,FLYER,LOCO,BULB,HELIX,SCOPE)
place("moon",(686,615),MOON[:2],11.2,11/15,MOON=(686,615,15))
place("rocket",(661,601),SV[1],10.0,.92,PAD=(661,601))
place("flyer",(759.5,616),SV[2],12.4,1.2,0,FLYER=(759.5,616))
place("loco",(800.5,631.4),(733.6,622.5),9.7,1.12,LOCO=(800.5,631.4))
place("bulb",(759.5,600),SV[4],11.4,1.0,BULB=(759.5,600))
for hx in SV[5]: place("helix",(711.5,596.5),hx,5.6,.72,HELIX=(711.5,596.5))
place("scope",(712.6,617),(818,676.6),10.6,.86,SCOPE=(712.6,617))
MOON,PAD,FLYER,LOCO,BULB,HELIX,SCOPE=SV
exec(BK["store"]); solid.append(STORE.buffer(1.5))
solid.append(Point(GLOBE[:2]).buffer(11))
# ── helpers: one family of world's fair buildings, cream stone below, green iron and glass on top
def archwin(b,x,yf,w,z0,zs,lit,frame="parw",bars="green9"):
    A=[(x-w/2,z0)]+[(x-w/2*math.cos(t),zs+w/2*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(x+w/2,z0)]; G_=[(x+(u-x)*1.14,zs+(z-zs)*1.14 if z>zs else z) for u,z in A]
    b.face([(u,yf,z) for u,z in G_][::-1],frame); b.face([(u,yf-.05,z) for u,z in A][::-1],lit); [b.box(.1,.08,z0,zs+w*.42,bars,cx=x+k*w/6,cy=yf-.1) for k in (-1,1)]; b.box(w,.08,zs-.1,zs+.1,bars,cx=x,cy=yf-.1)
def fair(q,H,n,wall,doors=(),z1=5.0,roof="whroof",aw=None,pil="parw",base="marbled",up=True):   # a hall with tall arched windows across the front
    x0,y0,x1,y1=q.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); r=b.rect(w,d); b.prism(r,0,H,wall,roof); b.prism(b.rect(w+.7,d+.7),0,.9,base,base); corn(b,r,H-.4,1.0,.8,pil); balus(b,b.rect(w-.6,d-.6),H+.6,1.1,pil,1.1); st=w/n
    for j in range(n):
        x=-w/2+st*(j+.5); dr=j in doors; archwin(b,x,-d/2-.08,st*.62,.2 if dr else 1.5,z1,"winlit" if dr or j%3==0 else "glassd",pil); b.box(.7,.5,0,H-.4,pil,pil,cx=x-st/2,cy=-d/2-.2)
        if up: b.box(st*.46,.1,z1+st*.31+.8,H-1.0,"winlit" if j%2 else "glassd",cx=x,cy=-d/2-.1) if H-1.0>z1+st*.31+1.4 else None
        if aw: b.awning((x-st*.42,-d/2-.2),(x+st*.42,-d/2-.2),z1+.2 if not dr else z1+.6,2.2,1.0,*aw)
    b.wins(r,1.5,H-1.6,2,4.4,"glassd",pil,.42,.62,only=(1,2,3)); solid.append(q.buffer(1.4)); return b,w,d
def canopy_(b,x0,x1,yb,yf,z,m="green9",n=None):   # iron and glass porch roof
    n=n or max(2,int((x1-x0)/4)); b.box(x1-x0,abs(yb-yf),z,z+.25,m,"glassv2",cx=(x0+x1)/2,cy=(yb+yf)/2)
    with Fine(b): [b.box(.12,abs(yb-yf),z+.25,z+.4,m,m,cx=x0+(x1-x0)*k/(2*n),cy=(yb+yf)/2) for k in range(2*n+1)]
    [ (b.cyl(.15,0,z,m,cx=x0+.3+(x1-x0-.6)*k/n,cy=yf+.25,n=7),b.cyl(.3,0,.5,m,cx=x0+.3+(x1-x0-.6)*k/n,cy=yf+.25,n=8,r1=.18)) for k in range(n+1)]; b.box(x1-x0,.2,z-.35,z+.35,m,"gold2",cx=(x0+x1)/2,cy=yf+.1)
def pavil(b,x,y,w,d,z,m="copg"): b.box(w,d,z,z+1.6,"parw","parw",cx=x,cy=y); b.wins(b.rect(w,d,x,y),z+.2,z+1.5,1,1.3,"winlit",None,.6,.8); b.hip(w,d,z+1.6,w*.32,m,cx=x,cy=y,o=.6,flat=.2); b.cyl(.09,z+1.6+w*.3,z+3.4+w*.3,"gold2",cx=x,cy=y,n=5); ball(b,x,y,z+3.5+w*.3,.26,.26,.26,"gold2",6,4)
# ── Bright Idea Café, with the giant light bulb on its corner tower
b,w,d=fair(CAFE,9.4,5,"parF",(2,),4.6,"deckw",("aw4","aw1")); [b.box(3.4,3.4,9.4,9.9,"woodd","grs",cx=x,cy=y) for x,y in ((9.5,8.5),(9.5,-6))]
b.box(8.6,8.6,9.4,11.0,"par2","marbled",cx=BULB[0]-677,cy=620-BULB[1]); corn(b,b.rect(8.6,8.6,BULB[0]-677,620-BULB[1]),10.6,.7,.5,"parw"); b.box(22,.5,9.4,12.0,"parw","parw",cy=-d/2+.1); b.done("cafe"); letter("BRIGHT IDEA CAFÉ",677,-632.6-.35,9.75,1.75,0,"brown",d=.25)
UBC=[umbrella("aw4","aw1"),umbrella("sgrn","aw1"),umbrella("aw0","aw1")]
for x,y in ((681,619),(686,619),(681,624.5),(686,624.5),(675.4,625)): put(UBC[0],x,y,1.0,x,9.45)
# ── Starbucks, in the same family: green iron, glass front, and the first airplane flying off the roof
b,w,d=fair(COFFEE,9.6,5,"par2",(1,2,3),4.9,"whroof"); canopy_(b,-w/2+.6,w/2-.6,-d/2,-d/2-3.0,4.6); b.box(16.4,.5,9.6,12.4,"parw","parw",cy=-d/2+.1); vault(b,w-7,9,9.9,3.6,"glassv","glassv2",cx=0,cy=-1,axis="x",n=14,over=.2,ribs="green9",every=2); b.box(4,4,9.6,12.4,"marbled","marble",cx=0,cy=5.4) if False else None; [b.ac(x,9.4,9.6,2.4,1.6) for x in (-9,9)] if hasattr(b,"ac") else None; b.done("coffee"); letter("STARBUCKS",704,-632.6-.35,10.0,1.85,0,"sgrn",d=.25)
# ── All Elements gets a glass porch for the crowds
b=B(779,632.6); canopy_(b,-16,16,0,-3.4,4.8) if False else None
# ── the two long wings: guest services and restrooms under the Moon, lockers and first aid under the Moon rocket
for q,s in ((FLW,1),(FLE,-1)):
    b,w,d=fair(q,9.0,4,"par0",(1,2),4.4,"whroof",("sgrn","aw1")); xi=s*w/2
    for k in range(9): y=-d/2+3+k*(d-6)/8; b.cyl(.18,0,4.6,"green9",cx=xi+s*3.2,cy=y,n=7)
    b.box(3.6,d-3,4.6,4.9,"green9","glassv2",cx=xi+s*1.7); [b.box(3.6,.14,4.9,5.05,"green9","green9",cx=xi+s*1.7,cy=-d/2+2+k*(d-4)/20) for k in range(21)]
    for sy in (-1,1): b.box(w-2.2,8.4,9.0,9.8,"parw","copg",cy=sy*(d/2-5.4)); b.hip(w-2.2,8.4,9.8,2.7,"copg",cy=sy*(d/2-5.4),o=.5,flat=.3); pavil(b,0,sy*(d/2-5.4),3.2,3.2,11.8,"copg2") if not (s<0 and sy<0) else None
    if s>0: b.cyl(12.0,9.0,11.0,"snav","snav",cy=0,n=56); ring(b,0,0,10.0,12.1,.2,"gold2",n=56,m=5); [ball(b,12.05*math.cos(a),12.05*math.sin(a),9.7+.5*(i%2),.16,.16,.16,"bulbs",5,4) for i,a in enumerate(np.arange(0,6.28,.18))]
    else: b.box(13.4,13.4,9.0,10.0,"concrete","asph",cy=-4)
    b.done("wing")
# ── a balloon, the first way anyone ever flew
x,y=653,641.5; b=B(x,y); cz=22; rb=5.2; prof=[(.9,-6.4),(1.9,-4.9),(3.6,-2.8),(4.9,-.6),(5.2,1.2),(4.7,3.0),(3.4,4.5),(1.6,5.4),(.05,5.7)]
for (r0,z0),(r1,z1_) in zip(prof,prof[1:]):
    for i in range(24): a0,a1=6.28318*i/24,6.28318*(i+1)/24; b.face([(r0*math.cos(a0),r0*math.sin(a0),cz+z0),(r0*math.cos(a1),r0*math.sin(a1),cz+z0),(r1*math.cos(a1),r1*math.sin(a1),cz+z1_),(r1*math.cos(a0),r1*math.sin(a0),cz+z1_)],"sgld" if -0.7<z0<1.3 and i%2==0 else ("snav" if i%4<2 else "ocean"),True)
[ring(b,0,0,cz+z,r,.12,"gold2",n=30,m=4) for r,z in ((4.95,-.6),(4.75,3.0),(1.9,-4.9))]; b.cyl(1.0,cz-9.4,cz-8.2,"wood","woodd",n=14,r1=1.25); [stick(b,(1.1*math.cos(a),1.1*math.sin(a),cz-8.3),(1.5*math.cos(a),1.5*math.sin(a),cz-5.4),.05,"rope",4) for a in np.arange(0,6.2,.785)]; stick(b,(0,0,11),(0,0,cz-9.4),.07,"rope",4); b.done("balloon")
# ── the iron bridge over the way in, with the steam locomotive crossing it
bx,by=BRG; b=B(bx,by); L=34.5; b.box(L,6.4,8.9,9.7,"green9","coal"); [b.box(L,.35,8.3,10.1,"green9","copg2",cy=s*3.3) for s in (-1,1)]
for s in (-1,1):
    arc=[(-L/2+1+(L-2)*t,s*3.3,3.6+5.0*math.sin(math.pi*t)**.8) for t in np.linspace(0,1,25)]; tube(b,arc,.32,"green9",7); [stick(b,p,(p[0],p[1],8.4),.12,"green9",5) for p in arc[1:-1:2]]; [ball(b,p[0],s*3.5,8.0,.16,.16,.16,"bulbs",5,4) for p in arc]
    with Fine(b): [stick(b,(-L/2+k*L/22,s*3.3,10.1),(-L/2+k*L/22,s*3.3,11.0),.06,"green9",4) for k in range(23)]; stick(b,(-L/2,s*3.3,11.0),(L/2,s*3.3,11.0),.09,"green9",4)
    b.box(3.0,7.6,0,8.9,"par2","marbled",cx=s*(L/2-1.0)); corn(b,b.rect(3.0,7.6,s*(L/2-1.0),0),8.3,.6,.45,"parw")
b.done("bridge"); solid+=[sbox(bx-L/2-.6,by-4,bx-L/2+2.6,by+4),sbox(bx+L/2-2.6,by-4,bx+L/2+.6,by+4)]; OVER=sbox(bx-L/2,by-9.5,bx+L/2,by+3.6)
for hx,hy in HELIX: b=B(hx,hy); b.box(3.6,3.6,0,.8,"marbled","marbled"); b.box(2.8,2.8,.8,5.0,"par2","marble"); corn(b,b.rect(2.8,2.8),4.6,.6,.5,"parw"); b.done("pillar"); solid.append(Point(hx,hy).buffer(2.6))
# ── the gate hall: one long green roof over the ticket gates
hx0,hy0,hx1,hy1=HALL.bounds; w,d=hx1-hx0,hy1-hy0; hx,hy=(hx0+hx1)/2,(hy0+hy1)/2; b=B(hx,hy); ZE=6.8
for x in np.linspace(-w/2+1.2,w/2-1.2,19):
    for y in (-d/2+.6,0,d/2-.6): b.cyl(.36,0,.8,"marble",cx=x,cy=y,n=8,r1=.24); b.cyl(.2,.8,ZE,"green9",cx=x,cy=y,n=8)
    if abs(x)>14: [stick(b,(x,-d/2+.6,ZE-1.6),(x+k*1.5,-d/2+.6,ZE-.15),.09,"green9",5) for k in (-1,1)]
b.box(w+1.6,.4,ZE-.35,ZE+.5,"green9","gold2",cy=-d/2-.3); b.box(w,d,ZE-.1,ZE+.1,"green9","green9"); b.hip(w,d,ZE,5.0,"copg",o=1.3,flat=.34)
b.box(w*.72,9.2,ZE+3.4,ZE+6.6,"parw","parw"); b.wins(b.rect(w*.72,9.2),ZE+4.6,ZE+6.4,1,2.0,"winlit","green9",.72,.84); b.hip(w*.72,9.2,ZE+6.6,2.2,"copg2",o=.8,flat=.3); [pavil(b,x,0,3.4,3.4,ZE+8.0,"copg") for x in (-32,32)]
with Fine(b): [stick(b,(x,-d/2-1.2,ZE+.2),(x*.985,-d/2*.36,ZE+3.45),.1,"copg2",4) for x in np.linspace(-w/2,w/2,31)]
def gvlt(c,wd,h,y0,y1,rise):   # a glass barrel over a wide opening
    vault(b,wd,y1-y0,h,rise,"glassv","glassv2",cx=c,cy=(y0+y1)/2,axis="y",n=16,over=.3); ys=np.linspace(y0,y1,8)
    for y in ys: tube(b,[(c-(wd/2+.35)*math.cos(t),y,h+(rise+.1)*math.sin(t)) for t in np.linspace(0,math.pi,19)],.2,"green9",6,False)
    [tube(b,[(c-(wd/2+.3)*math.cos(t),y0,h+(rise+.05)*math.sin(t)),(c-(wd/2+.3)*math.cos(t),y1,h+(rise+.05)*math.sin(t))],.1,"green9",4,False) for t in np.linspace(.35,2.79,8)]; b.box(wd+1,.4,h-.5,h+.05,"green9","green9",cx=c,cy=y0); [b.box(.5,y1-y0,ZE-.4,h+.1,"green9","copg2",cx=c+s*(wd/2+.3),cy=(y0+y1)/2) for s in (-1,1)]
    R0=rise-.55; tube(b,[(c-(wd/2-.3)*math.cos(t),y0-.1,h+R0*math.sin(t)) for t in np.linspace(0,math.pi,19)],.15,"gold2",5,False); [stick(b,(c,y0-.1,h+.1),(c-(wd/2-.2)*math.cos(t),y0-.1,h+(rise-.2)*math.sin(t)),.09,"gold2",4) for t in np.linspace(.26,2.88,11)]; b.face([(c-(wd/2-.1)*math.cos(t),y0+.1,h+(rise-.1)*math.sin(t)) for t in np.linspace(0,math.pi,19)][::-1],"glassv")
gvlt(0,25,10.4,-d/2-2.6,d/2+1.4,7.0); [gvlt(s*31,15,ZE+.6,-d/2-1.6,d/2+.6,4.0) for s in (-1,1)]
for x in (-12.6,12.6): [ (b.box(1.3,1.3,0,1.2,"marble","marble",cx=x,cy=y),b.cyl(.4,1.2,10.0,"green9","green9",cx=x,cy=y,n=10),b.box(1.1,1.1,9.6,10.2,"gold2","gold2",cx=x,cy=y)) for y in (-d/2-2.4,d/2+1.2)]
for s in (-1,1):   # clock towers: two beside the middle arch, two at the ends
    for x in (s*17.4,s*(w/2+1.4)):
        y=-d/2+1.8; b.box(5.6,5.6,0,1,"marbled","marbled",cx=x,cy=y); b.box(4.9,4.9,1,15.2,"par2","par2",cx=x,cy=y); q=b.rect(4.9,4.9,x,y); corn(b,q,6.2,.6,.45,"parw"); corn(b,q,15,.9,.8,"parw"); [win(b,x,y-2.45,z,1.4,2.6,"winlit","parw",1,True) for z in (1.8,7.8)]
        b.T=move(x,y-2.5,13.0,0,0,90); b.cyl(1.45,-.05,.18,"gold2","gold2",n=24); b.cyl(1.2,.18,.24,"fl3","fl3",n=24); b.box(.13,.95,.24,.3,"sblk","sblk",cy=.38); b.box(.7,.13,.24,.3,"sblk","sblk",cx=.27); b.T=None
        b.hip(5.2,5.2,15.9,2.6,"copg",cx=x,cy=y,o=.6,flat=.35); b.cyl(1.25,18.2,20.2,"parw","parw",cx=x,cy=y,n=12); b.box(.6,.12,18.5,19.8,"winlit","winlit",cx=x,cy=y-1.24); b.dome(1.5,20.2,1.6,"copg2",cx=x,cy=y,n=16,k=5); b.cyl(.09,21.7,24,"gold2",cx=x,cy=y,n=5); ball(b,x,y,22,.3,.3,.3,"gold2",7,5)
b.box(24,.7,17.6,20.6,"green9","green9",cy=-d/2-3.0); b.box(23.2,.1,17.85,20.35,"sgrn","sgrn",cy=-d/2-3.38); [b.box(24.3,.8,z,z+.24,"gold2","gold2",cy=-d/2-3.0) for z in (17.5,20.5)]; [stick(b,(x,-d/2-3,14),(x,-d/2-3,17.7),.2,"green9",5) for x in (-9,9)]
b.done("hall"); letter("ELEMENT EARTH",hx,-hy-d/2-3.5,18.2,2.15,0,"bulbs",d=.25)
b=B(hx,hy); earthball(b,0,-d/2-2.8,23.0,2.5,0,18); ring(b,0,-d/2-2.8,23.0,3.1,.17,"gold2",axis="x",n=28,m=5); [tube(b,[(s*.5,-d/2-2.8,20.6),(s*3.4,-d/2-2.8,21.6),(s*6.6,-d/2-2.8,20.8)],[.4,.75,.1],"land",7) for s in (-1,1)]; b.done("emblem")
solid.append(HALL.buffer(1.8))
b=B(hx,hy)   # thirty-two gates, with a light on each
for i in range(33):
    x=-w/2+4+i*(w-8)/32
    if abs(abs(x)-17.4)<3.4: continue
    y=-d/2-2.9; b.box(.65,3.0,0,1.15,"alu","green9",cx=x,cy=y); b.box(.3,.3,1.15,1.8,"sblk","fl6" if i%6==0 else "neonc",cx=x,cy=y-1.0)
    if i<32 and abs(abs(x+1.8)-17.4)>3.4: stick(b,(x+.35,y+.3,.9),(x+1.75,y+.3,.9),.07,"alu",4)
b.done("gates_"); solid.append(sbox(hx0,713,hx1,718.4))
for t_ in tix:   # ticket windows and guest help out front
    x0,y0,x1,y1=t_.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); b.box(w-1.4,d-1.6,0,3.6,"par2","whroof"); b.box(w-1,d-1.2,0,.7,"marbled","marbled"); n=10
    for j in range(n): x=-w/2+1+(w-2)/n*(j+.5); b.box(w/n*.7,.12,1.15,3.0,"winlit" if j%3 else "glassd","sblk",cx=x,cy=-d/2+.74); b.box(w/n*.8,.6,.95,1.12,"parw","parw",cx=x,cy=-d/2+.6)
    [b.cyl(.18,0,4.0,"green9",cx=-w/2+w/6*j,cy=s*(d/2+.4),n=8) for j in range(7) for s in (-1,1)]; b.hip(w+.6,d+1.2,4.0,2.4,"copg",o=.6,flat=.2); pavil(b,0,0,3,3,5.4,"copg2"); b.done("tickets"); solid.append(t_.buffer(1.0))
