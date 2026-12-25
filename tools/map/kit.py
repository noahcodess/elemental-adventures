"""Map drawing kit. Everything is seen from high above with a slight tilt: a building shows its whole roof plus a strip of its front.
x goes right, y goes down (toward the viewer). A footprint is (x, y, width, depth); h is how tall it looks."""
import math, random
f=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
def shade(c,k):
    r=[int(c[i:i+2],16) for i in (1,3,5)]; r=[int(v*(1+k)) if k<0 else int(v+(255-v)*k) for v in r]; return "#%02x%02x%02x"%tuple(max(0,min(255,v)) for v in r)
class Scene:
    def __init__(s): s.g=[]; s.it=[]; s.R=random.Random(7)
    def ground(s,x): s.g.append(x)
    def add(s,y,x): s.it.append((y,x))
    def out(s): return "".join(s.g)+"".join(x for _,x in sorted(s.it,key=lambda t:t[0]))
def P(pts,c,e=""): return f'<path d="M{" ".join(f(a)+","+f(b) for a,b in pts)}Z" fill="{c}" {e}/>'
def D(d,c,e=""): return f'<path d="{d}" fill="{c}" {e}/>'
def L(d,c,w,e=""): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def RC(x,y,w,h,c,r=0,e=""): return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"'+(f' rx="{f(r)}"' if r else '')+f' {e}/>'
def EL(x,y,a,b,c,e=""): return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(a)}" ry="{f(b)}" fill="{c}" {e}/>'
def smooth(pts,close=True):
    n=len(pts); d=f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n if close else n-1):
        g=lambda k:pts[k%n] if close else pts[max(0,min(n-1,k))]
        a,b,c,e=g(i-1),g(i),g(i+1),g(i+2); d+=f"C{f(b[0]+(c[0]-a[0])/6)} {f(b[1]+(c[1]-a[1])/6)} {f(c[0]-(e[0]-b[0])/6)} {f(c[1]-(e[1]-b[1])/6)} {f(c[0])} {f(c[1])}"
    return d+("Z" if close else "")
def shadow(x,y,w,d,h): k=h*.5; return P([(x+w,y-2),(x+w+k,y+k*.35),(x+w+k,y+d+k*.35),(x+k,y+d+k*.35),(x,y+d)],"#1d3b3a",'opacity=".2"')
def windows(x,y,w,h,rows,cols,c="#fff2c4",door=None,ww=.5,wh=.52):
    o="";cw=w/cols;rh=h/rows
    for r in range(rows):
        for k in range(cols): o+=RC(x+cw*(k+.5-ww/2),y+rh*(r+.5-wh/2),cw*ww,rh*wh,c,min(cw,rh)*.08)
    if door: o+=RC(x+w/2-door/2,y+h-door*1.25,door,door*1.25,"#5b3a2a",door*.2)
    return o
