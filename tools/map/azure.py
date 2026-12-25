"""Azure Palms Resort, matched to its picture: cream stone blocks with wide teal hip roofs, a tall center that steps down, a winding lagoon pool, and a long curved infinity pool with daybeds in the water."""
from props import *
import numpy as np
def tropics():
    M("azroof","#4a9197",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofd","#38757b",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofy","#4a9197",.55,.16,.3,.45,"row",.72,spec=.4); M("cap","#5aa3a6",.5,.08); M("lime","#fbf5e8",.8,.04,.25,.15); M("lime2","#f1e8d6",.85,.06,.25,.2); M("deckw","#f3ece0",.85,.06,.3,.2)
    M("teak","#a06a3c",.75,.18,1,.35); M("teakl","#c08a55",.75,.16,1,.35,"row",1.2); M("linen","#d9c6a6",.95,.06,.6,.15); M("linen2","#eadcc3",.95,.05,.6,.15); M("lattice","#8a6a48",.7,.2,1.4,.5); M("poolb","#2fb6d8",.08,.16,.4,.12,spec=.8); M("poolm","#46c6de",.08,.14,.5,.12,spec=.8); M("pools","#8fe2ea",.1,.1,.6,.1,spec=.7); M("glassr","#bfe6ee",.05,.08,.2,0,spec=1); M("warmw","#ffd489",.3,.12,.3,0,emit=.3); M("darkw","#4f8fa6",.05,.2,.3,0,spec=1); M("glassa","#7cc7d8",.04,.16,.3,0,spec=1); M("glassh","#a4dfe8",.04,.12,.3,0,spec=1); M("glasst","#a9e3ea",.05,.1,.3,0,spec=1); M("green1","#7fae4c",1,.25,.8,.8); M("green2","#9cc463",1,.2,.8,.8); M("deckt","#bd8850",.75,.14,1,.35,"row",1.1); M("whiter","#fdfcf7",.5,.04,.3,.1); M("sandm","#efdcb4",.95,.08,.4,.3); M("thatchl","#cdb27c",.98,.2,1.2,.8,"seam",1.4)
GF,FH=5.2,3.9
def hiproof(b,cx,cy,w,d,z,rise,o=2.2):
    """a wide hip roof with ridge caps; front and back slopes have seams running down, sides too"""
    a,c=w/2+o,d/2+o; m=min(a,c); r=[(cx-a+m,cy-c+m),(cx+a-m,cy-c+m),(cx+a-m,cy+c-m),(cx-a+m,cy+c-m)]; e=b.rect(2*a,2*c,cx,cy); b.prism(e,z-.35,z+.1,"trim","trim"); b.prism(b.rect(2*a-.3,2*c-.3,cx,cy),z+.1,z+.3,"azroofd","azroofd")
    for i in range(4): p,q=e[i],e[(i+1)%4]; g,h=r[(i+1)%4],r[i]; b.face([(p[0],p[1],z+.3),(q[0],q[1],z+.3),(g[0],g[1],z+rise),(h[0],h[1],z+rise)],"azroof" if i%2==0 else "azroofy")
    for p,q in ((e[0],r[0]),(e[1],r[1]),(e[2],r[2]),(e[3],r[3])): stick(b,(p[0],p[1],z+.38),(q[0],q[1],z+rise+.1),.2,"cap",5)
    A,B_=((r[0],r[1]) if a>c else (r[0],r[3])); stick(b,(A[0],A[1],z+rise+.1),(B_[0],B_[1],z+rise+.1),.26,"cap",5)
def front(b,cx,y,w,fl,R,lat=None,rail=True):
    """floor to ceiling glass right at the face of the building, thin white slab lines, slim white mullions, a few sliding timber screens"""
    n=max(2,round(w/4.4)); bw=w/n; top=GF+FH*(fl-1)
    for f in range(fl):
        z0=0 if f==0 else GF+FH*(f-1); z1=GF+FH*f; b.box(w+.7,.8,z1-.3,z1+.12,"whiter","whiter",cx=cx,cy=y+.15)
        for i in range(n):
            x=cx-w/2+bw*(i+.5); k=(i*3+f*5)%7; m="warmw" if R.random()<(.4 if f==0 else .13) else ("glassa" if k%3 else "glassh" if k else "darkw"); b.face([(x-bw*.5,y-.05,z0+.1),(x+bw*.5,y-.05,z0+.1),(x+bw*.5,y-.05,z1-.3),(x-bw*.5,y-.05,z1-.3)],m)
            b.box(.2,.3,z0,z1-.2,"whiter",cx=x-bw*.5,cy=y-.1); b.box(.09,.2,z0,z1-.2,"whiter",cx=x,cy=y-.1)
            if f and (i*5+f*3)%9==0: b.box(bw*.46,.2,z0+.12,z1-.32,"teakl","teak",cx=x-bw*.24,cy=y-.25)
    for s_ in (-1,1): b.box(.8,.9,0,top,"lime","lime",cx=cx+s_*(w/2-.1),cy=y-.05)
def lantern(b,cx,cy,w,d,z,h=1.7,axis="x"):
    """a long glass skylight with white ribs"""
    b.box(w+.5,d+.5,z-.4,z+.2,"whiter","whiter",cx=cx,cy=cy); vault(b,w,d,z+.2,h,"glasst","glassa",cx,cy,axis,8,0,"whiter",3); L=w if axis=="x" else d
    for i in range(int(L/2.6)+1):
        u=-L/2+i*2.6; S=(d if axis=="x" else w)/2; tube(b,[((cx+u,cy-S*math.cos(k*.3927),z+.25+h*math.sin(k*.3927)) if axis=="x" else (cx-S*math.cos(k*.3927),cy+u,z+.25+h*math.sin(k*.3927))) for k in range(9)],.13,"whiter",4,False)
def flatroof(b,cx,cy,w,d,z,o=.8,R=random.Random(4),deck=True,sky=True):
    """a modern flat roof: thin white slab with a timber underside, planting, a sun deck and a skylight"""
    W,D=w+2*o,d+2*o; slab(b,rrect(W-.7,D-.7,1.6,cx,cy),z-.35,.4,"teak"); slab(b,rrect(W,D,1.8,cx,cy),z+.05,.55,"whiter"); b.prism(rrect(W-1.8,D-1.8,1.2,cx,cy),z+.6,z+.66,"whiter","lime2"); long=W>D; L,S=(W,D) if long else (D,W); f=lambda u,v,l,s_:dict(w=l,d=s_,cx=cx+u,cy=cy+v) if long else dict(w=s_,d=l,cx=cx+v,cy=cy+u)
    def bx(u,v,l,s_,z0,z1,m,t): k=f(u,v,l,s_); b.box(k["w"],k["d"],z0,z1,m,t,cx=k["cx"],cy=k["cy"])
    if sky: k=f(0,S*.16,L*.62,S*.26); lantern(b,k["cx"],k["cy"],k["w"],k["d"],z+.7,1.5,"x" if long else "y")
    for q in (-1,1): bx(q*(L/2-2.6),0,2.6,S-4.4,z+.6,z+1.05,"whiter","green1")
    if deck: bx(0,-S*.27,L*.56,S*.24,z+.6,z+.8,"teak","deckt"); [bx(-L*.22+i*L*.147,-S*.27,1.9,1.1,z+.8,z+1.2,"linen2","linen2") for i in range(4)]
    else: bx(0,-S*.27,L*.56,S*.24,z+.6,z+1.0,"whiter","green2")
def hblock(b,cx,cy,w,d,fl,kind,R):
    top=GF+FH*(fl-1); b.box(w-.2,d-.2,0,top,"lime","lime2",cx=cx,cy=cy+.1); front(b,cx,cy-d/2,w,fl,R)
    if kind=="hip":
        r_=min(w,d)*.14; hiproof(b,cx,cy,w,d,top+.4,r_,.7); lx=w>=d; L=abs(w-d)+min(w,d)*.56; lantern(b,cx,cy,*((L,7.4) if lx else (7.4,L)),top+r_-.5,2.3,"x" if lx else "y")
    elif kind=="tower":   # roof bar with a small pool, under a glass pavilion
        flatroof(b,cx,cy,w,d,top+.4,.9,R,False,False); b.box(w*.44,d*.5,top+1,top+5.4,"whiter","lime2",cx=cx-w*.08,cy=cy+d*.12); b.wins(b.rect(w*.44,d*.5,cx-w*.08,cy+d*.12),top+1.2,top+5.2,1,2.4,"glassa","whiter",.94,.94); hiproof(b,cx-w*.08,cy+d*.12,w*.44,d*.5,top+5.6,2.6,2.2); lantern(b,cx-w*.08,cy+d*.12,6,3,top+7.9,1.2)
        b.box(w*.6,4.6,top+1,top+1.5,"whiter","deckt",cx=cx-2,cy=cy-d*.32); b.box(w*.4,3,top+1.5,top+1.56,"poolm","poolm",cx=cx-2,cy=cy-d*.32); b.box(w*.24,d*.6,top+1,top+1.2,"teak","deckt",cx=cx+w*.35,cy=cy+1); [b.box(2.6,2.6,top+3.4,top+3.6,"teak","linen2",cx=cx+w*.35,cy=cy-6+i*5.4) for i in range(3)]; [b.box(.2,.2,top+1,top+3.4,"teak",cx=cx+w*.35+a*1.1,cy=cy-6+i*5.4+c*1.1) for i in range(3) for a in (-1,1) for c in (-1,1)]
    elif kind.startswith("clere"): flatroof(b,cx,cy,w,d,top+.4,.8,R)
    elif kind=="grand":   # the lobby: a glass hall under a wide roof, open to the breeze
        hiproof(b,cx,cy,w,d,top+.4,3.6,1); b.box(w*.62,d*.6,top+2,top+5.4,"whiter","lime2",cx=cx,cy=cy); b.wins(b.rect(w*.62,d*.6,cx,cy),top+2.4,top+5.2,1,2.2,"glassa","whiter",.94,.94); slab(b,rrect(w*.62+4,d*.6+4,2,cx,cy),top+5.4,.5,"whiter"); lantern(b,cx,cy,w*.5,d*.42,top+6,3.4)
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
