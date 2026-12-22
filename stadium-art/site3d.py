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
mat('redm',(.42,.012,.02),.35,.25);mat('redled',(.3,0,0),.5,em=RED,es=3.1);mat('redsign',(.35,0,0),.5,em=(1,.008,.012),es=1.9);mat('wsign',(.8,.8,.8),.5,em=(1,.96,.92),es=2.6);mat('redsoft',(.3,0,0),.5,em=RED,es=1.3);mat('wled',(.8,.8,.8),.5,em=(1,.93,.84),es=6);mat('warmled',(.8,.7,.6),.5,em=WARM,es=5)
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
# ══ STADIUM ══
A0,B0,NN=64.,40.,2.7
def ring(th,off):
    c,s=np.cos(th),np.sin(th);return np.stack([(A0+off)*np.sign(c)*np.abs(c)**(2/NN),(B0+off)*np.sign(s)*np.abs(s)**(2/NN)],-1)
# even spacing along the outer wall
_t=np.linspace(-pi,pi,7201);_p=ring(_t,50);_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))];PER=_s[-1]
def even(n,off=0): return np.interp((np.arange(n)+off)/n*PER,_s,_t)
def at(th,off,z): p=ring(np.atleast_1d(th),off);return np.c_[p,np.broadcast_to(z,len(p))]
OPEN=.50   # half-width (radians) of the open east end
N=240;TH=np.r_[even(N),pi];roofz=lambda t:43+5.5*np.cos(2*t+.15)*-1+2.5*np.cos(t-2.2)      # saddle roof, high on the long sides
flat('field',0,0,.06,132,76);wall=at(TH,1.6,0);strip('redm',wall,at(TH,1.6,1.3));strip('redled',at(TH,1.55,1.3),at(TH,1.55,1.5));strip('road',at(TH,-12,.03),at(TH,1.7,.03))
seats=[]
def bowl(rows,off0,doff,z0,dz,curve,mask,col):
    for i in range(rows):
        o,z=off0+i*doff,z0+i*dz+curve*i*i;o2,z2=o+doff,z0+(i+1)*dz+curve*(i+1)**2;T=TH[mask(TH)]
        for seg in np.split(T,np.where(np.diff(T)>.2)[0]+1):
            if len(seg)>1: strip(col,at(seg,o,z),at(seg,o2,z));strip('dark',at(seg,o2,z),at(seg,o2,z2))
        q=ring(np.linspace(-pi,pi,3600),o+.35);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];n=int(L[-1]/.52);tt=np.interp(np.arange(n)/n*L[-1],L,np.linspace(-pi,pi,3600))
        ok=mask(tt);ais=np.abs(((np.interp(tt,_t,_s)/PER*44)%1)-.5)>.035;tt=tt[ok&ais];seats.append(at(tt,o+.35,z))
bowl(30,2.4,.84,1.5,.36,.0045,lambda t:np.abs(t)<9,'redm')
up=lambda t:np.abs(t)>OPEN
bowl(28,23.5,.8,22.6,.5,.0035,up,'redm')
S=np.concatenate(seats);print('SEATS (standing room and suites extra):',len(S),flush=True)
# two levels of suites under the upper deck, each one a lit room
sth=even(170);sth=np.sort(sth[up(sth)]);
for lv,z in enumerate((14.0,18.1)):
    for a,b in zip(sth[:-1],sth[1:]):
        if b-a>.2: continue
        w=WARM if R.random()<.8 else (1,.8,.62);k=R.uniform(.35,1.15);pa,pb=at(a+.004,28.4,z)[0],at(b-.004,28.4,z)[0]
        quads('glow',[[pa,pb,pb+[0,0,3.3],pa+[0,0,3.3]]],np.array(w)*k)
        if R.random()<.45: qa,qb=pa*.7+pb*.3,pa*.35+pb*.65;f=np.array([pa[0],pa[1],0]);f=-f/np.linalg.norm(f)*.15;quads('glowhi',[[qa+f+[0,0,1.5],qb+f+[0,0,1.5],qb+f+[0,0,2.7],qa+f+[0,0,2.7]]],[(1,.12,.12),(.35,.6,1),(.9,.9,1)][R.integers(3)])
    seg=TH[up(TH)]
    for sg in np.split(seg,np.where(np.diff(seg)>.2)[0]+1): strip('white',at(sg,25.6,z-.35),at(sg,29,z-.35));strip('white',at(sg,25.6,z-.35),at(sg,25.6,z+.15));strip('glass',at(sg,25.7,z+.15),at(sg,25.7,z+1.1))
    n=300;tt=np.linspace(-pi,pi,n);tt=tt[up(tt)];seats.append(at(tt,26.6,z-.3)[R.random(len(tt))<.8])
