# What's playing on the scoreboards, the LED ribbon and the fan zone ground
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';f=lambda s:ImageFont.truetype(F,int(s))
def grad(w,h,a,b,horiz=0):
    im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im);n=w if horiz else h
    for i in range(n): t=i/n;c=tuple(int(x*(1-t)+y*t) for x,y in zip(a,b));d.line([i,0,i,h] if horiz else [0,i,w,i],fill=c)
    return im
def slash(d,x,h,w,c,k=.45): d.polygon([(x,h),(x+w,h),(x+w+h*k,0),(x+h*k,0)],fill=c)
def ball(d,x,y,r):
    d.ellipse([x-r*1.5,y-r*.9,x+r*1.5,y+r*.9],fill=(150,72,34));d.ellipse([x-r*1.35,y-r*.8,x+r*1.1,y+r*.45],fill=(178,92,46));d.line([x-r*.6,y,x+r*.6,y],fill=(255,255,255),width=int(r*.12))
    for i in range(-2,3): d.line([x+i*r*.25,y-r*.2,x+i*r*.25,y+r*.2],fill=(255,255,255),width=int(r*.1))
# the big east board: very wide
W,H=3600,960;im=grad(W,H,(120,8,20),(30,4,12));d=ImageDraw.Draw(im)
for i in range(14): slash(d,i*300-300,H,90,(160,14,28) if i%2 else (92,6,18))
d.rectangle([0,0,W,120],fill=(12,12,16));d.rectangle([0,H-130,W,H],fill=(12,12,16))
d.text((W/2,430),'GAME DAY',font=f(430),fill=(255,255,255),anchor='mm');d.text((W/2,690),'FIELD DAY LEAGUE',font=f(120),fill=(255,214,80),anchor='mm')
for x,t,c,s in((430,'BLAZE',(255,96,40),21),(W-430,'RIPTIDE',(60,170,255),17)):
    d.rounded_rectangle([x-330,190,x+330,H-190],40,fill=(16,16,22));d.text((x,300),t,font=f(120),fill=c,anchor='mm');d.text((x,560),str(s),font=f(360),fill=(255,255,255),anchor='mm')
for i,t in enumerate(['4TH QUARTER','2:47','BALL ON 35','ESPN STADIUM','1ST AND 10']): d.text((360+i*720,H-65),t,font=f(76),fill=(255,255,255) if i%2==0 else (255,80,70),anchor='mm')
for i in range(5): d.text((360+i*720,60),'ESPN STADIUM',font=f(62),fill=(255,70,64),anchor='mm')
im.save('screenE.png')
W,H=2400,640;im=grad(W,H,(14,16,30),(90,8,22),1);d=ImageDraw.Draw(im)
for i in range(10): slash(d,1200+i*170,H,50,(130,12,26))
d.text((900,250),'TOUCHDOWN',font=f(250),fill=(255,255,255),anchor='mm');d.text((900,440),'BLAZE 21   RIPTIDE 17',font=f(96),fill=(255,214,80),anchor='mm');ball(d,2000,300,170);d.rectangle([0,H-90,W,H],fill=(200,18,32));d.text((W/2,H-46),'ESPN STADIUM   4TH QUARTER   2:47',font=f(58),fill=(255,255,255),anchor='mm');im.save('screenW.png')
W,H=2048,128;im=grad(W,H,(214,14,28),(150,6,18));d=ImageDraw.Draw(im);d.text((470,64),'ESPN STADIUM',font=f(92),fill=(255,255,255),anchor='mm');d.text((1500,64),'WELCOME FANS',font=f(80),fill=(255,226,200),anchor='mm')
for x in(960,1010,1060,1960,2010): slash(d,x-60,H,22,(255,120,110))
im.save('ribbon.png')
S=26;im=Image.new('RGB',(40*S,26*S),(26,92,44));d=ImageDraw.Draw(im)
for i in range(8): d.rectangle([i*5*S,0,(i+.5)*5*S,26*S],fill=(32,108,52))
d.rectangle([S,S,39*S,25*S],outline=(250,250,250),width=5);d.line([20*S,S,20*S,25*S],fill=(250,250,250),width=5);d.ellipse([16.5*S,9.5*S,23.5*S,16.5*S],outline=(250,250,250),width=5)
for x in(1,34): d.rectangle([x*S,8*S,(x+5)*S,18*S],outline=(250,250,250),width=5)
im.save('pitch.png')
im=grad(900,1500,(206,16,30),(120,6,18));d=ImageDraw.Draw(im)
for i in range(5): slash(d,i*260-300,1500,70,(226,34,46))
d.text((450,620),'GAME',font=f(250),fill=(255,255,255),anchor='mm');d.text((450,860),'DAY',font=f(330),fill=(255,255,255),anchor='mm');d.text((450,1360),'ESPN STADIUM',font=f(92),fill=(255,214,80),anchor='mm');im.save('flagA.png')
im=grad(900,1500,(18,18,26),(44,10,18));d=ImageDraw.Draw(im);slash(d,-100,1500,200,(200,18,32));ball(d,470,560,230);d.text((450,1100),'KICKOFF',font=f(170),fill=(255,255,255),anchor='mm');d.text((450,1300),'ESPN STADIUM',font=f(92),fill=(255,90,80),anchor='mm');im.save('flagB.png')