def box(S,x,y,w,d,h,roof,wall,win=None,style="flat",rh=None,wc="#fff2c4",door=None,awn=None,trim=None,units=0,zz=0):
    """style: flat, gx (ridge runs left-right), gy (gable end faces you), hip, saw"""
    o=shadow(x,y,w,d,h); F=y+d; T=y-h; B=F-h; rh=rh if rh is not None else min(w,d)*.3
    o+=RC(x,B,w,h,wall)
    if win: o+=windows(x+w*.03,B+h*.08,w*.94,h*(.84 if not awn else .58),win[0],win[1],wc,None)
    if door: o+=RC(x+w/2-door/2,F-door*1.3,door,door*1.3,"#4a3040",door*.15)
    if style=="flat":
        t=max(1,min(w,d)*.05); o+=RC(x,T,w,d,shade(roof,.28))+RC(x+t,T+t,w-2*t,d-2*t,roof)+RC(x+t,T+t,w-2*t,t*1.1,shade(roof,-.18))
        for i in range(units): u=min(w,d)*.13; ux=x+w*(.2+.6*S.R.random()); uy=T+d*(.25+.4*S.R.random()); o+=RC(ux,uy+u*.7,u*1.3,u*.5,shade(roof,-.35))+RC(ux,uy,u*1.3,u*.8,"#e6ebf0")
    elif style=="gx":
        e=min(w,d)*.05; m=T+d/2-rh; o+=P([(x-e,T),(x+w+e,T),(x+w+e,m),(x-e,m)],shade(roof,.2))+P([(x-e,m),(x+w+e,m),(x+w+e,B+e),(x-e,B+e)],roof)+L(f"M{f(x-e)} {f(m)}H{f(x+w+e)}",shade(roof,.45),e*.8)
        for k in (1,2): yy=m+(B-m)*k/3; o+=L(f"M{f(x)} {f(yy)}H{f(x+w)}",shade(roof,-.12),e*.5)
    elif style=="gy":
        e=min(w,d)*.05; c=x+w/2; o+=P([(x,B+.5),(c,B-rh),(x+w,B+.5)],wall)+P([(x-e,T),(c,T-rh),(c,B-rh-e),(x-e,B+e)],shade(roof,.12))+P([(x+w+e,T),(c,T-rh),(c,B-rh-e),(x+w+e,B+e)],shade(roof,-.14))+L(f"M{f(x-e)} {f(B+e)}L{f(c)} {f(B-rh-e)}L{f(x+w+e)} {f(B+e)}",trim or shade(roof,.5),e*1.1); o+=EL(c,B-rh*.36,w*.08,w*.08,wc)
    elif style=="hip":
        e=min(w,d)*.05; i=min(w*.5,d*.5); m=T+d/2-rh; a,b=(x-e,T),(x+w+e,T); c2,d2=(x+w+e,B+e),(x-e,B+e); p,q=(x+i,m),(x+w-i,m)
        o+=P([a,b,q,p],shade(roof,.22))+P([a,p,d2],shade(roof,.1))+P([b,q,c2],shade(roof,-.18))+P([d2,p,q,c2],roof)
    elif style=="saw":
        n=max(2,round(w/(d*.55))); k=w/n
        o+=RC(x,T,w,d,roof)
        for i in range(n): a=x+i*k; o+=P([(a,T),(a+k*.62,T-rh),(a+k*.62,B-rh),(a,B)],shade(roof,.15))+P([(a+k*.62,T-rh),(a+k,T),(a+k,B),(a+k*.62,B-rh)],"#a9d3de")+P([(a,B+.5),(a+k*.62,B-rh),(a+k,B+.5)],wall)
    if awn:
        n=max(4,round(w/(h*.32))); k=w/n; ay=F-h*.42; ah=h*.2
        for i in range(n): c=awn if i%2==0 else "#ffffff"; o+=P([(x+i*k,ay),(x+(i+1)*k,ay),(x+(i+1)*k+(i+1-n/2)*.02*k,ay+ah),(x+i*k,ay+ah)],c)+EL(x+(i+.5)*k,ay+ah,k/2,ah*.35,c)
    if trim and style!="gy": o+=RC(x,B,w,max(.6,h*.05),trim)
    S.add(F+zz,o); return o
def cyl(S,x,y,r,h,roof,wall,cone=0,dome=0,win=None,wc="#fff2c4",band=None,zz=0,sh=True):
    q=r*.8; o=(EL(x+h*.3,y+h*.12,r*1.05,q,"#1d3b3a",'opacity=".2"') if sh else ""); T=y-h
    o+=D(f"M{f(x-r)} {f(T)}V{f(y)}A{f(r)} {f(q)} 0 0 0 {f(x+r)} {f(y)}V{f(T)}Z",wall)+D(f"M{f(x+r*.35)} {f(T)}V{f(y+q*.94)}A{f(r)} {f(q)} 0 0 0 {f(x+r)} {f(y)}V{f(T)}Z","#1d1b3a",'opacity=".13"')
    if band:
        n=band[0]
        for i in range(1,n,2): a=T+h*i/n; b=T+h*(i+1)/n; o+=D(f"M{f(x-r)} {f(a)}A{f(r)} {f(q)} 0 0 0 {f(x+r)} {f(a)}V{f(b)}A{f(r)} {f(q)} 0 0 1 {f(x-r)} {f(b)}Z",band[1])
    if win:
        for i in range(win[0]):
            for k in range(win[1]): a=(k+.5)/win[1]*2-1; o+=RC(x+a*r*.86-r*.07,T+q*math.sqrt(max(0,1-a*a*.74))+h*(i+.3)/win[0]*.8,r*.14,h*.34/win[0],wc)
    o+=EL(x,T,r,q,shade(roof,.25) if not cone else roof)+(EL(x,T,r*.88,q*.88,roof) if not cone else "")
    if cone: e=r*1.12; o+=D(f"M{f(x-e)} {f(T)}A{f(e)} {f(q*1.12)} 0 0 0 {f(x+e)} {f(T)}L{f(x)} {f(T-cone)}Z",roof)+D(f"M{f(x+e*.2)} {f(T+q*1.09)}A{f(e)} {f(q*1.12)} 0 0 0 {f(x+e)} {f(T)}L{f(x)} {f(T-cone)}Z",shade(roof,-.2))
    if dome: o+=D(f"M{f(x-r*.9)} {f(T)}C{f(x-r*.9)} {f(T-dome*1.25)} {f(x+r*.9)} {f(T-dome*1.25)} {f(x+r*.9)} {f(T)}A{f(r*.9)} {f(q*.9)} 0 0 1 {f(x-r*.9)} {f(T)}Z",roof)+EL(x-r*.3,T-dome*.45,r*.24,dome*.2,"#ffffff",'opacity=".5"')
    S.add(y+q*.6+zz,o); return o