for sg in np.split(TH[up(TH)],np.where(np.diff(TH[up(TH)])>.2)[0]+1):
    strip('white',at(sg,23.2,22.3),at(sg,29,22));strip('dark',at(sg,23.2,22.3),at(sg,23.2,23.6));strip('board' if 0 else 'redled',at(sg,23.1,22.7),at(sg,23.1,23.3));strip('dark',at(sg,25.4,12.8),at(sg,46,12.8))
    # canopy: thin, curved, with a white light ring inside and red light outside
    zi,zo=roofz(sg)-3.4,roofz(sg);I0,O0=at(sg,31,zi),at(sg,59,zo);strip('dark',I0,O0);strip('light',at(sg,31,zi+.9),at(sg,59,zo+1.6));strip('dark',at(sg,59,zo),at(sg,59,zo+1.6))
    strip('wled',at(sg,30.9,zi-.05),at(sg,30.9,zi+.85));strip('redled',at(sg,59.15,zo+.1),at(sg,59.15,zo+1.5));strip('redled',at(sg,57.2,zo-.12),at(sg,58.2,zo-.1));strip('redsoft',at(sg,44,(zi+zo)/2-.1),at(sg,45,(zi+zo)/2-.1))
    for k in range(0,len(sg)-1,3): beam('char',at(sg[k],32,zi[k]-.25)[0],at(sg[k],58.4,zo[k]-.35)[0],.35,.8)
    strip('dark',at(sg,48,30),at(sg,48,zi+1.5))
    tt=np.linspace(sg[0],sg[-1],int(len(sg)*3));lo=at(tt,48.2,32.6);hi=at(tt,48.2,roofz(tt)-2.6);dd=ring(tt+.004,48.2)-ring(tt-.004,48.2);dd=np.c_[dd/np.linalg.norm(dd,axis=1)[:,None]*.5,np.zeros(len(tt))];f=.35+.65*(.5+.5*np.sin(np.arange(len(tt))*.23));quads('glow',np.stack([lo-dd,lo+dd,hi+dd,hi-dd],1),np.c_[f*.95,f*.05,f*.055])
# concourses: open decks with warm ceilings
for z,o1 in((.25,55),(8.6,54),(16.4,53.4),(24.2,52.8),(31.6,52)):
    seg=TH if z<9 else TH[up(TH)]
    for sg in np.split(seg,np.where(np.diff(seg)>.2)[0]+1):
        strip('conc',at(sg,42 if z>1 else 24,z),at(sg,o1,z));strip('white',at(sg,42,z-.6),at(sg,o1,z-.6));strip('dark',at(sg,o1,z-.6),at(sg,o1,z));strip('glass',at(sg,o1-.1,z),at(sg,o1-.1,z+1.15))
        if z>1: strip('warmled',at(sg,50.3,z-.66),at(sg,50.9,z-.66));strip('warmled',at(sg,46,z-.66),at(sg,46.4,z-.66));strip('redled',at(sg,o1+.06,z-.5),at(sg,o1+.06,z-.22))
cth=even(150)
for z,h in((.3,7.7),(8.7,7),(16.5,7),(24.3,6.6)):   # shopfronts and bars at the back of each deck
    for a,b in zip(cth,np.r_[cth[1:],cth[0]+2*pi]):
        if b-a>.2 or (z>9 and not(up(np.array([a]))[0] and up(np.array([b]))[0])): continue
        pa,pb=at(a,42.6,z)[0],at(b,42.6,z)[0];w=np.array([WARM,(1,.62,.32),(1,.1,.08),(1,.55,.24)][R.integers(4)])*R.uniform(.12,.55);panes(pa,pb,h*.72,w);quads('dark',[[pa+[0,0,h*.72],pb+[0,0,h*.72],pb+[0,0,h],pa+[0,0,h]]])
