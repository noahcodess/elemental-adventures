"""Path-traced renders of the stadium: reads a dump from scene.js, rebuilds it in Blender, renders with Cycles.
python3 blend.py dump.json out.png [samples] [width]"""
import bpy,json,sys,base64,math,os,tempfile,time
import numpy as np
from mathutils import Matrix,Vector
R=np.random.default_rng(5)
AX=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
def F(b,t=np.float32): return np.frombuffer(base64.b64decode(b),dtype=t)
def yup(p): p=p.reshape(-1,3); return np.stack([p[:,0],-p[:,2],p[:,1]],1)
def mesh_from(name,v,tri,uv=None,smooth=35,fcol=None,mi=None,weld=True):
    v=np.asarray(v,np.float32);tri=np.asarray(tri,np.int32)
    loops=tri.reshape(-1)
    if weld:
        k=np.round(v*2000).astype(np.int64);_,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1)
        t2=inv[tri];ok=(t2[:,0]!=t2[:,1])&(t2[:,1]!=t2[:,2])&(t2[:,0]!=t2[:,2]);v=v[ix];luv=uv[loops].reshape(-1,3,2)[ok].reshape(-1,2) if uv is not None else None;tri=t2[ok]
        if fcol is not None: fcol=fcol[ok]
        if mi is not None: mi=mi[ok]
    else: luv=uv[loops] if uv is not None else None
    m=bpy.data.meshes.new(name);n=len(tri);m.vertices.add(len(v));m.vertices.foreach_set('co',v.ravel());m.loops.add(n*3);m.loops.foreach_set('vertex_index',tri.ravel());m.polygons.add(n);m.polygons.foreach_set('loop_start',np.arange(0,n*3,3,dtype=np.int32))
    if luv is not None: l=m.uv_layers.new(name='UV');l.uv.foreach_set('vector',luv.astype(np.float32).ravel())
    if fcol is not None:
        a=m.attributes.new('Col','FLOAT_COLOR','FACE');c=np.ones((n,4),np.float32);c[:,:3]=fcol;a.data.foreach_set('color',c.ravel())
    if mi is not None: m.polygons.foreach_set('material_index',mi.astype(np.int32))
    m.update(calc_edges=True);m.validate()
    if smooth: m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool));m.set_sharp_from_angle(angle=math.radians(smooth))
    return m
def obj(name,m,mat=None,mw=None):
    o=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(o)
    if mat is not None and not m.materials: m.materials.append(mat)
    if mw is not None:o.matrix_world=mw
    return o
# ── small mesh kit (numpy, Z up) ──
def sphere(c,r,seg=10,rings=7,cut=None):
    c=np.array(c,float);r=np.broadcast_to(np.array(r,float),(3,));vs=[];n0=0
    th=np.linspace(0,math.pi if cut is None else cut,rings+1);ph=np.linspace(0,2*math.pi,seg,endpoint=False)
    for t in th:
        for p in ph: vs.append(c+r*np.array([math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)]))
    f=[]
    for i in range(rings):
        for j in range(seg):
            a=i*seg+j;b=i*seg+(j+1)%seg;f+=[[a,a+seg,b],[b,a+seg,b+seg]]
    return np.array(vs),np.array(f)
def tube(pts,rad,seg=8,cap=True):
    pts=[np.array(p,float) for p in pts];vs=[];f=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]);d/=np.linalg.norm(d)+1e-9;u=np.cross(d,[0.31,0.95,0.07]);u/=np.linalg.norm(u);w=np.cross(d,u);r=rad[i] if hasattr(rad,'__len__') else rad
        for j in range(seg): a=j/seg*2*math.pi;vs.append(p+r*(math.cos(a)*u+math.sin(a)*w))
    for i in range(len(pts)-1):
        for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg;f+=[[a,b,a+seg],[b,b+seg,a+seg]]
    if cap:
        for base,flip in ((0,1),((len(pts)-1)*seg,0)):
            for j in range(1,seg-1): t=[base,base+j,base+j+1];f.append(t[::-1] if flip else t)
    return np.array(vs),np.array(f)
def join(parts):
    V=[];T=[];C=[];n=0
    for (v,f),c in parts: V.append(v);T.append(f+n);C+= [c]*len(f);n+=len(v)
    return np.concatenate(V),np.concatenate(T),np.array(C)
