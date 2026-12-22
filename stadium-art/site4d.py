"""ESPN Stadium and the Elemental ESPN Sports Resort, one shared site.  python3 site3d.py hotel|stadium out.png [samples] [width]
Layout (meters, x east, y north): stadium centered on 0,0 with its open end facing east. Hotel to the west, facing south.
A sky bridge and a ground promenade connect them. One boulevard runs along the south. Basketball courts are behind the hotel."""
import sys,math,os,time;sys.path.insert(0,'/home/claude/work/art3d')
import blend_final as B
import bpy,numpy as np,cv2
from mathutils import Matrix,Vector
R=np.random.default_rng(11);pi=math.pi;HERE='/home/claude/work/art3d/site/';FT='/usr/share/fonts/truetype/google-fonts/'
VIEW=sys.argv[1];OUT=sys.argv[2];SMP=int(sys.argv[3]) if len(sys.argv)>3 else 24;WID=int(sys.argv[4]) if len(sys.argv)>4 else 1300
DUSK=VIEW=='hotel';t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
# ── materials ──
MT={}
def mat(n,col=(.5,.5,.5),rough=.6,metal=0,em=None,es=0,img=None,attr=False,alpha=None):
    m,nt,b=B.newmat(n);L=nt.links;b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    if img:
        t=B.nd(nt,'ShaderNodeTexImage');t.image=bpy.data.images.load(HERE+img);t.extension='EXTEND';L.new(t.outputs[0],b.inputs['Base Color'])
        if es: L.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=es
    if attr:
        a=B.nd(nt,'ShaderNodeAttribute',attribute_name='Col');L.new(a.outputs[0],b.inputs['Base Color'])
        if es: L.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=es
    if alpha is not None:
        o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');tr=B.nd(nt,'ShaderNodeBsdfTransparent');mx=B.nd(nt,'ShaderNodeMixShader');mx.inputs[0].default_value=alpha;L.new(tr.outputs[0],mx.inputs[1]);L.new(b.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0])
    MT[n]=m;return m
RED=(1,.012,.018);WARM=(1,.52,.2)
mat('dark',(.028,.029,.034),.38,.3);mat('char',(.06,.061,.068),.55);mat('conc',(.33,.325,.32),.8);mat('light',(.62,.62,.62),.6);mat('white',(.8,.8,.8),.5)
mat('redm',(.42,.012,.02),.35,.25);mat('redled',(.3,0,0),.5,em=RED,es=3.1 if DUSK else 2.3);mat('redsign',(.35,0,0),.5,em=(1,.008,.012),es=1.9);mat('wsign',(.8,.8,.8),.5,em=(1,.96,.92),es=2.6);mat('redsoft',(.3,0,0),.5,em=RED,es=1.3);mat('wled',(.8,.8,.8),.5,em=(1,.93,.84),es=6);mat('warmled',(.8,.7,.6),.5,em=WARM,es=5)
mat('glow',(.1,.1,.1),.4,attr=True,es=1.15);mat('glowhi',(.1,.1,.1),.4,attr=True,es=2.4);mat('glass',(.05,.07,.09),.05,alpha=.35);mat('dglass',(.015,.02,.028),.06)
mat('lawn',(.022,.06,.014),.95);mat('pave',(.2,.19,.18),.62);mat('pave2',(.115,.112,.115),.6);mat('road',(.022,.023,.026),.32);mat('line',(.75,.74,.7),.6);mat('soil',(.03,.02,.014),.95);mat('col',(.5,.5,.5),.75,attr=True);mat('water',(.01,.03,.05),.03)
B.noise_mix(MT['lawn'].node_tree,next(n for n in MT['lawn'].node_tree.nodes if n.type=='BSDF_PRINCIPLED'),(.018,.05,.011),(.04,.09,.02),.12,6,.4,4)
for i in range(8): mat(f'b{i}',img=f'b{i}.png',rough=.7,es=.95)
mat('tower',img='tower.png',rough=.5,es=1.1);mat('field',img='field.png',rough=.95);mat('court',img='court.png',rough=.6);mat('board',img='board.png',rough=.4,es=2.2)
# ── mesh collector: quads per material ──
Q={};QC={}
def quads(m,a,c=None):
    a=np.asarray(a,np.float32).reshape(-1,4,3);Q.setdefault(m,[]).append(a);QC.setdefault(m,[]).append(np.broadcast_to(np.asarray(c if c is not None else (.5,.5,.5),np.float32),(len(a),3)) if c is None or np.ndim(c)==1 else np.asarray(c,np.float32))
BF=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
def prism(m,p8,c=None): p8=np.asarray(p8,float);quads(m,p8[BF],c)
def box(m,x,y,z,w,d,h,rot=0,c=None):   # center x,y, base z
    ca,sa=math.cos(rot),math.sin(rot);p=[]
    for zz in(z,z+h):
        for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)): u,v=sx*w/2,sy*d/2;p.append((x+u*ca-v*sa,y+u*sa+v*ca,zz))
    prism(m,p,c)
def beam(m,a,b,w,d=None,up=(0,0,1),c=None):
    a,b=np.array(a,float),np.array(b,float);t=b-a;t/=np.linalg.norm(t);s=np.cross(t,up);s=s/np.linalg.norm(s) if np.linalg.norm(s)>1e-6 else np.array([1.,0,0]);n=np.cross(s,t);d=d or w;s=s*w/2;n=n*d/2
    prism(m,[a-s-n,a+s-n,a+s+n,a-s+n,b-s-n,b+s-n,b+s+n,b-s+n],c)
def poly(m,pts,z):   # flat convex fan
    c=np.mean(pts,0);n=len(pts);quads(m,[[(*c,z),(*pts[i],z),(*pts[(i+1)%n],z),(*c,z)] for i in range(n)])
def strip(m,A,Bq,c=None): A,Bq=np.asarray(A,float),np.asarray(Bq,float);quads(m,np.stack([A[:-1],A[1:],Bq[1:],Bq[:-1]],1),c)
def panel(m,a,b,z0,z1):  # textured upright panel from a to b (left to right as seen)
    me=bpy.data.meshes.new('p');me.from_pydata([(*a,z0),(*b,z0),(*b,z1),(*a,z1)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];B.obj('p',me,MT[m])
def panes(pa,pb,h,w,n=4,rows=2,back=1):
    d=(pb-pa)/n;up_=np.array([0,0,h/rows])
    for i in range(n):
        for j in range(rows):
            a=pa+d*(i+.04)+up_*(j+.03);b=pa+d*(i+.96)+up_*(j+.03);quads('glow',[[a,b,b+up_*.93,a+up_*.93]],np.array(w)*R.uniform(.45,1.25)*(1 if j==0 or R.random()<.7 else .25))
    if back: quads('dark',[[pa,pb,pb+[0,0,h],pa+[0,0,h]]-np.array([pa[0],pa[1],0])*.0012])
def flat(m,x,y,z,w,d,rot=0):
    ca,sa=math.cos(rot),math.sin(rot);me=bpy.data.meshes.new('f');me.from_pydata([(x+(a*w*ca-b*d*sa)/2,y+(a*w*sa+b*d*ca)/2,z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];B.obj('f',me,MT[m])
FC={}
def text(s,m,pos,size,face,depth=.5,font='Poppins-Bold.ttf',lean=0,space=1,tilt=0):   # face: angle (rad) the text looks toward
    if font not in FC: FC[font]=bpy.data.fonts.load(FT+font)
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=FC[font];c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=depth/2;c.shear=lean;c.space_character=space
    o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);c.materials.append(MT[m]);o.location=pos;o.rotation_euler=(pi/2-tilt,0,face+pi/2);return o
LN=[]
def lamp(x,y,z,e,c=WARM,r=.5,spot=None):
    LN.append(1);l=bpy.data.lights.new('l','SPOT' if spot else 'POINT');l.energy=e;l.color=c;l.shadow_soft_size=r
    o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=(x,y,z)
    if spot: l.spot_size=spot[1];l.spot_blend=.6;o.rotation_euler=(Vector((x,y,z))-Vector(spot[0])).to_track_quat('Z','Y').to_euler()
def area(p,t,e,s,c=(1,.97,.92)):
    l=bpy.data.lights.new('a','AREA');l.shape='DISK';l.size=s;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(p)-Vector(t)).to_track_quat('Z','Y').to_euler()
# ══ STADIUM ══  (second design)
A0,B0,NN=64.,40.,2.7
def ring(th,off):
    c,s=np.cos(th),np.sin(th);return np.stack([(A0+off)*np.sign(c)*np.abs(c)**(2/NN),(B0+off)*np.sign(s)*np.abs(s)**(2/NN)],-1)
_t=np.linspace(-pi,pi,7201);_p=ring(_t,50);_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))];PER=_s[-1]
def even(n,off=0): return np.interp((np.arange(n)+off)/n*PER,_s,_t)
def at(th,off,z): p=ring(np.atleast_1d(th),off);return np.c_[p,np.broadcast_to(z,len(p))]
def wrapd(t,g): return np.abs((np.asarray(t)-g+pi)%(2*pi)-pi)
TH=np.r_[even(240),pi]
def segs(mask,n=480):   # runs of angles where mask holds, going around without a seam at pi
    t=np.r_[even(n),pi]+0;t=np.unique(np.r_[t,np.linspace(-pi,pi,9)]);t2=np.r_[t[:-1],t+2*pi];w=(t2+pi)%(2*pi)-pi;ok=mask(w);out=[];cur=[]
    for a,k in zip(t2,ok):
        if k: cur.append(a)
        elif cur: out.append(np.array(cur));cur=[]
    if cur: out.append(np.array(cur))
    if len(out)==1 and out[0][-1]-out[0][0]>2*pi-.02: return [t]
    keep=[];seen=[]
    for s in out:
        m=((s.mean()+pi)%(2*pi))
        if len(s)<2 or any(abs(m-q)<.02 for q in seen) or (s[0]==t2[0] and len(out)>1): continue
        seen.append(m);keep.append(s)
    return keep
FULL=lambda t:wrapd(t,0)<9
OPEN=.50;WB=.34                          # half widths: open east end, west scoreboard
X0=A0+54.;PYL=40.                        # end zone fronts: flat glass walls between tall pylons
_e=np.abs(ring(_t,54)[:,1]);DE=float(np.min(np.abs(_t[(_e>PYL+3)&(np.abs(_t)<1)])));DW=float(np.min(wrapd(_t[(_e>PYL+3)&(np.abs(_t)>2)],pi)))
up=lambda t:(wrapd(t,0)>OPEN)&(wrapd(t,pi)>WB);roofm=lambda t:wrapd(t,0)>OPEN;side=lambda t:(wrapd(t,0)>DE)&(wrapd(t,pi)>DW);side3=lambda t:(wrapd(t,0)>OPEN)&(wrapd(t,pi)>DW)
roofz=lambda t:42.5+6.2*np.exp(-(wrapd(t,pi)/.46)**2)-3.2*np.exp(-((wrapd(t,0)-OPEN)/.5)**2)   # rises over the west scoreboard, dips toward the open end
# extra materials
mat('conw',(.60,.595,.58),.72);B.noise_mix(MT['conw'].node_tree,next(n for n in MT['conw'].node_tree.nodes if n.type=='BSDF_PRINCIPLED'),(.52,.515,.50),(.66,.655,.64),.35,6,.12,6)
mat('steel',(.34,.34,.36),.42,.5);mat('redp',(.40,.010,.016),.34);mat('clad',(.035,.036,.042),.42,.35);mat('metal',(.42,.43,.45),.38,.6);mat('wood',(.16,.085,.045),.5);mat('seatr',(.33,.012,.02),.55);mat('whiteled',(.9,.9,.9),.5,em=(1,.97,.93),es=5.5)
mat('screenE',img='screenE.png',rough=.4,es=2.1);mat('screenW',img='screenW.png',rough=.4,es=2.1);mat('ribbon',img='ribbon.png',rough=.4,es=1.7);mat('flagA',img='flagA.png',rough=.7,es=.55);mat('flagB',img='flagB.png',rough=.7,es=.55);mat('pitch',img='pitch.png',rough=.9);mat('letterw',(.85,.85,.85),.4,em=(1,.97,.94),es=1.45);mat('letterf',(.85,.85,.85),.4,em=(1,.97,.94),es=.95);mat('letterr',(.4,0,0),.4,em=(1,.01,.014),es=2.2)
for n in('ribbon',): 
    for q in MT[n].node_tree.nodes:
        if q.type=='TEX_IMAGE': q.extension='REPEAT'