# lower wall at the open end, then leaning fins that carry the roof
GATE=[math.radians(-63),math.radians(-122),math.radians(152)]   # southeast gate, resort gate (faces the hotel), northwest gate
def near(t,g,w): return abs((t-g+pi)%(2*pi)-pi)<w
fth=np.sort(even(92))
for i,t in enumerate(fth):
    if not up(np.array([t]))[0]: continue
    d=(.055 if i%2 else -.055);z=float(roofz(t));low=any(near(t,g,.17) for g in GATE);z0=15.5 if low else .1
    a,b=at(t,57-(1.2 if low else 0),z0)[0],at(t+d,58.3,z)[0];nrm=(a+b)/2;nrm[2]=0;nrm/=np.linalg.norm(nrm);beam('redm' if i%2 else 'char',a,b,.9,1.5,up=nrm);beam('redled',a+nrm*.8,b+nrm*.8,.16,.12,up=nrm)
# LED ribbon: thousands of slats sweeping up and down around the building
rt=even(1150);rt=rt[up(rt)];rt=rt[np.abs(rt)>OPEN+.03]
mid=26.5+6.5*np.sin(2*rt+.7)+2.2*np.sin(5*rt);hh=5.2+2.6*np.sin(3*rt+1.1)
p0=at(rt,60.6,0);ds=.0035;tn=ring(rt+ds,60.6)-ring(rt-ds,60.6);tn/=np.linalg.norm(tn,axis=1)[:,None];tn=np.c_[tn,np.zeros(len(tn))]*.3
u=np.interp(rt,_t,_s);
for k in range(6):   # six stacked pixels per slat, a moving wave pattern
    z0=mid-hh+2*hh*k/6;z1=mid-hh+2*hh*(k+.86)/6;v=np.clip(.5+.5*np.sin(u*.09+k*.8)+.35*np.sin(u*.31-k*1.3),0.05,1.2);c=np.stack([v*1.0,v*.045+np.clip(v-.95,0,1)*2.2,v*.05+np.clip(v-.95,0,1)*2],1)
    a=p0.copy();b=p0.copy();a[:,2]=z0;b[:,2]=z1;quads('glow',np.stack([a-tn,a+tn,b+tn,b-tn],1),c)
