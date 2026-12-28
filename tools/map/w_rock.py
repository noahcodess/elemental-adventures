# ═════════ the canyon of Tempest Ridge, built like stacked blocks: ledges, flat tops, and colored layers in every cliff. And the dark rock in the lagoon
def strata(name,flat,flat2,layers,lay_=1.7,moss=None):   # the cliffs show their layers by height, the flat tops are sand
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K_=m.node_tree.links; b=N["Principled BSDF"]; b.inputs["Roughness"].default_value=.95; b.inputs["Specular IOR Level"].default_value=.12
    ge=N.new("ShaderNodeNewGeometry"); sp=N.new("ShaderNodeSeparateXYZ"); K_.new(ge.outputs["Position"],sp.inputs[0]); sn=N.new("ShaderNodeSeparateXYZ"); K_.new(ge.outputs["True Normal"],sn.inputs[0])
    n1=N.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value=.09; n1.inputs["Detail"].default_value=5; K_.new(ge.outputs["Position"],n1.inputs["Vector"]); n2=N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=.8; n2.inputs["Detail"].default_value=6; K_.new(ge.outputs["Position"],n2.inputs["Vector"])
    mt=lambda op,a,c:(lambda q:([K_.new(v,q.inputs[i]) if hasattr(v,"links") else setattr(q.inputs[i],"default_value",v) for i,v in enumerate((a,c))],setattr(q,"operation",op),q.outputs[0])[-1])(N.new("ShaderNodeMath"))
    t=mt("FRACT",mt("DIVIDE",mt("ADD",sp.outputs[2],mt("MULTIPLY",n1.outputs[0],5.0)),lay_*len(layers)),0); rp=N.new("ShaderNodeValToRGB"); E=rp.color_ramp; n=len(layers); E.elements[0].position=0; E.elements[0].color=lin(layers[0]); E.elements[1].position=.985; E.elements[1].color=lin(layers[0])
    for i in range(n): p=i/n; e=E.elements.new(max(.001,p+.02)); e.color=lin(layers[i]); e=E.elements.new(min(.98,p+1/n-.02)); e.color=lin(layers[i])
    K_.new(t,rp.inputs[0]); r2=N.new("ShaderNodeValToRGB"); r2.color_ramp.elements[0].position=.36; r2.color_ramp.elements[1].position=.66; r2.color_ramp.elements[0].color=lin(flat); r2.color_ramp.elements[1].color=lin(flat2); K_.new(n1.outputs[0],r2.inputs[0])
    mix=lambda a,c,f,ty="MIX":(lambda q:(setattr(q,"data_type","RGBA"),setattr(q,"blend_type",ty),K_.new(f,q.inputs[0]) if hasattr(f,"links") else setattr(q.inputs[0],"default_value",f),K_.new(a,q.inputs[6]),K_.new(c,q.inputs[7]) if hasattr(c,"links") else setattr(q.inputs[7],"default_value",c),q.outputs[2])[-1])(N.new("ShaderNodeMix"))
    up=mt("MULTIPLY",mt("SUBTRACT",sn.outputs[2],.62),5.0); up=mt("MAXIMUM",mt("MINIMUM",up,1.0),0.0); c=mix(rp.outputs[0],r2.outputs[0],up)
    if moss: f=mt("MAXIMUM",mt("MINIMUM",mt("MULTIPLY",mt("SUBTRACT",mt("MULTIPLY",n1.outputs[0],up),.48),9.0),.85),0.0); c=mix(c,lin(moss),f)
    r3=N.new("ShaderNodeValToRGB"); r3.color_ramp.elements[0].position=.3; r3.color_ramp.elements[1].position=.7; r3.color_ramp.elements[0].color=(.72,.70,.68,1); r3.color_ramp.elements[1].color=(1.12,1.1,1.08,1); K_.new(n2.outputs[0],r3.inputs[0]); c=mix(c,r3.outputs[0],1.0,"MULTIPLY"); K_.new(c,b.inputs["Base Color"])
    bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.4; K_.new(n2.outputs[0],bp.inputs["Height"]); K_.new(bp.outputs[0],b.inputs["Normal"]); MATS[name]=m
