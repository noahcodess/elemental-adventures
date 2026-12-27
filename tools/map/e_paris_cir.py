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
b=B(565.5,325.6,-14); b.box(16,7,0,7.4,"tent2","tent2"); [b.box(.7,.6,.6,8.4,"tentg","tentg",cx=x,cy=-3.6) for x in (-7.8,-3.4,3.4,7.8)]; b.box(17,1.2,7.0,8.6,"tentg","tentg",cy=-3.5); b.face([(-8.6,-4.15,8.6),(8.6,-4.15,8.6),(6.4,-4.15,11.2),(0,-4.15,13.2),(-6.4,-4.15,11.2)],"tent"); b.face([(-8.6,-3.5,8.6),(-6.4,-3.5,11.2),(0,-3.5,13.2),(6.4,-3.5,11.2),(8.6,-3.5,8.6)],"tent2"); [b.box(2.9,.1,.4,4.8,"winlit","winlit",cx=x,cy=-3.55) for x in (-5.6,0,5.6)]; b.awning((-8,-3.7),(8,-3.7),6.8,2.6,1.4,"tent","aw1"); [ball(b,-8.4+k*.84,-4.3,8.75,.2,.2,.2,"bulbs",5,4) for k in range(21)]; ring(b,0,-4.2,12.0,.9,.14,"gold2",axis="y",n=18,m=5); b.prism(b.rect(17.6,7.6),7.4,7.9,"tentg","tent"); b.done("marquee")
import math as _m
t14=_m.radians(-14); mx_,my_=565.5+(-(4.4))*_m.sin(-t14),325.6+4.4*_m.cos(t14); letter("LE CIRQUE FANTASTIQUE",mx_-.0,-my_,9.0,1.25,-14,"bulbs",d=.16); solid.append(aff.rotate(sbox(557,321,574,330),14,origin=(565.5,325.6)))