# gates: tall portals with the sign above
for gi,g in enumerate(GATE):
    p=ring(np.array([g]),58)[0];n=ring(np.array([g+.01]),58)[0]-ring(np.array([g-.01]),58)[0];t=np.array([*n,0])/np.linalg.norm(n);o=np.array([t[1],-t[0],0]);C=np.array([*p,0]);face=math.atan2(o[1],o[0])
    W2,H2=21,15
    for s in(-1,1): q=C+t*s*W2;prism('dark',[q-t*2-o*8,q+t*2-o*8,q+t*2+o*7,q-t*2+o*7,*[v+np.array([0,0,H2]) for v in(q-t*2-o*8,q+t*2-o*8,q+t*2+o*7,q-t*2+o*7)]]);beam('redled',q+o*7.1-t*s*1.9+[0,0,.2],q+o*7.1-t*s*1.9+[0,0,H2],.3,.2,up=o)
    q=[C-t*(W2+2)-o*8,C+t*(W2+2)-o*8,C+t*(W2+2)+o*9,C-t*(W2+2)+o*9];prism('dark',[*[v+np.array([0,0,H2]) for v in q],*[v+np.array([0,0,H2+3.6]) for v in q]]);beam('redled',C-t*(W2+2)+o*9.1+[0,0,H2+.25],C+t*(W2+2)+o*9.1+[0,0,H2+.25],.3,.3)
    for s in(-12,-4,4,12): quads('warmled',[[C+t*(s-2.6)+o*0+[0,0,H2-.05],C+t*(s+2.6)+[0,0,H2-.05],C+t*(s+2.6)+o*.7+[0,0,H2-.05],C+t*(s-2.6)+o*.7+[0,0,H2-.05]]])
    for s in np.arange(-18,18.1,4): beam('dark',C+t*s-o*3+[0,0,0],C+t*s-o*3+[0,0,H2],.25)
    panes(C-t*W2-o*3.4,C+t*W2-o*3.4,H2-1,np.array(WARM)*.9,14,4)
    text(['EAST GATE','RESORT GATE','NORTH GATE'][gi],'wsign',C+o*9.2+[0,0,H2+1.9],2.5,face,.2)
    if gi<2:   # big standing letters on the roof edge
        zz=float(roofz(g))+5.6;P=ring(np.array([g]),57)[0];C3=np.array([*P,0]);text('ESPN','redsign',C3+[0,0,zz+10],17.8,face,1.4,'Poppins-Bold.ttf');text('STADIUM','wsign',C3+[0,0,zz+.6],6.3,face,.8,'Poppins-Bold.ttf',space=1.12)
        for s in np.arange(-16,16.1,4): beam('char',C3+t*s-o*1.2+[0,0,zz-3],C3+t*s-o*1.2+[0,0,zz+13],.28);beam('char',C3+t*s-o*1.2+[0,0,zz+11],C3+t*s-o*9+[0,0,zz-2],.2)
        prism('dark',[*[C3+t*a_-o*b_+[0,0,zz-2.4] for a_,b_ in((-19,.9),(19,.9),(19,1.7),(-19,1.7))],*[C3+t*a_-o*b_+[0,0,zz+17] for a_,b_ in((-19,.9),(19,.9),(19,1.7),(-19,1.7))]])
        for q1,q2 in(((-19,-2.4),(19,-2.4)),((-19,17),(19,17)),((-19,-2.4),(-19,17)),((19,-2.4),(19,17))): beam('redled',C3+t*q1[0]-o*.8+[0,0,zz+q1[1]],C3+t*q2[0]-o*.8+[0,0,zz+q2[1]],.32,.32)
        for zq in(-1.6,4.2,13): beam('char',C3-t*17-o*1.1+[0,0,zz+zq],C3+t*17-o*1.1+[0,0,zz+zq],.3)
    lamp(*(C+o*6+[0,0,11]),3000,WARM,1.5)
# athlete banners between the fins
bi=0
for t in np.sort(even(30)):
    if up(np.array([t]))[0] and abs(t)>OPEN+.08 and not any(near(t,g,.24) for g in GATE): 
        c=ring(np.array([t]),61.2)[0];d=ring(np.array([t+.01]),61.2)[0]-ring(np.array([t-.01]),61.2)[0];d=d/np.linalg.norm(d)*3.1;z1=float(26.5+6.5*math.sin(2*t+.7)+2.2*math.sin(5*t)-(5.2+2.6*math.sin(3*t+1.1)))-1;h=min(14.4,z1-3)
        if h>8: panel(f'b{bi%8}',c-d*h/14.4,c+d*h/14.4,z1-h,z1);bi+=1
# video boards: one under the west roof, two framing the open end
box('dark',-(A0+33),0,25.6,1.2,50,16.4);panel('board',(-(A0+32.3),-24.2),(-(A0+32.3),24.2),26.2,41.4)
for s in(-1,1):
    x,y=ring(np.array([s*(OPEN+.02)]),44)[0];bx=np.array([x+3,y*.96]);d=np.array([-.35,-s*1.0]);d/=np.linalg.norm(d);q=np.array([-d[1],d[0]]);q=q if q[0]<0 else -q
    box('dark',bx[0],bx[1],0,5,9,46,math.atan2(d[1],d[0])+pi/2);
    for zz in(10,20,30,40): box('redled',bx[0],bx[1],zz,5.2,9.2,.35,math.atan2(d[1],d[0])+pi/2)
