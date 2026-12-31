"""Flat pictures for the signs, banners and screens at the Sports Resort. The athletes are made up."""
from PIL import Image, ImageDraw, ImageFont
import math
GF="/usr/share/fonts/truetype/google-fonts/"; F=lambda s:ImageFont.truetype(GF+"Poppins-Bold.ttf",s)
RED=(206,38,45); LR=(255,77,66); BK=(20,21,27); NV=(27,38,74); WH=(250,248,244); SK=((222,164,120),(140,90,60),(240,190,150))
def text(d,xy,t,s,c): d.text(xy,t,font=F(s),fill=c,anchor="mm")
def man(d,cx,cy,h,kind,num,flip=1):
    """a big flat athlete: thick rounded arms and legs, with the head and gear of his sport"""
    P=lambda x,y:(cx+flip*x*h,cy+y*h); w=lambda v:max(2,int(v*h))
    def limb(pts,r,c): 
        q=[P(*p) for p in pts]; d.line(q,fill=c,width=w(r),joint="curve"); [d.ellipse((x-r*h/2,y-r*h/2,x+r*h/2,y+r*h/2),fill=c) for x,y in q]
    sh,pt,sk={"bb":(WH,RED,SK[1]),"fb":(RED,WH,SK[0]),"base":(NV,WH,SK[2]),"soc":(LR,NV,SK[1])}[kind]
    arms={"bb":(((.09,-.24),(.2,-.36),(.17,-.5)),((-.09,-.22),(-.2,-.12),(-.15,-.01))),"fb":(((.1,-.24),(.24,-.27),(.24,-.44)),((-.1,-.23),(-.23,-.16),(-.3,-.24))),"base":(((.09,-.23),(.18,-.33),(.1,-.4)),((-.09,-.22),(-.02,-.36),(.08,-.4))),"soc":(((.1,-.23),(.24,-.17),(.32,-.26)),((-.1,-.23),(-.24,-.2),(-.31,-.1)))}[kind]
    legs={"bb":(((.05,.05),(.2,.17),(.1,.34)),((-.05,.05),(-.12,.25),(-.26,.38))),"fb":(((.05,.05),(.18,.2),(.24,.42)),((-.05,.05),(-.17,.21),(-.31,.36))),"base":(((.05,.05),(.15,.24),(.25,.44)),((-.05,.05),(-.15,.23),(-.24,.44))),"soc":(((.05,.05),(.2,.12),(.37,.1)),((-.05,.05),(-.07,.25),(-.12,.45)))}[kind]
    for l in legs: limb(l,.098,pt if kind!="bb" else sk); limb(l[-1:]+((l[-1][0]+.05,l[-1][1]+.01),),.07,(25,25,30))
    if kind=="bb": [limb((l[0],((l[0][0]+l[1][0])/2,(l[0][1]+l[1][1])/2)),.13,pt) for l in legs]
    limb(arms[1],.07,sk); limb(arms[1][:1]+(((arms[1][0][0]+arms[1][1][0])/2,(arms[1][0][1]+arms[1][1][1])/2),),.09,sh)
    d.polygon([P(-.13,-.29),P(.13,-.29),P(.09,.06),P(-.09,.06)],fill=sh); limb(((-.1,-.26),(.1,-.26)),.08,sh); limb(((-.06,.05),(.06,.05)),.08,pt)
    limb(arms[0],.07,sk); limb(arms[0][:1]+(((arms[0][0][0]+arms[0][1][0])/2,(arms[0][0][1]+arms[0][1][1])/2),),.09,sh)
    x,y=P(0,-.4); r=.07*h; d.ellipse((x-r,y-r*1.1,x+r,y+r*1.1),fill=sk)
    if kind=="fb": d.pieslice((x-r*1.25,y-r*1.4,x+r*1.25,y+r*1.1),150,390,fill=RED); d.line([P(.03,-.37),P(.09,-.36)],fill=WH,width=w(.014)); bx,by=P(.25,-.49); d.ellipse((bx-.075*h,by-.045*h,bx+.075*h,by+.045*h),fill=(150,84,46)); d.line([(bx-.03*h,by),(bx+.03*h,by)],fill=WH,width=w(.01))
    if kind=="base": d.pieslice((x-r*1.15,y-r*1.35,x+r*1.15,y+r*.9),180,360,fill=NV); d.line([P(0,-.415),P(.11,-.41)],fill=NV,width=w(.026)); d.line([P(.1,-.38),P(-.12,-.62)],fill=(214,168,104),width=w(.04))
    if kind=="bb": bx,by=P(.16,-.57); q=.065*h; d.ellipse((bx-q,by-q,bx+q,by+q),fill=(238,128,52)); d.line([(bx-q,by),(bx+q,by)],fill=(60,30,20),width=w(.009)); d.line([(bx,by-q),(bx,by+q)],fill=(60,30,20),width=w(.009))
    if kind=="soc": bx,by=P(.46,.06); q=.055*h; d.ellipse((bx-q,by-q,bx+q,by+q),fill=WH); d.ellipse((bx-q*.4,by-q*.4,bx+q*.4,by+q*.4),fill=(30,30,36))
    text(d,P(0,-.14),num,w(.13),WH if kind!="bb" else RED)
def bg(W,H,c1,c2,k=5):
    im=Image.new("RGB",(W,H),c1); d=ImageDraw.Draw(im); s=W*.28
    for i in range(-3,k+6): y=i*H/k; d.polygon([(0,y+W*.9),(W,y),(W,y+s),(0,y+W*.9+s)],fill=tuple(int(a+(b-a)*(.35+.65*((i%3)/2))) for a,b in zip(c1,c2)) if i%2 else c1)
    return im,d
