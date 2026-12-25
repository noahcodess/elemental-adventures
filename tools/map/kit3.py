"""3D map kit for Blender. Plan coordinates are the ones from the sketch board: x right, y down. Height is z."""
import bpy, math, random
from mathutils import Matrix, Vector
def lin(c): 
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)]; return tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in v)+(1,)
MATS={}
def M(name,col,rough=.85,var=.16,scale=.35,bump=.25,pat=None,ps=1.0,spec=.25,metal=0,col2=None,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=N["Principled BSDF"]
    b.inputs["Roughness"].default_value=rough; b.inputs["Specular IOR Level"].default_value=spec; b.inputs["Metallic"].default_value=metal
    tc=N.new("ShaderNodeTexCoord"); ns=N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=scale; ns.inputs["Detail"].default_value=6; ns.inputs["Roughness"].default_value=.68; K.new(tc.outputs["Object"],ns.inputs["Vector"])
    rp=N.new("ShaderNodeValToRGB"); c=lin(col); rp.color_ramp.elements[0].position=.3; rp.color_ramp.elements[1].position=.72
    rp.color_ramp.elements[0].color=tuple(x*(1-var*1.5) for x in c[:3])+(1,); rp.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in c[:3])+(1,); K.new(ns.outputs[0],rp.inputs[0]); out=rp.outputs[0]; h=ns.outputs[0]
    if pat:
        w=N.new("ShaderNodeTexWave"); w.wave_type="BANDS"; w.bands_direction={"seam":"X","row":"Y","course":"Z"}[pat]; w.inputs["Scale"].default_value=ps; w.inputs["Distortion"].default_value=.25; w.inputs["Detail"].default_value=1; K.new(tc.outputs["Object"],w.inputs["Vector"])
        r2=N.new("ShaderNodeValToRGB"); r2.color_ramp.elements[0].position=.02; r2.color_ramp.elements[1].position=.3; r2.color_ramp.elements[0].color=(.55,.55,.58,1); r2.color_ramp.elements[1].color=(1,1,1,1); K.new(w.outputs[0],r2.inputs[0])
        mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="MULTIPLY"; mx.inputs[0].default_value=1; K.new(out,mx.inputs[6]); K.new(r2.outputs[0],mx.inputs[7]); out=mx.outputs[2]; h=w.outputs[0]
    K.new(out,b.inputs["Base Color"])
    if bump: bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; bp.inputs["Distance"].default_value=.35; K.new(h,bp.inputs["Height"]); K.new(bp.outputs[0],b.inputs["Normal"])
    if emit: b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=emit
    MATS[name]=m; return m