def glassmat(n,tint,refl):
    m,nt,b=B.newmat(n);L=nt.links;o=next(q for q in nt.nodes if q.type=='OUTPUT_MATERIAL');tr=B.nd(nt,'ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*tint,1);gl=B.nd(nt,'ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=B.nd(nt,'ShaderNodeFresnel');fr.inputs[0].default_value=1.5;ad=B.nd(nt,'ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=1.3;ad.inputs[2].default_value=refl;L.new(fr.outputs[0],ad.inputs[0]);mx=B.nd(nt,'ShaderNodeMixShader');L.new(ad.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(gl.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);MT[n]=m
glassmat('gl',(.90,.95,.96),.03);glassmat('glred',(.95,.80,.80),.03)
def curved(m,P,z0,z1,rep=None,flip=False):   # picture wrapped along a curve; P is xy points, left to right as seen
    P=np.asarray(P);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=L/L[-1] if rep is None else L/rep;n=len(P);z0,z1=np.broadcast_to(z0,n),np.broadcast_to(z1,n);V=[(*p,a) for p,a in zip(P,z0)]+[(*p,a) for p,a in zip(P,z1)];fs=[(i,i+1,n+i+1,n+i) for i in range(n-1)]
    me=bpy.data.meshes.new('cv');me.from_pydata(V,[],fs);uv=me.uv_layers.new()
    for i in range(n-1):
        for k,q in enumerate(((u[i],0),(u[i+1],0),(u[i+1],1),(u[i],1))): uv.data[i*4+k].uv=q
    B.obj('cv',me,MT[m])
from PIL import ImageFont
_F=ImageFont.truetype(FT+'Poppins-Bold.ttf',1000)
def arctext(s,m,P,z,size,depth=.6,gap=1.03):   # letters that follow a curve; P left to right as seen from the front
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];ad=[_F.getlength(c)/1000*size*gap for c in s];x=L[-1]/2-sum(ad)/2
    for c,a in zip(s,ad):
        q=x+a/2;x+=a
        if c==' ': continue
        p=np.array([np.interp(q,L,P[:,k]) for k in(0,1)]);d=np.array([np.interp(q+.3,L,P[:,k])-np.interp(q-.3,L,P[:,k]) for k in(0,1)]);text(c,m,(p[0],p[1],z),size,math.atan2(-d[0],d[1]),depth)
def vline(p,z0,z1,w=.25,m='redled'): box(m,p[0],p[1],z0,w,w,z1-z0)
CROWD=[]   # standing people inside the building
def stand(P): CROWD.append(np.asarray(P,float).reshape(-1,3))
# ── field, field suites, lower bowl ──
flat('field',0,0,.06,132,76)
for s_ in segs(FULL): strip('road',at(s_,-12,.03),at(s_,2,.03));strip('conw',at(s_,2.0,0),at(s_,2.0,1.15));strip('redled',at(s_,1.95,1.0),at(s_,1.95,1.16));strip('pave2',at(s_,2,.6),at(s_,7,.6))
seats=[];NS=0
tun=lambda t:(wrapd(t,0)>.10)&(wrapd(t,pi)>.10)
bx=even(118);bx=bx[tun(bx)]
for a,b in zip(bx[:-1],bx[1:]):       # patio boxes right at field level, each with its own glass room behind
    if b-a>.2: continue
    pa,pb=at(a,2.2,.6)[0],at(a,7,.6)[0];quads('conw',[[pa,pb,pb+[0,0,1.05],pa+[0,0,1.05]]]);qa,qb=at(a+.003,7,.7)[0],at(b-.003,7,.7)[0];k=R.uniform(.5,1.1);quads('glow',[[qa,qb,qb+[0,0,2.7],qa+[0,0,2.7]]],np.array((1,.66,.38))*k)
    for o in(3.5,5.1): seats.append(at(a+(b-a)*np.array([.2,.4,.6,.8]),o,.62+.25*(o>4)))
for s_ in segs(tun): strip('conw',at(s_,7,3.4),at(s_,7,4.25));strip('gl',at(s_,7.1,4.25),at(s_,7.1,5.1))
for g in(0,pi):
    p,q=at(g-.10 if g==0 else pi-.10,7,0)[0],at(g+.10 if g==0 else -pi+.10,7,0)[0];quads('dark',[[p,q,q+[0,0,3.4],p+[0,0,3.4]]]);strip('conw',at(np.linspace(g-.1,g+.1,8),7,3.4),at(np.linspace(g-.1,g+.1,8),7,4.25));beam('redled',p+[0,0,3.45],q+[0,0,3.45],.3)
def bowl(rows,off0,doff,z0,dz,curve,mask,col,nA=44,vom=None):
    for i in range(rows):
        o,z=off0+i*doff,z0+i*dz+curve*i*i;o2,z2=o+doff,z0+(i+1)*dz+curve*(i+1)**2
        for sg in segs(mask,300): strip('conc',at(sg,o,z),at(sg,o2,z));strip('conc',at(sg,o2,z),at(sg,o2,z2));strip(col,at(sg,o+.55,z+.02),at(sg,o+.58,z+.42))
        tq=np.linspace(-pi,pi,3600);q=ring(tq,o+.35);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];n=int(L[-1]/.48);tt=np.interp(np.arange(n)/n*L[-1],L,tq);f=(np.interp(tt,_t,_s)/PER*nA)%1;ok=mask(tt)&(np.abs(f-.5)>.045)
        if vom and vom[0]<=i<vom[1]: ok&=~(np.abs(((f+.5)%1)-.5)<.10)
        seats.append(at(tt[ok],o+.35,z))
    # doorways into the seating sections
    if vom:
        for k in range(nA):
            t=float(np.interp((k/nA)*PER,_s,_t))
            if not mask(np.array([t]))[0]: continue
            o1=off0+vom[0]*doff;zv=z0+vom[0]*dz+curve*vom[0]**2;w=1.25/np.linalg.norm(ring(np.array([t+.001]),o1)[0]-ring(np.array([t-.001]),o1)[0])*.002;o2=off0+vom[1]*doff;zt=z0+vom[1]*dz+curve*vom[1]**2
            for e in(-1,1): p,q=at(t+e*w,o1,0)[0],at(t+e*w,o2,0)[0];quads('conw',[[p+[0,0,zv-.2],q+[0,0,zv-.2],q+[0,0,zt+.9],p+[0,0,zv+1.1]]])
            p,q=at(t-w,o2,zv)[0],at(t+w,o2,zv)[0];quads('glow',[[p,q,q+[0,0,zt-zv+.2],p+[0,0,zt-zv+.2]]],(1,.8,.6));quads('conw',[[p+[0,0,zt-zv+.2],q+[0,0,zt-zv+.2],q+[0,0,zt-zv+1.1],p+[0,0,zt-zv+1.1]]])
bowl(25,7.4,.70,4.25,.315,.0041,FULL,'seatr',46,(14,20))
bowl(29,27.2,.69,24.2,.40,.0028,up,'seatr',46,(6,13))
SEATN=sum(map(len,seats));print('seats in the bowl',SEATN)
# main cross aisle behind the lower bowl
for s_ in segs(FULL): strip('pave',at(s_,25,14.6),at(s_,27.6,14.6));strip('gl',at(s_,25,14.65),at(s_,25,15.6))
n=420;t=R.uniform(-pi,pi,n);stand(at(t,25.6,14.62)*[1,1,1])
# ── two rings of suites: a glass room with its own balcony, seats and dividers ──
st=even(150);st=st[up(st)];SUITES=0
for lv,z in enumerate((15.4,19.7)):
    for s_ in segs(up): strip('white',at(s_,26.0,z-.4),at(s_,30.6,z-.4));strip('conc',at(s_,26.0,z),at(s_,30.6,z));strip('conw',at(s_,26.0,z-.45),at(s_,26.0,z+.12));strip('gl',at(s_,26.05,z+.12),at(s_,26.05,z+1.05));strip('steel',at(s_,26.05,z+1.05),at(s_,26.05,z+1.13));strip('warmled',at(s_,29.6,z+3.72),at(s_,29.75,z+3.72))
    for a,b in zip(st,np.r_[st[1:],9]):
        if not 0<b-a<.2: continue
        SUITES+=1;w=np.array([(1,.62,.34),(1,.70,.44),(1,.78,.58)][R.integers(3)])*R.uniform(.45,1.05)
        p,q=at(a,26.1,z)[0],at(a,30.6,z)[0];quads('conw',[[p,q,q+[0,0,3.8],p+[0,0,1.2]]])
        pa,pb=at(a+.002,30.6,z)[0],at(b-.002,30.6,z)[0];ba,bb=at(a+.002,34.5,z)[0],at(b-.002,34.5,z)[0];quads('glow',[[ba,bb,bb+[0,0,3.8],ba+[0,0,3.8]]],w*.75);quads('gl',[[pa,pb,pb+[0,0,3.4],pa+[0,0,3.4]]]);quads('white',[[pa+[0,0,3.8],pb+[0,0,3.8],bb+[0,0,3.8],ba+[0,0,3.8]]])
        for f in(.33,.66): m_=pa+(pb-pa)*f;beam('dark',m_,m_+[0,0,3.6],.1)
        c0,c1=ba*.62+bb*.38,ba*.36+bb*.64;i_=(pa-ba)*.03;quads('glowhi',[[c0+i_+[0,0,1.5],c1+i_+[0,0,1.5],c1+i_+[0,0,2.7],c0+i_+[0,0,2.7]]],[(1,.12,.12),(.3,.55,1),(.4,.9,.5)][R.integers(3)])
        for o in(27.0,28.1): seats.append(at(a+(b-a)*np.array([.18,.39,.6,.81]),o,z+.02+.3*(o>27.5)))
        if R.random()<.7: stand(at(a+(b-a)*R.uniform(.15,.85,2),R.uniform(29.2,30.2),z))
print('suites',SUITES)
for s_ in segs(up): strip('white',at(s_,26.0,23.6),at(s_,31,23.4));P_=ring(s_,25.95);curved('ribbon',P_[::1],23.55,25.0,26.)
# side walls that finish the upper deck neatly
def rake(t,o0,o1,z0,z1,th=.9):
    d=ring(np.array([t+.002]),35)[0]-ring(np.array([t-.002]),35)[0];d=d/np.linalg.norm(d)*th/2;a,b=ring(np.array([t]),o0)[0],ring(np.array([t]),o1)[0]
    prism('conw',[(*(a-d),z0-3.2),(*(a+d),z0-3.2),(*(b+d),z0-3.2),(*(b-d),z0-3.2),(*(a-d),z0+1.2),(*(a+d),z0+1.2),(*(b+d),z1+1.2),(*(b-d),z1+1.2)])
for t in(pi-WB,-pi+WB): rake(t,26,46,24.2,37.7)
# ── west scoreboard: sits where seats used to be, with walkways and loge boxes in front, roof lifted over it ──
wt=np.linspace(pi-WB+.012,pi+WB-.012,41)
for j in range(4):
    o,z=26+j*3.0,20.4+j*1.55;strip('pave2',at(wt,o,z),at(wt,o+3.0,z));strip('conw',at(wt,o,z-1.6),at(wt,o,z));strip('gl',at(wt,o+.05,z),at(wt,o+.05,z+1.1));strip('steel',at(wt,o+.05,z+1.1),at(wt,o+.05,z+1.18))
    bt=np.linspace(wt[0],wt[-1],13)
    for a,b in zip(bt[:-1],bt[1:]): p,q=at(a,o,z)[0],at(a,o+2.0,z)[0];quads('conw',[[p,q,q+[0,0,1.05],p+[0,0,1.05]]]);seats.append(at(a+(b-a)*np.array([.14,.27,.4,.53,.66,.79]),o+.9,z+.02))
    stand(at(R.uniform(wt[0],wt[-1],16),o+2.4,z))