strata("cany","#d29a58","#c2834a",("#a9552f","#c97f45","#8f412a","#dba061","#b56a3b","#cf8c52")); strata("slat2","#7b8688","#667276",("#4d575f","#5f6b73","#424b53","#6f7b82","#566169"),1.9,"#5d7a48")
def heights(plates,cuts,seed=4,cell=5.0,jit=1.9,steps=(.36,.70,1.0),ledge=2.6,rise=1.0,q=2.0,soft=.55):
    g_=U([p for p,_ in plates]); x0,y0,x1,y1=[math.floor(v) for v in g_.buffer(3).bounds]; W,H=int((x1-x0)*q),int((y1-y0)*q); rs=np.random.RandomState(seed)
    def ras_(p):
        m=np.zeros((H,W),np.uint8)
        for z in polys(p):
            if z.is_empty: continue
            cv2.fillPoly(m,[((np.array(z.exterior.coords)-(x0,y0))*q).astype(np.int32)],1)
            for h in z.interiors: cv2.fillPoly(m,[((np.array(h.coords)-(x0,y0))*q).astype(np.int32)],0)
        return m
    n=int(W*H/(cell*q)**2); m=np.ones((H,W),np.uint8); m[rs.randint(0,H,n),rs.randint(0,W,n)]=0; _,lb=cv2.distanceTransformWithLabels(m,cv2.DIST_L1,5,labelType=cv2.DIST_LABEL_PIXEL); J=rs.uniform(-1,1,lb.max()+1).astype(np.float32)[lb]; T_=rs.uniform(-1,1,lb.max()+1).astype(np.float32)[lb]
    dt=lambda p:cv2.distanceTransform(np.pad(p,1),cv2.DIST_L2,5)[1:-1,1:-1]/q
    ct=cv2.distanceTransform(1-ras_(U(cuts)),cv2.DIST_L2,5)/q if cuts else None; Z=np.zeros((H,W),np.float32)
    for p,h in plates:
        d=dt(ras_(p)); d=np.minimum(d,ct) if ct is not None else d; e=np.where(d>0,d+J*jit,0); z=np.zeros_like(e); a=0
        for k,s_ in enumerate(steps): b0=steps[k-1] if k else 0; z=np.maximum(z,np.where(e>a,h*b0+np.minimum((e-a)*h*.9/rise,h*(s_-b0)),0)); a+=rise+ledge
        Z=np.maximum(Z,np.where(d>.4,z,0))
    Z=np.where(Z>.4,Z+T_*.45,0); Z=np.maximum(Z,0); return x0,y0,q,cv2.GaussianBlur(Z,(0,0),soft)