# crowd
SE=np.concatenate(seats);SE=SE[R.random(len(SE))<.93];n=len(SE);print('crowd',n)
# reuse real people near the camera is overkill at this scale: a small shaped body and head
bw=np.array([[-.23,-.16,0],[.23,-.16,0],[.23,.16,0],[-.23,.16,0],[-.2,-.12,.82],[.2,-.12,.82],[.2,.12,.82],[-.2,.12,.82]]);bh=np.array([[-.12,-.12,.86],[.12,-.12,.86],[.12,.12,.86],[-.12,.12,.86],[-.1,-.1,1.14],[.1,-.1,1.14],[.1,.1,1.14],[-.1,.1,1.14]])
ang=np.arctan2(SE[:,1],SE[:,0]);ca,sa=np.cos(ang)[:,None],np.sin(ang)[:,None];hs=R.uniform(.9,1.15,n)[:,None]
def inst(bp): x=-bp[:,1][None]*ca-bp[:,0][None]*sa;y=-bp[:,1][None]*sa+bp[:,0][None]*ca;return np.stack([x+SE[:,0:1],y+SE[:,1:2],bp[:,2][None]*hs+SE[:,2:3]],-1)[:,BF]
pal=np.array([[.62,.02,.03],[.62,.02,.03],[.75,.74,.72],[.03,.03,.035],[.05,.12,.42],[.75,.5,.06],[.35,.35,.37],[.7,.7,.7],[.5,.015,.03],[.08,.35,.2]]);cb=pal[R.integers(0,len(pal),n)]*R.uniform(.7,1.1,(n,1));ch=B.SKIN[R.integers(0,6,n)]*.9
for bp,cc in((bw,cb),(bh,ch)): quads('col',inst(bp).reshape(-1,4,3),np.repeat(cc,6,0))
for p,t in(((-58,-62,46),(10,20,0)),((-58,62,46),(10,-20,0)),((38,-66,46),(-10,20,0)),((38,66,46),(-10,-20,0))): area(p,t,52000,9)
area((-92,0,44),(20,0,0),30000,9)
for t in np.linspace(-pi,pi,15)[:-1]:
    if up(np.array([t]))[0]: q=ring(np.array([t]),33)[0];q2=ring(np.array([t]),46)[0];lamp(q[0]*.62,q[1]*.62,34,4200,(1,.96,.9),2,((q2[0],q2[1],28),1.7))
# ══ GROUND ══
flat('lawn',0,0,-.05,9000,9000);poly('pave',ring(np.linspace(-pi,pi,160)[:-1],92),.02);strip('pave2',at(TH,55,.04),at(TH,64,.04));strip('pave2',at(TH,84,.04),at(TH,87,.04))
def rect(m,x0,y0,x1,y1,z): quads(m,[[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]])
HX=-262.;RC=(HX+4,-92.)      # hotel center line, drop-off circle
rect('pave',HX-92,-138,-150,-22,.01);rect('pave',-172,-74,-120,-38,.015)
BY=-160;rect('road',-900,BY-9,900,BY+9,.03);rect('pave',-900,BY+9,900,BY+15,.02);rect('pave',-900,BY-15,900,BY-9,.02)
for y in(BY-.25,BY+.25): rect('line',-900,y-.09,900,y+.09,.05)
for x in np.arange(-890,890,9): rect('line',x,BY-4.6,x+3.6,BY-4.45,.05);rect('line',x,BY+4.45,x+3.6,BY+4.6,.05)
a=np.linspace(-pi,pi,97);circ=lambda r,z,c=RC:np.c_[c[0]+np.cos(a)*r,c[1]+np.sin(a)*r,np.full(97,z)]
strip('road',circ(20,.05),circ(31,.05));strip('conc',circ(31,.12),circ(31.5,.12));strip('conc',circ(19.5,.16),circ(20,.16));strip('redled',circ(19.3,.3),circ(19.45,.3))
rect('road',RC[0]-8,BY+8,RC[0]+8,RC[1]-26,.045);rect('line',RC[0]-.15,BY+16,RC[0]+.15,RC[1]-33,.06)
for y in(BY+18,): [rect('line',x,y,x+.9,y+3.4,.065) for x in np.arange(RC[0]-7.4,RC[0]+7.4,1.75)]
# stadium front walk: straight from the boulevard to the east gate, and from the hotel to the resort gate
g=GATE[0];gp=ring(np.array([g]),60)[0];walk=[(gp[0]-13,gp[1]),(gp[0]+13,gp[1]),(gp[0]+13,BY+12),(gp[0]-13,BY+12)];rect('pave',gp[0]-15,BY+12,gp[0]+15,gp[1]+6,.03)
for s in(-15,15): rect('redled',gp[0]+s-.12,BY+16,gp[0]+s+.12,gp[1]-14,.07)
for k in range(1,9): rect('pave2',gp[0]-14.6,BY+14+k*4.2,gp[0]+14.6,BY+14.8+k*4.2,.05)
for x in np.arange(gp[0]-12,gp[0]+12,1.8): rect('line',x,BY-8.6,x+.95,BY+8.6,.055)
# plants
leafs=[B.leafmat('pl%d'%i,(.05,.14,.02),(.19,.31,.05)) for i in range(4)];bark=mat('pbark',(.27,.2,.13),.85);PM=[B.make_palm(i,leafs[i],bark) for i in range(4)];tb=mat('bark',(.12,.075,.045),.9);TR=[B.make_tree(i,B.leafmat('lf%d'%i,(.03,.09,.016),(.1,.19,.035)),tb) for i in range(3)]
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
    bed(x,y,4.6,4.6,1,12)