def tall():   # the giant banner on the slab
    W,H=560,1500; im,d=bg(W,H,(66,14,28),(190,30,40),5); d.rectangle((0,0,W,300),fill=BK); text(d,(W/2,120),"ESPN",190,LR); text(d,(W/2,238),"SPORTS RESORT",58,WH)
    man(d,215,560,430,"fb","12"); man(d,345,925,420,"bb","5"); man(d,215,1290,430,"base","7"); im.save("tex/tall.png")
def pair(i,k,n,c,f=1): im,d=bg(300,660,*c,3); man(d,146,350,400,k,n,f); im.save(f"tex/p{i}.png")
def sign(name,W,H,lines,frame=True):
    im=Image.new("RGB",(W,H),BK); d=ImageDraw.Draw(im)
    if frame: d.rectangle((0,0,W-1,H-1),outline=LR,width=max(4,W//110))
    for y,t,s,c in lines: text(d,(W/2,y),t,s,c)
    im.save(f"tex/{name}.png")
def board():
    im,d=bg(1500,460,(120,22,34),(206,38,45),2); text(d,(560,180),"TOUCHDOWN",168,WH); text(d,(560,320),"BLAZE 21    RIPTIDE 17",78,(255,214,120)); cx,cy=1260,215
    d.ellipse((cx-170,cy-100,cx+170,cy+100),fill=(196,104,52)); d.line([(cx-70,cy),(cx+70,cy)],fill=WH,width=14); [d.line([(cx+u,cy-26),(cx+u,cy+26)],fill=WH,width=11) for u in (-54,-27,0,27,54)]; [d.arc((cx+s*120-60,cy-110,cx+s*120+60,cy+110),70 if s<0 else 250-0,110 if s<0 else 290,fill=WH,width=10) for s in ()]
    d.rectangle((0,410,1499,459),fill=(236,232,224)); text(d,(750,436),"ESPN STADIUM   4TH QUARTER   2:07",34,RED); d.rectangle((0,0,1499,459),outline=BK,width=10); im.save("tex/board.png")
    sign("garage",1200,290,((102,"ESPN STADIUM",118,LR),(222,"GARAGE",96,WH)))
if __name__=="__main__":
    import os; os.makedirs("tex",exist_ok=True); A,B_=((66,14,28),(200,34,42)),((20,24,48),(150,26,44)); tall(); [pair(i,*a) for i,a in enumerate((("fb","12",B_),("bb","5",A),("base","7",B_),("soc","9",A),("bb","21",A,-1),("fb","80",B_,-1)))]
    sign("roof",1200,470,((92,"ELEMENTAL",92,WH),(236,"ESPN",200,LR),(388,"SPORTS RESORT",92,WH))); sign("road",900,420,((78,"ELEMENTAL",76,WH),(208,"ESPN",170,LR),(346,"SPORTS RESORT",76,WH)),False); sign("stad",900,420,((90,"ESPN",120,LR),(212,"STADIUM",130,WH),(346,"EVENT PARKING",70,WH)),False); sign("play",1300,120,((62,"PLAY. STAY. BELONG.",86,WH),),False); im=Image.open("tex/play.png"); px=im.load()
    im=Image.new("RGB",(1300,120),RED); d=ImageDraw.Draw(im); text(d,(650,62),"PLAY. STAY. BELONG.",84,WH); im.save("tex/play.png")
    sign("hqb",1200,300,((158,"ESPN",290,LR),)); sign("hq",1200,300,((112,"ESPN",170,LR),(234,"HEADQUARTERS",92,WH))); sign("hqm",1200,300,((100,"MEMBERS",118,WH),(218,"LOUNGE",118,LR))); sign("hqr",900,420,((82,"ESPN",130,LR),(196,"HEADQUARTERS",92,WH),(330,"MEMBERS LOUNGE",80,WH)),False); sign("gate",700,130,((68,"ESPN STADIUM",84,WH),)); sign("beer",520,130,((68,"BEER GARDEN",70,(255,206,110)),)); sign("prem",420,140,((48,"PREMIUM",60,WH),(104,"PARKING",40,LR))); board()
    im=Image.new("RGB",(150,900),(226,223,216)); d=ImageDraw.Draw(im); [text(d,(75,170+i*185),c,150,RED) for i,c in enumerate("ESPN")]; im.save("tex/vert.png")
    im=Image.new("RGB",(200,560),RED); d=ImageDraw.Draw(im); d.polygon([(0,300),(200,180),(200,560),(0,560)],fill=BK); man(d,100,350,240,"fb","12"); text(d,(100,80),"PLAY",66,WH); im.save("tex/flag0.png"); im=Image.new("RGB",(200,560),BK); d=ImageDraw.Draw(im); d.polygon([(0,300),(200,180),(200,560),(0,560)],fill=RED); man(d,100,350,240,"bb","5"); text(d,(100,80),"STAY",66,WH); im.save("tex/flag1.png")
    sheet=Image.new("RGB",(2100,1000),(120,120,120)); x=0
    for n in ("tall","p0","p1","p2","p3","p4","p5"): q=Image.open(f"tex/{n}.png"); q=q.resize((int(q.width*.62),int(q.height*.62))); sheet.paste(q,(x,0)); x+=q.width+8
    y=430; x=360
    for n in ("roof","road","board","play","gate","beer","prem","vert","flag0"): q=Image.open(f"tex/{n}.png"); q=q.resize((int(q.width*.42),int(q.height*.42))); (x,y)=(360,y+205) if x+q.width>2090 else (x,y); sheet.paste(q,(x,y)); x+=q.width+8
    sheet.save("z.png")