HM=[]
def rockmesh(x0,y0,q,Z,mat,name):
    H,W=Z.shape; X,Y=np.meshgrid(x0+(np.arange(W)+.5)/q,y0+(np.arange(H)+.5)/q); idx=np.full((H,W),-1); cell_=np.maximum(np.maximum(Z[:-1,:-1],Z[1:,:-1]),np.maximum(Z[:-1,1:],Z[1:,1:]))>.12; use=np.zeros((H,W),bool)
    for a,c in ((0,0),(1,0),(0,1),(1,1)): use[a:H-1+a,c:W-1+c]|=cell_
    idx[use]=np.arange(use.sum()); zz=np.where(Z>.12,Z,-.3); V=np.stack([X[use],-Y[use],zz[use]],1); j,i=np.nonzero(cell_); F=np.stack([idx[j+1,i],idx[j+1,i+1],idx[j,i+1],idx[j,i]],1)
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set("co",V.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set("vertex_index",F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start",np.arange(0,len(F)*4,4,dtype=np.int32)); me.polygons.foreach_set("loop_total",np.full(len(F),4,np.int32)); me.update(calc_edges=True); me.materials.append(MATS[mat]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); HM.append((x0,y0,q,Z)); print(name,len(F),"faces"); return o
def zrock(x,y):
    r=0
    for x0,y0,q,Z in HM:
        i,j=int((x-x0)*q),int((y-y0)*q)
        if 0<=j<Z.shape[0] and 0<=i<Z.shape[1]: r=max(r,float(Z[j,i]))
    return r
def mesas(reg,n,lo,hi,seed,size,far):
    Q=random.Random(seed); rp=prep(reg.buffer(-6)); x0,y0,x1,y1=reg.bounds; o=[]; dg=math.hypot(x1-x0,y1-y0)
    for _ in range(n*40):
        if len(o)>=n: break
        x,y=Q.uniform(x0,x1),Q.uniform(y0,y1)
        if not rp.contains(Point(x,y)): continue
        t=1-min(1,math.dist((x,y),far)/dg*1.5); h=lo+(hi-lo)*min(1,max(0,.62*t+.45*Q.random())); r=Q.uniform(*size); o.append((blob(x,y,r,r*Q.uniform(.55,.8),Q.randrange(999),.22).intersection(reg.buffer(-3)),h))
    return [z for z in o if not z[0].is_empty]
GAPB=sbox(162.4,222,169.6,252)   # where the bridge to the loading island goes through the rim
RAFTOPEN=[]; WST_=[]   # filled in by the desert file's plan
DBLD=U([sbox(MINE[0]-20,MINE[1]-10,MINE[0]+20,MINE[1]+10),DST.buffer(DSW+12.6).intersection(sbox(96,190,212,262)),DST.buffer(DSW+3.4),desert.buffer(2.6)])
SPIRES=[(blob(x,y,r,r*.8,i+50,.2),h) for i,(x,y,r,h) in enumerate(((58,142,5.4,31),(96,121,4.6,27),(46,158,4.4,28),(172,136,5.4,28),(192,146,4.4,24),(46,232,4.6,27),(44,284,4.2,23),(124,124,4.2,24),(84,308,3.8,20)))]
x0_,y0_,q_,Z_=heights(CANYON+mesas(canyon,13,9,20,7,(9,19),(70,130))+mesas(canyon,17,13,27,21,(4.5,9),(70,130))+SPIRES,[DBLD,PRM.buffer(3),POOL.buffer(2.4),RAPIDS.buffer(6.4),GAPB,pirate.buffer(4),abyss.buffer(3),LG.buffer(9)]); rockmesh(x0_,y0_,q_,Z_,"cany","canyon"); ZC=(x0_,y0_,q_,Z_)
lo_=(Z_>1.2).astype(np.uint8); cs_,_=cv2.findContours(lo_,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); ROCKF=U([PC([(x0_+p[0][0]/q_,y0_+p[0][1]/q_) for p in c]).buffer(.5) for c in cs_ if len(c)>4]); solid.append(ROCKF)
# the dark rock: steep and jagged, taller at the back, with a cave high up where the boats come out
RX,RY=ROCK; rp_=[(blob(RX,RY,22,15,3,.16),7),(blob(RX-1,RY-3,18,11.5,5,.16),14),(blob(RX-3,RY-5,13.4,8.4,8,.16),21),(blob(RX-4,RY-7,9.4,6,11,.2),28),(blob(RX-6,RY-8.6,4.6,3.4,2,.2),35),(blob(RX-12,RY-6,3.2,2.6,4,.2),27),(blob(RX+5.4,RY-8,2.6,2.2,4,.2),26)]
CUT2=PC([(RX+1.6,RY-2.4),(RX+7.4,RY-2.4),(RX+8.4,RY+16),(RX+1.2,RY+16)]); x0_,y0_,q_,Z2=heights(rp_,[CUT2],9,2.6,1.2,(.4,.75,1.0),1.2,.7,3.0,.5); rockmesh(x0_,y0_,q_,Z2,"slat2","slaterock"); SLATE=blob(RX,RY,23,16,3,.16); solid.append(SLATE)
