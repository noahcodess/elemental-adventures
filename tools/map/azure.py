"""Azure Palms Resort, matched to its picture: cream stone blocks with wide teal hip roofs, a tall center that steps down, a winding lagoon pool, and a long curved infinity pool with daybeds in the water."""
from props import *
import numpy as np
def tropics():
    M("azroof","#4a9197",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofd","#38757b",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofy","#4a9197",.55,.16,.3,.45,"row",.72,spec=.4); M("cap","#5aa3a6",.5,.08); M("lime","#f6ead3",.88,.06,.25,.25); M("lime2","#e8d9bd",.9,.1,.25,.3); M("deckw","#f3ece0",.85,.06,.3,.2)
    M("teak","#a06a3c",.75,.18,1,.35); M("teakl","#c08a55",.75,.16,1,.35,"row",1.2); M("linen","#d9c6a6",.95,.06,.6,.15); M("linen2","#eadcc3",.95,.05,.6,.15); M("lattice","#8a6a48",.7,.2,1.4,.5); M("poolb","#2fb6d8",.08,.16,.4,.12,spec=.8); M("poolm","#46c6de",.08,.14,.5,.12,spec=.8); M("pools","#8fe2ea",.1,.1,.6,.1,spec=.7); M("glassr","#bfe6ee",.05,.08,.2,0,spec=1); M("warmw","#ffd489",.3,.12,.3,0,emit=.3); M("darkw","#3c5560",.08,.2,.3,0,spec=.9); M("sandm","#efdcb4",.95,.08,.4,.3); M("thatchl","#cdb27c",.98,.2,1.2,.8,"seam",1.4)
GF,FH=4.8,3.6
def hiproof(b,cx,cy,w,d,z,rise,o=2.2):
    """a wide hip roof with ridge caps; front and back slopes have seams running down, sides too"""
    a,c=w/2+o,d/2+o; m=min(a,c); r=[(cx-a+m,cy-c+m),(cx+a-m,cy-c+m),(cx+a-m,cy+c-m),(cx-a+m,cy+c-m)]; e=b.rect(2*a,2*c,cx,cy); b.prism(e,z-.35,z+.1,"trim","trim"); b.prism(b.rect(2*a-.3,2*c-.3,cx,cy),z+.1,z+.3,"azroofd","azroofd")
    for i in range(4): p,q=e[i],e[(i+1)%4]; g,h=r[(i+1)%4],r[i]; b.face([(p[0],p[1],z+.3),(q[0],q[1],z+.3),(g[0],g[1],z+rise),(h[0],h[1],z+rise)],"azroof" if i%2==0 else "azroofy")
    for p,q in ((e[0],r[0]),(e[1],r[1]),(e[2],r[2]),(e[3],r[3])): stick(b,(p[0],p[1],z+.38),(q[0],q[1],z+rise+.1),.2,"cap",5)
    A,B_=((r[0],r[1]) if a>c else (r[0],r[3])); stick(b,(A[0],A[1],z+rise+.1),(B_[0],B_[1],z+rise+.1),.26,"cap",5)
def front(b,cx,y,w,fl,R,lat=None,rail=True):
    """balconies on the side you can see: stone columns, slabs, glass rails, warm rooms behind"""
    n=max(2,round(w/4.6)); bw=w/n; top=GF+FH*(fl-1)
    for f in range(fl):
        z0=0 if f==0 else GF+FH*(f-1); z1=GF+FH*f
        b.box(w,2.2,z1-.75,z1,"lime","lime2",cx=cx,cy=y+1.1)
        for i in range(n):
            x=cx-w/2+bw*(i+.5)
            if lat and i in lat and f: b.box(bw*.7,.4,z0+.3,z1-.7,"lattice",cx=x,cy=y+.3); continue
            m="warmw" if R.random()<(.75 if f==0 else .42) else "darkw"; b.face([(x-bw*.4,y+2,z0+.1),(x+bw*.4,y+2,z0+.1),(x+bw*.4,y+2,z1-.6),(x-bw*.4,y+2,z1-.6)],m); None
            if rail and f: b.face([(x-bw*.42,y+.1,z0+.05),(x+bw*.42,y+.1,z0+.05),(x+bw*.42,y+.1,z0+1.05),(x-bw*.42,y+.1,z0+1.05)],"glassr"); None
    for i in range(n+1): x=cx-w/2+bw*i; x=max(cx-w/2+.5,min(cx+w/2-.5,x)); b.box(1.5 if i in(0,n) else 1.05,1.1,0,top,"lime","lime",cx=x,cy=y+.4)
def hblock(b,cx,cy,w,d,fl,kind,R):
    top=GF+FH*(fl-1); b.box(w-.2,d-2.2,0,top,"lime","lime2",cx=cx,cy=cy+1.1); front(b,cx,cy-d/2,w,fl,R,lat={"hip":(0,),"tower":(0,),"grand":()}.get(kind))
    if kind=="hip": hiproof(b,cx,cy,w,d,top+.4,min(w,d)*.2,1.7)
    elif kind=="tower":
        hiproof(b,cx,cy,w,d,top+.4,4.2,2.6); b.box(w*.5,d*.42,top+2.6,top+6.6,"lime","lime2",cx=cx,cy=cy); b.wins(b.rect(w*.5,d*.42,cx,cy),top+3.6,top+6.2,1,2.2,"warmw","trim",.75,.8); hiproof(b,cx,cy,w*.5,d*.42,top+6.8,3,1.8)
    elif kind.startswith("clere"):   # lower wing: a terrace with planters in front, rooms set back under a long low roof
        NS=kind.endswith("N"); b.rim(b.rect(w,d,cx,cy),top,.5,.5,"trim"); fr=b.rect(w-.4,d-.4,cx,cy)
        if NS: W2,D2,X2,Y2=w-7,d,cx+2.4,cy
        else: W2,D2,X2,Y2=w,d-6.4,cx,cy+2.4
        b.box(W2,D2,top,top+2.9,"lime","lime2",cx=X2,cy=Y2); b.wins(b.rect(W2,D2,X2,Y2),top+.3,top+2.6,1,3,"warmw","trim",.78,.8,only=[0]); hiproof(b,X2,Y2,W2-1.4,D2-1,top+3.2,min(W2,D2)*.17,1.6)
        if NS: [b.box(1.2,3.2,top,top+.8,"deckw","hedge",cx=cx-w/2+1.3,cy=cy-d/2+3.2+i*6.4) for i in range(int(d/6.4))]
        else: [b.box(3.2,1.2,top,top+.8,"deckw","hedge",cx=cx-w/2+3+i*6.6,cy=cy-d/2+1.3) for i in range(int(w/6.6))]; b.face([(cx-w/2,cy-d/2+.05,top+.05),(cx+w/2,cy-d/2+.05,top+.05),(cx+w/2,cy-d/2+.05,top+1.15),(cx-w/2,cy-d/2+.05,top+1.15)],"glassr")
    elif kind=="grand":   # open-air lobby: two stacked roofs on big stone columns
        hiproof(b,cx,cy,w,d,top+.4,4.4,3); b.box(w*.52,d*.5,top+3,top+6.4,"lime","lime2",cx=cx,cy=cy); b.wins(b.rect(w*.52,d*.5,cx,cy),top+3.6,top+6,1,2.4,"warmw","trim",.8,.8); hiproof(b,cx,cy,w*.52,d*.5,top+6.6,3.6,2.2); b.cyl(.3,top+10,top+12.4,"gold",cx=cx,cy=cy,n=6)
def low(b,cx,cy,w,d,h=4.6,o=1.8,R=None,open_=False,rise=None):
    """a one story pavilion under a teal hip roof"""
    if open_: [b.box(.9,.9,0,h,"lime","lime",cx=cx+sx*(w/2-.6),cy=cy+sy*(d/2-.6)) for sx in (-1,-.33,.33,1) for sy in (-1,1)]; b.box(w-2,d-2,0,.3,"deckw","teakl",cx=cx,cy=cy); b.box(w*.5,2,.3,1.4,"teak","lime2",cx=cx,cy=cy+d*.18)
    else: b.box(w,d,0,h,"lime","lime2",cx=cx,cy=cy); b.wins(b.rect(w,d,cx,cy),.4,h-.6,1,3.2,"warmw","trim",.74,.82)
    hiproof(b,cx,cy,w,d,h+.3,rise or min(w,d)*.24,o)
def pergola(b,cx,cy,w,d,h=3.3,rot=0,lounge=True):
    """a dark wood cabana with a flat linen roof and sofas"""
    b.T=move(cx,cy,0,rot); [b.box(.35,.35,0,h,"teak","teak",cx=sx*(w/2-.2),cy=sy*(d/2-.2)) for sx in (-1,1) for sy in (-1,1)]; b.box(w+.8,d+.8,h,h+.28,"teak","linen2"); [b.box(.2,d+.9,h+.28,h+.42,"teak","teak",cx=-w/2+i*w/5) for i in range(6)]
    if lounge: b.box(w-1,1.5,.1,.7,"linen","linen2",cy=d/2-1.1); b.box(1.5,d-1.6,.1,.7,"linen","linen2",cx=-w/2+1.1); b.box(1.6,1.2,.1,.5,"teak","teakl",cx=.6,cy=-.4)
    b.T=None
def daybed(b,cx,cy,z,rot,w=5.4,d=4.2):
    b.T=move(cx,cy,z,rot); b.box(w+.5,d+.5,0,.35,"deckw","deckw"); b.box(w,d,.35,.75,"teak","teak"); b.box(w-.2,d-.2,.75,1.25,"linen","linen"); [b.box(1.2,.55,1.25,1.8,"linen2","linen2",cx=-w/2+1+i*1.6,cy=d/2-.6) for i in range(3)]; b.T=None
def lounger():
    b=B(); b.box(1.1,2.6,.12,.32,"teak","teak"); b.box(1,1.7,.32,.55,"linen","linen2",cy=-.4); b.face([(-.5,.45,.5),(.5,.45,.5),(.5,1.25,1.15),(-.5,1.25,1.15)],"linen2"); b.face([(.5,1.25,1.15),(.5,.45,.5),(.5,1.25,.3)],"linen"); return b.done("lg",True)
def parasolb():
    b=B(); b.cyl(.09,0,2.9,"teak",n=5)
    for i in range(8): a,c=i/8*6.283,(i+1)/8*6.283; b.face([(2*math.cos(a),2*math.sin(a),2.5),(2*math.cos(c),2*math.sin(c),2.5),(0,0,3.4)],"linen2" if i%2 else "linen")
    return b.done("pb",True)
def thatch():
    b=B(); b.cyl(.13,0,2.8,"teak",n=6); b.cyl(2.3,2.3,3.7,"thatchl",n=14,r1=.15); b.cyl(2.42,2.15,2.35,"thatchl",n=14); return b.done("th",True)
def fern(seed):
    """big broad tropical leaves close to the ground"""
    R=random.Random(seed); b=B()
    for j in range(13):
        t=j/13*6.283+R.uniform(-.2,.2); L=R.uniform(1.5,2.4); d=Vector((math.cos(t),math.sin(t),0)); sd=Vector((-d.y,d.x,0)); m=f"palm{R.choice((0,1,2,2))}"; up=R.uniform(.7,1.6); P=[d*L*s+Vector((0,0,.3+up*math.sin(s*2.3))) for s in (0,.25,.5,.75,1)]; wd=(.1,.42,.5,.34,.03)
        for k in range(4): b.face([P[k]-sd*wd[k],P[k]+sd*wd[k],P[k+1]+sd*wd[k+1],P[k+1]-sd*wd[k+1]],m,True)
    return b.done("fern",True)
def waterfall_rocks(b,cx,cy,R,n=11,s=2.2):
    for i in range(n): a=i/n*3.4-.1; ball(b,cx+s*2.1*math.cos(a)*R.uniform(.8,1.1),cy+s*.9*math.sin(a)*R.uniform(.8,1.2),R.uniform(.2,1),s*R.uniform(.6,1),s*R.uniform(.5,.9),s*R.uniform(.7,1.2),"rock",8,5)
