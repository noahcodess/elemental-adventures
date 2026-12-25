# helpers for painting roads, lots and paving; run inside a scene script that has g, BB and the plan
def bond(w,h,v=60):
    def d(L,f): x0,y0,x1,y1=BB; [dr(L,f,[(x0,y),(x1,y)],v) for y in np.arange(y0,y1,h)]; [dr(L,f,[(x+(i%2)*w/2,y),(x+(i%2)*w/2,y+h)],v) for i,y in enumerate(np.arange(y0,y1,h)) for x in np.arange(x0,x1,w)]
    return d
def slant(s,v=52):
    def d(L,f): x0,y0,x1,y1=BB; h=y1-y0; [dr(L,f,[(x,y0),(x+h,y1)],v) for x in np.arange(x0-h,x1,s)]; [dr(L,f,[(x,y0),(x-h,y1)],v) for x in np.arange(x0,x1+h,s)]
    return d
def boards(s=1.1,v=88): return lambda L,f:[dr(L,f,[(BB[0],y),(BB[2],y)],v) for y in np.arange(BB[1],BB[3],s)]
def grid(s,v=40): return lambda L,f:[dr(L,f,[(BB[0],y),(BB[2],y)],v) for y in np.arange(BB[1],BB[3],s)]+[dr(L,f,[(x,BB[1]),(x,BB[3])],v) for x in np.arange(BB[0],BB[2],s)]
def polys(q): return [q] if q.geom_type=="Polygon" else [z for z in getattr(q,"geoms",[]) if z.geom_type=="Polygon"]
def lay(q,cols,lines=None,rim="#b3a48f",**k):
    global BB
    for z in polys(q):
        if z.area>.5: BB=[math.floor(v/12)*12 for v in z.bounds[:2]]+[z.bounds[2]+2,z.bounds[3]+2]; g.lay(z,cols,(14,4),edge=.16,rim=rim,lines=lines,shadow=.25,**k)
B4=lambda *p:cv(*p,n=6); S0=lambda x,y,w,d:sbox(x-w/2,y-d/2,x+w/2,y+d/2)
W_="#f1f1ec"; Y_="#edc95c"; jx=None
def stripe(l,c,w,dash=None,cut="jx"):
    cut=jx if isinstance(cut,str) else cut
    q=l.difference(cut) if cut is not None else l
    for z in ([q] if q.geom_type=="LineString" else q.geoms):
        if z.length>2: g.line(list(z.coords),c,w,dash)
def par(l,d): q=l.parallel_offset(abs(d),"left" if d>0 else "right"); return q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length)
def arrow(x,y,a,s=1.0):
    t=math.radians(a); u=(math.cos(t),math.sin(t)); n=(-u[1],u[0]); P=lambda f,k:(x+u[0]*f*s+n[0]*k*s,y+u[1]*f*s+n[1]*k*s); g.line([P(-2,0),P(1.2,0)],W_,.3*s); g.line([P(.7,-.85),P(2,0),P(.7,.85)],W_,.34*s)
def zebra(x,y,L,ax):   # ax: the way people walk
    for i in range(4): o=-1.45+i*.96; g.line([(x-L/2,y+o),(x+L/2,y+o)] if ax=="x" else [(x+o,y-L/2),(x+o,y+L/2)],W_,.5)
def word(t,x,y,h,rot=0):
    s=h*g.k/22; (w,hh),_b=cv2.getTextSize(t,cv2.FONT_HERSHEY_DUPLEX,s,2); q=int(max(w,hh)*.6)+8; m=np.zeros((2*q,2*q),np.uint8); cv2.putText(m,t,(q-w//2,q+hh//2),cv2.FONT_HERSHEY_DUPLEX,s,255,max(1,int(g.k*.28)),cv2.LINE_AA); m=cv2.warpAffine(m,cv2.getRotationMatrix2D((q,q),rot,1),(2*q,2*q)); X,Y=int((x-g.o[0])*g.k),int((y-g.o[1])*g.k); v=g.im[Y-q:Y+q,X-q:X+q]; a=(m/np.float32(255))[...,None]; v[:]=v*(1-a)+np.array([241,241,236],np.float32)*a
STALL=[]; GREEN=[]; SPINE=[]
def lot(l,mids,blue):
    a,b,c,d=l.bounds; y=b+8
    while y<d-5:
        n=int((c-a)//44); ends=[a+3.4,c-7.4]+[a+3.4+(c-7.4-a-3.4)*i/n for i in range(1,n)]; ends=[u for u in ends if all(abs(u+2-m)>8 for m in mids)]
        for u in ends: q=sbox(u,y-4.4,u+4,y+4.4).buffer(-1.4).buffer(1.4); GREEN.append(q); g.lay(q,("#77a848","#90bd5c"),edge=.2,rim="#e2dfd4",shadow=.2)
        x=a+8.2
        while x<c-8.6:
            if any(abs(x+1.45-m)<3.4 for m in mids) or any(u-2.6<x<u+3.9 for u in ends): x+=1.45; continue
            for s in (-1,1):
                bl=blue(x,y,s); STALL.append((x+1.45,y+s*2.45,bl))
                if bl: g.lay(sbox(x+.15,min(y,y+s*4.8),x+2.75,max(y,y+s*4.8)),("#3b78b8","#4a86c4"),edge=0,shadow=0)
            [g.line([(xx,y-4.8),(xx,y+4.8)],"#e9ebec",.2) for xx in (x,x+2.9)]; g.line([(x,y),(x+2.9,y)],"#e9ebec",.2); x+=2.9
        for m in mids:
            g.lay(sbox(m-1.6,y-5,m+1.6,y+5),("#cfcdc4","#dedcd3"),edge=.1,shadow=.1)
            if y+12<d: [g.line([(m-1.1+i*1.1,y+5.6),(m-1.1+i*1.1,y+11.8)],W_,.5) for i in range(3)]
        if y+12<d: [arrow(x,y+8.7,0 if int((y-b)/17.6)%2 else 180,.8) for x in range(int(a)+16,int(c)-10,34) if all(abs(x-m)>5 for m in mids)]
        y+=17.6