class B:
    """One building or object. Local x is along its front, local y goes back, the front faces -y (toward the camera when not turned)."""
    def __init__(s,x=0,y=0,rot=0,z=0): s.v=[]; s.f=[]; s.m=[]; s.sm=[]; s.names=[]; s.at=(x,-y,z); s.rot=rot
    def mi(s,n):
        if n not in s.names: s.names.append(n)
        return s.names.index(n)
    def face(s,pts,mat,sm=False): i=len(s.v); s.v+=[tuple(p) for p in pts]; s.f.append(tuple(range(i,i+len(pts)))); s.m.append(s.mi(mat)); s.sm.append(sm)
    def prism(s,p,z0,z1,side,top,sm=False):
        n=len(p)
        for i in range(n): a,b=p[i],p[(i+1)%n]; s.face([(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)],side,sm)
        s.face([(a[0],a[1],z1) for a in p],top)
    def rect(s,w,d,cx=0,cy=0): return [(cx-w/2,cy-d/2),(cx+w/2,cy-d/2),(cx+w/2,cy+d/2),(cx-w/2,cy+d/2)]
    def box(s,w,d,z0,z1,side,top=None,cx=0,cy=0): s.prism(s.rect(w,d,cx,cy),z0,z1,side,top or side)
    def rim(s,p,z,t,h,mat):
        n=len(p); V=[Vector(q) for q in p]; area=sum(V[i].x*V[(i+1)%n].y-V[(i+1)%n].x*V[i].y for i in range(n)); g=1 if area>0 else -1; O=[];I=[]
        for i in range(n):
            u=(V[i]-V[i-1]); w=(V[(i+1)%n]-V[i]); 
            if u.length<1e-5 or w.length<1e-5: u=w=(V[(i+1)%n]-V[i-1])
            u.normalize(); w.normalize(); n1=Vector((u.y,-u.x))*g; n2=Vector((w.y,-w.x))*g; m=(n1+n2)/max(.35,1+n1.dot(n2)); O.append(V[i]+m*t*.35); I.append(V[i]-m*t*.65)
        for i in range(n):
            j=(i+1)%n; F=lambda A,B_,za,zb:[(A.x,A.y,za),(B_.x,B_.y,za),(B_.x,B_.y,zb),(A.x,A.y,zb)]
            s.face(F(O[i],O[j],z,z+h),mat); s.face(F(I[j],I[i],z,z+h),mat); s.face([(O[i].x,O[i].y,z+h),(O[j].x,O[j].y,z+h),(I[j].x,I[j].y,z+h),(I[i].x,I[i].y,z+h)],mat)
    def wins(s,p,z0,z1,rows,step,mat="glass",frame="trim",fill=.55,hh=.58,only=None,sill=False):
        n=len(p)
        for i in range(n):
            if only and i not in only: continue
            a,b=Vector(p[i]),Vector(p[(i+1)%n]); u=b-a; L=u.length; k=max(1,int(L/step+.35)) if L>step*.55 else 0
            if not k: continue
            u/=L; o=Vector((u.y,-u.x)); st=L/k; rh=(z1-z0)/rows
            for r in range(rows):
                for j in range(k):
                    c=a+u*st*(j+.5); w=st*fill/2; zc=z0+rh*(r+.5); h=rh*hh/2
                    for e,mt,off in ((.16*min(st,rh),frame,.04),(0,mat,.08)):
                        if mt: l=c-u*(w+e)+o*off; q=c+u*(w+e)+o*off; s.face([(l.x,l.y,zc-h-e),(q.x,q.y,zc-h-e),(q.x,q.y,zc+h+e),(l.x,l.y,zc+h+e)],mt)
                    if sill: l=c-u*(w*1.35); q=c+u*(w*1.35); s.prism([tuple(l+o*.9),tuple(q+o*.9),tuple(q),tuple(l)],zc-h-.25,zc-h+.35,frame,frame)
    def flat(s,p,z0,z1,wall,roof,rim=None,t=.9,h=.9): s.prism(p,z0,z1,wall,roof); s.rim(p,z1,t,h,rim or wall)
    def gable(s,w,d,z,rh,roof,wall,cx=0,cy=0,o=.9,th=.45,axis="x"):
        # axis x: ridge runs along x, slopes face front and back
        if axis=="y": 
            k=len(s.v); s.gable(d,w,z,rh,roof,wall,0,0,o,th); s.v[k:]=[(-y+cx,x+cy,zz) for x,y,zz in s.v[k:]]; return
        a,b=w/2,d/2; q=rh/b; e=b+o; ze=z-o*q
        for sx in (-1,1): t=[(cx+sx*a,cy-b,z),(cx+sx*a,cy+b,z),(cx+sx*a,cy,z+rh)]; s.face(t if sx>0 else t[::-1],wall)
        A=a+o
        for sy in (-1,1):
            q4=[(cx-A,cy+sy*e,ze+th),(cx+A,cy+sy*e,ze+th),(cx+A,cy,z+rh+th),(cx-A,cy,z+rh+th)]; s.face(q4 if sy<0 else q4[::-1],roof)
            q5=[(cx-A,cy+sy*e,ze),(cx+A,cy+sy*e,ze),(cx+A,cy+sy*e,ze+th),(cx-A,cy+sy*e,ze+th)]; s.face(q5 if sy<0 else q5[::-1],"trim")
            for sx in (-1,1): q6=[(cx+sx*A,cy+sy*e,ze),(cx+sx*A,cy,z+rh),(cx+sx*A,cy,z+rh+th),(cx+sx*A,cy+sy*e,ze+th)]; s.face(q6 if sx*sy<0 else q6[::-1],"trim")
        s.box(2*A,.7,z+rh+th-.25,z+rh+th+.25,"trim",cx=cx,cy=cy)
    def hip(s,w,d,z,rh,roof,cx=0,cy=0,o=1,th=.4,flat=0):
        a,b=w/2+o,d/2+o; m=min(a,b)*(1-flat); r=[(cx-a+m,cy-b+m),(cx+a-m,cy-b+m),(cx+a-m,cy+b-m),(cx-a+m,cy+b-m)]; e=s.rect(2*a,2*b,cx,cy); s.prism(e,z,z+th,"trim","trim")
        for i in range(4): p,q=e[i],e[(i+1)%4]; g,h=r[(i+1)%4],r[i]; s.face([(p[0],p[1],z+th),(q[0],q[1],z+th),(g[0],g[1],z+rh),(h[0],h[1],z+rh)],roof)
        if flat: s.face([(p[0],p[1],z+rh) for p in r],"roof"); s.rim(r,z+rh,.6,.5,"trim")
    def circ(s,r,n=28,cx=0,cy=0,ry=None): return [(cx+r*math.cos(6.28318*i/n),cy+(ry or r)*math.sin(6.28318*i/n)) for i in range(n)]
    def cyl(s,r,z0,z1,side,top=None,cx=0,cy=0,n=28,r1=None):
        r1=r if r1 is None else r1; p,q=s.circ(r,n,cx,cy),s.circ(max(r1,.001),n,cx,cy)
        for i in range(n): j=(i+1)%n; s.face([(*p[i],z0),(*p[j],z0),(*q[j],z1),(*q[i],z1)],side,True)
        if r1>.01: s.face([(*a,z1) for a in q],top or side)
    def dome(s,r,z,h,mat,cx=0,cy=0,n=28,k=8,ribs=None):
        for j in range(k):
            a,b=j/k*1.5708,(j+1)/k*1.5708; p,q=s.circ(r*math.cos(a),n,cx,cy),s.circ(max(.001,r*math.cos(b)),n,cx,cy)
            for i in range(n): i2=(i+1)%n; s.face([(*p[i],z+h*math.sin(a)),(*p[i2],z+h*math.sin(a)),(*q[i2],z+h*math.sin(b)),(*q[i],z+h*math.sin(b))],ribs if ribs and i%4==0 else mat,True)
    def ac(s,cx,cy,z,w=2.6,d=2,h=1.3): s.box(w,d,z,z+h,"metal","metal",cx,cy); s.cyl(min(w,d)*.36,z+h,z+h+.12,"dark","dark",cx,cy,12)
    def awning(s,p,q,z,out,drop,c1,c2="white",n=None):
        a,b=Vector(p),Vector(q); u=b-a; L=u.length; u/=L; o=Vector((u.y,-u.x)); n=n or max(3,int(L/1.6))
        for i in range(n):
            l,r=a+u*L*i/n,a+u*L*(i+1)/n; c=c1 if i%2==0 else c2; s.face([(*(l+o*out),z-drop),(*(r+o*out),z-drop),(*r,z),(*l,z)],c); s.face([(*(l+o*out),z-drop-.7),(*(r+o*out),z-drop-.7),(*(r+o*out),z-drop),(*(l+o*out),z-drop)],c)
    def door(s,p,q,z0,h,w,mat="dark",t=.5):
        a,b=Vector(p),Vector(q); u=(b-a).normalized(); o=Vector((u.y,-u.x)); c=a.lerp(b,t); l,r=c-u*w/2+o*.1,c+u*w/2+o*.1; s.face([(*l,z0),(*r,z0),(*r,z0+h),(*l,z0+h)],mat)
    def done(s,name="o",hide=False):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); 
        for n in s.names: me.materials.append(MATS[n])
        me.polygons.foreach_set("material_index",s.m); me.polygons.foreach_set("use_smooth",s.sm); me.update()
        if hide: return me
        o=bpy.data.objects.new(name,me); o.location=s.at; o.rotation_euler[2]=math.radians(s.rot); bpy.context.scene.collection.objects.link(o); return o
