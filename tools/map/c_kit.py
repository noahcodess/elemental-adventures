# ═════════ parts for Celestial Park: water in every shape, moon lamps, domed shelters, glass roofs
CQ=random.Random(17)
_k=open("f_kit.py").read(); exec(_k[_k.index("def people("):_k.index("def board(")].replace("FQ.","CQ.")); from PIL import ImageFont as _IF; exec(_k[_k.index("def arctext("):_k.index("def arcband(")])
for n_,c_,e_ in (("orb","#fff6da",1.4),("starl","#f3fbff",2.0),("cglow","#ffdf9a",.8),("cblue","#9fd8ff",1.0),("cviol","#c9b4ff",.9)): M(n_,c_,.4,.02,1,0,emit=e_)
M("jet","#f4fbff",.35,.02,1,0,emit=.75); M("foamw","#ffffff",.5,.02,1,0,emit=.5); M("cst","#e7e0d2",.85,.08,.5,.2); M("cst2","#d3cab8",.88,.1,.5,.25); M("cst3","#f4efe4",.8,.05); M("cnv","#26406f",.5,.12,.5,.1,spec=.5); M("cnv2","#1a2d52",.5,.12,.5,.1,spec=.5)
M("cgold","#d9ac4a",.3,.12,.5,.1,metal=.55,spec=.8); M("cbrs","#a98245",.4,.16,.5,.15,metal=.5,spec=.6); M("cteal","#5f9c9f",.65,.16,.4,.4,"seam",.55); M("cteald","#467f86",.65,.16,.4,.4,"seam",.55); M("cirn","#3a4a5e",.5,.1,spec=.5); M("cwhi","#f3f2ec",.5,.05,spec=.4)
M("gls0","#a9dcee",.06,.16,.2,0,spec=1); M("gls1","#7fc0dd",.06,.2,.2,0,spec=1); M("gls2","#c8ecf5",.06,.14,.2,0,spec=1); M("glsw","#ffe0a0",.25,.1,.4,0,emit=.5); M("cblk","#5b6fa0",.92,.14,.7,.3,"course",1.3); M("cblk2","#46588a",.92,.14,.7,.3,"course",1.3); M("cviole","#6a5a9c",.7,.16,.5,.4,"course",1.6); M("cpool","#2c74c8",.06,.2,.5,.12,spec=1); M("cpool2","#4fa5e2",.06,.2,.5,.12,spec=1); M("cred2","#c4573f",.8,.1); M("cor","#e08a3c",.7,.1); M("cpk","#e9a3b4",.7,.1); M("smk","#e9ebee",.9,.05,1,0,emit=.1)
_done1=B.done
def _done2(s,name="o",hide=False):   # water goes in an object of its own: no ink around it and no shadow under it
    o=_done1(s,name,hide); j=getattr(s,"_j",None)
    if j is not None and j.f: q=_done1(j,"jets"); q.pass_index=1; q.visible_shadow=False
    return o
B.done=_done2
def J_(b):
    if not hasattr(b,"_j"): b._j=B(); b._j.at=b.at; b._j.rot=b.rot
    b._j.T=getattr(b,"T",None); return b._j
def jet(b,x,y,h,r=.15,z=.1):   # one jet straight up. x, y are plan numbers from the middle of b
    y=-y; b=J_(b); r*=1.15; tube(b,[(x,y,z),(x,y,z+h*.6),(x,y,z+h*.9),(x,y,z+h)],[r*.8,r,r*.85,r*.2],"jet",5,False); ball(b,x,y,z+h*.97,r*1.35,r*1.35,r*1.8,"jet",6,4)
    for a in np.arange(0,6.2,1.26): c,s=math.cos(a),math.sin(a); tube(b,[(x+r*c,y+r*s,z+h*.95),(x+(r*2+h*.05)*c,y+(r*2+h*.05)*s,z+h*.86),(x+(r*2.8+h*.09)*c,y+(r*2.8+h*.09)*s,z+h*.5)],[r*.45,r*.4,r*.1],"jet",3,False)
    b.cyl(r*2.2,z-.06,z,"foamw","foamw",cx=x,cy=y,n=9)
def arc(b,x0,y0,x1,y1,h,r=.12,z0=.3,z1=.1,n=9):   # a jet that jumps from one spot to another
    b=J_(b); r*=1.1
    tube(b,[(x0+(x1-x0)*t,-(y0+(y1-y0)*t),z0+(z1-z0)*t+4*h*t*(1-t)) for t in np.linspace(0,1,n)],[r*(.8+.5*t) for t in np.linspace(0,1,n)],"jet",5,False); b.cyl(r*2.5,z1-.03,z1+.03,"foamw","foamw",cx=x1,cy=-y1,n=8)
