# ═════════ the Ember Grand Hotel: the old city's great stone hotel, cracked and still burning inside
HQ=random.Random(46)
x0,y0,x1,y1=HOTEL; hx=(x0+x1)/2; b=B(hx,y1); W_=x1-x0; D_=y1-y0; fh=3.7
def wing_(u0,u1,yf,fl,mz=6.4,ins=3.0,dep=None,lit=.6):
    d=dep or D_-yf; H=.8+fh*fl; p=[(u0,yf),(u1,yf),(u1,yf+d),(u0,yf+d)]; b.prism(p,0,H,"hst","soot"); b.box(u1-u0+.7,.7,0,1.0,"hst2","hst2",cx=(u0+u1)/2,cy=yf-.2); grandwall(b,u0+.7,u1-.7,yf,.9,fl,fh,HQ,lit); corn(b,p,H,.9,.8,"hst3"); frus(b,u1-u0-.6,d-.6,H+.8,H+.8+mz,ins,"green8","as0",(u0+u1)/2,yf+d/2); b.hip(u1-u0-.6-2*ins-.4,d-.6-2*ins-.4,H+.8+mz,min(3.4,(min(u1-u0,d)-2*ins)*.34),"as0",(u0+u1)/2,yf+d/2,o=.3,th=.2,flat=0); n=max(1,round((u1-u0)/4.6)); [dormer(b,u0+(u1-u0)*(k+.5)/n,yf+.75,H+1.1,HQ) for k in range(n)]; return H
wing_(-W_/2+3,W_/2-3,6,6,6.4,3.0,13); wing_(-W_/2+3,-W_/2+18,6,6,6.4,3.0,D_-6); wing_(W_/2-18,W_/2-3,6,6,6.4,3.0,D_-6); wing_(-W_/2+3,W_/2-3,D_-13,5,6.4,3.0,13); wing_(-W_/2,-W_/2+15,0,6,7.4,3.4,24); wing_(W_/2-15,W_/2,0,6,7.4,3.4,24)   # the long house and its two end pavilions
wing_(-W_/2+22,W_/2-22,1.5,7,6.4,3.0,30)
b.box(W_-36,20,0,18,"hst2","soot",cy=27)
for s_ in (-1,1):   # two glass courts between the wings, some panes gone
    vault(b,21,15.6,18,6.6,"green7","hst2",s_*13.4,27.4,axis="x",n=12,over=.1)
    for q in range(8):
        for k in range(1,10):
            a0,a1=math.pi*k/12,math.pi*(k+1)/12; X0,X1=s_*13.4-10.4+20.8*q/8+.15,s_*13.4-10.4+20.8*(q+1)/8-.15; Y=lambda a:27.4-7.95*math.cos(a); Z=lambda a:18.05+6.7*math.sin(a); r_=HQ.random(); b.face([(X0,Y(a0),Z(a0)),(X1,Y(a0),Z(a0)),(X1,Y(a1),Z(a1)),(X0,Y(a1),Z(a1))],"whglass" if r_<.55 else "wdk" if r_<.78 else "wfire")
    [tube(b,[(s_*13.4-10.4+20.8*q/8,27.4-8.0*math.cos(a),18+6.8*math.sin(a)) for a in np.linspace(0,math.pi,13)],.17,"iron2",5,False) for q in range(9)]