def put(me,x,y,s=1,rot=0,z=0,tilt=0,ix=0): o=bpy.data.objects.new("i",me); o.pass_index=ix; o.location=(x,-y,z); o.scale=(s,s,s); o.rotation_euler=(tilt,0,rot); bpy.context.scene.collection.objects.link(o); return o
def basics():
    M("trim","#e9e4d8",.7,.06); M("white","#f4f2ec",.6,.05); M("dark","#33363d",.7,.1); M("metal","#b9bfc4",.45,.1,spec=.5); M("roof","#a3a5a4",.95,.24,.22,.5); M("roof2","#8d9092",.95,.24,.22,.5); M("roofw","#d3d2cb",.9,.16,.25,.4)
    M("glass","#39617f",.12,.2,.3,0,spec=.9); M("glassw","#ffd98f",.3,.1,.3,0,emit=.35); M("glasst","#6fc3cf",.1,.15,.3,0,spec=.9)
    M("wood","#a9713f",.8,.2,1.2,.4); M("woodd","#6b4427",.8,.2,1.2,.4); M("deck","#c79560",.8,.14,.8,.35,"row",1.1); M("stone","#cbbd9f",.95,.2,.5,.6); M("rock","#8b8a86",1,.35,.3,1.2); M("brick","#a9573c",.95,.16,.8,.3,"course",.9); M("cream","#efdfbd",.9,.08); M("peach","#e9b98f",.9,.1); M("sandy","#dcc394",.95,.12)
    M("tile","#b9502f",.9,.2,.8,.7,"seam",.62); M("tileb","#2f6fa8",.75,.14,.5,.6,"seam",.5); M("tilet","#2b8f94",.75,.14,.5,.6,"seam",.5); M("tileg","#4a7d57",.8,.16,.5,.6,"seam",.5); M("tiley","#d99a35",.8,.15,.5,.6,"seam",.5); M("tilep","#6a5296",.8,.15,.5,.6,"seam",.5); M("tiled","#4b5057",.85,.18,.5,.6,"seam",.5)
    M("navy","#1d3860",.5,.12); M("red","#c5342f",.55,.1); M("yellow","#efb93a",.6,.08); M("teal","#2a969a",.6,.1); M("orange","#e07f33",.6,.1); M("purple","#5b3d96",.6,.12); M("gold","#d9a83f",.35,.1,metal=.6,spec=.6); M("sail","#f6efde",.85,.06,.6,.15); M("rope","#5a3c26",.9,.1); M("blue","#2f7ac0",.5,.1); M("green","#4f9e58",.7,.12)
    M("pool","#27a9dc",.08,.2,.5,.15,spec=.8); M("hedge","#4f8a35",1,.4,1.4,1.5); M("rubber","#26272b",.9,.05)
    for i,c in enumerate(("#6fa63a","#83b74a","#5b9636","#97c457")): M(f"leaf{i}",c,.75,.22,1.5,0,spec=.3)
    for i,c in enumerate(("#6cab36","#8cc24a","#4f9133")): M(f"palm{i}",c,.65,.2,1.5,0,spec=.35)
    M("bark","#7d6046",.95,.2,1,.4); M("palmt","#a08560",.95,.2,1,.5)