# part ids: 0 shirt, 1 skin, 2 hair, 3 trousers
def person(kind,hi=False):
    s=8 if not hi else 12;p=[]
    if kind=='sit':   # seen from the front and above: torso, head, hair, arms on knees, thighs
        p=[(tube([(0,0,.0),(0,0,.12),(0,0,.42),(0,0,.52)],[.17,.215,.205,.1],s),0),(tube([(0,0,.5),(0,0,.6)],.06,6),1),(sphere((0,0,.72),(.115,.125,.145),s,6),1),(sphere((0,.018,.75),(.125,.135,.135),s,4,1.75),2)]
        for x in(-1,1): p+=[(tube([(x*.21,0,.43),(x*.27,-.1,.2),(x*.17,-.3,.12)],[.065,.055,.045],6),0),(sphere((x*.16,-.33,.12),.05,6,4),1),(tube([(x*.1,0,.02),(x*.12,-.42,.03),(x*.12,-.44,-.36)],[.09,.075,.055],6),3)]
    elif kind=='cheer':
        p=[(tube([(0,0,.0),(0,0,.12),(0,0,.42),(0,0,.52)],[.17,.215,.205,.1],s),0),(tube([(0,0,.5),(0,0,.6)],.06,6),1),(sphere((0,0,.72),(.115,.125,.145),s,6),1),(sphere((0,.018,.75),(.125,.135,.135),s,4,1.75),2)]
        for x in(-1,1): p+=[(tube([(x*.2,0,.43),(x*.3,-.04,.72)],[.065,.055],6),0),(tube([(x*.3,-.04,.7),(x*.26,-.08,1.0)],[.05,.045],6),1)]
        p+=[(tube([(0,0,-.75),(0,0,.05)],[.12,.18],s),3)]
    else:
        p=[(tube([(0,0,.85),(0,0,.98),(0,0,1.32),(0,0,1.45)],[.16,.2,.21,.09],s),0),(sphere((0,0,1.62),(.11,.12,.14),s,6),1),(sphere((0,.02,1.65),(.12,.13,.13),s,4,1.75),2)]
        for x,k in((-1,.17),(1,-.17)): p+=[(tube([(x*.21,0,1.36),(x*.25,k*.5,1.08),(x*.22,k*1.2,.86)],[.06,.05,.045],6),0),(tube([(x*.09,0,.9),(x*.1,k,.46),(x*.1,k*1.5,.03)],[.09,.07,.055],6),3)]
    return join(p)
SKIN=np.array([[.83,.55,.38],[.66,.38,.23],[.38,.19,.10],[.19,.085,.045],[.88,.63,.47],[.27,.13,.07]]);HAIR=np.array([[.02,.012,.008],[.06,.03,.015],[.012,.01,.01],[.25,.14,.05],[.5,.33,.13],[.3,.28,.26]]);PANT=np.array([[.03,.05,.11],[.02,.02,.025],[.25,.22,.17],[.09,.12,.2],[.4,.4,.4]])
def people(name,P,C,mat,kinds,face=None,scale=1.12):
    V=[];T=[];Q=[];n0=0;N=len(P);which=R.choice(len(kinds),N,p=[k[1] for k in kinds])
    for w,(kind,_) in enumerate(kinds):
        ix=np.where(which==w)[0]
        if not len(ix):continue
        v,f,c=person(kind);a=(face[ix] if face is not None else R.uniform(0,6.28,len(ix)))+R.normal(0,.22,len(ix));sc=scale*R.uniform(.9,1.08,len(ix))
        ca,sa=np.cos(a),np.sin(a);vv=v[None]*sc[:,None,None];x=vv[...,0]*ca[:,None]-vv[...,1]*sa[:,None];y=vv[...,0]*sa[:,None]+vv[...,1]*ca[:,None];W=np.stack([x,y,vv[...,2]],-1)+P[ix][:,None]
        V.append(W.reshape(-1,3));T.append((f[None]+(np.arange(len(ix))*len(v))[:,None,None]+n0).reshape(-1,3));n0+=len(ix)*len(v)
        pal=np.stack([C[ix],SKIN[R.integers(0,6,len(ix))]*R.uniform(.85,1.1,(len(ix),1)),HAIR[R.integers(0,6,len(ix))],PANT[R.integers(0,5,len(ix))]],1);Q.append(pal[:,c].reshape(-1,3))
    return obj(name,mesh_from(name,np.concatenate(V),np.concatenate(T),fcol=np.concatenate(Q),smooth=60,weld=False),mat)
