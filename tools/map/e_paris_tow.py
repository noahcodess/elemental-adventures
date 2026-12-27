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
