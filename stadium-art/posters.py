# Made-up athletes for the big wall banners, plus the field and court textures
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
F='/usr/share/fonts/truetype/google-fonts/'
def limb(d,a,b,ra,rb,c):
    ax,ay=a;bx,by=b;t=math.atan2(by-ay,bx-ax);n=(math.sin(t),-math.cos(t));d.polygon([(ax+n[0]*ra,ay+n[1]*ra),(bx+n[0]*rb,by+n[1]*rb),(bx-n[0]*rb,by-n[1]*rb),(ax-n[0]*ra,ay-n[1]*ra)],fill=c)
    for (x,y),r in((a,ra),(b,rb)): d.ellipse([x-r,y-r,x+r,y+r],fill=c)
# joints in a 100 x 160 box: head, neck, hips, shoulders L/R, elbows, hands, hips L/R, knees, feet
P={
'football':dict(head=(52,30),neck=(50,40),hip=(47,82),sl=(38,45),sr=(63,46),el=(22,52),er=(80,36),hl=(16,38),hr=(84,14),pl=(42,84),pr=(53,84),kl=(28,106),kr=(66,108),fl=(18,136),fr=(76,138),ball=(86,9,'f'),helmet=1),
'basketball':dict(head=(50,34),neck=(49,44),hip=(46,86),sl=(39,48),sr=(60,47),el=(26,62),er=(70,28),hl=(34,76),hr=(76,8),pl=(41,88),pr=(52,88),kl=(26,102),kr=(66,104),fl=(36,126),fr=(60,130),ball=(80,3,'b')),
'baseball':dict(head=(46,34),neck=(47,43),hip=(52,84),sl=(37,48),sr=(58,48),el=(50,58),er=(72,54),hl=(70,42),hr=(74,38),pl=(46,86),pr=(58,86),kl=(30,108),kr=(72,108),fl=(20,138),fr=(84,136),bat=((72,40),(98,4)),cap=1),
'soccer':dict(head=(44,32),neck=(45,41),hip=(50,80),sl=(34,46),sr=(56,45),el=(18,38),er=(74,54),hl=(6,46),hr=(88,46),pl=(44,82),pr=(55,82),kl=(40,108),kr=(76,98),fl=(34,138),fr=(94,112),ball=(98,122,'s')),
'tennis':dict(head=(46,36),neck=(46,46),hip=(46,88),sl=(35,50),sr=(56,48),el=(24,36),er=(70,34),hl=(18,18),hr=(80,16),pl=(41,90),pr=(51,90),kl=(34,112),kr=(60,112),fl=(30,140),fr=(70,136),racket=((80,16),(92,-4)))}
def athlete(im,kind,box,skin,shirt,pant,num,hair=(22,16,14)):
    p=P[kind];x0,y0,s=box;q=lambda a:(x0+a[0]*s,y0+a[1]*s);W=im.size
    def draw(d,sk,sh,pt,hr,sock,off=(0,0)):
        o=lambda a:(q(a)[0]+off[0],q(a)[1]+off[1])
        r=s
        limb(d,o(p['sl']),o(p['el']),5.2*r,4*r,sh);limb(d,o(p['el']),o(p['hl']),3.8*r,2.8*r,sk)
        limb(d,o(p['pl']),o(p['kl']),7.4*r,5.4*r,pt);limb(d,o(p['kl']),o(p['fl']),4.8*r,3.2*r,sock)
        limb(d,o(p['pr']),o(p['kr']),7.4*r,5.4*r,pt);limb(d,o(p['kr']),o(p['fr']),4.8*r,3.2*r,sock)
        for f,dx in((p['fl'],-5),(p['fr'],6)): limb(d,o(f),o((f[0]+dx,f[1]+2.5)),3.4*r,2.6*r,(240,240,244) if off==(0,0) else sh)
        d.polygon([o((p['sl'][0]-4,p['sl'][1]-3)),o((p['neck'][0],p['neck'][1]-2)),o((p['sr'][0]+4,p['sr'][1]-3)),o((p['pr'][0]+6,p['pr'][1]+1)),o((p['pl'][0]-6,p['pl'][1]+1))],fill=sh)
        for a in('sl','sr'): limb(d,o(p[a]),o(p[a]),(7 if p.get('helmet') else 5.4)*r,(7 if p.get('helmet') else 5.4)*r,sh)
        limb(d,o(p['sr']),o(p['er']),5.2*r,4*r,sh);limb(d,o(p['er']),o(p['hr']),3.8*r,2.8*r,sk)
        for a in('hl','hr'): limb(d,o(p[a]),o(p[a]),3.4*r,3.4*r,sk)
        h=o(p['head']);limb(d,o(p['neck']),h,3.6*r,3.6*r,sk);d.ellipse([h[0]-6*r,h[1]-7.4*r,h[0]+6*r,h[1]+7*r],fill=sk)
        if p.get('helmet'): d.ellipse([h[0]-8.2*r,h[1]-9*r,h[0]+8*r,h[1]+6*r],fill=sh);d.rectangle([h[0]+1*r,h[1]-2*r,h[0]+8*r,h[1]+3*r],fill=(26,28,34) if off==(0,0) else sh);d.line([h[0]+3*r,h[1]+5*r,h[0]+9.5*r,h[1]+5*r,h[0]+9.5*r,h[1]],fill=(230,230,234) if off==(0,0) else sh,width=max(1,int(1.2*r)))
        elif p.get('cap'): d.pieslice([h[0]-7*r,h[1]-8.6*r,h[0]+7*r,h[1]+5*r],180,360,fill=sh);d.rectangle([h[0]+2*r,h[1]-3*r,h[0]+12*r,h[1]-1.2*r],fill=sh)
        else: d.pieslice([h[0]-6.6*r,h[1]-8.6*r,h[0]+6.6*r,h[1]+4.6*r],175,365,fill=hr)
    lay=Image.new('RGBA',W,(0,0,0,0));d=ImageDraw.Draw(lay);r=s
    draw(d,*[(255,60,40)]*5,off=(-2.2*s,-1.2*s));draw(d,*[(255,236,220)]*5,off=(1.3*s,-1*s));draw(d,skin,shirt,pant,hair,skin if kind in('basketball','tennis') else pant)
    # soft shading: darker toward the feet and one side
    sh=Image.new('L',W,0);ds=ImageDraw.Draw(sh)
    for i in range(40): ds.rectangle([0,q((0,60+i*2.5))[1],W[0],q((0,62.5+i*2.5))[1]],fill=int(i*3.1))
    blk=Image.new('RGBA',W,(10,4,8,255));lay=Image.composite(Image.blend(lay,Image.composite(blk,lay,lay.split()[3]),.6),lay,sh) if False else lay
    if num:
        f=ImageFont.truetype(F+'Poppins-Bold.ttf',int(17*s));c=q(((p['sl'][0]+p['sr'][0]+p['hip'][0])/3,(p['sl'][1]+p['hip'][1])/2));d.text(c,str(num),font=f,fill=(250,250,252) if sum(shirt)<500 else (190,20,34),anchor='mm')
    if 'ball' in p:
        x,y=q(p['ball'][:2]);t=p['ball'][2]
        if t=='f': d.ellipse([x-8*r,y-4.6*r,x+8*r,y+4.6*r],fill=(140,70,35));d.line([x-3*r,y,x+3*r,y],fill=(245,245,245),width=int(1.2*r)+1)
        if t=='b': d.ellipse([x-9*r,y-9*r,x+9*r,y+9*r],fill=(236,112,40));d.line([x-9*r,y,x+9*r,y],fill=(40,20,10),width=int(r)+1);d.line([x,y-9*r,x,y+9*r],fill=(40,20,10),width=int(r)+1)
        if t=='s': d.ellipse([x-7*r,y-7*r,x+7*r,y+7*r],fill=(248,248,250));d.regular_polygon((x,y,3.2*r),5,fill=(25,25,30))
    if 'bat' in p: limb(d,q(p['bat'][0]),q(p['bat'][1]),1.4*r,3*r,(214,168,108))
    if 'racket' in p: a,b=map(q,p['racket']);limb(d,a,b,1.2*r,1.2*r,(230,230,235));d.ellipse([b[0]-7*r,b[1]-12*r,b[0]+9*r,b[1]+6*r],outline=(240,60,50),width=int(1.6*r)+1)
    im.alpha_composite(lay)