def tree(seed,kind="oak"):
    R=random.Random(seed); b=B(); b.cyl(.55,0,4,"bark",n=7,r1=.35)
    blobs=[(R.uniform(-2.6,2.6),R.uniform(-2.6,2.6),R.uniform(4.2,6.4),R.uniform(1.9,2.9)) for _ in range(8)]+[(0,0,7,3)]
    for cx,cy,cz,r in blobs:
        for _ in range(int(105*r*r/6)):
            u=R.uniform(-.35,1); t=R.uniform(0,6.283); q=math.sqrt(1-u*u); n=Vector((q*math.cos(t),q*math.sin(t),u)); c=Vector((cx,cy,cz))+n*r*R.uniform(.82,1.1); k=R.uniform(.42,.78)
            a=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))); nn=(n+a*.55).normalized(); e=nn.orthogonal().normalized(); e2=nn.cross(e); ph=R.uniform(0,6.28); e,e2=e*math.cos(ph)+e2*math.sin(ph),e2*math.cos(ph)-e*math.sin(ph)
            b.face([c-e*k,c+e2*k*.55,c+e*k,c-e2*k*.55],f"leaf{min(3,max(0,int(1.3+u*1.6+R.uniform(-.9,.9))))}")
        # dark inside so it doesn't look hollow
        for j in range(3):
            aa,bb=j/3*1.57,(j+1)/3*1.57
            for i in range(8): i2=i+1; g=lambda A,I:(cx+r*.8*math.cos(A)*math.cos(I*.7854),cy+r*.8*math.cos(A)*math.sin(I*.7854),cz-.2+r*.8*math.sin(A)); b.face([g(aa,i),g(aa,i2),g(bb,i2),g(bb,i)],"leaf2")
    return b.done("t",True)
def palm(seed):
    R=random.Random(seed); b=B(); h=R.uniform(8,10.5); lx,ly=R.uniform(-1.2,1.2),R.uniform(-1.2,1.2)
    for k in range(6): a,c=k/6,(k+1)/6; p=b.circ(.42-.12*a,7,lx*a*a,ly*a*a); q=b.circ(.42-.12*c,7,lx*c*c,ly*c*c); [b.face([(*p[i],h*a),(*p[(i+1)%7],h*a),(*q[(i+1)%7],h*c),(*q[i],h*c)],"palmt",True) for i in range(7)]
    n=17
    for j in range(n):
        t=j/n*6.283+R.uniform(-.14,.14); up=R.uniform(.05,.95); L=R.uniform(5,6.4); d=Vector((math.cos(t),math.sin(t),0)); sd=Vector((-d.y,d.x,0)); m=f"palm{R.choice((0,0,1,1,2))}"; pts=[]
        for k in range(11): s=k/10; pts.append(Vector((lx,ly,h))+d*L*s*(1-.12*s)+Vector((0,0,up*L*.55*s-L*.75*s*s)))
        for k in range(1,10):
            w=1.55*max(0,math.sin(3.1416*min(1,.12+k/10*.92)))**.7
            for g in (-1,1): p=pts[k]; q=pts[k+1]; tip=p+(q-p)*2.0+sd*g*w+Vector((0,0,-.42*w)); b.face([p,q,tip] if g<0 else [q,p,tip],m)
            b.face([pts[k]-sd*.07,pts[k]+sd*.07,pts[k+1]+sd*.07,pts[k+1]-sd*.07],"palm1")
    return b.done("p",True)