def curb(b,q,w=.8,h=.6,m="cst3",m2="cst2"): block(b,q.buffer(w).difference(q),0,h,m2,m)   # the stone edge of a pool
def bowl(b,x,y,r,z,h=.5,m="cst3"): y=-y; b.cyl(r*.35,z-h*1.6,z-h,m,m,cx=x,cy=y,n=18,r1=r*.5); b.cyl(r*.5,z-h,z,m,m,cx=x,cy=y,n=26,r1=r); b.cyl(r*.9,z-.02,z+.03,"cpool2","cpool2",cx=x,cy=y,n=26)
def spill(b,x,y,r0,z0,r1,z1,n=22):   # water running over the edge of a bowl
    b=J_(b); y=-y; [tube(b,[(x+r0*math.cos(a),y+r0*math.sin(a),z0),(x+(r0+(r1-r0)*.7)*math.cos(a),y+(r0+(r1-r0)*.7)*math.sin(a),z0-(z0-z1)*.35),(x+r1*math.cos(a),y+r1*math.sin(a),z1)],[.16,.14,.10],"jet",4,False) for a in np.linspace(0,6.2832,n,endpoint=False)]
def star3(b,x,y,z,r,th=.4,m="cgold",yaw=0,k=5,q=.42,flat=False):   # a five-pointed star standing up
    P_=[(r*(1 if i%2==0 else q)*math.sin(i*math.pi/k),r*(1 if i%2==0 else q)*math.cos(i*math.pi/k)) for i in range(2*k)]; T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(x,y,z,yaw,0,90 if not flat else 0)
    b.prism(P_[::-1],-th/2,th/2,"cbrs",m); b.face([(p[0],p[1],-th/2) for p in P_],m); b.T=T0
def sphere_(b,x,y,z,r,m,ringm=None): ball(b,x,y,z,r,r,r,m,18,12); ring(b,x,y,z,r*1.55,r*.09,ringm,n=26,m=5) if ringm else None
def mlamp(x,y,z=0,h=4.6):   # a lamp like a moon in a ring
    b=B(x,y); b.cyl(.36,z,z+.6,"cirn","cbrs",n=8,r1=.2); b.cyl(.1,z+.6,z+h,"cirn",n=6); ball(b,0,0,z+h+.5,.46,.46,.46,"orb",10,7); ring(b,0,0,z+h+.5,.72,.07,"cgold",axis="y",n=16,m=4); b.done("mlamp"); solid.append(Point(x,y).buffer(.35))
def cbench(b,x,y,yaw,L=2.3,m="wood"):   # yaw 0 looks down the page
    T0=getattr(b,"T",None); b.T=move(x,-y,0,yaw); b.box(L,.62,.40,.52,m,m); b.box(L,.1,.6,1.05,m,m,cy=.32); [b.box(.14,.62,0,.42,"cirn","cirn",cx=s*(L/2-.3)) for s in (-1,1)]; b.T=T0
def domeroof(b,r,z,h,m0,m1,rib="cgold",n=24,k=6,cx=0,cy=0,every=2,tip=True):   # a dome in slices, with gold ribs
    P_=lambda i,j:(cx+r*math.cos(j/k*1.5)*math.cos(6.2832*i/n),cy+r*math.cos(j/k*1.5)*math.sin(6.2832*i/n),z+h*math.sin(j/k*1.5)/math.sin(1.5))
    for i in range(n):
        for j in range(k): b.face([P_(i,j),P_(i+1,j),P_(i+1,j+1),P_(i,j+1)],(m0,m1)[i%2],False)
        if i%every==0: tube(b,[tuple(Vector(P_(i,j))+Vector((0,0,.06))) for j in range(k+1)],max(.05,r*.012),rib,4,False)
    b.cyl(r*.1,z+h*.98,z+h*1.02+.1,rib,rib,cx=cx,cy=cy,n=12); (b.cyl(.09,z+h,z+h+r*.25+.5,rib,cx=cx,cy=cy,n=5),ball(b,cx,cy,z+h+r*.25+.6,.05*r+.12,.05*r+.12,.05*r+.12,rib,8,6)) if tip else None
