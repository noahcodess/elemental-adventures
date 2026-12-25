"""Azure Palms Resort, matched to its picture: cream stone blocks with wide teal hip roofs, a tall center that steps down, a winding lagoon pool, and a long curved infinity pool with daybeds in the water."""
from props import *
import numpy as np
def tropics():
    M("azroof","#4a9197",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofd","#38757b",.55,.16,.3,.45,"seam",.72,spec=.4); M("azroofy","#4a9197",.55,.16,.3,.45,"row",.72,spec=.4); M("cap","#5aa3a6",.5,.08); M("lime","#fff3d9",.8,.04,.25,.15,emit=.1); M("lime2","#f1e8d6",.85,.06,.25,.2); M("deckw","#f3ece0",.85,.06,.3,.2)
    M("teak","#a06a3c",.75,.18,1,.35); M("teakl","#c08a55",.75,.16,1,.35,"row",1.2); M("linen","#d9c6a6",.95,.06,.6,.15); M("linen2","#eadcc3",.95,.05,.6,.15); M("lattice","#8a6a48",.7,.2,1.4,.5); M("poolb","#2fb6d8",.08,.16,.4,.12,spec=.8); M("poolm","#46c6de",.08,.14,.5,.12,spec=.8); M("pools","#8fe2ea",.1,.1,.6,.1,spec=.7); M("glassr","#bfe6ee",.05,.08,.2,0,spec=1); M("warmw","#ffd489",.3,.12,.3,0,emit=.3); M("darkw","#4f8fa6",.05,.2,.3,0,spec=1); M("glassa","#7cc7d8",.04,.16,.3,0,spec=1); M("glassh","#a4dfe8",.04,.12,.3,0,spec=1); M("glasst","#a9e3ea",.05,.1,.3,0,spec=1); M("green1","#7fae4c",1,.25,.8,.8); M("green2","#9cc463",1,.2,.8,.8); M("cas1","#ee7f5a",.55,.08); M("lime3","#a9cf5b",.6,.08); M("warm3","#ffcf85",.3,.1,.3,0,emit=.55); M("azroofg","#4f9b8e",.55,.18,.3,.45,"seam",.72,spec=.4); M("azroofh","#4f9b8e",.55,.18,.3,.45,"row",.72,spec=.4); M("shut","#8a4f2e",.7,.14,1,.4,"row",1.6); M("deckt","#bd8850",.75,.14,1,.35,"row",1.1); M("whiter","#fffdf6",.5,.04,.3,.1,emit=.16); M("sandm","#efdcb4",.95,.08,.4,.3); M("thatchl","#cdb27c",.98,.2,1.2,.8,"seam",1.4)
GF,FH=4.7,3.55
def hiproof(b,cx,cy,w,d,z,rise,o=2.2,mt=("azroof","azroofy")):
    """a wide hip roof with ridge caps; front and back slopes have seams running down, sides too"""
    a,c=w/2+o,d/2+o; m=min(a,c); r=[(cx-a+m,cy-c+m),(cx+a-m,cy-c+m),(cx+a-m,cy+c-m),(cx-a+m,cy+c-m)]; e=b.rect(2*a,2*c,cx,cy); b.prism(e,z-.35,z+.1,"trim","trim"); b.prism(b.rect(2*a-.3,2*c-.3,cx,cy),z+.1,z+.3,"azroofd","azroofd")
    for i in range(4): p,q=e[i],e[(i+1)%4]; g,h=r[(i+1)%4],r[i]; b.face([(p[0],p[1],z+.3),(q[0],q[1],z+.3),(g[0],g[1],z+rise),(h[0],h[1],z+rise)],mt[0] if i%2==0 else mt[1])
    for p,q in ((e[0],r[0]),(e[1],r[1]),(e[2],r[2]),(e[3],r[3])): stick(b,(p[0],p[1],z+.38),(q[0],q[1],z+rise+.1),.2,"cap",5)
    A,B_=((r[0],r[1]) if a>c else (r[0],r[3])); stick(b,(A[0],A[1],z+rise+.1),(B_[0],B_[1],z+rise+.1),.26,"cap",5)
def front(b,cx,y,w,fl,R,lat=None,rail=True):
    """a Jamaican great house: round white columns, deep verandas with white railings, fretwork in the corners, arches along the ground floor, mahogany shutters, and glass doors behind it all"""
    n=max(3,round(w/5.6)); bw=w/n; top=GF+FH*(fl-1); X=lambda i:cx-w/2+bw*i
    for f in range(fl):
        z0=0 if f==0 else GF+FH*(f-1); z1=GF+FH*f; b.box(w+.9,1.0,z1-.42,z1+.1,"whiter","teakl",cx=cx,cy=y-.3)
        for i in range(n):
            x0,x1=X(i),X(i+1); xm=(x0+x1)/2; m="warm3" if R.random()<(.5 if f==0 else .2) else ("glassa" if (i+f)%3 else "glassh"); b.face([(x0,y+.1,z0+.1),(x1,y+.1,z0+.1),(x1,y+.1,z1-.28),(x0,y+.1,z1-.28)],"lime"); g_=.37 if f else .42
            b.face([(xm-bw*g_,y+.02,z0+.12),(xm+bw*g_,y+.02,z0+.12),(xm+bw*g_,y+.02,z1-.4),(xm-bw*g_,y+.02,z1-.4)],m); b.box(.1,.1,z0,z1-.4,"whiter",cx=xm,cy=y)
            if f: [b.box(bw*.1,.12,z0+.15,z1-.45,"shut","shut",cx=xm+s*bw*.43,cy=y-.04) for s in (-1,1)]
            if f:   # railing
                b.box(bw,.1,z0+.1,z0+.72,"whiter","whiter",cx=xm,cy=y-.76)
                for s in (-1,1): xe=x0 if s<0 else x1; q=[(xe,y-.84,z1-.28),(xe,y-.84,z1-1.15),(xe-s*.95,y-.84,z1-.28)]; b.face(q if s>0 else q[::-1],"whiter"); b.face(q if s<0 else q[::-1],"whiter")
            else:   # arches
                P=[(x0+bw*t/8,z1-1.75+1.35*math.sqrt(max(0,1-((t-4)/4)**2))) for t in range(9)]
                for (xa,za),(xb,zb) in zip(P,P[1:]): b.face([(xa,y-.8,za),(xb,y-.8,zb),(xb,y-.8,z1-.28),(xa,y-.8,z1-.28)],"lime")
    for i in range(n+1): b.cyl(.44,0,top,"whiter","whiter",cx=X(i),cy=y-.72,n=10); b.box(1.2,1.1,0,.9,"lime","lime",cx=X(i),cy=y-.72)
def cupola(b,cx,cy,z,s=3):
    """a louvered lantern on the roof ridge, with its own little hip roof and a finial"""
    b.box(s,s,z-1,z+s*.72,"whiter","whiter",cx=cx,cy=cy); [b.box(s*.7,.1,z+.2+q*.42,z+.44+q*.42,"shut" if q%2 else "lime",cx=cx,cy=cy-s/2-.04) for q in range(int((s*.72-.3)/.42))]; hiproof(b,cx,cy,s,s,z+s*.72,s*.5,.5); b.cyl(.1,z+s*1.2,z+s*1.2+1.5,"gold",cx=cx,cy=cy,n=5); ball(b,cx,cy,z+s*1.2+1,.24,.24,.24,"gold",7,5)
def dormers(b,cx,cy,w,d,z,rise,n,o=1.2):
    """little windows with pointed roofs looking out over the front slope"""
    m=min(w/2+o,d/2+o); yf=cy-d/2-o
    for i in range(n):
        x=cx+(i-(n-1)/2)*min(6.4,(w-6)/max(1,n-1) if n>1 else 1); y0=yf+m*.34; z0=z+rise*.34; b.box(2.2,3.4,z0-.4,z0+1.9,"whiter","whiter",cx=x,cy=y0+1.6); b.face([(x-.8,y0-.13,z0+.25),(x+.8,y0-.13,z0+.25),(x+.8,y0-.13,z0+1.65),(x-.8,y0-.13,z0+1.65)],"warm3" if i%2 else "glassa")
        for s in (-1,1): q=[(x,y0-.6,z0+3.1),(x+s*1.8,y0-.6,z0+2.2),(x+s*1.8,y0+4,z0+2.2),(x,y0+4,z0+3.1)]; b.face(q if s<0 else q[::-1],"azroof"); b.face(q if s>0 else q[::-1],"azroof")
        b.face([(x-1.4,y0-.2,z0+1.85),(x+1.4,y0-.2,z0+1.85),(x,y0-.2,z0+3)],"whiter")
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
    top=GF+FH*(fl-1); b.box(w-.2,d-.3,0,top,"lime","lime2",cx=cx,cy=cy+.15); front(b,cx,cy-d/2,w,fl,R); G=("azroofg","azroofh")
    if kind=="dorm": r_=min(w,d)*.24; hiproof(b,cx,cy,w,d,top+.3,r_,1.5); dormers(b,cx,cy,w,d,top+.6,r_,2 if w<30 else 3,1.5)
    elif kind=="cup": r_=min(w,d)*.26; hiproof(b,cx,cy,w,d,top+.3,r_,1.5,G); cupola(b,cx,cy,top+r_+.2,3.2); dormers(b,cx,cy,w,d,top+.6,r_,1 if w<24 else 2,1.5)
    elif kind=="long": r_=min(w,d)*.2; hiproof(b,cx,cy,w,d,top+.3,r_,1.4); lantern(b,cx,cy,w*.34,3.4,top+r_+.2,1.5); dormers(b,cx,cy,w,d,top+.6,r_,4,1.4)
    elif kind=="longN": r_=min(w,d)*.2; hiproof(b,cx,cy,w,d,top+.3,r_,1.2,G); lantern(b,cx,cy,3.4,d*.34,top+r_+.2,1.5,"y"); dormers(b,cx,cy,w,d,top+.6,r_,2,1.2)
    elif kind=="tower":   # an open veranda up top, under a second roof
        hiproof(b,cx,cy,w,d,top+.3,3,1.7); z=top+2.6; W2,D2=w*.56,d*.56; b.box(W2+2.4,D2+2.4,z-1.6,z,"whiter","deckt",cx=cx,cy=cy); b.box(W2-3,D2-3,z,z+3.4,"lime","lime2",cx=cx,cy=cy+.6); b.wins(b.rect(W2-3,D2-3,cx,cy+.6),z+.2,z+3.1,1,2.6,"warm3","whiter",.8,.9); [b.cyl(.34,z,z+3.5,"whiter",cx=cx-W2/2+W2*i/6,cy=cy+s*D2/2,n=8) for i in range(7) for s in (-1,1)]; b.box(W2,.1,z+.85,z+1,"whiter",cx=cx,cy=cy-D2/2-.4); hiproof(b,cx,cy,W2,D2,z+3.5,4.4,1.8,G); cupola(b,cx,cy,z+7.4,3.6)
        dormers(b,cx-w*.36,cy,8,d,top+.5,3,1,1.7); dormers(b,cx+w*.36,cy,8,d,top+.5,3,1,1.7)
    elif kind=="grand":   # the lobby: three roofs stacked up, glass between them, a cupola on top
        hiproof(b,cx,cy,w,d,top+.3,3.4,1.8); z=top+2.2; b.box(w*.64,d*.62,z-1,z+3,"lime","lime2",cx=cx,cy=cy); b.wins(b.rect(w*.64,d*.62,cx,cy),z+.3,z+2.8,1,2.4,"warm3","whiter",.84,.9); hiproof(b,cx,cy,w*.64,d*.62,z+3,3.4,1.7,G); z+=5; b.box(w*.32,d*.3,z-1,z+2.6,"whiter","lime2",cx=cx,cy=cy); b.wins(b.rect(w*.32,d*.3,cx,cy),z+.5,z+2.4,1,2,"glassa","whiter",.86,.9); hiproof(b,cx,cy,w*.32,d*.3,z+2.6,2.8,1.3); cupola(b,cx,cy,z+5.2,2.6); dormers(b,cx,cy,w,d,top+.5,3.4,4,1.8)
def low(b,cx,cy,w,d,h=4.6,o=1.8,R=None,open_=False,rise=None):
    """a one story pavilion under a teal hip roof"""
    if open_: [b.box(.9,.9,0,h,"whiter","whiter",cx=cx+sx*(w/2-.6),cy=cy+sy*(d/2-.6)) for sx in (-1,-.33,.33,1) for sy in (-1,1)]; b.box(w-2,d-2,0,.3,"deckw","teakl",cx=cx,cy=cy); b.box(w*.5,2,.3,1.4,"teak","lime2",cx=cx,cy=cy+d*.18)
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
