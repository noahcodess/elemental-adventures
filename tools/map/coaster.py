# ═════════ coaster tracks. Points are plan x, y and height; the track banks by itself from its speed and curves
NOSUP=prep(U([lands2,WLK,pst,elane,tramw,links]).buffer(.5))
def cat_(P,closed=True,step=.9):   # a smooth line through the points, evenly spaced
    P=np.array(P,float); n=len(P); out=[]
    for i in range(n if closed else n-1):
        p0,p1,p2,p3=(P[(i-1)%n],P[i],P[(i+1)%n],P[(i+2)%n]) if closed else (P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)])
        t0=0; d=lambda a,b:max(1e-4,np.linalg.norm(b-a)**.5); t1=t0+d(p0,p1) if np.linalg.norm(p1-p0)>0 else t0+1e-3; t2=t1+d(p1,p2); t3=t2+(d(p2,p3) if np.linalg.norm(p3-p2)>0 else 1e-3)
        for t in np.linspace(t1,t2,24,endpoint=False):
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1; A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3; B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3; out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    Q=np.array(out+([out[0]] if closed else [P[-1]])); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; m=max(8,int(s[-1]/step)); u=np.linspace(0,s[-1],m+1); R_=np.stack([np.interp(u,s,Q[:,k]) for k in range(3)],1); return R_[:-1] if closed else R_
def loop_(x,y,z,r,dx,shift):   # a vertical loop you can see from the front: travels toward dx, moves sideways by shift
    return [(x+dx*r*math.sin(a)*(1.0-.12*math.sin(a/2)),y+shift*a/6.283,z+r*1.16*(1-math.cos(a))) for a in np.linspace(.55,5.73,11)]