def nd(nt,t,loc=None,**k):
    n=nt.nodes.new(t)
    for a,b in k.items():
        if a.startswith('i_'): n.inputs[a[2:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def newmat(name): 
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');return m,nt,b
def noise_mix(nt,b,c1,c2,scale,detail=6,bump=0,bscale=None,coord='Object',rough=None):
    L=nt.links;tc=nd(nt,'ShaderNodeTexCoord');n=nd(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;L.new(tc.outputs[coord],n.inputs['Vector'])
    r=nd(nt,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        n2=nd(nt,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bscale or scale*8;n2.inputs['Detail'].default_value=4;L.new(tc.outputs[coord],n2.inputs['Vector']);bp=nd(nt,'ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05;L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    return r
def materials(D,night):
    imgs=[]
    for i,t in enumerate(D['texs']):
        p=os.path.join(tempfile.gettempdir(),f'tx_{os.getpid()}_{i}.png');open(p,'wb').write(base64.b64decode(t));imgs.append(bpy.data.images.load(p))
    out=[]
    for k,q in enumerate(D['mats']):
        q={**dict(rough=None,metal=0,em=None,ei=0),**q};D['mats'][k]=q
        m,nt,b=newmat(f'm{k}');L=nt.links;tag=q['tag'] or '';c=q['color'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=q['rough'] if q['rough'] is not None else .6;b.inputs['Metallic'].default_value=q['metal'] or 0
        img=None
        if q['map'] is not None: img=nd(nt,'ShaderNodeTexImage');img.image=imgs[q['map']];img.interpolation='Cubic'
        if q['basic']:   # screens and light beams
            e=nd(nt,'ShaderNodeEmission');o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
            if img: L.new(img.outputs[0],e.inputs[0]);e.inputs[1].default_value=2.6 if not night else 3.2
            else: e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=30 if night and not q['add'] else 1
            if q['add']: tr=nd(nt,'ShaderNodeBsdfTransparent');ad=nd(nt,'ShaderNodeAddShader');e.inputs[1].default_value=.16;L.new(e.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],o.inputs[0])
            else: L.new(e.outputs[0],o.inputs[0])
            if q['wire']: e.inputs[1].default_value=.6
            out.append(m);continue
        if img: L.new(img.outputs[0],b.inputs['Base Color'])
        if q['em'] and sum(q['em'])>0: b.inputs['Emission Color'].default_value=(*q['em'],1);b.inputs['Emission Strength'].default_value=(q['ei'] or 0)*(2.2 if night else 1.2);
        if q['em'] and img: L.new(img.outputs[0],b.inputs['Emission Color'])
        if q['op']<1: b.inputs['Alpha'].default_value=q['op']*.55;b.inputs['Roughness'].default_value=1
        if tag=='glass':
            b.inputs['Base Color'].default_value=(.045,.095,.13,1);b.inputs['Roughness'].default_value=.03;b.inputs['Metallic'].default_value=0;b.inputs['Specular IOR Level'].default_value=1;b.inputs['IOR'].default_value=2.1
            b.inputs['Emission Strength'].default_value=0
            if night and q['em'] and sum(q['em'])>0:   # lit rooms behind glass: each bay a little different, with dark floor lines
                ge=nd(nt,'ShaderNodeNewGeometry');sp=nd(nt,'ShaderNodeSeparateXYZ');L.new(ge.outputs['Position'],sp.inputs[0])
                vm=nd(nt,'ShaderNodeVectorMath');vm.operation='MULTIPLY';vm.inputs[1].default_value=(.14,.14,.2);L.new(ge.outputs['Position'],vm.inputs[0])
                vo=nd(nt,'ShaderNodeTexVoronoi');L.new(vm.outputs[0],vo.inputs['Vector']);vo.inputs['Scale'].default_value=1
                se=nd(nt,'ShaderNodeSeparateXYZ');L.new(vo.outputs['Color'],se.inputs[0])
                def mt(op,x,y):
                    n=nd(nt,'ShaderNodeMath');n.operation=op
                    for i,v in enumerate((x,y)):
                        if isinstance(v,(int,float)): n.inputs[i].default_value=v
                        elif v is not None: L.new(v,n.inputs[i])
                    return n.outputs[0]
                fr=mt('FRACT',mt('MULTIPLY',sp.outputs[2],.22),None);fl=mt('GREATER_THAN',fr,.13)
                L.new(mt('MULTIPLY',mt('ADD',mt('MULTIPLY',mt('POWER',se.outputs[0],1.6),.62),.10),mt('ADD',mt('MULTIPLY',fl,.85),.15)),b.inputs['Emission Strength'])
        elif tag=='panel': b.inputs['Base Color'].default_value=(.78,.79,.8,1);b.inputs['Roughness'].default_value=.32;b.inputs['Coat Weight'].default_value=.25
        elif tag=='concrete': noise_mix(nt,b,(.42,.43,.44),(.52,.53,.54),.35,8,.12,6)
        elif tag=='flood': b.inputs['Emission Color'].default_value=(1,.97,.92,1);b.inputs['Emission Strength'].default_value=95 if night else 1
        elif tag=='ground': noise_mix(nt,b,(.085,.165,.035),(.17,.27,.065),.03,10,.6,3.5);b.inputs['Roughness'].default_value=.95
        elif tag=='lawn': noise_mix(nt,b,(.06,.15,.03),(.13,.26,.055),.5,8,.6,9);b.inputs['Roughness'].default_value=.95
        elif tag=='paving':
            r=noise_mix(nt,b,(.6,.5,.37),(.74,.63,.48),.2,6,0);br=nd(nt,'ShaderNodeTexBrick');br.inputs['Scale'].default_value=.32;br.inputs['Mortar Size'].default_value=.012;br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.9,.9,.9,1);br.inputs['Mortar'].default_value=(.55,.55,.55,1);tc=nd(nt,'ShaderNodeTexCoord');L.new(tc.outputs['Object'],br.inputs['Vector']);mx=nd(nt,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;L.new(r.outputs[0],mx.inputs[6]);L.new(br.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
        elif tag=='earth': noise_mix(nt,b,(.12,.058,.026),(.25,.135,.066),.9,12,1,3.2);b.inputs['Roughness'].default_value=.95
        elif tag=='shrub': noise_mix(nt,b,tuple(x*.55 for x in c),tuple(min(1,x*1.25) for x in c),7,6,1,9);b.inputs['Roughness'].default_value=.8
        elif tag=='dust':
            lw=nd(nt,'ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=nd(nt,'ShaderNodeMath',operation='SUBTRACT');iv.inputs[0].default_value=1;L.new(lw.outputs[1],iv.inputs[1]);pw=nd(nt,'ShaderNodeMath',operation='POWER');pw.inputs[1].default_value=2.2;L.new(iv.outputs[0],pw.inputs[0]);ml=nd(nt,'ShaderNodeMath',operation='MULTIPLY');ml.inputs[1].default_value=q['op']*.55;L.new(pw.outputs[0],ml.inputs[0]);L.new(ml.outputs[0],b.inputs['Alpha'])
        elif tag=='asphalt': noise_mix(nt,b,(.045,.047,.05),(.075,.077,.08),.6,8,.25,14);b.inputs['Roughness'].default_value=.75
        elif tag=='water':
            b.inputs['Roughness'].default_value=.02;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02;n=nd(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.9;n.inputs['Detail'].default_value=3;tc=nd(nt,'ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);bp=nd(nt,'ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.12;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);L.new(bp.outputs[0],b.inputs['Coat Normal'])
        elif tag.startswith('floor_') or tag.startswith('apron_'):
            kind=tag.split('_',1)[1];tc=nd(nt,'ShaderNodeTexCoord');turf=kind not in('dirt','sand','stage','work')
            n=nd(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9 if turf else 1.1;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.72;L.new(tc.outputs['Object'],n.inputs['Vector'])
            bp=nd(nt,'ShaderNodeBump');bp.inputs['Strength'].default_value=.75 if turf else 1;bp.inputs['Distance'].default_value=.09 if turf else .28;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
            n3=nd(nt,'ShaderNodeTexNoise');n3.inputs['Scale'].default_value=22 if turf else 3;n3.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n3.inputs['Vector']);rp=nd(nt,'ShaderNodeMapRange');rp.inputs[1].default_value=.3;rp.inputs[2].default_value=.7;rp.inputs[3].default_value=.42 if turf else .62;rp.inputs[4].default_value=.92 if turf else 1.05;L.new(n3.outputs[0],rp.inputs[0])
            mx=nd(nt,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;L.new(rp.outputs[0],mx.inputs[7])
            if img: L.new(img.outputs[0],mx.inputs[6])
            else: mx.inputs[6].default_value=(*c,1)
            L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9 if kind!='stage' else .35;b.inputs['Sheen Weight'].default_value=.12 if turf else 0
        elif not img and not q['metal'] and (q['rough'] or 0)>=.78 and not q['em']: b.inputs['Roughness'].default_value=.62
        elif not img and sum(q['em'] or [0])==0 and (q['rough'] or 1)<.4: b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.05
        out.append(m)
    return out
# ── planting ──
def leafmat(name,c1,c2):
    m,nt,b=newmat(name);L=nt.links;oi=nd(nt,'ShaderNodeObjectInfo');at=nd(nt,'ShaderNodeAttribute',attribute_name='Col');mx=nd(nt,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);ad=nd(nt,'ShaderNodeMath',operation='ADD');sp=nd(nt,'ShaderNodeSeparateColor');L.new(at.outputs[0],sp.inputs[0]);ml=nd(nt,'ShaderNodeMath',operation='MULTIPLY');ml.inputs[1].default_value=.55;L.new(oi.outputs['Random'],ml.inputs[0]);L.new(ml.outputs[0],ad.inputs[0]);ml2=nd(nt,'ShaderNodeMath',operation='MULTIPLY');ml2.inputs[1].default_value=.45;L.new(sp.outputs[0],ml2.inputs[0]);L.new(ml2.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5
    tr=nd(nt,'ShaderNodeBsdfTranslucent');L.new(mx.outputs[2],tr.inputs[0]);ms=nd(nt,'ShaderNodeMixShader');ms.inputs[0].default_value=.35;o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');L.new(b.outputs[0],ms.inputs[1]);L.new(tr.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],o.inputs[0]);return m
def cards(P,N,s,asp=1.6):
    n=len(P);u=np.cross(N,R.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None]+1e-9;w=np.cross(N,u);s=s[:,None];V=np.stack([P-u*s*asp,P-w*s*.55,P+u*s*asp,P+w*s*.55],1).reshape(-1,3);b=np.arange(n)[:,None]*4;return V,np.concatenate([b+[0,1,2],b+[0,2,3]],1).reshape(-1,3)
def make_tree(v,leaf,bark):
    H=R.uniform(4.6,5.6);parts=[(tube([(0,0,-.2),(.05,0,1),(R.uniform(-.2,.2),R.uniform(-.2,.2),2.4),(R.uniform(-.3,.3),0,3.6)],[.24,.19,.15,.07],8),0)]
    cl=[];
    for i in range(26):
        a=R.uniform(0,6.28);h=R.uniform(0,1);rad=(1.0+1.55*math.sin(math.pi*min(1,h*.85+.12)))*math.sqrt(R.uniform(.1,1));cl.append((math.cos(a)*rad,math.sin(a)*rad,2.2+h*(H-2.2),R.uniform(.55,.95)))
    for c in cl[:9]: parts.append((tube([(0,0,R.uniform(1.5,2.6)),(c[0]*.55,c[1]*.55,c[2]*.8),(c[0]*.9,c[1]*.9,c[2])],[.08,.05,.02],5),0))
    V,T,_=join(parts);P=[];N=[];sh=[]
    for x,y,z,r in cl:
        d=R.normal(size=(170,3));d/=np.linalg.norm(d,axis=1)[:,None];rr=r*np.cbrt(R.uniform(.35,1,170))[:,None];P.append(np.array([x,y,z])+d*rr*[1,1,.8]);q=d+R.normal(size=d.shape)*.55;N.append(q/np.linalg.norm(q,axis=1)[:,None]);sh.append(np.clip((d[:,2]*.5+.5)*.7+R.uniform(0,.4,170),0,1))
    P=np.concatenate(P);LV,LT=cards(P,np.concatenate(N),R.uniform(.13,.21,len(P)));s2=np.repeat(np.concatenate(sh),2);col=np.zeros((len(T)+len(LT),3));col[len(T):]=s2[:,None]
    m=mesh_from('tree%d'%v,np.concatenate([V,LV]),np.concatenate([T,LT+len(V)]),fcol=col,mi=np.r_[np.zeros(len(T)),np.ones(len(LT))],smooth=0,weld=False);m.materials.append(bark);m.materials.append(leaf);return m
def make_palm(v,leaf,bark):
    H=10;lean=R.uniform(-.8,.8);pts=[(lean*(t/12)**2,R.uniform(-.03,.03),H*t/12) for t in range(13)];rad=[(.3 if i==0 else .21-.006*i)+(.018 if i%2 else 0) for i in range(13)];V,T,_=join([(tube(pts,rad,9),0)]);top=np.array(pts[-1]);LV=[];LT=[];n=len(V);sh=[]
    for i in range(30):
        a=i*2.399+R.uniform(-.15,.15);el=1.25-1.75*(i/30)+R.uniform(-.1,.1);L=R.uniform(2.7,3.5);d=np.array([math.cos(a),math.sin(a)]);p=top+[0,0,.1];K=20;prev=p.copy();ang=el
        for k in range(K):
            st=L/K;q=prev+np.array([d[0]*math.cos(ang)*st,d[1]*math.cos(ang)*st,math.sin(ang)*st]);ang-=.105+.02*k/K*2;t=k/K;ll=.78*math.sin(math.pi*min(1,t*.86+.12))+.08;sd=np.array([-d[1],d[0],0]);fw=(q-prev)/st
            for s in(-1,1):
                tip=q+sd*s*ll*.86+fw*ll*.5+np.array([0,0,-ll*(.34+.25*t)]);wv=fw*.075;b=n+len(LV)*1;LV+=[prev-wv*.1,q+wv,tip];LT.append([b,b+1,b+2]);sh.append(.3+.6*R.uniform())
            prev=q
    LV=np.array(LV);LT=np.array(LT);col=np.zeros((len(T)+len(LT),3));col[len(T):]=np.array(sh)[:,None];m=mesh_from('palm%d'%v,np.concatenate([V,LV]),np.concatenate([T,LT]),fcol=col,mi=np.r_[np.zeros(len(T)),np.ones(len(LT))],smooth=0,weld=False);m.materials.append(bark);m.materials.append(leaf);return m
def make_car(v):
    import bmesh
    W=.9;pr=[(-2.15,.35),(-2.2,.75),(-1.95,.92),(-1.35,.98),(-.75,1.42),(.55,1.45),(1.2,.98),(2.05,.85),(2.2,.6),(2.15,.33)] if v==0 else [(-2.25,.4),(-2.3,.95),(-2.2,1.05),(-2.05,1.65),(.35,1.72),(1.05,1.12),(2.1,1.0),(2.25,.75),(2.2,.4)]
    bm=bmesh.new();a=[bm.verts.new((x,-W,z)) for x,z in pr];b=[bm.verts.new((x,W,z)) for x,z in pr];bm.faces.new(a);bm.faces.new(b[::-1]);n=len(pr)
    for i in range(n): bm.faces.new((a[(i+1)%n],a[i],b[i],b[(i+1)%n]))
    for vv in bm.verts:
        if vv.co.z>1.1: vv.co.y*=.8
    bm.normal_update();gz=[f for f in bm.faces if f.calc_center_median().z>1.08 and abs(f.normal.z)<.93 and abs(f.normal.y)<.5]
    for f in gz: f.material_index=1
    bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=.07,segments=2,affect='EDGES',profile=.6)
    m=bpy.data.meshes.new('car%d'%v);bm.to_mesh(m);bm.free();m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
    p,nt,bs=newmat('paint');oi=nd(nt,'ShaderNodeObjectInfo');nt.links.new(oi.outputs['Color'],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.35;bs.inputs['Coat Weight'].default_value=1;bs.inputs['Coat Roughness'].default_value=.03;bs.inputs['Metallic'].default_value=.25
    g,_,gb=newmat('cg');gb.inputs['Base Color'].default_value=(.01,.013,.018,1);gb.inputs['Roughness'].default_value=.04;t,_,tb=newmat('ty');tb.inputs['Base Color'].default_value=(.012,.012,.013,1);tb.inputs['Roughness'].default_value=.7;m.materials.append(p);m.materials.append(g)
    ex=[]
    for x in(-1.35,1.35):
        for y in(-.86,.86): ex.append((tube([(x,y-.1,.35),(x,y+.1,.35)],.35,16),0))
    V,T,_=join(ex);w=mesh_from('wh',V,T,smooth=40,weld=False);w.materials.append(t)
    sg=[]   # side windows
    zz=(1.02,1.36) if v==0 else (1.16,1.62)
    for y in(-1,1): x0,x1=((-1.0,.85) if v==0 else (-1.95,.65));q=[(x0,y*.86,zz[0]),(x1,y*.86,zz[0]),(x1-.42,y*.745,zz[1]),(x0+.3,y*.745,zz[1])];sg.append(((np.array(q),np.array([[0,1,2],[0,2,3]])),0))
    V,T,_=join(sg);s=mesh_from('sw',V,T,smooth=0,weld=False);s.materials.append(g)
    return [m,w,s]
def world(mode):
    sc=bpy.context.scene;w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;nt=w.node_tree;L=nt.links;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');tc=nd(nt,'ShaderNodeTexCoord')
    if mode=='night':
        sx=nd(nt,'ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sx.inputs[0]);r=nd(nt,'ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.115,.085,.16,1);e[1].position=.55;e[1].color=(.006,.012,.045,1);m=e.new(.16);m.color=(.035,.045,.13,1);L.new(sx.outputs[2],r.inputs[0]);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.25;return
    sk=nd(nt,'ShaderNodeTexSky',sky_type='MULTIPLE_SCATTERING');sk.sun_disc=False;sk.sun_elevation=math.radians(36 if mode=='day' else 7);sk.sun_rotation=math.radians(-128 if mode=='day' else -120);sk.altitude=0;sk.air_density=1;sk.aerosol_density=.7 if mode=='day' else 1.6;sk.ozone_density=1.4
    # soft fair-weather clouds
    sx=nd(nt,'ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sx.inputs[0]);mz=nd(nt,'ShaderNodeMath',operation='ADD');mz.inputs[1].default_value=.16;L.new(sx.outputs[2],mz.inputs[0]);dv=nd(nt,'ShaderNodeVectorMath',operation='SCALE');iv=nd(nt,'ShaderNodeMath',operation='DIVIDE');iv.inputs[0].default_value=1;L.new(mz.outputs[0],iv.inputs[1]);L.new(tc.outputs['Generated'],dv.inputs[0]);L.new(iv.outputs[0],dv.inputs['Scale'])
    n=nd(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.05;n.inputs['Detail'].default_value=11;n.inputs['Roughness'].default_value=.56;n.inputs['Distortion'].default_value=.25;L.new(dv.outputs[0],n.inputs['Vector']);mr=nd(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');mr.inputs[1].default_value=.5;mr.inputs[2].default_value=.72;mr.inputs[4].default_value=.92;L.new(n.outputs[0],mr.inputs[0]);hz=nd(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');hz.inputs[1].default_value=.0;hz.inputs[2].default_value=.22;L.new(sx.outputs[2],hz.inputs[0]);mm=nd(nt,'ShaderNodeMath',operation='MULTIPLY');L.new(mr.outputs[0],mm.inputs[0]);L.new(hz.outputs[0],mm.inputs[1])
    sc1=nd(nt,'ShaderNodeVectorMath',operation='SCALE');sc1.inputs['Scale'].default_value=.11 if mode=='day' else .2;L.new(sk.outputs[0],sc1.inputs[0]);mx=nd(nt,'ShaderNodeMix',data_type='RGBA');mx.inputs[7].default_value=(1.35,1.38,1.42,1) if mode=='day' else (1.25,.72,.5,1);L.new(mm.outputs[0],mx.inputs[0]);L.new(sc1.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1
def main(src,out,samples=64,width=None):
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);D=json.load(open(src));sc=bpy.context.scene;mode=D['mode'];night=mode=='night';ext=D['name'] in('ext','resort');mats=materials(D,night);world(mode)
    ms={}
    for k,o in enumerate(D['objs']):
        g=D['geos'][o['g']];mk=(o['g'],str(o['m']))
        if mk not in ms:
            v=yup(F(g['p']));uv=F(g['u']).reshape(-1,2) if g['u'] else None;tri=F(g['i'],np.uint32).astype(np.int32).reshape(-1,3) if g['i'] else np.arange(len(v),dtype=np.int32).reshape(-1,3);mi=None
            if isinstance(o['m'],list):
                mi=np.zeros(len(tri));
                for z in g['gr']: mi[z['start']//3:(z['start']+z['count'])//3]=z['materialIndex']
            m=mesh_from('g%d'%k,v,tri,uv,mi=mi);[m.materials.append(mats[i]) for i in (o['m'] if isinstance(o['m'],list) else [o['m']])];ms[mk]=m
        obj('o%d'%k,ms[mk],mw=AX@Matrix(np.array(o['x']).reshape(4,4).T.tolist())@AX.inverted())
    cm,nt,b=newmat('crowd');at=nd(nt,'ShaderNodeAttribute',attribute_name='Col');nt.links.new(at.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75;b.inputs['Sheen Weight'].default_value=.15
    for q in D['inst']:
        P=yup(F(q['p']).copy());C=F(q['c']).reshape(-1,3)
        if q['role']=='body':
            ctr=np.array([0,0]) ;xy=P[:,:2]-(P[:,:2].mean(0) if ext else 0);tgt=np.clip(xy[:,0],-45,45);f=np.arctan2(-xy[:,1],tgt-xy[:,0])+math.pi/2;P2=P.copy();up=(P[:,2]*1000%2);P2[:,2]-=.32
            people('crowd',P2,C,cm,[('sit',.74),('cheer',.26)],face=f,scale=1.13)
        elif q['role']=='stand': P2=P.copy();P2[:,2]=(0 if D['name']!='concert' else .02);people('stand',P2,C,cm,[('stand',.72 if D['name']!='concert' else .25),('stand',.28 if D['name']!='concert' else .75)] if D['name']!='concert' else [('stand',1)],scale=1.15 if ext else 1.25)
        elif q['role']=='seat':
            v,f,_=join([(tube([(0,0,-.1),(0,0,.0)],.27,4),0)]);v=np.array([[-.24,-.22,.1],[.24,-.22,.1],[.24,.2,.1],[-.24,.2,.1],[-.24,.2,.55],[.24,.2,.55]]);f=np.array([[0,1,2],[0,2,3],[3,2,5],[3,5,4]]);xy=P[:,:2]-(P[:,:2].mean(0) if ext and len(P)>500 else 0);a=np.arctan2(-xy[:,1],np.clip(xy[:,0],-45,45)-xy[:,0])+math.pi/2;ca,sa=np.cos(a)[:,None],np.sin(a)[:,None];W=np.stack([v[None,:,0]*ca-v[None,:,1]*sa,v[None,:,0]*sa+v[None,:,1]*ca,np.broadcast_to(v[None,:,2],(len(P),len(v)))-.15],-1)+P[:,None];obj('seats',mesh_from('seats',W.reshape(-1,3),(f[None]+(np.arange(len(P))*len(v))[:,None,None]).reshape(-1,3),fcol=np.repeat(C,len(f),0),smooth=0,weld=False),cm)
        elif q['role']=='car':
            if 'cars' not in ms: ms['cars']=[make_car(0),make_car(1)]
            for i in range(len(P)):
                if P[i,2]<-1: continue
                for m in ms['cars'][int(R.random()<.45)]:
                    o=obj('c',m);o.location=(P[i,0],P[i,1],0);o.rotation_euler[2]=(math.pi if R.random()<.5 else 0)+R.normal(0,.02)+q['ry'];o.color=(*[min(.8,c) for c in C[i]],1)
    if D['protos']:
        bk,_,bb=newmat('bark');bb.inputs['Base Color'].default_value=(.12,.075,.045,1);bb.inputs['Roughness'].default_value=.9;pk,_,pb=newmat('pbark');pb.inputs['Base Color'].default_value=(.27,.2,.13,1);pb.inputs['Roughness'].default_value=.85
        T=[make_tree(i,leafmat('leaf%d'%i,(.05,.125,.022),(.2,.31,.055)),bk) for i in range(5)];Pm=[make_palm(i,leafmat('pl%d'%i,(.05,.14,.02),(.19,.31,.05)),pk) for i in range(4)]
        for p in D['protos']:
            if p['proto']=='car':
                if 'cars' not in ms: ms['cars']=[make_car(0),make_car(1)]
                h=p['col'].lstrip('#');co=[int(h[i:i+2],16)/255 for i in(0,2,4)]
                for m in ms['cars'][p['v']]: o=obj('c',m);o.matrix_world=AX@Matrix(np.array(p['m']).reshape(4,4).T.tolist())@AX.inverted()@Matrix.Diagonal((1,1,.74 if p['crush'] else 1,1));o.color=(*co,1)
                continue
            M=AX@Matrix(np.array(p['m']).reshape(4,4).T.tolist())@AX.inverted();o=obj('p',T[p['v']%5] if p['proto']=='tree' else Pm[p['v']%4]);s=p['k']*1.12 if p['proto']=='tree' else p['h']/10;o.matrix_world=M@Matrix.Diagonal((s,s,s*(R.uniform(.9,1.15) if p['proto']=='tree' else 1),1))
    if mode=='dusk':   # stadium lights, on before sunset
        for loc,en in (((-38,-42,44),19000),((46,-30,44),12000),((10,48,44),13000)):
            l=bpy.data.lights.new('rig','AREA');l.shape='DISK';l.size=9;l.energy=en;l.color=(1,.95,.88);o=bpy.data.objects.new('rig',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(loc)-Vector((4,0,0))).to_track_quat('Z','Y').to_euler()
    # sun
    if not night:
        l=bpy.data.lights.new('sun','SUN');l.energy=4.6 if mode=='day' else 3.4;l.angle=math.radians(.9);l.color=(1,.93,.82) if mode=='day' else (1,.62,.36);o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o);d=Vector((-105,-95,120)) if mode=='day' else Vector((-150,-90,52));o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if D['name']=='resort': o.rotation_euler=Vector((-95,-120,105)).to_track_quat('Z','Y').to_euler()
    else:
        l=bpy.data.lights.new('moon','SUN');l.energy=.16 if ext else .05;l.angle=.05;l.color=(.6,.72,1);o=bpy.data.objects.new('moon',l);sc.collection.objects.link(o);o.rotation_euler=Vector((-60,-90,120)).to_track_quat('Z','Y').to_euler()
        if ext:   # warm plaza lamps
            cx,cy=(0,0) if D['name']=='ext' else (0,-30);n=18 if D['name']=='ext' else 10
            for i in range(n):
                a=i/n*6.283;l=bpy.data.lights.new('lamp','POINT');l.energy=5200 if D['name']=='ext' else 3800;l.color=(1,.72,.42);l.shadow_soft_size=1.2;o=bpy.data.objects.new('lamp',l);sc.collection.objects.link(o);o.location=(cx+math.cos(a)*(137 if D['name']=='ext' else 70),cy+math.sin(a)*(116 if D['name']=='ext' else 30),9)
    cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);sc.collection.objects.link(co);sc.camera=co;co.matrix_world=AX@Matrix(np.array(D['cam']['m']).reshape(4,4).T.tolist());a=D['cam']['aspect'];cam.sensor_fit='HORIZONTAL';cam.angle=2*math.atan(math.tan(math.radians(D['cam']['fov'])/2)*a);cam.clip_end=60000
    if not ext: cam.dof.use_dof=True;cam.dof.focus_distance=23 if D['name']!='concert' else 45;cam.dof.aperture_fstop=.42
    W=width or (1400 if ext else 1200);sc.render.resolution_x=W;sc.render.resolution_y=int(round(W/a));sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=samples;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transparent_max_bounces=40;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print('dn',e)
    sc.render.use_persistent_data=False;v=sc.view_settings;v.view_transform='AgX';v.exposure=((.18 if ext else .1) if mode=='day' else .25 if mode=='dusk' else .35)
    try:v.look='AgX - Medium High Contrast'
    except Exception:
        try:v.look='Medium High Contrast'
        except Exception as e:print(e)
    sc.view_layers[0].use_pass_z=True;print('built',round(time.time()-t0),'s, faces',sum(len(m.polygons) for m in bpy.data.meshes),flush=True);bpy.ops.render.render();im=bpy.data.images['Render Result'];f=sc.render.image_settings;f.file_format='PNG';im.save_render(out,scene=sc)
    try:f.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    try:f.file_format='OPEN_EXR_MULTILAYER';f.color_depth='32';im.save_render(out.replace('.png','.exr'),scene=sc)
    except Exception as e:print('exr',e)
    print(D['name'],mode,'done',round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    a=sys.argv[1:];main(a[0],a[1],int(a[2]) if len(a)>2 else 64,int(a[3]) if len(a)>3 else None)