def bg(w,h,c1,c2,seed):
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
    for y in range(h): t=y/h;d.line([0,y,w,y],fill=tuple(int(a*(1-t)+b*t) for a,b in zip(c1,c2))+(255,))
    R=random.Random(seed);ov=Image.new('RGBA',(w,h),(0,0,0,0));o=ImageDraw.Draw(ov)
    for i in range(5): x=R.uniform(-.4,1)*w;q=R.uniform(.03,.13)*w;o.polygon([(x,h),(x+q,h),(x+q+h*.42,0),(x+h*.42,0)],fill=(235,28,40,R.randint(40,150)))
    g=Image.new('L',(w,h),0);ImageDraw.Draw(g).ellipse([-w*.2,h*.1,w*1.2,h*.75],fill=110);im.alpha_composite(Image.composite(Image.new('RGBA',(w,h),(200,40,46,120)),Image.new('RGBA',(w,h),(0,0,0,0)),g.filter(ImageFilter.GaussianBlur(w*.16))));im.alpha_composite(ov);return im
SK=[(226,168,130),(146,92,60),(96,58,38),(198,138,98)]
def banner(kind,i,w=420,h=980):
    im=bg(w,h,(26,8,14),(70,10,20) if i%2 else (12,14,26),i);athlete(im,kind,(w*.02,h*.17,w/104),SK[i%4],[(196,20,34),(28,34,48),(232,232,236),(210,60,30)][i%4],[(240,240,242),(196,20,34),(30,32,40),(24,26,34)][i%4],[12,7,24,9,31,88][i%6] if kind!='tennis' else 0);im.convert('RGB').save(f'b{i}.png')