# the tower, cracked from top to bottom
tw,td,tz=17,17,46; ty=9; b.box(tw,td,0,tz-10,"hst","soot",cy=ty); grandwall(b,-tw/2+.6,tw/2-.6,ty-td/2,2.6,8,4.1,HQ,.7,4.0); [b.box(1.3,1.3,0,tz-9.6,"hst3","hst3",cx=s*tw/2,cy=ty-td/2) for s in (-1,1)]; corn(b,b.rect(tw,td,0,ty),tz-10,1.1,1.1,"hst3")
b.box(tw-2.6,td-2.6,tz-9,tz-2.6,"hst","soot",cy=ty); yf=ty-td/2+1.3; [b.face([(u-1.35*math.cos(t),yf-.06,tz-6.4+(1.35*math.sin(t) if t>0 else 0)+1.2) for t in np.linspace(0,math.pi,11)]+[(u+1.35,yf-.06,tz-8.6),(u-1.35,yf-.06,tz-8.6)],"glow") for u in (-4.4,0,4.4)]; [col(b,u,yf-.5,tz-8.8,tz-3.2,.36,"hst3") for u in (-6.6,-2.2,2.2,6.6)]; corn(b,b.rect(tw-2.6,td-2.6,0,ty),tz-2.6,.9,.9,"hst3"); frus(b,tw-2.4,td-2.4,tz-1.8,tz+7.6,4.7,"green8","iron2",0,ty); brazier(b,0,ty,tz+7.4,2.6,False); [(b.box(1.7,1.7,tz-10,tz-6.4,"hst3","hst3",cx=sx*(tw/2-.4),cy=ty+sy*(td/2-.4)),b.cyl(1.2,tz-6.4,tz-3.4,"cobr","cobr",cx=sx*(tw/2-.4),cy=ty+sy*(td/2-.4),n=8,r1=.1)) for sx in (-1,1) for sy in (-1,1)]
yt=ty-td/2-.05; crack(b,[(3.4,yt,tz-10.4),(2.2,yt,33.4),(3.9,yt,31.6),(1.4,yt,30.0),(2.8,yt,28.6)],.42); crack(b,[(-14,1.4,26),(-12.6,1.4,22),(-14.6,1.4,18.6),(-13.2,1.4,14.4)],.3); crack(b,[(W_/2-5,-.1,23.4),(W_/2-6.4,-.1,19.4),(W_/2-4.6,-.1,16),(W_/2-6.2,-.1,12),(W_/2-5.2,-.1,9)],.36); crack(b,[(-W_/2+8,-.1,20.6),(-W_/2+6.4,-.1,17),(-W_/2+8.6,-.1,13.4)],.26)
for u,v,z in ((-W_/2+5,3,24),(W_/2-20,8,27),(-20,9,27)): flame(b,u,v,z,1.7,HQ)
# the sign on the roof, scaffolding on the end being repaired, chimneys
zs=29.4; [stick(b,(u,-.9,zs-1.6),(u,-.9,zs+4.4),.12,"iron2",4) for u in np.linspace(-19,19,14)]; [stick(b,(-19,-.9,z),(19,-.9,z),.11,"iron2",4) for z in (zs-.4,zs+4.3)]; b.box(40,.3,zs-1.0,zs+4.6,"iron2","iron2",cy=-.72); [b.box(40.6,.5,z,z+.34,"cobr","cobr",cy=-.8) for z in (zs-1.2,zs+4.5)]; sgn("EMBER GRAND",hx,y1+1.2,zs,4.0,0,"glow2","cinzel",.4)
for z in np.arange(3,25,3.6): b.box(14.4,1.5,z,z+.18,"woodd","wood",cx=-W_/2+7.4,cy=-1.5)
for u in np.linspace(-W_/2+.4,-W_/2+14.4,6): [stick(b,(u,v,0),(u,v,24.6),.08,"steelg",4) for v in (-.9,-2.2)]
[stick(b,(-W_/2+.4+2.8*k,-2.25,3+3.6*((k)%6)),(-W_/2+3.2+2.8*k,-2.25,6.6+3.6*(k%6)),.07,"steelg",4) for k in range(5)]
[crchim(b,u,v,28,7.5,HQ,f,"hst2") for u,v,f in ((-28,24,1),(-14,30,2),(14,30,1),(28,24,2),(-36,16,2),(36,16,1))]; [ftank(b,u,v,31,1.9,7.4,n=14) for u,v in ((-22,20),(22,20))]
# the way in: broken steps, an iron and glass canopy with fire in the lamps
ex=154-hx; b.box(20,5.4,0,.35,"hst2","hst3",cx=ex,cy=-2.7); b.box(18,4.0,.35,.7,"hst2","hst3",cx=ex,cy=-2.0); [ (b.box(2.7,.3,.7,5.2,"tb","tb",cx=ex+u,cy=-.16),b.box(2.1,.34,.9,4.8,"wfire","wfire",cx=ex+u,cy=-.18)) for u in (-4.4,0,4.4)]; b.box(17.6,5.4,6.4,6.9,"iron2","green7",cx=ex,cy=-2.7); b.box(18.2,.3,6.2,7.7,"iron2","cobr",cx=ex,cy=-5.5); [(b.cyl(.28,0,6.4,"iron2",cx=ex+u,cy=-5.0,n=8),brazier(b,ex+u,-5.0,7.5,.9,False)) for u in (-8.4,8.4)]
b.names=["hst3" if q in("trim","wh") else q for q in b.names]; b.done("hotel"); sgn("EMBER GRAND HOTEL",154,y1+5.75,6.55,1.0,0,"glow2","cinzel",.12); solid.append(sbox(x0,y0,x1,y1+1)); solid.append(sbox(145,146,163,150))
# ── the gift shop, in the hotel's old glasshouse: iron ribs, glass and copper, warm inside
x0,y0,x1,y1=GIFT; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,6.4,"hst","hst2"); corn(b,b.rect(w,d,0,d/2),6.4,.7,.6,"hst3")
[win(b,u,-.03,1.0,2.6,4.2,"wfire","hst3",1) for u in (-10.4,-6.8,6.8,10.4)]; b.box(6.8,.5,0,6.0,"hst3","hst3",cy=-.2); b.box(4.6,.6,0,4.6,"tb","tb",cy=-.3); b.box(3.9,.7,.2,4.2,"wfire","wfire",cy=-.3)
vault(b,w-8,d-2,6.9,7.6,"green7","wfire",0,d/2,axis="y",n=16,over=.2,ribs=None); r_=(w-8)/2+.25
for t in np.linspace(0,1,14): y_=1.0+(d-2)*t; tube(b,[(-r_*math.cos(a),y_,6.9+7.75*math.sin(a)) for a in np.linspace(0,math.pi,15)],.16,"cobr",5,False)
for k in range(1,16,2):   # glass strips between the ribs, glowing
    a0,a1=math.pi*k/16,math.pi*(k+1)/16
    for q in range(13): y_a,y_b=1.4+(d-2)*q/13,1.0+(d-2)*(q+1)/13-.4; r2=r_-.05; b.face([(-r2*math.cos(a0),y_a,6.95+7.7*math.sin(a0)),(-r2*math.cos(a0),y_b,6.95+7.7*math.sin(a0)),(-r2*math.cos(a1),y_b,6.95+7.7*math.sin(a1)),(-r2*math.cos(a1),y_a,6.95+7.7*math.sin(a1))][::-1],"wfire" if HQ.random()<.34 else "wdk" if HQ.random()<.45 else "whglass")