for x in np.arange(-440,330,17):
    if abs(x-RC[0])>13 and abs(x-gp[0])>19 and not(RC[0]<x<RC[0]+75) and not(VIEW=='hotel' and x<-262): palm(x,BY+18.5,11,abs(x+120)<330)
    if VIEW!='hotel' or not -370<x<-160: palm(x+8,BY-18,11,False)
for y in np.arange(BY+24,gp[1]-14,11): [palm(gp[0]+s,y,11) for s in(-18.5,18.5)]
for x in(-166,-150,-134): [palm(x,y,10.5) for y in(-77,-35)]
for i in range(520):
    r=R.uniform(230,900);w=R.uniform(0,6.28);x,y=math.cos(w)*r-60,math.sin(w)*r
    if y<130 and (y>-185 or abs(y-BY)<30) and -420<x<250: continue
    if abs(y-BY)<26: continue
    o=B.obj('t',TR[R.integers(3)]);s=R.uniform(1.5,2.6);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@Matrix.Diagonal((s,s,s,1))
def slamp(x,y,h=7.5,e=900):
    e*=2.3 if not DUSK else 1.7
    beam('dark',(x,y,0),(x,y,h),.16);box('dark',x,y,h,1.5,.5,.16);box('wled',x,y,h-.06,1.3,.36,.06);lamp(x,y,h-.35,e,(1,.8,.56),.3)
for x in np.arange(-430,300,34): 
    if abs(x-RC[0])>12 and abs(x-gp[0])>17: slamp(x,BY+11)
for t in even(13): 
    if not any(near(t,g,.12) for g in GATE): slamp(*ring(np.array([t]),87)[0],8,1600)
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
g=GATE[1];e1=at(-2.62,55,10)[0];s1=np.array([x1+13.5,yE+7,13.]);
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
fl=ring(np.zeros(1),0);crowd(np.c_[R.uniform(-42,42,22),R.uniform(-20,20,22),np.full(22,.1)],1.25)
CAR=[B.make_car(0),B.make_car(1)]
def car(x,y,r,c,v=0):
    for m in CAR[v]: o=B.obj('c',m);o.matrix_world=Matrix.Translation((x,y,.06))@Matrix.Rotation(r,4,'Z');o.color=(*c,1)
    f=np.array([math.cos(r),math.sin(r)]);s=np.array([-f[1],f[0]])
    for k in(-.62,.62): h=np.array([x,y])+f*2.2+s*k;box('wled',*h,.68,.12,.42,.16,r);h=np.array([x,y])-f*2.24+s*k;box('redled',*h,.8,.1,.4,.14,r)