strip('conw',at(wt,26,14.6),at(wt,26,20.4));strip('pave',at(wt,38,26.0),at(wt,42,26.0));strip('conw',at(wt,38,25),at(wt,38,26.0));strip('gl',at(wt,38,26.0),at(wt,38,27.1));stand(at(R.uniform(wt[0],wt[-1],40),39.4,26.0))
zt=roofz(wt)-4.6;curved('screenW',ring(wt,41.4)[::-1],28.4,zt[::-1]);strip('clad',at(wt,43,27.6),at(wt,43,zt+.6));strip('clad',at(wt,41.4,28.3),at(wt,43,27.6));strip('clad',at(wt,41.4,zt),at(wt,43,zt+.6))
strip('whiteled',at(wt,41.3,28.05),at(wt,41.3,28.35));strip('whiteled',at(wt,41.3,zt),at(wt,41.3,zt+.3))
# ── roof: ribs on top, light bank along the inner edge ──
RI,RO=40.,59.
for sg in segs(roofm):
    zo=roofz(sg);zi=zo-2.2;strip('white',at(sg,RI,zi),at(sg,RO,zo));strip('metal',at(sg,RI+5,zi+1.35),at(sg,RO,zo+1.3));strip('gl',at(sg,RI,zi+.95),at(sg,RI+5,zi+1.35));strip('white',at(sg,RO,zo),at(sg,RO,zo+1.3));strip('redled',at(sg,RO+.08,zo+.2),at(sg,RO+.08,zo+.62));strip('steel',at(sg,RI,zi),at(sg,RI,zi+.95))
    strip('redsoft',at(sg,55.5,zo-.55),at(sg,55.9,zo-.53))
    tt=np.interp(np.arange(0,1,1/ (len(sg)//2)),np.linspace(0,1,len(sg)),sg)
    for t in tt: z=float(roofz(t));a,b=at(t,RI+.3,z-2.2+1.02)[0],at(t,RO-.1,z+1.36)[0];beam('steel',a,b,.14,.2);beam('steel',at(t,RI+.5,z-2.5)[0],at(t,RO-.6,z-.35)[0],.28,.7)
    # light bank
    tl=np.interp(np.linspace(0,1,int(len(sg)*1.6)),np.linspace(0,1,len(sg)),sg);tl=tl[wrapd(tl,pi)>WB+.03]
    for o,dz in((39.2,-.1),(39.2,1.1)):
        q=at(tl,o,roofz(tl)-2.2+dz);
        for p in q[::2]: r_=math.atan2(p[1],p[0]);box('whiteled',p[0],p[1],p[2],.55,.9,.62,r_)
    for o,dz in((39.7,.75),(39.7,-.35),(39.7,1.8)): V,T=B.tube([p for p in at(tl[::3],o,roofz(tl[::3])-2.2+dz)],.09,5,False);B.obj('tr',B.mesh_from('tr',V,T,smooth=0),MT['steel'])
# ── floors one to three are glass all the way around; the floors above are open balconies ──
LEV=((7.8,55.6,side),(15.6,54.8,side),(23.4,54.0,side3),(31.4,53.0,side3))
SIGN=[(1,.10,.08),(1,.50,.14),(.95,.93,.90),(1,.27,.10),(.98,.74,.20),(.20,.62,1),(.30,.85,.45)]
def concessions(z,h,o,mask,n=112,doors=True,bright=1.):
    tq=even(n)
    for i,(a,b) in enumerate(zip(tq,np.r_[tq[1:],tq[0]+2*pi])):
        if not(mask(np.array([a]))[0] and mask(np.array([(b+pi)%(2*pi)-pi]))[0]): continue
        p,q=at(a,o,z)[0],at(b,o,z)[0];d=q-p;o_=np.array([p[0]+q[0],p[1]+q[1],0]);o_=o_/np.linalg.norm(o_);Z=np.array([0,0,1.]);Lw=np.linalg.norm(d)
        F=lambda u,out,zz:p+d*u+o_*out+Z*zz
        if doors and i%4==1:      # doorway into the seats
            inn=[F(.12,-5,0),F(.88,-5,0)];quads('glow',[[inn[0],inn[1],inn[1]+Z*3.4,inn[0]+Z*3.4]],(.50,.36,.24));quads('conw',[[F(.12,0,0),inn[0],inn[0]+Z*3.4,F(.12,0,3.4)]]);quads('conw',[[F(.88,0,0),inn[1],inn[1]+Z*3.4,F(.88,0,3.4)]]);quads('redp',[[F(0,0,0),F(.12,0,0),F(.12,0,h),F(0,0,h)]]);quads('redp',[[F(.88,0,0),F(1,0,0),F(1,0,h),F(.88,0,h)]]);quads('redp',[[F(.12,0,3.4),F(.88,0,3.4),F(.88,0,h),F(.12,0,h)]]);quads('glowhi',[[F(.34,.06,3.9),F(.66,.06,3.9),F(.66,.06,4.9),F(.34,.06,4.9)]],(.42,.42,.42));continue
        c=np.array(SIGN[(i*3+int(z))%7]);w=(.05,.95)
        quads('conw',[[F(0,0,0),F(1,0,0),F(1,0,h),F(0,0,h)]])
        quads('glow',[[F(w[0],.05,1.1),F(w[1],.05,1.1),F(w[1],.05,2.75),F(w[0],.05,2.75)]],np.array((1,.70,.42))*.62*bright)            # lit kitchen behind the counter
        for k in range(3): beam('steel',F(w[0],.12,1.35+k*.45),F(w[1],.12,1.35+k*.45),.05,.22)
        for k in range(int(Lw*2.2)): u=w[0]+.02+R.random()*(w[1]-w[0]-.04);k2=R.integers(3);box('col',*F(u,.2,0)[:2],z+1.38+k2*.45,.16,.16,R.uniform(.18,.34),0,[(.6,.03,.03),(.7,.45,.05),(.75,.74,.7),(.05,.25,.5),(.1,.4,.15)][R.integers(5)])
        m=max(3,int(Lw/1.35))                                                                    # menu boards
        for k in range(m): u0=w[0]+(w[1]-w[0])*(k+.06)/m;u1=w[0]+(w[1]-w[0])*(k+.94)/m;quads('dark',[[F(u0,.62,2.8),F(u1,.62,2.8),F(u1,.45,3.75),F(u0,.45,3.75)]]);quads('glowhi',[[F(u0+.004,.66,2.9),F(u0+(u1-u0)*.42,.66,2.9),F(u0+(u1-u0)*.42,.5,3.65),F(u0+.004,.5,3.65)]],np.array([(1,.62,.26),(1,.30,.14),(.95,.85,.6)][(i+k)%3])*.55*bright);[quads('glowhi',[[F(u0+(u1-u0)*.5,.66,3.0+r*.2),F(u0+(u1-u0)*(.7+.22*R.random()),.66,3.0+r*.2),F(u0+(u1-u0)*(.7+.22*R.random()),.64,3.07+r*.2),F(u0+(u1-u0)*.5,.64,3.07+r*.2)]],(.55,.55,.55)) for r in range(3)]
        prism('white',[F(w[0],1.5,0),F(w[1],1.5,0),F(w[1],2.2,0),F(w[0],2.2,0),F(w[0],1.5,1.05),F(w[1],1.5,1.05),F(w[1],2.2,1.05),F(w[0],2.2,1.05)]);prism('wood',[F(w[0]-.01,1.4,1.05),F(w[1]+.01,1.4,1.05),F(w[1]+.01,2.35,1.05),F(w[0]-.01,2.35,1.05),F(w[0]-.01,1.4,1.13),F(w[1]+.01,1.4,1.13),F(w[1]+.01,2.35,1.13),F(w[0]-.01,2.35,1.13)]);quads('glow',[[F(w[0],2.22,.12),F(w[1],2.22,.12),F(w[1],2.22,.2),F(w[0],2.22,.2)]],c)
        prism('clad',[F(w[0],.1,3.9),F(w[1],.1,3.9),F(w[1],1.9,3.9),F(w[0],1.9,3.9),F(w[0],.1,5.15),F(w[1],.1,5.15),F(w[1],1.9,5.15),F(w[0],1.9,5.15)]);quads('glow',[[F(w[0]+.03,1.94,4.05),F(w[1]-.03,1.94,4.05),F(w[1]-.03,1.94,5.0),F(w[0]+.03,1.94,5.0)]],c*.75*bright)                                  # stand sign
        for k in range(5): u0=.2+k*.125;quads('glowhi',[[F(u0,1.98,4.32),F(u0+.075,1.98,4.32),F(u0+.075,1.98,4.74),F(u0,1.98,4.74)]],(.5,.5,.5) if c.min()<.8 else (.45,.03,.03))
        quads('whiteled',[[F(w[0],1.2,3.86),F(w[1],1.2,3.86),F(w[1],1.5,3.86),F(w[0],1.5,3.86)]])
        stand([F(R.uniform(.12,.88),.95,0) for _ in range(2)]+[F(R.uniform(.05,.95),R.uniform(2.8,3.6),0) for _ in range(3)])
MT['whitelo']=None;mat('whitelo',(.9,.9,.9),.5,em=(1,.95,.88),es=3.4)
for i,(z,o1,mk) in enumerate(LEV):
    h=(7.05,7.05,7.2,4.6)[i];ob=(43,43,40.6,45.2)[i]
    for sg in segs(mk):
        strip('pave',at(sg,ob-1,z),at(sg,o1,z));strip('white',at(sg,ob-1,z-.75),at(sg,o1,z-.75));strip('conw',at(sg,o1,z-.75),at(sg,o1,z+.1));strip('redled',at(sg,o1+.05,z-.7),at(sg,o1+.05,z-.45))
        for o in(46.5,49.5,52.2): strip('whitelo',at(sg,o,z-.8),at(sg,o+.4,z-.8))
        if i<2:      # glass wall, floor to ceiling
            zt=(LEV[i+1][0]-.75);strip('gl',at(sg,o1-.12,z+.1),at(sg,o1-.12,zt));strip('white',at(sg,o1-.2,z+.1),at(sg,o1,z+.1));
        else: strip('gl',at(sg,o1-.05,z+.1),at(sg,o1-.05,z+1.12));strip('steel',at(sg,o1-.05,z+1.12),at(sg,o1-.05,z+1.2))
    if i<2:
        zt=LEV[i+1][0]-.75
        for t in even(300):
            if mk(np.array([t]))[0]: p=at(t,o1-.1,z+.1)[0];beam('white',p,p+[0,0,zt-z-.1],.12,.22)
        for sg in segs(mk):
            for zz in(z+3.55,): strip('white',at(sg,o1,zz),at(sg,o1,zz+.13));strip('white',at(sg,o1,zz+.13),at(sg,o1-.2,zz+.13))
        for t in even(150,.3):                      # window bars with stools and hanging lights
            if mk(np.array([t]))[0]: p=at(t,o1-1.3,z)[0];r_=math.atan2(p[1]*1.5,p[0]);box('wood',p[0],p[1],z+1.0,.5,2.0,.07,r_);box('steel',p[0],p[1],z,.08,.08,1.0);q=at(t,o1-3.4,z)[0];box('warmled',q[0],q[1],z+3.9,.34,.34,.3);beam('dark',q+[0,0,4.2],q+[0,0,zt-z],.03)
    concessions(z,h,ob,mk,112 if i<2 else (104 if i==2 else 96),i<3,1.0 if i<2 else 1.25)
    k=[430,380,300,170][i];t=R.uniform(-pi,pi,k*2);t=t[mk(t)][:k];stand(np.c_[np.array([ring(np.array([a]),o_)[0] for a,o_ in zip(t,R.uniform(ob+4,o1-.8,len(t)))]),np.full(len(t),z)])
    if i>=2:                                        # balcony tables, umbrellas of light and planters
        for t in even(84,.2):
            if not mk(np.array([t]))[0]: continue
            p=at(t,o1-2.4,z)[0];box('wood',p[0],p[1],z+.98,.95,.95,.06,t);box('steel',p[0],p[1],z,.09,.09,.98);box('warmled',p[0],p[1],z+1.05,.13,.13,.2)
        lt=[t for t in even(26,.4) if mk(np.array([t]))[0]]
        for t in lt: p=at(t,48.5,z)[0];lamp(p[0],p[1],z+(5.4 if i==2 else 3.6),420,(1,.88,.74),.8)
for sg in segs(side3): strip('white',at(sg,40.5,31.0),at(sg,46.4,36.2));strip('conw',at(sg,46.4,36.2),at(sg,46.4,39.4));strip('whitelo',at(sg,45.2,35.2),at(sg,45.5,35.45));strip('redled',at(sg,46.45,38.7),at(sg,46.45,38.95))
# LED ribbon with the stadium name, wrapped around the second walkway
for sg in segs(side): curved('ribbon',ring(sg,55.75),14.62,15.95,26.)
# red pillars: evenly spaced blades from the sidewalk to the roof
for t in even(58,.5):
    if not side3(np.array([t]))[0] or wrapd(t,0)<OPEN+.05: continue
    z=float(roofz(t));a,b=at(t,57.2,0)[0],at(t,58.0,z)[0];r=math.atan2(*(ring(np.array([t+.002]),57)[0]-ring(np.array([t-.002]),57)[0])[::-1]);n_=np.array([math.sin(r),-math.cos(r),0]);n_=n_ if n_@a>0 else -n_;tg=np.array([math.cos(r),math.sin(r),0])*.42
    pr=lambda c,i_,o_:[c-tg-n_*i_,c+tg-n_*i_,c+tg+n_*o_,c-tg+n_*o_];prism('redp',pr(a,1.1,1.1)+pr(b,.9,.7));c=a+n_*1.13;d=b+n_*.73;beam('redled',c+[0,0,.3],d-[0,0,.5],.16,.1,up=n_)
    for z_,o1,_ in LEV[:4]: e=at(t,o1,z_-.45)[0];f=a+(b-a)*(z_-.45)/z;beam('redp',e,f,.35,.6)
    if len(LN)<60: lamp(*(a+n_*1.9+[0,0,.35]),520,(1,.10,.07),.2,((*(b+n_*.3)[:2],z),.7))
# ── ground level: white modern glass concessions all the way around ──
SG=(-1.24,1.9)                                      # south gate, north gate
def gate_(t): return any(wrapd(t,g)<.155 for g in SG)
for sg in segs(side):
    strip('pave',at(sg,41,.12),at(sg,54,.12));strip('white',at(sg,41,6.9),at(sg,54,6.9));strip('conw',at(sg,54.2,5.7),at(sg,54.2,7.1));strip('steel',at(sg,54,.1),at(sg,54,.42));strip('gl',at(sg,54,.42),at(sg,54,5.7))
    for o in(44,46,48,50,52): strip('whiteled',at(sg,o,6.86),at(sg,o+.7,6.86))
    strip('conw',at(sg,54.2,5.6),at(sg,57.6,5.75));strip('conw',at(sg,54.2,5.95),at(sg,57.6,5.95));strip('white',at(sg,57.6,5.6),at(sg,57.6,5.95));strip('whiteled',at(sg,56.6,5.66),at(sg,56.8,5.67))
mt=even(300)
for i,t in enumerate(mt):
    if not side(np.array([t]))[0]: continue
    p=at(t,54.02,.1)[0];beam('white',p,p+[0,0,5.6],.12,.22)
concessions(.12,6.7,45,side,112,False,1.05)
for t in even(150,.6):
    if side(np.array([t]))[0]: p=at(t,51.2,.12)[0];box('wood',p[0],p[1],1.05,.9,.9,.06,t);box('steel',p[0],p[1],.12,.08,.08,.93);q=at(t,49.6,.12)[0];box('warmled',q[0],q[1],4.3,.34,.34,.3)
t=R.uniform(-pi,pi,900);t=t[side(t)];stand(np.c_[np.array([ring(np.array([a]),o_)[0] for a,o_ in zip(t,R.uniform(47.5,53.2,len(t)))]),np.full(len(t),.12)])
for g in SG:      # side gates: a white portal, a red canopy and the name on top
    P=ring(np.linspace(g-.15,g+.15,9),60.4);c=ring(np.array([g]),57)[0];d=ring(np.array([g+.01]),57)[0]-ring(np.array([g-.01]),57)[0];tg=np.array([*d,0])/np.linalg.norm(d);o=np.array([tg[1],-tg[0],0]);o=o if o[:2]@c>0 else -o;tg=np.array([-o[1],o[0],0]);C=np.array([*c,0]);W2=15
    for s in(-1,1): q=C+tg*s*W2+o*1.8;prism('conw',[q-tg*1.3-o*2.2,q+tg*1.3-o*2.2,q+tg*1.3+o*5.5,q-tg*1.3+o*5.5,*[v+np.array([0,0,11.5]) for v in(q-tg*1.3-o*2.2,q+tg*1.3-o*2.2,q+tg*1.3+o*5.5,q-tg*1.3+o*5.5)]]);beam('redled',q+o*5.56+[0,0,.2],q+o*5.56+[0,0,11.4],.4,.1,up=o)
    a_,b_=C-tg*(W2-1.3),C+tg*(W2-1.3);prism('redp',[a_+o*2+[0,0,7.2],b_+o*2+[0,0,7.2],b_+o*9.5+[0,0,7.9],a_+o*9.5+[0,0,7.9],a_+o*2+[0,0,8.4],b_+o*2+[0,0,8.4],b_+o*9.5+[0,0,8.6],a_+o*9.5+[0,0,8.6]])
    for s in np.linspace(-11,11,5): quads('whiteled',[[C+tg*(s-1.6)+o*3+[0,0,7.2],C+tg*(s+1.6)+o*3+[0,0,7.2],C+tg*(s+1.6)+o*3.5+[0,0,7.25],C+tg*(s-1.6)+o*3.5+[0,0,7.25]]])
    text('ESPN STADIUM','letterw',C+o*9.2+[0,0,10.1],3.5,math.atan2(o[1],o[0]),.4);lamp(*(C+o*6+[0,0,6.4]),2400,(1,.86,.7),1)
    for s in np.arange(-9,9.1,3): box('steel',*(C+tg*s+o*4.5)[:2],0,.5,1.7,1.1,math.atan2(o[1],o[0]))
# ── end zone fronts: tall white pylons, slanted glass, bright lobby, the name across the top ──
def front(sg,name,ztop=26.5):
    P=lambda o,t,z:np.array([sg*(X0+o),sg*t,z],float);face=0 if sg>0 else pi;OUT=np.array([sg,0,0.]);TG=np.array([0,sg*1.,0])
    def bk(m,o0,o1,t0,t1,z0,z1,o2=None): o2=o1 if o2 is None else o2;prism(m,[P(o0,t0,z0),P(o0,t1,z0),P(o1,t1,z0),P(o1,t0,z0),P(o0,t0,z1),P(o0,t1,z1),P(o2,t1,z1),P(o2,t0,z1)])
    for t,w,h,out in((-PYL,8.4,34,4.6),(PYL,8.4,34,4.6),(-15.8,4.6,30.5,3.4),(15.8,4.6,30.5,3.4)):
        for s in(-1,1): bk('conw',-11,out,t+s*(w/2+.45)-(w/2-.45)/1,t+s*(w/2+.45)+(w/2-.45)/1,0,h) if 0 else bk('conw',-11,out,min(t+s*.45,t+s*w/2),max(t+s*.45,t+s*w/2),0,h)
        bk('redled',out-1.0,out-.8,t-.45,t+.45,.4,h-.3);bk('clad',-11,out+.12,t-w/2-.06,t+w/2+.06,h,h+.7)
        for z in np.arange(4.2,h,4.2): bk('dark',out,out+.025,t-w/2,t-.45,z,z+.07);bk('dark',out,out+.025,t+.45,t+w/2,z,z+.07);
        for s in(-1,1):
            for z in np.arange(4.2,h,4.2): q=t+s*(w/2+.012);prism('dark',[P(-11,q-.012,z),P(-11,q+.012,z),P(out,q+.012,z),P(out,q-.012,z),P(-11,q-.012,z+.07),P(-11,q+.012,z+.07),P(out,q+.012,z+.07),P(out,q-.012,z+.07)])
    for b0,b1 in((-PYL+4.2,-18.1),(-13.5,13.5),(18.1,PYL-4.2)):
        w=b1-b0;n=max(4,round(w/2.25))
        # upper glass hall, leaning out
        tl=2.0;ZA=10.2;quads('glred' if 0 else 'gl',[[P(0,b0,ZA),P(0,b1,ZA),P(tl,b1,ztop),P(tl,b0,ztop)]])
        for k in range(n+1): f=b0+w*k/n;beam('steel',P(0,f,ZA),P(tl,f,ztop),.13,.3,up=(sg,0,0))
        for z in np.arange(ZA,ztop+.1,(ztop-ZA)/5): o=tl*(z-ZA)/(ztop-ZA);beam('steel',P(o,b0,z),P(o,b1,z),.12,.26)
        bk('conw',-10,.35,b0,b1,ZA-1.5,ZA);bk('redled',.36,.42,b0,b1,ZA-.95,ZA-.65);bk('conw',-10,tl+.6,b0,b1,ztop,ztop+1.1);bk('redled',tl+.61,tl+.68,b0,b1,ztop+.25,ztop+.6);bk('gl',tl+.35,tl+.4,b0,b1,ztop+1.1,ztop+2.15)
        for zf in(ZA+.02,18.2): bk('wood' if zf>12 else 'pave',-10,(-1.0 if zf>12 else -.1),b0,b1,zf-.45,zf);
        bk('conw',-1.05,-1.0,b0,b1,17.7,18.25);bk('gl',-1.0,-.96,b0,b1,18.25,19.3)
        for zf,h in((ZA,7.2),(18.2,ztop-18.4)):      # glowing back wall: red art wall, bar shelves, screens
            for k in range(n): a0,a1=b0+w*k/n+.12,b0+w*(k+1)/n-.12;v=.35+.55*(.5+.5*math.sin(k*1.7+zf));quads('glow',[[P(-9.8,a0,zf+.1),P(-9.8,a1,zf+.1),P(-9.8,a1,zf+h),P(-9.8,a0,zf+h)]],(v*1.0,v*.09,v*.07) if (k//2)%3 else (v,v*.58,v*.32))
            for o in(-7.5,-4.6,-2.2): quads('warmled',[[P(o,b0+.4,zf+h-.1),P(o,b1-.4,zf+h-.1),P(o+.16,b1-.4,zf+h-.1),P(o+.16,b0+.4,zf+h-.1)]])
            m=int(w*.75);stand([P(R.uniform(-8,-1.6),R.uniform(b0+.6,b1-.6),zf) for _ in range(m)])
            for k in range(int(w/3.6)): t=b0+1.8+k*3.6;c=P(-3.0,t,0);box('dark',c[0],c[1],zf,.12,.12,1.0);box('wood',c[0],c[1],zf+1.0,1.0,1.0,.06)
        lamp(*P(-5,(b0+b1)/2,15),1500,(1,.32,.22),2);lamp(*P(-5,(b0+b1)/2,23),1500,(1,.62,.4),2)
        # bright lobby below, set back under a folded canopy
        for k in range(n+1): f=b0+w*k/n;beam('white',P(-4,f,0),P(-4,f,8.6),.14,.3,up=(sg,0,0))
        quads('gl',[[P(-4,b0,.1),P(-4,b1,.1),P(-4,b1,8.6),P(-4,b0,8.6)]]);beam('white',P(-4,b0,3.6),P(-4,b1,3.6),.16,.3);bk('pave',-13,-4,b0,b1,.02,.12)
        for k in range(n): a0,a1=b0+w*k/n,b0+w*(k+1)/n;quads('glow',[[P(-12.5,a0,.1),P(-12.5,a1,.1),P(-12.5,a1,8.4),P(-12.5,a0,8.4)]],np.array((.95,.92,.88))*R.uniform(.7,1.0) if k%4 else np.array((1,.12,.08)))
        for o in(-11,-8.5,-6): quads('whiteled',[[P(o,b0+.3,8.45),P(o,b1-.3,8.45),P(o+.4,b1-.3,8.45),P(o+.4,b0+.3,8.45)]])
        stand([P(R.uniform(-11.5,-4.8),R.uniform(b0+.8,b1-.8),.12) for _ in range(int(w*1.1))]);lamp(*P(.5,(b0+b1)/2,7.4),1700,(1,.95,.88),1.5)
        nc=2 if w>24 else 1
        for k in range(nc):
            a0,a1=b0+w*k/nc+.25,b0+w*(k+1)/nc-.25;prism('clad',[P(-4,a0,8.1),P(-4,a1,8.1),P(8.2,a1,8.9),P(8.2,a0,8.9),P(-4,a0,8.7),P(-4,a1,8.7),P(8.2,a1,9.35),P(8.2,a0,9.35)]);beam('redled',P(8.25,a0,9.1),P(8.25,a1,9.1),.16,.2)
            for o in np.arange(-3,8,1.5): z=8.1+.8*(o+4)/12.2;beam('steel',P(o,a0,z-.12),P(o,a1,z-.12),.1,.24)
            for o in(1.5,5.5): z=8.1+.8*(o+4)/12.2;quads('whiteled',[[P(o,a0+1,z-.26),P(o,a1-1,z-.26),P(o+.22,a1-1,z-.25),P(o+.22,a0+1,z-.25)]])
        for t in((b0+1.4,b1-1.4) if w<24 else (b0+1.4,(b0+b1)/2,b1-1.4)): bk('conw',5.2,6.3,t-.55,t+.55,0,8.5);bk('clad',5.05,6.45,t-.7,t+.7,0,1.2)
        for t in np.arange(b0+2.2,b1-1.5,2.1): bk('steel',-2.4,-.7,t-.13,t+.13,.02,1.1)
    bk('clad',-10,-9.4,-PYL,PYL,ztop,ztop+3.4)
    text('ESPN STADIUM','letterf',P(3.1,0,ztop+4.3),6.1,face,.7)
    for t in np.arange(-18,18.1,4): beam('steel',P(2.2,t,ztop+1),P(2.6,t,ztop+6),.14)
    text(name,'letterr',P(8.45,0,10.35),1.7,face,.25);stand([P(R.uniform(-8,1),R.uniform(-13,13),ztop+1.1) for _ in range(30)]+[P(R.uniform(-8,1),s*R.uniform(19,35),ztop+1.1) for s in(-1,1) for _ in range(18)])
    for s in(-1,1):       # tall printed banners on the outer pylons
        c=P(4.66,s*PYL+2.45,0);q=TG*1.35;a_,b_=c-q,c+q;panel('flagA' if s>0 else 'flagB',a_[:2],b_[:2],11.5,16.1)
front(1,'EAST ENTRANCE');front(-1,'RESORT ENTRANCE')
# corner terraces where the walkways meet the open end
for s in(-1,1):
    a,b=(DE,OPEN) if s>0 else (-OPEN,-DE);sg=np.linspace(a,b,14);strip('pave',at(sg,42,23.4),at(sg,54,23.4));strip('conw',at(sg,42,22.7),at(sg,54,22.7));strip('conw',at(sg,54,22.7),at(sg,54,23.5));strip('gl',at(sg,54,23.5),at(sg,54,24.6));strip('redled',at(sg,54.06,22.8),at(sg,54.06,23.05));strip('conw',at(sg,42,7.8),at(sg,42,23.4));stand(at(R.uniform(a+.02,b-.03,26),R.uniform(45,52),23.4))
# ── stair towers that frame the open end ──
def slab(t,o0,o1,th,z1,m='conw',z0=0):
    a,b=ring(np.array([t]),o0)[0],ring(np.array([t]),o1)[0];d=(b-a)/np.linalg.norm(b-a);n=np.array([-d[1],d[0]])*th/2;prism(m,[(*p,z0) for p in(a-n,b-n,b+n,a+n)]+[(*p,z1) for p in(a-n,b-n,b+n,a+n)]);return a,b,d,n
for s in(-1,1):
    t=s*(OPEN-.012);h=float(roofz(OPEN))+4.2;a,b,d,n=slab(t,27.5,60.5,6.4,h);slab(t,27.3,60.7,6.6,h+.7,'clad',h);u=n/np.linalg.norm(n)
    for z in np.arange(4.2,h,4.2): slab(t,27.45,60.55,6.46,z+.07,'dark',z)
    face=math.atan2(d[1],d[0]);
    for e in(-1,1): q=b+u*e*2.75+d*.08;vline(q,.4,h-.3,.32)
    for k,c in enumerate('ESPN'): text(c,'letterr',(*(b+d*.2),h-6-k*6.0),6.2,face,.4)
    out=u if (u[0]>0) else -u;q=(a*.2+b*.8)+out*3.3;fo=math.atan2(out[1],out[0]);tq=np.array([-out[1],out[0]]);p0,p1=q-tq*4.2,q+tq*4.2;panel('flagA' if s<0 else 'flagB',p0+out*.02,p1+out*.02,25.2,39.2) if 1 else None
# ── the giant curved scoreboard ──
et=np.linspace(-OPEN+.085,OPEN-.085,61);Z0,Z1=19.6,45.2;SF=ring(et,38.4);SB=ring(et,41.4)
curved('screenE',SF[::-1],Z0,Z1);strip('clad',np.c_[SB,np.full(61,Z0-.8)],np.c_[SB,np.full(61,Z1+.9)]);strip('clad',np.c_[SF,np.full(61,Z0-.8)],np.c_[SB,np.full(61,Z0-.8)]);strip('clad',np.c_[SF,np.full(61,Z1+.9)],np.c_[SB,np.full(61,Z1+.9)]);strip('clad',np.c_[SF,np.full(61,Z1)],np.c_[SF,np.full(61,Z1+.9)]);strip('clad',np.c_[SF,np.full(61,Z0-.8)],np.c_[SF,np.full(61,Z0)])
for k in(0,-1): quads('clad',[[(*SF[k],Z0-.8),(*SB[k],Z0-.8),(*SB[k],Z1+.9),(*SF[k],Z1+.9)]])
b2=ring(et,41.46)
for i in range(0,61,4): beam('dark',(*b2[i],Z0-.8),(*b2[i],Z1+.9),.09,.09)
for z in np.arange(Z0+2.4,Z1,3.2): strip('dark',np.c_[b2,np.full(61,z)],np.c_[b2,np.full(61,z+.09)])
b3=ring(et,41.6)
for z in(Z0-.55,Z1+.45): strip('redled',np.c_[b3,np.full(61,z)],np.c_[b3,np.full(61,z+.35)])
for k in(0,-1): vline(b3[k],Z0-.5,Z1+.7,.35)
arctext('ESPN STADIUM','letterw',ring(et,42.0),37.4,9.5,.9);print('big board',round(float(np.linalg.norm(np.diff(SF,axis=0),axis=1).sum()),1),'m wide,',Z1-Z0,'m tall')
for t in et[3::6]: a=ring(np.array([t]),40)[0];b=ring(np.array([t]),45.5)[0];beam('steel',(*a,14.6),(*a,Z0),.8,.8);beam('steel',(*b,14.6),(*ring(np.array([t]),41.6)[0],Z1-8) if 0 else (*ring(np.array([t]),41.6)[0],Z0+6),.45,.45)
# terrace under the big board
sg=np.linspace(-OPEN+.05,OPEN-.05,31);strip('pave',at(sg,27.6,14.6),at(sg,48,14.6));stand(np.c_[np.array([ring(np.array([a]),o_)[0] for a,o_ in zip(R.uniform(-OPEN+.09,OPEN-.09,150),R.uniform(28,36,150))]),np.full(150,14.6)])
for t in np.linspace(-.34,.34,7): p=ring(np.array([t]),32)[0];box('wood',p[0],p[1],14.6,1.1,4.2,1.1,math.atan2(p[1]*2,p[0]));box('warmled',p[0],p[1],17.9,.3,4.2,.12,math.atan2(p[1]*2,p[0]))
# ── crowd in the seats ──
SE=np.concatenate(seats);SE=SE[R.random(len(SE))<.95];n=len(SE);print('people in seats',n,'of',sum(map(len,seats)))
bw=np.array([[-.23,-.16,0],[.23,-.16,0],[.23,.16,0],[-.23,.16,0],[-.19,-.11,.80],[.19,-.11,.80],[.19,.11,.80],[-.19,.11,.80]]);bh=np.array([[-.10,-.10,.84],[.10,-.10,.84],[.10,.10,.84],[-.10,.10,.84],[-.09,-.09,1.10],[.09,-.09,1.10],[.09,.09,1.10],[-.09,.09,1.10]]);bl=np.array([[-.19,-.5,.0],[.19,-.5,.0],[.19,-.1,.0],[-.19,-.1,.0],[-.17,-.5,.2],[.17,-.5,.2],[.17,-.1,.24],[-.17,-.1,.24]])
ang=np.arctan2(SE[:,1]*1.45,SE[:,0]);ca,sa=np.cos(ang)[:,None],np.sin(ang)[:,None];hs=R.uniform(.88,1.18,n)[:,None]
def inst(bp): x=-bp[:,1][None]*-ca-bp[:,0][None]*sa;y=bp[:,1][None]*sa+bp[:,0][None]*ca;return np.stack([x+SE[:,0:1],y+SE[:,1:2],bp[:,2][None]*hs+SE[:,2:3]],-1)[:,BF]
pal=np.array([[.50,.015,.025],[.55,.02,.03],[.62,.60,.58],[.02,.02,.024],[.03,.07,.26],[.42,.27,.05],[.20,.20,.22],[.55,.54,.52],[.36,.012,.02],[.05,.16,.11],[.10,.18,.33]]);cb=pal[R.integers(0,len(pal),n)]*R.uniform(.6,1.1,(n,1));ch=B.SKIN[R.integers(0,6,n)]*.85;hr=B.HAIR[R.integers(0,6,n)]
for bp,cc in((bw,cb),(bh,np.where(R.random((n,1))<.45,ch,hr)),(bl,B.PANT[R.integers(0,5,n)])): quads('col',inst(bp).reshape(-1,4,3),np.repeat(cc,6,0))
# ── game lights ──
for t in(-2.35,-1.95,-1.57,-1.2,-.8,.8,1.2,1.57,1.95,2.35): p=ring(np.array([t]),36)[0];area((p[0],p[1],float(roofz(t))-2.6),(p[0]*-.12,p[1]*-.35,0),21000,5,(1,.97,.93))
area((-92,0,40),(30,0,0),14000,8,(1,.85,.85));area((94,0,32),(0,0,8),16000,14,(1,.55,.5))
for t in np.linspace(-2.7,2.7,9): q=ring(np.array([t]),40)[0];q2=ring(np.array([t]),44)[0];lamp(q[0]*.72,q[1]*.72,37,2600,(1,.95,.9),2,((q2[0],q2[1],29),1.6)) if abs(t)>OPEN else None
GATE=[SG[0],math.radians(-122),SG[1]];gp=ring(np.array([SG[0]]),60)[0]
def near(t,g,w): return abs((t-g+pi)%(2*pi)-pi)<w
fth=np.sort(even(92))
# ══ GROUND ══
if DUSK:   # the hotel picture keeps every window, palm and person exactly where they were
    import json;_a,_b=json.load(open(HERE+'rng_hotel.json'));R.bit_generator.state=_a;B.R.bit_generator.state=_b;GATE=[math.radians(-63),math.radians(-122),math.radians(152)];gp=ring(np.array([GATE[0]]),60)[0]
flat('lawn',0,0,-.05,9000,9000);poly('pave',ring(np.linspace(-pi,pi,160)[:-1],92),.02);strip('pave2',at(TH,55,.04),at(TH,64,.04));strip('pave2',at(TH,84,.04),at(TH,87,.04))
def rect(m,x0,y0,x1,y1,z): quads(m,[[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]])
HX=-262.;RC=(HX+4,-92.)      # hotel center line, drop-off circle
rect('pave',HX-92,-138,-150,-22,.01);rect('pave',-172,-74,-120,-38,.015)
BY=-160;BE=900 if DUSK else 78;rect('road',-900,BY-9,BE,BY+9,.03);rect('pave',-900,BY+9,BE,BY+15,.02);rect('pave',-900,BY-15,BE,BY-9,.02)
for y in(BY-.25,BY+.25): rect('line',-900,y-.09,BE-2,y+.09,.05)
for x in np.arange(-890,BE-8,9): rect('line',x,BY-4.6,x+3.6,BY-4.45,.05);rect('line',x,BY+4.45,x+3.6,BY+4.6,.05)
a=np.linspace(-pi,pi,97);circ=lambda r,z,c=RC:np.c_[c[0]+np.cos(a)*r,c[1]+np.sin(a)*r,np.full(97,z)]
strip('road',circ(20,.05),circ(31,.05));strip('conc',circ(31,.12),circ(31.5,.12));strip('conc',circ(19.5,.16),circ(20,.16));strip('redled',circ(19.3,.3),circ(19.45,.3))
rect('road',RC[0]-8,BY+8,RC[0]+8,RC[1]-26,.045);rect('line',RC[0]-.15,BY+16,RC[0]+.15,RC[1]-33,.06)
for y in(BY+18,): [rect('line',x,y,x+.9,y+3.4,.065) for x in np.arange(RC[0]-7.4,RC[0]+7.4,1.75)]
# stadium front walk: straight from the boulevard to the east gate, and from the hotel to the resort gate
g=GATE[0];walk=[(gp[0]-13,gp[1]),(gp[0]+13,gp[1]),(gp[0]+13,BY+12),(gp[0]-13,BY+12)];rect('pave',gp[0]-15,BY+12,gp[0]+15,gp[1]+6,.03)
for s in(-15,15): rect('redled',gp[0]+s-.12,BY+16,gp[0]+s+.12,gp[1]-14,.07)
for k in range(1,9): rect('pave2',gp[0]-14.6,BY+14+k*4.2,gp[0]+14.6,BY+14.8+k*4.2,.05)
for x in np.arange(gp[0]-12,gp[0]+12,1.8): rect('line',x,BY-8.6,x+.95,BY+8.6,.055)
# plants
leafs=[B.leafmat('pl%d'%i,(.05,.14,.02),(.19,.31,.05)) for i in range(4)];bark=mat('pbark',(.27,.2,.13),.85);PM=[B.make_palm(i,leafs[i],bark) for i in range(4)] if DUSK else []
if not DUSK:      # fuller palms for the realistic picture
    import inspect;src=inspect.getsource(B.make_palm).replace('range(30)','range(48)').replace('(i/30)','(i/48)').replace('K=20','K=26').replace("H*t/12) for t in range(13)]","H*t/12) for t in range(13)]");nsp=dict(B.__dict__);exec(src,nsp);PM=[nsp['make_palm'](i,leafs[i],bark) for i in range(4)]
tb=mat('bark',(.12,.075,.045),.9);TR=[B.make_tree(i,B.leafmat('lf%d'%i,(.03,.09,.016),(.1,.19,.035)),tb) for i in range(3)]
def palm(x,y,h=11,up_=True,z=0):
    o=B.obj('p',PM[R.integers(4)]);s=h/10*R.uniform(.92,1.1);o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@Matrix.Diagonal((s,s,s,1))
    if up_: lamp(x+.9,y-.9,z+.4,620,(1,.6,.28),.25,((x,y,z+h),1.15))
def shrubs(P,s=.7):
    P=np.asarray(P);n=len(P);V=[];
    for _ in range(5): V.append(P+np.c_[R.normal(0,.35*s,n),R.normal(0,.35*s,n),R.uniform(.15,.8,n)*s])
    V=np.concatenate(V);N_=R.normal(size=(len(V)*4,3));N_/=np.linalg.norm(N_,axis=1)[:,None];LV,LT=B.cards(np.repeat(V,4,0)+N_*.28*s,N_,R.uniform(.1,.2,len(N_)));m=B.mesh_from('sh',LV,LT,fcol=np.repeat(R.uniform(.1,.7,len(N_)),2)[:,None]*np.ones(3),smooth=0,weld=False);B.obj('sh',m,leafs[0])
def bed(x,y,rx,ry,np_=0,h=10,red=True):
    th=np.linspace(-pi,pi,49);e=lambda r,z:np.c_[x+np.sign(np.cos(th))*np.abs(np.cos(th))**.8*rx*r,y+np.sign(np.sin(th))*np.abs(np.sin(th))**.8*ry*r,np.full(49,z)]
    strip('light',e(1,0),e(1,.55));strip('light',e(1,.55),e(.95 if min(rx,ry)>3 else .88,.55));poly('soil',e(.95,.5)[:-1,:2],.5)
    if red: strip('redled',e(1.012,.08),e(1.012,.2))
    k=int(rx*ry*2.2);q=np.sqrt(R.random(k))*.86;w=R.uniform(0,6.28,k);shrubs(np.c_[x+np.cos(w)*q*rx,y+np.sin(w)*q*ry,np.full(k,.45)])
    for i in range(np_): f=(i+.5)/np_*2-1;palm(x+f*rx*.72 if rx>=ry else x,y if rx>=ry else y+f*ry*.72,h,z=.4)
for t in even(26,.5):   # plaza beds in a ring, leaving the gate paths clear
    if any(near(t,g,.17) for g in GATE): continue
    x,y=ring(np.array([t]),75)[0]
    if -178<x<-118 and -84<y<-28: continue
    if not DUSK and x>118 and abs(y)<34: continue
    bed(x,y,4.6,4.6,1,12)
for x in np.arange(-440,330 if DUSK else 66,17):
    if abs(x-RC[0])>13 and abs(x-gp[0])>19 and not(RC[0]<x<RC[0]+75) and not(VIEW=='hotel' and x<-262): palm(x,BY+18.5,11,abs(x+120)<330)
    if VIEW!='hotel' or not -370<x<-160: palm(x+8,BY-18,11,False)
for y in np.arange(BY+24,gp[1]-14,11): [palm(gp[0]+s,y,11) for s in(-18.5,18.5)]
for x in(-166,-150,-134): [palm(x,y,10.5) for y in(-77,-35)]
for i in range(520):
    r=R.uniform(230,900);w=R.uniform(0,6.28);x,y=math.cos(w)*r-60,math.sin(w)*r
    if y<130 and (y>-185 or abs(y-BY)<30) and -420<x<250: continue
    if abs(y-BY)<26 or (not DUSK and ((60<x<430 and y<260) or ((x+190)/225)**2+((y-205)/60)**2<1 or any(abs(x-a)<b and abs(y-c)<30 for a,b,c in((-150,75,300),(30,65,365),(-420,85,250),(210,85,400),(-640,75,90),(-300,95,470),(-820,85,330))))): continue
    o=B.obj('t',TR[R.integers(3)]);s=R.uniform(1.5,2.6);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@Matrix.Diagonal((s,s,s,1))
def slamp(x,y,h=7.5,e=900):
    e*=2.3 if not DUSK else 1.7
    beam('dark',(x,y,0),(x,y,h),.16);box('dark',x,y,h,1.5,.5,.16);box('wled',x,y,h-.06,1.3,.36,.06);lamp(x,y,h-.35,e,(1,.8,.56),.3)
for x in np.arange(-430,300 if DUSK else 70,34): 
    if abs(x-RC[0])>12 and abs(x-gp[0])>17: slamp(x,BY+11)
for t in even(13): 
    if not any(near(t,g,.12) for g in GATE): slamp(*ring(np.array([t]),87)[0],8,1600)
if not DUSK:
    exec(compile(open(HERE+'around.py').read(),'around.py','exec'),(NSP:=dict(globals())));PX,PLAY=NSP['PX'],NSP['PLAY']
# ══ HOTEL ══
FL,FH,BW=15,3.3,4.2;NB=30;H0=12.;Lh=NB*BW/2
def fy(u): return -14.-15*(np.asarray(u)/Lh)**2     # front wall curves toward the guest
def hp(u,out,z): u=np.asarray(u,float);d=-30*u/Lh**2;n=np.stack([d,-np.ones_like(d)],-1);n/=np.linalg.norm(n,axis=-1)[...,None];return np.stack([HX+u+n[...,0]*out,fy(u)+n[...,1]*out,np.broadcast_to(z,u.shape)],-1)
U=np.linspace(-Lh,Lh,NB+1);UT=np.linspace(-Lh,Lh,61);top=H0+FL*FH;crown=lambda u:top+3.2+7*((Lh-np.asarray(u))/(2*Lh))**2.2
strip('dark',hp(UT,-22,0),hp(UT,-22,crown(UT)));strip('dark',hp(UT,0,top),hp(UT,0,crown(UT)));strip('dark',hp(UT,-22,top),hp(UT,0,top+.1));strip('redled',hp(UT,.35,crown(UT)-.5),hp(UT,.35,crown(UT)));strip('redled',hp(UT,1.6,top+.5),hp(UT,1.6,top+.85))
for s in(-Lh,Lh): a_,b_=hp(np.array([s]),0,0)[0],hp(np.array([s]),-22,0)[0];c_=float(crown(s));quads('dark',[[a_,b_,b_+[0,0,c_],a_+[0,0,c_]]])
for f in range(FL):
    z=H0+f*FH;strip('light',hp(UT,0,z),hp(UT,1.7,z));strip('light',hp(UT,0,z-.28),hp(UT,1.7,z-.28));strip('light',hp(UT,1.7,z-.28),hp(UT,1.7,z));strip('glass',hp(UT,1.6,z),hp(UT,1.6,z+1.05));strip('dark',hp(UT,1.6,z+1.05),hp(UT,1.6,z+1.12))
    for i in range(NB):
        a_,b_=hp(np.array([U[i]+.25,U[i+1]-.25]),.05,z);lit=R.random();w=b_-a_;c=np.array([WARM,(1,.7,.42),(1,.78,.56)][R.integers(3)])*(R.uniform(.35,1.0) if lit<.62 else .012)
        quads('dglass' if lit>=.62 else 'glow',[[a_+[0,0,.05],b_+[0,0,.05],b_+[0,0,2.85],a_+[0,0,2.85]]],c)
        o_=hp(np.array([(U[i]+U[i+1])/2]),.09,0)[0]-hp(np.array([(U[i]+U[i+1])/2]),.05,0)[0];beam('dark',a_+w*.5+o_,a_+w*.5+o_+[0,0,2.85],.12)
        if lit<.62 and R.random()<.7: cw=w*R.uniform(.12,.3);quads('glow',[[a_+o_+[0,0,.05],a_+cw+o_+[0,0,.05],a_+cw+o_+[0,0,2.85],a_+o_+[0,0,2.85]]],c*.45)
for i in range(NB+1):
    if i%2==0: a_,b_=hp(np.array([U[i]]),0,H0)[0],hp(np.array([U[i]]),1.75,H0)[0];quads('light',[[a_,b_,b_+[0,0,FL*FH],a_+[0,0,FL*FH]]])
for u in(-31.5,-6.3,18.9,44.1): a_,b_=hp(np.array([u,u]),1.95,H0);beam('redled',a_,b_+[0,0,FL*FH+.4],.28,.2,up=(0,-1,0))
for k,u in enumerate((-18.9,-12.6+25.2-6.3,31.5)):   # hanging athlete banners
    for j,du in enumerate((-4.4,4.4)): c0,c1=hp(np.array([u+du-4.05,u+du+4.05]),2.3,0);panel(f'b{(k*2+j)%8}',c0[:2],c1[:2],H0+4,H0+4+18.9)
# corner tower with the three-athlete wall, and the slim east tower
x0=HX-Lh-22;yF=float(fy(-Lh))-6;TT=top+15;box('dark',x0+11,yF+15,0,22,30,TT);box('char',x0+11,yF+15,TT,16,20,4);panel('tower',(x0+2.6,yF-.35),(x0+19.4,yF-.35),12.5,TT-2.6);box('char',x0+11,yF-.1,11.6,18.4,.3,TT-13)
for x in(x0+.1,x0+21.9): beam('redled',(x,yF-.2,.5),(x,yF-.2,TT),.36,.3)
beam('redled',(x0,yF-.2,TT),(x0+22,yF-.2,TT),.36,.3);beam('redled',(x0+22.1,yF,TT),(x0+22.1,yF+30,TT),.36,.3);beam('redled',(x0-.1,yF,TT),(x0-.1,yF+30,TT),.36,.3)
x1=HX+Lh;yE=float(fy(Lh))-3;box('dark',x1+7,yE+14,0,14,28,top+6)
for z in np.arange(16,top+4,FH*2): box('redsoft',x1+7,yE+14,z,14.15,28.15,.3)
for x in(x1+.1,x1+13.9): beam('redled',(x,yE-.15,.5),(x,yE-.15,top+6),.34,.3)
for f in range(FL):    # tower side windows
    for j in range(5): quads('glow',[[(x1+14.1,yE+3+j*5,H0+f*FH+.6),(x1+14.1,yE+6.4+j*5,H0+f*FH+.6),(x1+14.1,yE+6.4+j*5,H0+f*FH+2.7),(x1+14.1,yE+3+j*5,H0+f*FH+2.7)]],np.array(WARM)*(R.uniform(.3,1) if R.random()<.55 else .02))
# main sign high on the front
sc_=hp(np.array([-Lh+21]),3.4,0)[0];sf=math.atan2(-1,-30*(-Lh+21)/Lh**2*1.);sf=-pi/2-math.atan(30*(Lh-21)/Lh**2)*-1
tx=np.array([math.cos(sf+pi/2),math.sin(sf+pi/2),0]);on=np.array([math.cos(sf),math.sin(sf),0]);zS=top-9
p=[sc_-tx*17.5-on*2.6,sc_+tx*17.5-on*2.6,sc_+tx*17.5+on*.6,sc_-tx*17.5+on*.6];prism('dark',[*[q+[0,0,zS] for q in p],*[q+[0,0,zS+22] for q in p]])
for zz in(zS,zS+22): beam('redled',sc_-tx*17.5+on*.7+[0,0,zz],sc_+tx*17.5+on*.7+[0,0,zz],.3,.3)
C0=sc_+on*.75;text('ELEMENTAL','wsign',C0+[0,0,zS+18.3],3.9,sf,.3,space=1.3);text('ESPN','redsign',C0+[0,0,zS+11],10.8,sf,.4,'Poppins-Bold.ttf');text('SPORTS RESORT','wsign',C0+[0,0,zS+3.5],3.6,sf,.3,space=1.08)
# lobby: two bright glass floors with a roof terrace
UL=np.linspace(-Lh+4,Lh-2,41);PO=11.;strip('dark',hp(UL,0,10.4),hp(UL,PO+2,10.4));strip('dark',hp(UL,PO+2,10.4),hp(UL,PO+2,11.7));strip('pave2',hp(UL,0,11.7),hp(UL,PO+2,11.7));strip('redled',hp(UL,PO+2.1,10.6),hp(UL,PO+2.1,10.95));strip('glass',hp(UL,PO+1.7,11.7),hp(UL,PO+1.7,12.8));strip('conc',hp(UL,0,.12),hp(UL,PO,.12));strip('dark',hp(UL,2,5.4),hp(UL,PO-.6,5.4));strip('warmled',hp(UL,PO-1.4,10.3),hp(UL,PO-1.9,10.3));strip('warmled',hp(UL,6,10.3),hp(UL,5.5,10.3));strip('warmled',hp(UL,PO-1.4,5.3),hp(UL,PO-1.8,5.3))
for i in range(40):
    a_,b_=hp(UL[i:i+2],1.2,.12);panes(a_,b_,10.2,np.array([(1,.55,.24),(1,.6,.3),(.9,.1,.08),(1,.52,.22)][R.integers(4)])*R.uniform(.5,1),3,4,0)
for u in np.linspace(-Lh+4,Lh-2,49): a_=hp(np.array([u]),PO,0)[0];beam('dark',a_,a_+[0,0,10.4],.16,.3)
strip('glass',hp(UL,PO,0),hp(UL,PO,10.4))
for s in(0,-1): a_,b_=hp(np.array([UL[s]]),0,0)[0],hp(np.array([UL[s]]),PO,0)[0];quads('glass',[[a_,b_,b_+[0,0,10.4],a_+[0,0,10.4]]])
for u in np.arange(-Lh+9,Lh-6,9.3): a_=hp(np.array([u]),PO-1.2,0)[0];palm(a_[0],a_[1],5.5,False,z=11.7)
# grand entrance: a red folded wing floating over the driveway
ex=RC[0];yb,yf=-30.,-71.;W=23
top8=[(ex-W,yb,12.2),(ex+W,yb,12.2),(ex+W+5,yf,13.6),(ex-W-5,yf,13.6)];mid8=[(ex-W,yb,10.6),(ex+W,yb,10.6),(ex+W+3,yf+1.5,9.6),(ex-W-3,yf+1.5,9.6)];prism('redm',[*mid8,*top8])
def under(a_,b_): return
for k in range(7): 
    x=ex-W+3+k*(2*W-6)/6;quads('warmled',[[(x-.22,yb-3,10.42),(x+.22,yb-3,10.42),(x+.22+(x-ex)*.1,yf+4,9.56),(x-.22+(x-ex)*.1,yf+4,9.56)]])
fq=np.array([[ex-W-3,yf+1.4,9.6],[ex+W+3,yf+1.4,9.6],[ex+W+5,yf-.1,13.6],[ex-W-5,yf-.1,13.6]]);beam('redled',fq[0]+[0,-.15,0],fq[1]+[0,-.15,0],.35,.35);beam('redled',fq[3]+[0,-.15,0],fq[2]+[0,-.15,0],.35,.35)
text('PLAY. STAY. BELONG.','wsign',(ex-6.5,yf+.45,11.6),2.7,-pi/2,.25,space=1.1,tilt=-.36)
for sx in(-1,1):
    for yy in(yb-6,yf+9): beam('redm',(ex+sx*(W-1),yy,0),(ex+sx*(W+4),yy-3,10.4),1.5,1.9,up=(1,0,0));beam('redm',(ex+sx*(W-1),yy,0),(ex+sx*(W-7),yy+2,10.4),1.1,1.5,up=(1,0,0));beam('redled',(ex+sx*(W-1)-sx*.0,yy-1.0,.2),(ex+sx*(W+4),yy-4.05,10.2),.2,.15,up=(1,0,0))
for x in(-14,0,14): lamp(ex+x,yb-14,9,1500,WARM,1);lamp(ex+x,yf+12,8.8,1500,WARM,1)
rect('road',ex-30,-62,ex+30,-50,.048);rect('line',ex-26,-49.9,ex+26,-49.7,.06)
# globe fountain in the drop-off circle
strip('light',circ(10.5,0),circ(10.5,1.1));strip('light',circ(10.5,1.1),circ(9.8,1.1));poly('water',circ(9.8,0)[:-1,:2],.95);strip('redled',circ(9.75,.98),circ(9.6,.98));k=np.sqrt(R.uniform(.36,.86,420))*19;w=R.uniform(0,6.28,420);shrubs(np.c_[RC[0]+np.cos(w)*k,RC[1]+np.sin(w)*k,np.zeros(420)],.8);poly('soil',circ(19.5,0)[:-1,:2],.08)
GR=5.4;GZ=7.4;gp3=[]
for lon in np.linspace(0,pi,8)[:-1]: q=np.linspace(0,2*pi,49);gp3.append(np.c_[RC[0]+GR*np.sin(q)*math.cos(lon),RC[1]+GR*np.sin(q)*math.sin(lon),GZ+GR*np.cos(q)])
for lat in(-1.0,-.55,-.1,.35,.8): q=np.linspace(0,2*pi,49);gp3.append(np.c_[RC[0]+GR*math.cos(lat)*np.cos(q),RC[1]+GR*math.cos(lat)*np.sin(q),np.full(49,GZ+GR*math.sin(lat))])
for tl in(.5,2.1): q=np.linspace(0,2*pi,65);v=np.c_[np.cos(q),np.sin(q)*math.cos(1.05),np.sin(q)*math.sin(1.05)]*(GR+1.3);gp3.append(np.c_[RC[0]+v[:,0]*math.cos(tl)-v[:,1]*math.sin(tl),RC[1]+v[:,0]*math.sin(tl)+v[:,1]*math.cos(tl),GZ+v[:,2]])
for i,g3 in enumerate(gp3):
    V,T=B.tube(list(g3),.13 if i<12 else .24,6,False);B.obj('g',B.mesh_from('g',V,T,smooth=60),MT['redled' if i>=12 or i%3==0 else 'redm'])
V,T=B.sphere((RC[0],RC[1],GZ),(3.3,3.3,3.3),32,20);B.obj('gs',B.mesh_from('gs',V,T,smooth=80),MT['redsoft']);beam('dark',(RC[0],RC[1],0),(RC[0],RC[1],3),2.4)
for i in range(6): lamp(RC[0]+math.cos(i)*8,RC[1]+math.sin(i)*8,1.6,500,(1,.12,.1),.4)
for i in range(4): w=pi/4+i*pi/2;palm(RC[0]+math.cos(w)*15.5,RC[1]+math.sin(w)*15.5,9)
# monument sign at the entry drive, turned toward arriving cars
mx,my=RC[0]+40,-126.;mf=math.atan2(-1,-.72);t=np.array([-math.sin(mf),math.cos(mf),0]);o=np.array([math.cos(mf),math.sin(mf),0]);C=np.array([mx,my,0])
bed(mx,my,17,9,0);b8=lambda w,d0,d1,z:[C-t*w-o*d0+[0,0,z],C+t*w-o*d0+[0,0,z],C+t*w+o*d1+[0,0,z],C-t*w+o*d1+[0,0,z]]
prism('light',b8(14,2.4,2.4,.4)+b8(14,2.4,2.4,1.6));prism('dark',b8(13,1.9,1.9,1.6)+b8(10.8,1.1,1.0,14.2));beam('redled',C-t*13+o*2+[0,0,1.8],C+t*13+o*2+[0,0,1.8],.28,.28)
for z,s_,sz,m_,ft,sp in((12.1,'ELEMENTAL',2.35,'wsign','Poppins-Bold.ttf',1.3),(7.8,'ESPN',6.7,'redsign','Poppins-Bold.ttf',1),(3.7,'SPORTS RESORT',2.35,'wsign','Poppins-Bold.ttf',1.05)): text(s_,m_,C+o*(1.95-.9*(z-1.6)/12.6+.12)+[0,0,z],sz,mf,.25,ft,space=sp,tilt=.07)
# forecourt beds, lamps, flags
for x,y,rx,ry,n_ in((HX-64,-112,15,8,3),(HX-64,-72,13,7,3),(RC[0]+52,-76,9,9,2),(RC[0]-20,-128,10,3.4,2),(-176,-104,13,8,3),(-190,-46,8,5,2)): bed(x,y,rx,ry,n_,11)
for x,y in((HX-84,-92),(HX-46,-92),(HX-44,-130),(RC[0]+38,-96),(-176,-88),(-196,-62),(RC[0]-34,-52),(RC[0]+36,-52),(RC[0]+14,-132),(-156,-56),(-140,-56)): slamp(x,y,7,1100)
for i,(x,y) in enumerate(((RC[0]-14,-136),(RC[0]-38,-70),(RC[0]+38,-68),(-182,-70),(-160,-40),(-160,-72),(-142,-40))): beam('dark',(x,y,0),(x,y,9),.16);panel(f'b{i%8}',(x+.15,y),(x+2.6,y),2.9,8.6);panel(f'b{i%8}',(x+2.6,y+.03),(x+.15,y+.03),2.9,8.6)
# sky bridge: hotel level two to the stadium concourse
g=GATE[1];e1=at(-2.62,55.4,6.7)[0];s1=np.array([x1+13.5,yE+7,13.]);
br=[s1+(e1+[0,0,1.2]-s1)*f+np.array([0,-6*math.sin(f*pi),2.2*math.sin(f*pi)]) for f in np.linspace(0,1,25)]
for i in range(24):
    p,q=br[i],br[i+1];d=(q-p)/np.linalg.norm(q-p);s=np.cross(d,(0,0,1));s/=np.linalg.norm(s);z=np.array([0,0,1.])
    quads('conc',[[p-s*3,p+s*3,q+s*3,q-s*3]]);quads('dark',[[p-s*3-z*.8,p+s*3-z*.8,q+s*3-z*.8,q-s*3-z*.8]]);quads('dark',[[p-s*3+z*4.4,p+s*3+z*4.4,q+s*3+z*4.4,q-s*3+z*4.4]]);quads('warmled',[[p-s*.3+z*4.3,p+s*.3+z*4.3,q+s*.3+z*4.3,q-s*.3+z*4.3]])
    for sg in(-1,1): quads('glass',[[p+s*3*sg,q+s*3*sg,q+s*3*sg+z*4.4,p+s*3*sg+z*4.4]]);beam('redled',p+s*3.1*sg+z*4.5,q+s*3.1*sg+z*4.5,.25,.25);beam('redled',p+s*3.1*sg-z*.5,q+s*3.1*sg-z*.5,.25,.25);beam('dark',p+s*3*sg,(p+q)/2+s*3*sg+z*4.4,.18);beam('dark',(p+q)/2+s*3*sg+z*4.4,q+s*3*sg,.18)
    if i in(6,12,18): beam('redm',(p[0]-1.8,p[1],0),p-z*.8,.9);beam('redm',(p[0]+1.8,p[1],0),p-z*.8,.9)
# basketball courts behind the hotel
for i in range(3):
    x=HX-38+i*36;flat('court',x,58,.06,32,19)
    for s in(-1,1): beam('dark',(x+s*14.6,58,0),(x+s*14.6,58,3.2),.2);box('white',x+s*13.6,58,2.9,.08,1.8,1.05);area((x+s*8,72,11),(x,58,0),1500,1)
# people and cars
def crowd(P,sc_=1.12,face=None):
    P=np.asarray(P,float);n=len(P);c=pal[R.integers(0,len(pal),n)]*R.uniform(.7,1.1,(n,1));B.people('pp',P,c,MT['col'],[('stand',.9),('cheer',.1)] if 0 else [('stand',1)],face=face,scale=sc_)
def clear(P):   # keep people off roads and out of planters and the fountain
    x,y=P[:,0],P[:,1];r=np.hypot(x-RC[0],y-RC[1]);ok=(np.abs(y-BY)>10)&(r>32.5)&~((np.abs(x-RC[0])<9.5)&(y<RC[1]));
    for bx,by,rx,ry in((HX-64,-112,15,8),(HX-64,-72,13,7),(RC[0]+52,-76,9,9),(RC[0]-20,-128,10,3.4),(-176,-104,13,8),(-190,-46,8,5),(mx,my,17,9)): ok&=((x-bx)/(rx+1))**2+((y-by)/(ry+1))**2>1
    for t in even(26,.5): q=ring(np.array([t]),75)[0];ok&=np.hypot(x-q[0],y-q[1])>5.4
    return P[ok]
P=[]
for g,k in((GATE[0],520),(GATE[1],420)): q=ring(np.array([g]),66)[0];P.append(np.c_[R.normal(q[0],17,k),R.normal(q[1]-(6 if g==GATE[0] else 3),10,k)])
P.append(np.c_[R.uniform(gp[0]-13,gp[0]+13,330),R.uniform(BY+17,gp[1]-4,330)]);w=R.uniform(-pi,pi,700);P.append(ring(w,0)*0+np.stack([ring(np.array([a_]),b_)[0] for a_,b_ in zip(w,R.uniform(65,90,700))]))
P.append(np.c_[R.uniform(-172,-122,130),R.uniform(-72,-40,130)]);P.append(np.c_[R.uniform(HX-85,-160,230),R.uniform(-134,-28,230)]);P.append(np.c_[R.uniform(ex-24,ex+24,60),R.uniform(-48,-33,60)]);P.append(np.c_[R.uniform(-330,120,90),R.uniform(BY+10,BY+14.5,90)])
P=clear(np.concatenate(P));rr=np.hypot((P[:,0])/1,(P[:,1]));P=P[~((np.abs(P[:,0])<118)&(np.abs(P[:,1])<92)&(((np.abs(P[:,0])/(A0+62))**NN+(np.abs(P[:,1])/(B0+62))**NN)<1))];crowd(np.c_[P,np.full(len(P),.05)])
if CROWD: crowd(np.concatenate(CROWD),1.1)
if not DUSK:
    crowd(np.concatenate([np.asarray(p,float).reshape(-1,3) for p in PLAY]),1.12);k=520;P=np.c_[R.uniform(124,290,k),R.uniform(-13,13,k)];P=np.r_[P,np.c_[R.normal(130,7,240),R.uniform(-36,36,240)],np.c_[R.uniform(112,230,260),R.uniform(-132,-60,260)]];ok=P[:,0]>123.6
    for cx,cy,w_,h_ in((142,-121,34,20),(177,-121,34,20),(186,-88,42,28),(145,-104.5,44,3.4)): ok&=~((np.abs(P[:,0]-cx)<w_/2)&(np.abs(P[:,1]-cy)<h_/2))
    crowd(np.c_[P[ok],np.full(ok.sum(),.05)],1.12)
fl=ring(np.zeros(1),0);crowd(np.c_[R.uniform(-42,42,22),R.uniform(-20,20,22),np.full(22,.1)],1.25)
CAR=[B.make_car(0),B.make_car(1)]
def car(x,y,r,c,v=0):
    for m in CAR[v]: o=B.obj('c',m);o.matrix_world=Matrix.Translation((x,y,.06))@Matrix.Rotation(r,4,'Z');o.color=(*c,1)
    f=np.array([math.cos(r),math.sin(r)]);s=np.array([-f[1],f[0]])
    for k in(-.62,.62): h=np.array([x,y])+f*2.2+s*k;box('wled',*h,.68,.12,.42,.16,r);h=np.array([x,y])-f*2.24+s*k;box('redled',*h,.8,.1,.4,.14,r)
cc=[(.03,.035,.04),(.5,.5,.52),(.35,.02,.03),(.04,.08,.2),(.75,.75,.75),(.12,.12,.13)]
for i,(x,d) in enumerate(((-352,1),(-318,-1),(-226,1),(-196,-1),(-150,1),(-92,-1),(-30,1),(22,-1),*(((96,1),(128,-1),(170,1)) if DUSK else ((44,1),(58,-1))),(-400,1))): car(x,BY-(2.4 if d>0 else -2.4)*(1 if i%3 else 2.8),0 if d>0 else pi,cc[i%6],i%2)
car(RC[0]+4,-118,pi/2,cc[4],1)
for w,i in((.35,0),(2.4,2)): car(RC[0]+math.cos(w)*25.5,RC[1]+math.sin(w)*25.5,w+pi/2,cc[i],i%2)
if not DUSK:
    for x,y,r in PX:
        for m in CAR[R.integers(2)]: pass
        v=R.integers(2);c_=[(.03,.035,.04),(.45,.45,.47),(.28,.015,.02),(.03,.06,.16),(.7,.7,.7),(.1,.1,.11),(.02,.02,.022)][R.integers(7)];r+=pi*(R.random()<.3)
        for m in CAR[v]: o=B.obj('c',m);o.matrix_world=Matrix.Translation((x,y,.04))@Matrix.Rotation(r,4,'Z');o.color=(*c_,1)
car(ex-12,-56,0,cc[5],1);car(ex+10,-56,0,cc[1])
if not DUSK:
    nt=MT['pave'].node_tree;L=nt.links;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=B.nd(nt,'ShaderNodeTexCoord');bk_=B.nd(nt,'ShaderNodeTexBrick');bk_.inputs['Scale'].default_value=1;bk_.inputs['Brick Width'].default_value=1.2;bk_.inputs['Row Height'].default_value=.6;bk_.inputs['Mortar Size'].default_value=.018;bk_.inputs['Color1'].default_value=(.25,.235,.22,1);bk_.inputs['Color2'].default_value=(.185,.175,.168,1);bk_.inputs['Mortar'].default_value=(.07,.065,.06,1);L.new(tc.outputs['Object'],bk_.inputs['Vector']);no=B.nd(nt,'ShaderNodeTexNoise');no.inputs['Scale'].default_value=.08;no.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],no.inputs['Vector']);mx=B.nd(nt,'ShaderNodeMix',data_type='RGBA');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.55;L.new(bk_.outputs[0],mx.inputs[6]);L.new(no.outputs['Color'],mx.inputs[7]);L.new(bk_.outputs[0],b.inputs['Base Color']);mr=B.nd(nt,'ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.65;mr.inputs[3].default_value=.24;mr.inputs[4].default_value=.62;L.new(no.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],b.inputs['Roughness']);bu=B.nd(nt,'ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.01;L.new(bk_.outputs['Fac'],bu.inputs['Height']);bu.invert=True;L.new(bu.outputs[0],b.inputs['Normal'])
    nt=MT['road'].node_tree;B.noise_mix(nt,next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'),(.016,.017,.019),(.034,.035,.038),.25,8,.1,30)
# ── build meshes ──
for m,L in Q.items():
    V=np.concatenate(L).reshape(-1,3);C=np.concatenate(QC[m]);n=len(V)//4;i=np.arange(n)[:,None]*4;T=np.concatenate([i+[0,1,2],i+[0,2,3]],1).reshape(-1,3)
    B.obj('m_'+m,B.mesh_from('m_'+m,V,T,smooth=0,fcol=np.repeat(C,2,0) if m in('glow','glowhi','col') else None,weld=False),MT[m])
# ── sky ──
H,Wd=1024,2048;v=(np.arange(H)+.5)/H;el=(v-.5)*pi;ph=(.5-(np.arange(Wd)+.5)/Wd)*2*pi;E,PH=np.meshgrid(np.sin(el),ph,indexing='ij')
def ramp(x,s): xs=[a for a,_ in s];return np.stack([np.interp(x,xs,[c[k] for _,c in s]) for k in range(3)],-1)
nz=sum(cv2.resize(R.random((2**k*2,2**k*5)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC)*.55**k for k in range(1,7));nz=(nz-nz.mean())/nz.std()
if DUSK:
    az=np.clip(np.cos(PH-math.radians(108))*.5+.5,0,1)**2.2
    hot=ramp(E,[(0,(1.15,.42,.10)),(.05,(1.0,.33,.13)),(.13,(.62,.21,.24)),(.26,(.20,.13,.33)),(.5,(.045,.075,.26)),(1,(.015,.03,.12))]);cool=ramp(E,[(0,(.30,.15,.24)),(.07,(.17,.12,.29)),(.2,(.07,.09,.28)),(.5,(.03,.055,.21)),(1,(.012,.025,.11))])
    sky=hot*az[...,None]+cool*(1-az[...,None]);st=cv2.resize(nz,None,fx=1,fy=1);cl=np.clip((nz-.35)*.8,0,1)*np.clip(E*9,0,1)*np.clip(1.25-E*1.7,0,1);cc_=ramp(E,[(0,(1.1,.34,.12)),(.12,(.62,.17,.17)),(.3,(.17,.09,.19)),(1,(.05,.05,.13))])*(.35+.9*az[...,None]);sky=sky*(1-.62*cl[...,None])+cc_*.62*cl[...,None];K=.5
else:
    az=np.clip(np.cos(PH-math.radians(172))*.5+.5,0,1)**3.2
    hot=ramp(E,[(0,(.30,.125,.070)),(.018,(.20,.092,.082)),(.045,(.105,.068,.112)),(.10,(.055,.055,.125)),(.22,(.032,.043,.125)),(.5,(.016,.026,.095)),(1,(.008,.014,.05))]);cool=ramp(E,[(0,(.085,.062,.105)),(.07,(.05,.052,.12)),(.2,(.028,.038,.115)),(.5,(.014,.023,.082)),(1,(.007,.012,.045))])
    sky=hot*az[...,None]+cool*(1-az[...,None]);cl=np.clip((nz-.1)*.75,0,1)*np.clip(E*16,0,1)*np.clip(1.2-E*1.5,0,1);cc_=ramp(E,[(0,(.36,.13,.08)),(.05,(.20,.085,.095)),(.15,(.07,.06,.105)),(1,(.03,.035,.075))])*(.45+.9*az[...,None]);sky=sky*(1-.6*cl[...,None])+cc_*.6*cl[...,None]
    s=R.random((H,Wd))>.9997;sky[s&(E>.2)]+=R.uniform(.05,.35,(int((s&(E>.2)).sum()),1));K=1.9
sky[E<0]=np.array([.012,.013,.018]);im=bpy.data.images.new('sky',Wd,H,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(np.dstack([sky,np.ones((H,Wd))]).astype(np.float32).ravel())
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');e=B.nd(nt,'ShaderNodeTexEnvironment');e.image=im;nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=K
l=bpy.data.lights.new('sun','SUN');l.energy=.5 if DUSK else .1;l.angle=.6;l.color=(1,.5,.35) if DUSK else (.5,.62,1);o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o);o.rotation_euler=Vector((-120,-60,70) if DUSK else (60,-90,120)).to_track_quat('Z','Y').to_euler()
k=1500;rr=(900 if DUSK else 1500)+R.random(k)**1.5*6500;w_=R.uniform(0,6.28,k);cl_=np.array([(1,.6,.28),(1,.8,.55),(1,.5,.2),(.8,.9,1)])[R.integers(0,4,k)]*R.uniform(.3,1.6,(k,1));q=np.c_[np.cos(w_)*rr,np.sin(w_)*rr,np.full(k,4.)];sz=(rr*(.0011 if DUSK else .0007))[:,None];tx_=np.c_[-np.sin(w_),np.cos(w_),np.zeros(k)]*sz;uz=np.c_[np.zeros((k,2)),np.ones(k)]*sz
me=B.mesh_from('town',np.stack([q-tx_-uz,q+tx_-uz,q+tx_+uz,q-tx_+uz],1).reshape(-1,3),np.concatenate([np.arange(k)[:,None]*4+[0,1,2],np.arange(k)[:,None]*4+[0,2,3]],1).reshape(-1,3),fcol=np.repeat(cl_,2,0),smooth=0,weld=False);B.obj('town',me,MT['glow'])
# ── camera ──
CAM={'hotel':((-338,-208,23),(-236.5,-46,36),71),'stadium':((326,-176,86),(43,-31,13),49),'plan':((-110,-60,620),(-110,-59,0),50)}[VIEW]
if len(sys.argv)>5: CAM=eval(sys.argv[5])
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=CAM[0];co.rotation_euler=(Vector(CAM[0])-Vector(CAM[1])).to_track_quat('Z','Y').to_euler();cam.sensor_fit='HORIZONTAL';cam.angle=math.radians(CAM[2]);cam.clip_end=20000
sc.render.resolution_x=WID;sc.render.resolution_y=round(WID*.62);sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=SMP;c.use_adaptive_sampling=True;c.adaptive_threshold=.04 if DUSK else .05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.time_limit=0 if DUSK else 545;c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10 if DUSK else 8;c.light_sampling_threshold=.01 if DUSK else .03;c.sample_clamp_indirect=4;c.sample_clamp_direct=0;c.caustics_reflective=c.caustics_refractive=False
if os.environ.get('BOX'):   # BOX=x0,y0,x1,y1 (0 to 1, from the top left) renders just that part
    x0,y0,x1,y1=map(float,os.environ['BOX'].split(','));sc.render.use_border=True;sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=x0,x1,1-y1,1-y0
sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.6 if DUSK else .85
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception:pass
sc.view_layers[0].cycles.use_denoising=True;c.denoising_input_passes='RGB_ALBEDO_NORMAL'
sc.view_layers[0].use_pass_z=True;print('built',round(time.time()-t0),'s, lights',len(LN),'faces',sum(len(m.polygons) for m in bpy.data.meshes),flush=True);sc.render.filepath=OUT;sc.render.image_settings.file_format='PNG';tr=time.time();bpy.ops.render.render(write_still=True);print('render only',round(time.time()-tr),'s',flush=True);im_=bpy.data.images['Render Result'];f=sc.render.image_settings
try:f.media_type='MULTI_LAYER_IMAGE'
except Exception:pass
f.file_format='OPEN_EXR_MULTILAYER';f.color_depth='32';im_.save_render(OUT.replace('.png','.exr'),scene=sc);print('done',round(time.time()-t0),'s',flush=True)