[stick(b,(0,.72,7),(r_*math.cos(a),.72,6.9+7.6*math.sin(a)),.12,"iron2",5) for a in np.linspace(.2,2.94,9)]; tube(b,[(-r_*math.cos(a),.7,6.9+7.75*math.sin(a)) for a in np.linspace(0,math.pi,19)],.34,"cobr",6,False); [b.cyl(1.7,6.8,10.4,"hst3","hst3",cx=s*(w/2-1.8),cy=1.8,n=8) for s in (-1,1)]; [brazier(b,s*(w/2-1.8),1.8,10.3,1.3,False) for s in (-1,1)]
b.names=["hst3" if q=="trim" else q for q in b.names]; b.done("gift"); board((x0+x1)/2,y1-.2,15.6,"EMBER GRAND GIFTS",6.5,1.0); solid.append(sbox(x0-.4,y0,x1+.4,y1+1))
# ── behind the hotel: the ride's huge building, wearing the roofs and works of the old city
x0,y0,x1,y1=HSHOW; b=B((x0+x1)/2,y1-1); b.prism(b.rect(x1-x0-2,y1-y0-4,0,(y1-y0)/2),0,9,"ab1","soot"); b.done("showcore"); TUR=True
for (ya,xa,xb,H_) in ((43,38,98,(11,17)),(43,112,165,(11,17)),(56.5,36.4,140,(12,19)),(56.5,156,166.6,(12,18)),(70,37.4,66,(12,19)),(70,92,166,(12,19)),(83,36.6,118,(12,20)),(83,130,166.8,(12,18)),(95.4,37,84,(14,23))): row((xa,ya),(xb,ya),HQ,(12.4,13.4) if ya<95 else (11,12),H_,(5.4,9.6),True,0,False)
b=B()   # old works standing between the houses: burning tanks, a foundry, a glass-roofed hall
for x_,y_,r_,h_ in ((105,38,5.4,24),(148,50,5.8,25),(124,78,4.8,23)): b.cyl(r_+1.2,8,14,"ab6","iron2",cx=x_,cy=-y_,n=24); ftank(b,x_,-y_,14,r_,h_-6,n=26,fl=3); flame(b,x_-.4*r_,-y_-.3*r_,16.6,r_*.6,HQ); solid.append(Point(x_,y_).buffer(r_))
b.prism([(67,-70.4),(91,-70.4),(91,-57.4),(67,-57.4)],0,13,"ab0","soot"); vault(b,23,12.4,13.2,6.4,"green8","ab0",79,-64,axis="x",n=14,over=.3); [tube(b,[(u,-64-6.6*math.cos(a),13.2+6.5*math.sin(a)) for a in np.linspace(0,math.pi,13)],.17,"cobr",5,False) for u in np.linspace(68,90,9)]; b.box(17,2.0,18.8,20.8,"iron2","green7",cx=79,cy=-64); [b.box(1.5,.2,19.2,20.5,"wfire","wfire",cx=u,cy=-65.05) for u in np.linspace(72,86,7)]; [win(b,u,-70.45,8.6,2.6,3.4,"wfire","apD",1) for u in np.linspace(70,88,5)]
gpipe(b,[(105,-43,20),(105,-50,20),(142,-50,20)],.45,3.4); gpipe(b,[(124,-73,20),(124,-64,20),(148,-64,20),(148,-56,20)],.45,3.4); b.names=["beam" if q=="trim" else q for q in b.names]; b.done("oldworks"); solid.append(sbox(x0-1,y0-1,x1+1,y1+1))
b=B()
for x_ in np.arange(-10,206,4.6):
    ya,yb=shore(x_)+2.6,shore(x_+4.6)+2.6; b.prism([(x_,-ya-.7),(x_+4.6,-yb-.7),(x_+4.6,-yb+.7),(x_,-ya+.7)],-2,1.7,"ab4","apD")
b.done("quay")