cc=[(.03,.035,.04),(.5,.5,.52),(.35,.02,.03),(.04,.08,.2),(.75,.75,.75),(.12,.12,.13)]
for i,(x,d) in enumerate(((-352,1),(-318,-1),(-226,1),(-196,-1),(-150,1),(-92,-1),(-30,1),(22,-1),(96,1),(128,-1),(170,1),(-400,1))): car(x,BY-(2.4 if d>0 else -2.4)*(1 if i%3 else 2.8),0 if d>0 else pi,cc[i%6],i%2)
car(RC[0]+4,-118,pi/2,cc[4],1)
for w,i in((.35,0),(2.4,2)): car(RC[0]+math.cos(w)*25.5,RC[1]+math.sin(w)*25.5,w+pi/2,cc[i],i%2)
car(ex-12,-56,0,cc[5],1);car(ex+10,-56,0,cc[1])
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
    sky=ramp(E,[(0,(.026,.02,.036)),(.06,(.022,.021,.048)),(.2,(.012,.017,.05)),(.6,(.006,.010,.036)),(1,(.004,.007,.026))]);cl=np.clip((nz-.5)*.7,0,1)*np.clip(E*7,0,1);sky+=cl[...,None]*np.array([.045,.02,.035])*np.clip(1-E*1.4,.1,1)[...,None]
    sky*=1.5;s=R.random((H,Wd))>.9996;sky[s&(E>.12)]+=R.uniform(.1,.7,(int((s&(E>.12)).sum()),1));K=1.0
sky[E<0]=np.array([.012,.013,.018]);im=bpy.data.images.new('sky',Wd,H,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(np.dstack([sky,np.ones((H,Wd))]).astype(np.float32).ravel())
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');e=B.nd(nt,'ShaderNodeTexEnvironment');e.image=im;nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=K
l=bpy.data.lights.new('sun','SUN');l.energy=.5 if DUSK else .1;l.angle=.6;l.color=(1,.5,.35) if DUSK else (.5,.62,1);o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o);o.rotation_euler=Vector((-120,-60,70) if DUSK else (60,-90,120)).to_track_quat('Z','Y').to_euler()
k=1500;rr=900+R.random(k)**1.5*6500;w_=R.uniform(0,6.28,k);cl_=np.array([(1,.6,.28),(1,.8,.55),(1,.5,.2),(.8,.9,1)])[R.integers(0,4,k)]*R.uniform(.3,1.6,(k,1));q=np.c_[np.cos(w_)*rr,np.sin(w_)*rr,np.full(k,4.)];sz=(rr*.0011)[:,None];tx_=np.c_[-np.sin(w_),np.cos(w_),np.zeros(k)]*sz;uz=np.c_[np.zeros((k,2)),np.ones(k)]*sz
me=B.mesh_from('town',np.stack([q-tx_-uz,q+tx_-uz,q+tx_+uz,q-tx_+uz],1).reshape(-1,3),np.concatenate([np.arange(k)[:,None]*4+[0,1,2],np.arange(k)[:,None]*4+[0,2,3]],1).reshape(-1,3),fcol=np.repeat(cl_,2,0),smooth=0,weld=False);B.obj('town',me,MT['glow'])
# ── camera ──
CAM={'hotel':((-338,-208,23),(-236.5,-46,36),71),'stadium':((224,-190,84),(-16,-18,15),48),'plan':((-110,-60,620),(-110,-59,0),50)}[VIEW]
if len(sys.argv)>5: CAM=eval(sys.argv[5])
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=CAM[0];co.rotation_euler=(Vector(CAM[0])-Vector(CAM[1])).to_track_quat('Z','Y').to_euler();cam.sensor_fit='HORIZONTAL';cam.angle=math.radians(CAM[2]);cam.clip_end=20000
sc.render.resolution_x=WID;sc.render.resolution_y=round(WID*.62);sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=SMP;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=4;c.sample_clamp_direct=0;c.caustics_reflective=c.caustics_refractive=False
sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.6 if DUSK else .85
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception:pass
sc.view_layers[0].cycles.use_denoising=True
print('built',round(time.time()-t0),'s, lights',len(LN),'faces',sum(len(m.polygons) for m in bpy.data.meshes),flush=True);sc.render.filepath=OUT;sc.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);print('done',round(time.time()-t0),'s',flush=True)