def kiosk(x,y,r=3.2,c=("cteal","cteald"),seat_=True,h=3.4):   # a round shelter with a segmented dome
    b=B(x,y); b.cyl(r*1.04,0,.18,"cst2","cst3",n=24); [b.cyl(.13,.18,h,"cwhi",cx=r*.86*math.cos(a),cy=r*.86*math.sin(a),n=7) for a in np.arange(.26,6.3,.7854)]; ring(b,0,0,h,r*.92,.14,"cgold",n=28,m=5); domeroof(b,r*1.12,h,r*.62,*c,n=16,k=4,every=2)
    if seat_: b.cyl(r*.44,.18,.65,"cst3","wood",n=14); 
    b.done("kiosk"); solid.append(Point(x,y).buffer(r*1.05))
def parasol(b,x,y,c1="cnv",c2="cwhi",r=1.7,z=2.5):
    y=-y; b.cyl(.06,0,z+.5,"cwhi",cx=x,cy=y,n=5); [b.face([(x+r*math.cos(a),y+r*math.sin(a),z),(x+r*math.cos(a+.7854),y+r*math.sin(a+.7854),z),(x,y,z+.75)],c1 if i%2 else c2) for i,a in enumerate(np.arange(0,6.2,.7854))]; b.cyl(.55,.72,.8,"cst3","wood",cx=x,cy=y,n=12); [b.cyl(.24,0,.46,"cirn","wood",cx=x+1.05*math.cos(a),cy=y+1.05*math.sin(a),n=8) for a in (0.8,2.37,3.94,5.5)]
def arcade(b,x0,x1,y,z0,z1,n,m="cwhi",gl="gls1",gold=True,lit=.35):   # a row of tall glass bays between white posts, on a front at local y
    w=(x1-x0)/n
    for i in range(n):
        u=x0+w*(i+.5); g_="glsw" if CQ.random()<lit else gl; r_=w*.38; za=z1-r_-.35; b.face([(u-r_,y-.12,z0+.15),(u+r_,y-.12,z0+.15)]+[(u+r_*math.cos(a),y-.12,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,9)],g_); tube(b,[(u-r_,y-.16,z0+.15)]+[(u-r_*math.cos(a),y-.16,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,9)]+[(u+r_,y-.16,z0+.15)],.09,"cgold" if gold else m,4,False); [b.box(.07,.06,z0+.1,za+r_*.8,m,m,cx=u+q,cy=y-.15) for q in (-r_*.33,r_*.33)]
    [b.box(.34,.4,z0,z1,m,m,cx=x0+w*i,cy=y-.1) for i in range(n+1)]
def glassvault(b,w,d,z,h,cx=0,cy=0,n=14,bay=3.0,rib="cwhi",big="cgold",ends=True):   # a barrel roof of glass panes in white iron, ridge along x
    a=d/2; q=lambda i:(cy-a*math.cos(math.pi*i/n),z+h*math.sin(math.pi*i/n)); k=max(2,round(w/bay)); x0=cx-w/2
    for j in range(k):
        for i in range(n): (y0,z0),(y1,z1)=q(i),q(i+1); xa,xb=x0+w*j/k,x0+w*(j+1)/k; b.face([(xa,y0,z0),(xb,y0,z0),(xb,y1,z1),(xa,y1,z1)],CQ.choice(("gls0","gls0","gls1","gls2","gls2","glsw") if CQ.random()<.5 else ("gls0","gls1","gls2")))
    for j in range(k+1): tube(b,[(x0+w*j/k,*q(i)) for i in range(n+1)],.17 if j%4==0 else .09,big if j%4==0 else rib,4,False)
    for i in range(1,n): tube(b,[(x0,*q(i)),(x0+w,*q(i))],.12 if i==n//2 else .055,big if i==n//2 else rib,4,False)
    if ends:
        for s in (-1,1): p=[(x0 if s<0 else x0+w,*q(i)) for i in range(n+1)]; b.face(p if s>0 else p[::-1],"gls1"); [tube(b,[((x0 if s<0 else x0+w)+s*.08,cy,z),((x0 if s<0 else x0+w)+s*.08,*q(i))],.07,rib,4,False) for i in range(1,n,2)]
def signb(b,x,y,w,t,z,h,yaw=0,m="cnv",mat="orb",font="cinzel",k=1.7,rim="cgold",d=.12):   # a name board in plan numbers, centered, facing yaw
    q=B(x,y,yaw); q.box(w,.34,z,z+h*k,m,m); [q.box(w+.3,.44,v-.08,v+.08,rim,rim) for v in (z,z+h*k)]; q.done("sign"); a=math.radians(yaw); sgn(t,x+.3*math.sin(a),y+.3*math.cos(a),z+h*(k-1)*.5+h*.06,h,yaw,mat,font,d)