def track(P,closed=True,rail="cgrn",spine="cgrn",style="bm",sup="cwht",v0=17,every=9.5,colors=None,skip=(),fins=(),gauge=.72,scale=1.0,hide=None,rr=.17):
    P=np.array(P,float); W=np.stack([P[:,0],-P[:,1],P[:,2]],1); n=len(W); idx=lambda i:(i%n if closed else max(0,min(n-1,i)))
    T=np.array([W[idx(i+1)]-W[idx(i-1)] for i in range(n)]); T/=np.linalg.norm(T,axis=1)[:,None]; C=np.array([(T[idx(i+2)]-T[idx(i-2)])/max(1e-3,np.linalg.norm(W[idx(i+2)]-W[idx(i-2)])) for i in range(n)]); ztop=W[:,2].max(); v2=np.maximum(60,v0**2+19.6*(ztop-W[:,2])*.55-19.6*ztop*.28)
    Up=np.array([0,0,9.8])+C*v2[:,None]; ker=np.ones(9)/9; Up=np.stack([np.convolve(np.r_[Up[-8:,k],Up[:,k],Up[:8,k]] if closed else np.r_[[Up[0,k]]*8,Up[:,k],[Up[-1,k]]*8],ker,"same")[8:-8] for k in range(3)],1); Up-=(Up*T).sum(1)[:,None]*T; Up/=np.linalg.norm(Up,axis=1)[:,None]; S_=np.cross(T,Up)
    vis=[not (hide and hide(P[i][0],P[i][1],P[i][2])) for i in range(n)]; rng=n if closed else n-1; b=B(); V=lambda v:tuple(float(q) for q in v)
    col=(lambda i:colors[int(i/rng*len(colors)*3)%len(colors)]) if colors else None
    def runs(off,r,m,nn):   # tubes along the track, broken where it goes inside something, or by color
        i=0
        while i<rng:
            if not vis[i]: i+=1; continue
            j=i; c0=col(i) if col else m
            while j<rng and vis[j] and (not col or col(j)==c0) and j-i<60: j+=1
            tube(b,[V(W[idx(k)]+off(idx(k))) for k in range(i,j+1)],r*scale,c0 if col else m,nn,False); i=j
    g_=gauge*scale; runs(lambda k:S_[k]*g_,rr,rail,6); runs(lambda k:-S_[k]*g_,rr,rail,6)
    if style=="bm":     # one square box spine under the rails, with V-shaped ties
        hw,hh=.34*scale,.36*scale; dn=-1.05*scale
        for i in range(rng):
            if not (vis[i] and vis[idx(i+1)]): continue
            j=idx(i+1); q=lambda k:[W[k]+Up[k]*(dn+a*hh)+S_[k]*c*hw for a,c in ((-1,-1),(-1,1),(1,1),(1,-1))]; q0,q1=q(i),q(j)
            for e in range(4): f=(e+1)%4; b.face([V(q0[e]),V(q0[f]),V(q1[f]),V(q1[e])],spine); b.face([V(q1[e]),V(q1[f]),V(q0[f]),V(q0[e])],spine)
        for i in range(0,rng,2):
            if vis[i]: [stick(b,V(W[i]+S_[i]*s*g_),V(W[i]+Up[i]*(dn+hh)),.09*scale,spine,4) for s in (-1,1)]
    elif style=="flat":  # low launch track: two rails, cross ties and two slim beams
        runs(lambda k:S_[k]*g_*.5-Up[k]*.62*scale,.14,spine,5); runs(lambda k:-S_[k]*g_*.5-Up[k]*.62*scale,.14,spine,5)
        for i in range(0,rng,2):
            if vis[i]: c=col(i) if col else spine; stick(b,V(W[i]+S_[i]*g_),V(W[i]-S_[i]*g_),.08*scale,c,4); [stick(b,V(W[i]+S_[i]*g_*s),V(W[i]+S_[i]*g_*s*.5-Up[i]*.62*scale),.06*scale,c,4) for s in (-1,1)]
    elif style=="tri":   # three-tube lattice track for the family launch coaster
        runs(lambda k:-Up[k]*1.1*scale,rr+.03,spine,6)
        for i in range(0,rng,2):
            if not vis[i]: continue
            c=col(i) if col else spine; stick(b,V(W[i]+S_[i]*g_),V(W[i]-S_[i]*g_),.08*scale,c,4); j=idx(i+1); [stick(b,V(W[i]+S_[i]*g_*s),V(W[j]-Up[j]*1.1*scale),.08*scale,c,4) for s in (-1,1)]
    for a,z in fins:     # launch motors between the rails
        for i in range(int(a*rng),int(z*rng)):
            if vis[i] and i%2==0: q=W[i]-Up[i]*.12; b.face([V(q+S_[i]*.22-T[i]*.6),V(q+S_[i]*.22+T[i]*.6),V(q-S_[i]*.22+T[i]*.6),V(q-S_[i]*.22-T[i]*.6)],"fl6" if (i//2)%2 else "alu"); b.face([V(q-S_[i]*.22-T[i]*.6),V(q-S_[i]*.22+T[i]*.6),V(q+S_[i]*.22+T[i]*.6),V(q+S_[i]*.22-T[i]*.6)],"fl6" if (i//2)%2 else "alu")
    b.done("track"); b=B(); b.fine=True; st=max(2,int(every/np.linalg.norm(W[1]-W[0])))
    for i in range(st//2,rng,st):   # supports: one column, or an A-frame where it is high
        if not vis[i] or W[i][2]<1.6: continue
        q=W[i]-Up[i]*((1.35 if style=="bm" else 1.05)*scale); 
        if any(math.hypot(q[0]-u,-q[1]-v)<w for u,v,w in skip) or q[2]<.6: continue
        if NOSUP.contains(Point(float(q[0]),-float(q[1]))): continue
        if Up[i][2]<-.2: q=W[i]-Up[i]*1.3
        side=np.array([S_[i][0],S_[i][1],0]); side/=max(1e-3,np.linalg.norm(side)); r_=(.34 if style=="bm" else .24)*scale
        if W[i][2]>9: [stick(b,V(q),(float(q[0]+side[0]*s*q[2]*.2),float(q[1]+side[1]*s*q[2]*.2),0),r_,sup,8) for s in (-1,1)]
        else: tube(b,[V(q),(float(q[0]),float(q[1]),0)],r_,sup,8)
        [b.cyl(r_*2.0,0,.35,"concrete","concrete",cx=float(q[0]+side[0]*s*q[2]*.2*(W[i][2]>9)),cy=float(q[1]+side[1]*s*q[2]*.2*(W[i][2]>9)),n=8) for s in ((-1,1) if W[i][2]>9 else (0,))]
    b.done("supports"); return W,T,Up,S_
def cars_(W,T,Up,S_,i0,n,gap,fn):   # a train: fn(b,k) draws one car around the origin, x forward, z up
    for k in range(n):
        i=int(i0-k*gap)%len(W); b=B(); fn(b,k); o=b.done("car"); M4=Matrix(((T[i][0],-S_[i][0],Up[i][0],W[i][0]),(T[i][1],-S_[i][1],Up[i][1],W[i][1]),(T[i][2],-S_[i][2],Up[i][2],W[i][2]),(0,0,0,1))); o.matrix_basis=M4