# ── plants: drawn once, stamped many times
DEFS='''<g id="t0"><ellipse cx="4" cy="1" rx="11" ry="6" fill="#1d3b3a" opacity=".22"/><rect x="-1.4" y="-5" width="2.8" height="7" fill="#7a5233"/><circle cy="-11" r="10" fill="#3c8a4b"/><circle cx="-2" cy="-13" r="7.6" fill="#56a85a"/><circle cx="-4" cy="-15.5" r="3.6" fill="#7cc46c"/></g>
<g id="t1"><ellipse cx="4" cy="1" rx="10" ry="5.5" fill="#1d3b3a" opacity=".22"/><rect x="-1.4" y="-4" width="2.8" height="6" fill="#7a5233"/><circle cx="-4" cy="-8" r="7" fill="#2f7a48"/><circle cx="5" cy="-8" r="6.6" fill="#2f7a48"/><circle cy="-13" r="7.8" fill="#3f9553"/><circle cx="-2.4" cy="-15" r="4.4" fill="#62b162"/></g>
<g id="t2"><ellipse cx="4" cy="1" rx="8" ry="4.4" fill="#1d3b3a" opacity=".22"/><rect x="-1.2" y="-3" width="2.4" height="5" fill="#6d472c"/><path d="M-8 -3L0 -15L8 -3Q0 1 -8 -3Z" fill="#27694a"/><path d="M-6.4 -9L0 -20L6.4 -9Q0 -5.6 -6.4 -9Z" fill="#2f7d55"/><path d="M-4.6 -15L0 -25L4.6 -15Q0 -12.4 -4.6 -15Z" fill="#3f9466"/><path d="M-4 -15.4L0 -25V-14Z" fill="#6bb585"/></g>
<g id="t3"><ellipse cx="4" cy="1" rx="10" ry="5.5" fill="#1d3b3a" opacity=".2"/><rect x="-1.3" y="-4" width="2.6" height="6" fill="#7a5233"/><circle cy="-10" r="9.4" fill="#5c9a3c"/><circle cx="-2" cy="-12" r="7" fill="#7db94e"/><circle cx="-3.6" cy="-14" r="3.2" fill="#a4d36c"/></g>
<g id="pm"><ellipse cx="5" cy=".5" rx="8" ry="3.4" fill="#1d3b3a" opacity=".2"/><path d="M-1 1Q.6 -8 -.6 -17L1.4 -17Q2.4 -8 1.4 1Z" fill="#a9794a"/><path d="M0 -17Q-6 -23 -12 -17Q-7 -19 0 -16ZM0 -17Q6 -24 12.5 -18Q7 -19 0 -16ZM0 -17Q-9 -18 -10.5 -9.5Q-6 -15 0 -16ZM0 -17Q8 -18 10.5 -10Q6 -15 0 -16ZM0 -17Q-3 -26 -7 -25.5Q-3 -22 -.4 -16ZM0 -17Q4 -26 7.5 -24.5Q3 -22 .4 -16ZM0 -17Q-3 -13 -3.4 -8Q1 -11 .8 -16Z" fill="#3f9a50"/><path d="M0 -17Q-6 -23 -12 -17Q-6 -20.5 0 -17ZM0 -17Q4 -26 7.5 -24.5Q3.4 -23 0 -17Z" fill="#7cc865"/></g>
<g id="bu"><ellipse cx="1.4" cy=".6" rx="5" ry="2.4" fill="#1d3b3a" opacity=".2"/><circle cx="-2" cy="-1.6" r="2.8" fill="#3f8f4f"/><circle cx="2" cy="-1.8" r="3" fill="#3f8f4f"/><circle cy="-3.2" r="2.8" fill="#63b061"/></g>
<g id="um"><ellipse cx="2" cy=".6" rx="5" ry="2.4" fill="#1d3b3a" opacity=".2"/><rect x="-.4" y="-6" width=".8" height="7" fill="#fff"/><path d="M-5.6 -5.6Q0 -13 5.6 -5.6Q0 -2.6 -5.6 -5.6Z" fill="currentColor"/><path d="M-1.9 -4.4Q-1.6 -8.6 0 -9.4Q1.6 -8.6 1.9 -4.4Q0 -3.6 -1.9 -4.4Z" fill="#fff"/></g>
<g id="car"><rect x="-2.4" y="-4.4" width="6" height="9.4" rx="1.4" fill="#1d3b3a" opacity=".25"/><rect x="-3" y="-5" width="6" height="9.6" rx="1.7" fill="currentColor"/><rect x="-2.3" y="-2.6" width="4.6" height="2" rx=".5" fill="#d7eef8"/><rect x="-2.3" y="1.7" width="4.6" height="1.4" rx=".5" fill="#b8d6e4"/></g>'''
def use(S,i,x,y,s=1,c=None): S.add(y,f'<use href="#{i}" transform="translate({f(x)} {f(y)}) scale({f(s) if s>=1 else "%.2f"%s})"'+(f' color="{c}"' if c else '')+'/>')
CARS=("#e2574c","#ffffff","#3f7fc9","#2b2f3a","#c9ced6","#ffffff","#8d96a5","#f0b23c","#4fa67a")
def parking(S,x,y,w,h,seed=1,full=.72,k=1):
    R=random.Random(seed); S.ground(RC(x-3,y-3,w+6,h+6,"#d9dccb",6)+RC(x,y,w,h,"#8f95a3",4))
    rows=max(1,int((h-6)//(26*k))); gap=(h-6)/rows
    for r in range(rows):
        yy=y+3+gap*(r+.5); n=int((w-14)//(9*k)); d=""
        for i in range(n+1): d+=f"M{f(x+7+i*9*k)} {f(yy-9*k)}v{f(18*k)}"
        S.ground(L(d+f"M{f(x+7)} {f(yy)}h{f(n*9*k)}","#ffffff",.8*k,'opacity=".7"'))
        for i in range(n):
            for s in (-1,1):
                if R.random()<full: S.ground(f'<use href="#car" transform="translate({f(x+11.5*k+(7-7*k)+i*9*k)} {f(yy+s*4.9*k)}) scale({f(.82*k)[:4]})" color="{R.choice(CARS)}"/>')
def boat(S,x,y,s,c="#ffffff",top="#e2574c",flip=1):
    X=lambda v:x+v*s*flip; Y=lambda v:y+v*s
    S.add(y,L(f"M{f(X(-16))} {f(Y(3))}Q{f(X(-26))} {f(Y(5))} {f(X(-38))} {f(Y(3))}M{f(X(-15))} {f(Y(6))}Q{f(X(-24))} {f(Y(9))} {f(X(-32))} {f(Y(8))}","#ffffff",1.4*s,'opacity=".75"')+D(f"M{f(X(-15))} {f(Y(-3))}H{f(X(9))}Q{f(X(16))} {f(Y(-1))} {f(X(19))} {f(Y(2))}Q{f(X(12))} {f(Y(8))} {f(X(6))} {f(Y(8))}H{f(X(-15))}Z",c)+D(f"M{f(X(-15))} {f(Y(4))}H{f(X(16))}Q{f(X(11))} {f(Y(8))} {f(X(6))} {f(Y(8))}H{f(X(-15))}Z",shade(top,-.1))+RC(min(X(-11),X(6)),Y(-9),17*s,7*s,"#d7eef8")+RC(min(X(-13),X(8)),Y(-13),21*s,6*s,top,2*s))
def fountain(S,x,y,r,jets=1):
    o=EL(x,y+r*.08,r*1.12,r*.92,"#e9e2d2")+EL(x,y,r,r*.8,"#5fc4e2")+EL(x,y,r*.66,r*.52,"#8fdcee")
    for i in range(jets):
        a=i/jets*6.283; jx=x+(math.cos(a)*r*.5 if jets>1 else 0); jy=y+(math.sin(a)*r*.4 if jets>1 else 0); h=r*(1.1 if jets==1 else .7)
        o+=L(f"M{f(jx)} {f(jy)}Q{f(jx-h*.1)} {f(jy-h)} {f(jx-h*.34)} {f(jy-h*.2)}M{f(jx)} {f(jy)}Q{f(jx+h*.1)} {f(jy-h)} {f(jx+h*.34)} {f(jy-h*.2)}M{f(jx)} {f(jy)}V{f(jy-h*.8)}","#ffffff",r*.1,'opacity=".9"')
    S.add(y,o)