def shrub(seed,mats=("leaf0","leaf1","leaf2")):
    R=random.Random(seed); b=B()
    for _ in range(170):
        u=R.uniform(0,1); t=R.uniform(0,6.283); q=math.sqrt(1-u*u); n=Vector((q*math.cos(t),q*math.sin(t),u*.8)); c=Vector((n.x*1.3,n.y*1.3,n.z*1.2+.15))*R.uniform(.8,1.05); k=R.uniform(.22,.42); e=n.orthogonal().normalized(); e2=n.cross(e).normalized(); a=R.uniform(0,6.28); e,e2=e*math.cos(a)+e2*math.sin(a),e2*math.cos(a)-e*math.sin(a); b.face([c-e*k,c+e2*k*.7,c+e*k,c-e2*k*.7],R.choice(mats))
    b.dome(1.1,0,1,"leaf2",n=8,k=3); return b.done("s",True)
def umbrella(c1,c2):
    b=B(); b.cyl(.09,0,2.8,"white",n=5)
    for i in range(8): a,c=i/8*6.283,(i+1)/8*6.283; b.face([(1.75*math.cos(a),1.75*math.sin(a),2.35),(1.75*math.cos(c),1.75*math.sin(c),2.35),(0,0,3.15)],c1 if i%2 else c2)
    b.cyl(.6,.9,1,"wood",n=10)
    for i in range(4): a=i*1.57+.7; b.box(.5,.5,0,.75,"dark",cx=1.05*math.cos(a),cy=1.05*math.sin(a))
    return b.done("u",True)
def car(mat):
    b=B(); b.prism([(-.95,-2.2),(.95,-2.2),(1,-1.6),(1,1.7),(.9,2.2),(-.9,2.2),(-1,1.7),(-1,-1.6)],.35,1.0,mat,mat); p=[(-.85,-1.25),(.85,-1.25),(.85,1.5),(-.85,1.5)]; q=[(-.7,-.6),(.7,-.6),(.7,1.1),(-.7,1.1)]
    for i in range(4): j=(i+1)%4; b.face([(*p[i],1),(*p[j],1),(*q[j],1.55),(*q[i],1.55)],"glass")
    b.face([(*a,1.55) for a in q],mat); b.box(1.9,3.6,.1,.4,"rubber"); return b.done("c",True)
def camera(x0,y0,x1,y1,px,tilt=34,samples=40):
    """Straight-down plan with a lean: the ground keeps the sketch's exact proportions, and anything tall leans up the page."""
    sc=bpy.context.scene; t=math.radians(tilt); k=1/math.cos(t); w,h=x1-x0,y1-y0; cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; o=bpy.data.objects.new("c",cam); sc.collection.objects.link(o); sc.camera=o
    cx,cy=(x0+x1)/2,-(y0+y1)/2; D=900; o.location=(cx,cy-D*math.sin(t),D*math.cos(t)); o.rotation_euler=(t,0,0); cam.clip_end=3000
    r=sc.render; r.resolution_x=px; r.resolution_y=round(px*h/w); r.resolution_percentage=100; r.pixel_aspect_x=k; r.pixel_aspect_y=1; cam.sensor_fit="HORIZONTAL"; cam.ortho_scale=w
    sc.render.engine="CYCLES"; c=sc.cycles; c.device="CPU"; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False
    sc.view_settings.view_transform="Standard"; sc.view_settings.look="None"; r.image_settings.file_format="PNG"; r.use_persistent_data=True
    s=bpy.data.lights.new("s","SUN"); s.energy=3.1; s.angle=math.radians(5); s.color=(1,.95,.86); so=bpy.data.objects.new("s",s); so.rotation_euler=(math.radians(40),math.radians(-24),math.radians(0)); sc.collection.objects.link(so)
    wd=sc.world or bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes["Background"]; bg.inputs[0].default_value=(.72,.83,1,1); bg.inputs[1].default_value=.62