for i,k in enumerate(['football','basketball','baseball','soccer','tennis','football','basketball','soccer']): banner(k,i)
# the tall wall on the hotel's corner tower: three athletes, one panel
w,h=900,2700;im=bg(w,h,(14,10,16),(48,8,16),40);d=ImageDraw.Draw(im)
f=ImageFont.truetype(F+'Poppins-Bold.ttf',250);d.text((w/2,230),'ESPN',font=f,fill=(238,32,44),anchor='mm');d.text((w/2,400),'SPORTS RESORT',font=ImageFont.truetype(F+'Poppins-Bold.ttf',88),fill=(255,255,255),anchor='mm')
athlete(im,'football',(20,560,5.6),SK[0],(196,20,34),(236,236,240),12);athlete(im,'basketball',(330,1130,5.6),SK[2],(236,236,240),(190,20,34),23);athlete(im,'baseball',(40,1690,5.8),SK[1],(28,36,58),(236,236,240),7)
for y in(1330,1900): d.line([0,y+170,w,y-170],fill=(238,32,44),width=9)
im.convert('RGB').save('tower.png')
# field: 120 yd x 53.3 yd plus sidelines, red end zones
S=16;W,H=int(132*S),int(76*S);im=Image.new('RGB',(W,H),(30,92,38));d=ImageDraw.Draw(im);X0,Y0=(W-109.7*S)/2,(H-48.8*S)/2;yd=.9144*S
for i in range(24): d.rectangle([X0+i*5*yd,0,X0+(i+1)*5*yd,H],fill=(38,112,46) if i%2 else (31,98,40))
for x in(0,110): d.rectangle([X0+x*yd,Y0,X0+(x+10)*yd,Y0+48.8*S],fill=(176,18,30))
for i in range(0,21): d.line([X0+(10+i*5)*yd,Y0,X0+(10+i*5)*yd,Y0+48.8*S],fill=(238,240,238),width=4)
d.rectangle([X0,Y0,X0+109.7*S,Y0+48.8*S],outline=(245,245,245),width=9)
for i in range(1,100):
    for yy in(.02,.38,.62,.98): d.line([X0+(10+i)*yd,Y0+48.8*S*yy-6,X0+(10+i)*yd,Y0+48.8*S*yy+6],fill=(235,238,235),width=2)
f=ImageFont.truetype(F+'Poppins-Bold.ttf',int(3.2*S))
for i,n in enumerate([10,20,30,40,50,40,30,20,10]):
    for yy in(.17,.83): d.text((X0+(20+i*10)*yd,Y0+48.8*S*yy),str(n),font=f,fill=(240,242,240),anchor='mm')
d.ellipse([W/2-9*S,H/2-9*S,W/2+9*S,H/2+9*S],fill=(176,18,30),outline=(245,245,245),width=8);d.text((W/2,H/2),'EA',font=ImageFont.truetype(F+'Poppins-Bold.ttf',int(9*S)),fill=(255,255,255),anchor='mm')
for x,t,a in((5,'ELEMENTAL',90),(115,'ELEMENTAL',270)):
    tt=Image.new('RGBA',(int(44*S),int(8*S)),(0,0,0,0));ImageDraw.Draw(tt).text((22*S,4*S),t,font=ImageFont.truetype(F+'Poppins-Bold.ttf',int(6.4*S)),fill=(255,255,255,255),anchor='mm');tt=tt.rotate(a,expand=True);im.paste(tt,(int(X0+x*yd-tt.width/2),int(H/2-tt.height/2)),tt)
im.save('field.png')
S=30;im=Image.new('RGB',(32*S,19*S),(28,32,44));d=ImageDraw.Draw(im);d.rectangle([2*S,2*S,30*S,17*S],fill=(176,24,36),outline=(245,245,245),width=5);d.line([16*S,2*S,16*S,17*S],fill=(245,245,245),width=5);d.ellipse([14.2*S,7.7*S,17.8*S,11.3*S],outline=(245,245,245),width=5)
for x,s in((2,1),(30,-1)): a=sorted([x*S,(x+s*5.8)*S]);d.rectangle([a[0],7*S,a[1],12*S],fill=(34,40,56),outline=(245,245,245),width=5);a=sorted([(x-6.7+1.5*s)*S,(x+6.7+1.5*s)*S]);d.arc([a[0],2.8*S,a[1],16.2*S],-90 if s>0 else 90,90 if s>0 else 270,fill=(245,245,245),width=5)
im.save('court.png')
# video board
im=bg(1600,620,(20,10,20),(120,14,28),7);d=ImageDraw.Draw(im);d.text((800,250),'GAME NIGHT',font=ImageFont.truetype(F+'Poppins-Bold.ttf',210),fill=(255,255,255),anchor='mm');d.text((800,450),'ESPN STADIUM',font=ImageFont.truetype(F+'Poppins-Bold.ttf',110),fill=(255,90,90),anchor='mm');im.convert('RGB').save('board.png')
s=Image.new('RGB',(8*230+720,1180));[s.paste(Image.open(f'b{i}.png').resize((220,618)),(i*230,0)) for i in range(8)];s.paste(Image.open('tower.png').resize((393,1180)),(1860,0));s.save('chk.png')
