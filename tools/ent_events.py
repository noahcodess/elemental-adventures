"""Parade and event pictures for entertainment.js (used by ent_art.py)."""
import math, random
from ent_art import Pic, W, H, sky, glow, stars, snow, confetti, crowd, whitehouse, face
def star(P,x,y,r,c): P.p("M"+"L".join(f"{x+math.sin(k*math.pi/5)*(r if k%2==0 else r*.42):.1f} {y-math.cos(k*math.pi/5)*(r if k%2==0 else r*.42):.1f}" for k in range(10))+"Z",c)
def soldier(P,x,y,s,coat="#c22f3d"):
    P.rect(x-9*s,y-34*s,8*s,34*s,"#22304f"); P.rect(x+1*s,y-34*s,8*s,34*s,"#1a2540"); P.rect(x-20*s,y-70*s,8*s,30*s,coat,4*s); P.rect(x+12*s,y-70*s,8*s,30*s,coat,4*s)
    P.rect(x-13*s,y-72*s,26*s,40*s,coat,4*s); P.rect(x+2*s,y-72*s,11*s,40*s,"#12082a",3*s,'opacity=".18"'); P.ln(f"M{x-10*s} {y-68*s}L{x+10*s} {y-40*s}M{x+10*s} {y-68*s}L{x-10*s} {y-40*s}","#fff",3*s)
    P.c(x,y-83*s,11*s,"#f0bd97"); [P.c(x+k*4*s,y-84*s,1.7*s,"#1c1420") for k in (-1,1)]; [P.c(x+k*6*s,y-79*s,2.4*s,"#e2574c",'opacity=".6"') for k in (-1,1)]
    P.rect(x-11*s,y-118*s,22*s,28*s,"#1d2233",4*s); P.rect(x-14*s,y-93*s,28*s,4*s,"#e7bd55",2*s); P.c(x,y-106*s,4*s,"#e7bd55"); P.rect(x-2*s,y-128*s,4*s,12*s,"#fff",2*s)
def tree(P,x,base,h,c1="#1f6b45",c2="#174f36"):
    P.rect(x-8,base-14,16,16,"#5b3620")
    for k in range(5):
        t=base-h+h*.16*k; b=base-10-h*(.78-.195*k); w=h*(.13+.085*k)
        P.p(f"M{x} {t:.0f}L{x+w:.0f} {b:.0f}Q{x} {b+12:.0f} {x-w:.0f} {b:.0f}Z",c1); P.p(f"M{x} {t:.0f}L{x+w:.0f} {b:.0f}Q{x+w*.5:.0f} {b+7:.0f} {x+w*.12:.0f} {b+7:.0f}Z",c2)
        m=5+k*2
        for j in range(m): P.c(x-w*.86+w*1.72*j/(m-1),b-3+4*math.sin(j*1.7),3.6,["#ffd98f","#ff6b6b","#7fe0ff","#ffd98f"][j%4])
def wheels(P,xs,y,r=13):
    for x in xs: P.c(x,y,r,"#1d1530"); P.c(x,y,r*.45,"#d9a441")
def bunting(P,y,cols,sag,n,size):
    for k in range(n):
        a,b=k*W/n,(k+1)*W/n; P.ln(f"M{a} {y}Q{(a+b)/2} {y+sag*2} {b} {y}","#fff",2,'opacity=".7"')
        for j in range(1,9): t=j/9; x=a+(b-a)*t; yy=y+4*sag*t*(1-t); P.p(f"M{x-size*.55:.0f} {yy:.0f}H{x+size*.55:.0f}L{x:.0f} {yy+size:.0f}Z",cols[j%len(cols)])
def firework(P,x,y,r,cols,n=16):
    glow(P,x,y,r*1.25,cols[0],.35)
    for k in range(n):
        a=k*2*math.pi/n; c,s=math.cos(a),math.sin(a); P.ln(f"M{x+c*r*.3:.0f} {y+s*r*.3:.0f}L{x+c*r*.82:.0f} {y+s*r*.82:.0f}",cols[k%len(cols)],3); P.c(x+c*r,y+s*r,3.6,cols[(k+1)%len(cols)]); P.c(x+math.cos(a+.2)*r*.58,y+math.sin(a+.2)*r*.58,2.4,cols[(k+1)%len(cols)])
def clouds(P,L):
    for x,y,a,b in L: P.el(x,y,a,b,"#fff",'opacity=".9"')

def holiday():
    P=Pic(); sky(P,(0,"#131d4f"),(.6,"#4a3a86"),(1,"#c9709a")); stars(P,50,9,150); whitehouse(P,170,296,.98,"#e6e6f4","#b9bbd8"); tree(P,400,300,250); glow(P,400,48,54,"#ffe9a0",.95); star(P,400,50,19,"#ffd75e")
    for x in (60,280,520,740): P.rect(x-2.5,200,5,110,"#1d2247"); glow(P,x,196,42,"#ffdf9f",.85); P.c(x,196,9,"#fff1c4")
    P.rect(0,296,800,104,"#dfe6f6"); P.p("M0 312Q400 296 800 312V344H0Z","#c7d2ec")
    # giant snowman balloon on its lines
    P.ln("M610 214L584 318M650 214L664 318M630 220V318","#fff",1.5,'opacity=".7"'); P.form("M584 176a46 44 0 1 0 92 0a46 44 0 1 0 -92 0Z","#fff","M640 80H720V260H652Z",.13); P.form("M596 110a34 33 0 1 0 68 0a34 33 0 1 0 -68 0Z","#fff","M640 60H700V150H646Z",.13); P.c(620,104,4,"#1d2233"); P.c(642,104,4,"#1d2233"); P.p("M630 112L662 118L630 122Z","#f08a3c"); P.ln("M618 127Q630 134 643 127","#1d2233",3)
    P.p("M594 134Q630 152 666 134L664 146Q630 162 596 146Z","#c22f3d"); P.p("M654 142L674 176L656 180L646 146Z","#a32632"); P.rect(600,72,60,9,"#1d2233",3); P.rect(610,38,40,36,"#1d2233",4); P.rect(610,62,40,8,"#c22f3d"); [P.c(630,y,4.5,"#1d2233") for y in (166,184,202)]
    # Santa's float
    P.p("M66 364Q60 300 120 300H400Q440 302 436 364Z","#8c1f33"); P.p("M66 364Q62 336 76 318H428Q440 338 436 364Z","#b3202c"); [P.c(84+i*22,336,5,"#ffd98f") for i in range(16)]; P.p("M68 352"+"".join("q10 -11 20 0t20 0" for _ in range(9))+"V366H68Z","#fff"); wheels(P,(130,370),368)
    [(P.rect(x,y,w,h,c,3),P.rect(x+w/2-3,y,6,h,"#ffd98f")) for x,y,w,h,c in [(104,268,38,34,"#2fa37b"),(116,244,26,24,"#3f73c9"),(356,272,34,30,"#8740b5"),(392,280,26,22,"#2fa37b")]]
    P.form("M208 262Q206 200 250 196Q294 200 292 262Z","#c22f3d","M256 190H300V270H262Z",.2); P.rect(205,234,90,9,"#1d1530"); P.rect(243,231,16,15,"#e7bd55",2); P.ln("M284 212L312 180","#c22f3d",13); P.c(315,176,8,"#fff")
    P.form("M196 300Q168 300 168 262Q168 244 184 240Q186 262 216 262H300Q326 262 334 226Q352 230 348 262Q344 300 312 300Z","#d9a441","M270 220H360V310H270Z",.2); P.ln("M160 306H330Q360 306 362 286","#f6d98a",5)
    P.c(250,174,20,"#f0bd97"); P.p("M230 172Q228 218 250 220Q272 218 270 172Q262 184 250 182Q238 184 230 172Z","#fff"); P.c(243,171,2.4,"#1c1420"); P.c(257,171,2.4,"#1c1420"); P.c(250,177,3.4,"#e2574c"); P.p("M230 164Q232 132 262 130Q284 136 288 156Q276 150 270 164Z","#c22f3d"); P.rect(227,158,46,10,"#fff",5); P.c(289,158,6.5,"#fff")
    [soldier(P,x,372,.98) for x in (492,552,694,752)]; soldier(P,622,376,1.06,"#2f55b5"); crowd(P,398,"#1a1a44",3,.4,.8); snow(P,110); P.save("holiday-parade")

def nyelands():
    P=Pic(); sky(P,(0,"#080a2a"),(.7,"#1d2a6b"),(1,"#4a3a8c")); stars(P,60,4,160)
    for x,x2,c in [(60,240,"#ffb3e6"),(220,120,"#9fd8ff"),(580,680,"#9fd8ff"),(740,560,"#ffb3e6"),(400,330,"#ffe9a0"),(400,470,"#ffe9a0")]: P.p(f"M{x-5} 330L{x2-46} -10H{x2+46}L{x+5} 330Z",c,'opacity=".14"')
    whitehouse(P,400,318,1.52,"#aebcf2","#7f8ad0","#ffd98a","#c4cef8"); P.rect(50,172,700,146,P.grad((0,"#ff5fb0"),(1,"#5f7bff"),x2=1,y2=0),0,'opacity=".28"')
    glow(P,400,168,150,"#ffe9a0",.75); P.c(400,168,82,"#e7bd55"); P.c(400,168,74,"#fff8e2")
    for k in range(12): a=k*math.pi/6; q=52 if k%3==0 else 56; P.ln(f"M{400+math.sin(a)*q:.1f} {168-math.cos(a)*q:.1f}L{400+math.sin(a)*66:.1f} {168-math.cos(a)*66:.1f}","#1d2a6b",7 if k%3==0 else 4)
    P.ln("M400 168V128","#1d2a6b",9); P.ln("M400 168L394 112","#c22f3d",5); P.c(400,168,8,"#1d2a6b"); P.rect(0,318,800,82,"#141a4a")
    for x,c in [(150,"#d9498f"),(650,"#2fc6c0")]:   # stilt walkers
        P.ln(f"M{x-9} 392V262M{x+9} 392V262","#e7bd55",7); P.ln(f"M{x-14} 218L{x-46} 184M{x+14} 218L{x+46} 180",c,9); P.p(f"M{x-22} 270L{x-14} 208H{x+14}L{x+22} 270Z",c); P.c(x,192,15,"#d99f7c"); P.c(x-5,192,1.8,"#1c1420"); P.c(x+5,192,1.8,"#1c1420"); P.ln(f"M{x-5} 198q5 4 10 0","#7a2530",2); P.rect(x-20,176,40,6,"#0d1030",3); P.rect(x-12,148,24,30,"#0d1030",3); P.rect(x-12,168,24,6,c)
    confetti(P,150,["#ffd75e","#ff6b9e","#7fe0ff","#fff","#a78bfa"],8,0,330); crowd(P,362,"#0b0d30",4,.6,1.05); P.save("nye-lands")

def carnaval():
    P=Pic(); sky(P,(0,"#2a0f4f"),(.55,"#8c2470"),(1,"#ff8a4a")); stars(P,30,3,110)
    for x,w,h,c in [(0,130,190,"#c2560c"),(130,110,160,"#0f8a6d"),(240,90,210,"#b3204f"),(470,100,200,"#2f6fc9"),(570,110,160,"#d98a1a"),(680,130,200,"#a3266b")]:
        P.rect(x,330-h,w,h,c); P.rect(x+w*.6,330-h,w*.4,h,"#12082a",0,'opacity=".18"'); P.rect(x-4,322-h,w+8,12,"#fff3dc",2); [P.p(f"M{x+w*f-13:.0f} {330-h+82}V{330-h+48}q13 -16 26 0v34Z","#ffd98a") for f in (.28,.72)]; P.rect(x+10,330-h+86,w-20,5,"#3a1530")
    for y in (26,78):   # papel picado
        for half in (0,400):
            P.ln(f"M{half} {y}Q{half+200} {y+44} {half+400} {y}","#fff",2,'opacity=".6"')
            for j in range(8): t=(j+.5)/8; x=half+400*t-18; yy=y+88*t*(1-t); P.p(f"M{x:.0f} {yy:.0f}h36v24l-6 7l-6 -7l-6 7l-6 -7l-6 7l-6 -7Z",["#ff5f7e","#ffd75e","#3fd0b0","#7fb0ff"][j%4]); P.c(x+18,yy+12,5,"#2a0f4f",'opacity=".45"')
    P.rect(0,328,800,72,"#3a1440"); P.p("M210 372Q206 316 250 316H550Q594 316 590 372Z","#0f8a6d"); [P.c(236+i*30,344,7,"#ffd75e") for i in range(12)]; glow(P,400,210,190,"#ffd75e",.6)
    for k in range(20): a=k*math.pi/10; c,s=math.cos(a),math.sin(a); P.p(f"M{400+c*88-s*14:.0f} {210+s*88+c*14:.0f}L{400+c*136:.0f} {210+s*136:.0f}L{400+c*88+s*14:.0f} {210+s*88-c*14:.0f}Z","#ff9f3c")
    P.c(400,210,96,"#ffd75e"); P.c(400,210,84,"#ffb93c")
    for k in range(-7,8):   # headdress
        a=k*.2; L=172-abs(k)*7; x1,y1=400+math.sin(a)*40,176-math.cos(a)*30; x2,y2=400+math.sin(a)*L,184-math.cos(a)*L; nx,ny=math.cos(a)*17,math.sin(a)*17
        P.p(f"M{x1:.0f} {y1:.0f}Q{(x1+x2)/2-nx:.0f} {(y1+y2)/2-ny:.0f} {x2:.0f} {y2:.0f}Q{(x1+x2)/2+nx:.0f} {(y1+y2)/2+ny:.0f} {x1:.0f} {y1:.0f}Z",["#ff3f7f","#2fc6c0","#a855f7"][abs(k)%3]); P.ln(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}","#fff",1.6,'opacity=".5"'); P.c(x2,y2+4,4.5,"#ffd75e")
    P.ln("M356 268Q300 244 276 190M444 268Q500 244 524 190","#a96a45",19); [P.rect(x-13,206,26,11,"#ffd75e",4,f'transform="rotate({a} {x} 212)"') for x,a in [(287,-26),(513,26)]]; [P.c(x,184,12,"#a96a45") for x in (274,526)]
    P.form("M334 400Q340 300 362 254H438Q460 300 466 400Z","#d6256b","M410 240H480V400H414Z",.22); [P.c(400+k*17,294-abs(k)*4,5,"#ffd75e") for k in range(-3,4)]; P.p("M334 336Q400 306 466 336L516 400H284Z","#2fc6c0"); [P.ln(f"M{400+k*12} 326L{400+k*22} 400","#12988f",3) for k in range(-4,5)]
    P.p("M362 256Q400 296 438 256L430 246H370Z","#a96a45"); P.rect(386,226,28,30,"#8a5638"); face(P,400,192,34,"#b87850","#1d120c"); P.p("M364 184Q364 146 400 144Q436 146 436 184Q400 162 364 184Z","#ffd75e"); P.c(400,160,8,"#2fc6c0"); [P.c(x,208,5,"#ffd75e") for x in (365,435)]
    for x,c in [(120,"#ffd75e"),(680,"#3fd0b0")]:   # drummers
        P.form(f"M{x-46} 400Q{x-42} 316 {x-16} 306H{x+16}Q{x+42} 316 {x+46} 400Z","#fff",f"M{x+10} 300H{x+60}V400H{x+12}Z",.15); P.rect(x-9,288,18,22,"#a96a45"); face(P,x,264,25,"#c98a63","#1d120c"); P.el(x,241,46,8,c); P.p(f"M{x-22} 240Q{x-20} 214 {x} 214Q{x+20} 214 {x+22} 240Z",c); P.rect(x-22,231,44,6,"#b3204f")
        P.form(f"M{x-34} 346H{x+34}L{x+28} 400H{x-28}Z","#b3204f",f"M{x+6} 340H{x+40}V400H{x+6}Z",.22); P.el(x,346,34,9,"#fff3dc"); P.ln(f"M{x-40} 326L{x-10} 344M{x+42} 318L{x+12} 343","#5b3620",5)
    confetti(P,70,["#ffd75e","#ff6b9e","#3fd0b0","#fff"],5,0,300); P.save("carnaval")

def starstripes():
    P=Pic(); sky(P,(0,"#2f6fc9"),(.7,"#ffc9a0"),(1,"#ffe9c9")); whitehouse(P,400,296,1.3); P.rect(0,294,800,106,"#4f9e4a"); P.p("M0 330Q400 312 800 330V400H0Z","#cbbfa8"); bunting(P,8,["#c22f3d","#fff","#24407f"],24,4,22)
    for x in (88,232,556,700):   # flags
        P.rect(x-2.5,96,5,210,"#e7bd55"); P.c(x,94,6,"#e7bd55"); P.p(f"M{x+2} 104q20 -9 38 0t38 0v58q-20 9 -38 0t-38 0Z","#fff"); [P.p(f"M{x+2} {104+k*16.6:.0f}q20 -9 38 0t38 0v8.3q-20 9 -38 0t-38 0Z","#c22f3d") for k in range(4)]; P.p(f"M{x+2} 104q16 -7 34 -1v30q-18 -6 -34 0Z","#24407f")
        P.rect(x-15,240,30,64,"#24407f",6); P.rect(x+2,240,13,64,"#12082a",4,'opacity=".2"'); P.c(x,226,13,"#e3aa82"); P.rect(x-15,206,30,12,"#fff",4); P.rect(x-16,216,32,4,"#c22f3d",2); P.ln(f"M{x-10} 254L{x} 268","#24407f",9)
    P.p("M256 372Q250 312 292 312H508Q550 312 544 372Z","#24407f"); [star(P,282+i*34,340,9,"#fff") for i in range(8)]; P.rect(262,358,276,8,"#c22f3d"); wheels(P,(310,490),372)   # bell float
    P.ln("M318 312V168Q318 158 328 158H472Q482 158 482 168V312","#7a5230",13); P.form("M400 176Q438 178 440 224Q442 262 462 284H338Q358 262 360 224Q362 178 400 176Z","#c98a3c","M408 170H470V290H416Z",.25); P.rect(334,280,132,11,"#a86f28",5); P.c(400,298,11,"#8a5a1c"); P.ln("M412 284L406 256L414 238L408 218","#7a4d1c",4); P.ln("M362 224Q400 232 438 224M352 252Q400 262 448 252","#a86f28",3.5)
    for i,x in enumerate((70,176,624,730)):   # drum line
        P.rect(x-13,356,11,44,"#fff"); P.rect(x+2,356,11,44,"#e3e3ee"); P.rect(x-20,284,40,76,"#c22f3d",8); P.rect(x+3,284,17,76,"#12082a",6,'opacity=".18"'); [P.rect(x-14,y,28,4,"#e7bd55",2) for y in (296,308)]; face(P,x,258,19,"#9c6443" if i%2 else "#eebd98"); P.rect(x-21,222,42,20,"#24407f",5); P.rect(x-24,238,48,6,"#1a2f60",3); P.p(f"M{x-4} 224Q{x-8} 200 {x+8} 196Q{x+2} 210 {x+5} 224Z","#fff")
        P.rect(x-30,322,60,36,"#fff",4); P.rect(x-30,322,60,7,"#24407f",3); P.rect(x-30,351,60,7,"#24407f",3); P.ln(f"M{x-24} 331L{x-12} 349L{x} 331L{x+12} 349L{x+24} 331","#c22f3d",2.5); P.ln(f"M{x-32} 300L{x-8} 320M{x+34} 296L{x+8} 319","#7a5230",4.5)
    confetti(P,60,["#c22f3d","#fff","#24407f"],7,40,260); P.save("stars-stripes")

def pumpkin():
    P=Pic(); sky(P,(0,"#3a1a5c"),(.55,"#c2560c"),(1,"#ffc26b")); glow(P,640,92,120,"#ffe3a0",.6); P.c(640,92,46,"#fff1c4"); [P.p(f"M{x} {y}q14 -16 26 -2q4 -9 8 0q12 -14 26 2q-15 -3 -20 8q-5 -5 -10 0q-5 -5 -10 0q-5 -11 -20 -8Z","#2a1038") for x,y in [(596,70),(690,128),(150,60),(92,104)]]; P.p("M0 250Q200 200 420 240T800 226V400H0Z","#5a2458")
    for x,h,c in [(60,190,"#ff8ab0"),(150,130,"#ffd75e"),(744,200,"#7fd0c0"),(668,140,"#ff8ab0")]:   # the giant flowers of Wonder Gardens
        P.ln(f"M{x} 330Q{x-10} {330-h/2} {x} {330-h}","#2f6b45",9); P.p(f"M{x-4} {330-h*.45}q-38 -22 -48 6q28 20 48 -6Z","#3f8a58"); [P.c(x+math.cos(k*math.pi/3)*25,330-h+math.sin(k*math.pi/3)*25,17,c) for k in range(6)]; P.c(x,330-h,16,"#8a4b22")
    P.rect(0,318,800,82,"#3f1b48"); P.p("M0 330Q400 312 800 330V352H0Z","#4d2358"); glow(P,400,230,210,"#ffb93c",.55)
    P.p("M392 122Q384 84 412 66L430 76Q412 92 416 122Z","#2f6b45")
    for dx,w,c in [(-84,60,"#d9660f"),(84,60,"#d9660f"),(-46,58,"#ee7a1a"),(46,58,"#ee7a1a"),(0,54,"#ff8f2e")]: P.form(f"M{400+dx-w} 222Q{400+dx-w} 118 {400+dx} 118Q{400+dx+w} 118 {400+dx+w} 222Q{400+dx+w} 334 {400+dx} 334Q{400+dx-w} 334 {400+dx-w} 222Z",c,"M430 90H640V340H450Z",.16)
    P.p("M196 374Q190 326 236 326H564Q610 326 604 374Z","#2f6b45"); [P.p(f"M{214+i*32} 328q8 -18 16 0q-2 10 -16 0Z","#3f8a58") for i in range(12)]; [P.c(222+i*30,352,6,"#ffd75e") for i in range(13)]; wheels(P,(262,538),376)
    P.p("M316 204L352 164L374 212Z","#ffe98a"); P.p("M484 204L448 164L426 212Z","#ffe98a"); P.p("M400 212L412 232H388Z","#ffe98a"); P.p("M300 238Q400 270 500 238Q486 304 400 306Q314 304 300 238Z","#ffe98a"); [P.rect(x,y,20,18,c,2) for x,y,c in [(346,250,"#ee7a1a"),(434,250,"#ee7a1a"),(390,289,"#ff8f2e")]]
    for x,y,s in [(150,296,1),(652,290,1.05)]:   # friendly ghosts
        P.p(f"M{x+34*s:.0f} {y+14*s:.0f}h42l-4 30h-34Z","#ee7a1a"); P.ln(f"M{x+36*s:.0f} {y+14*s:.0f}q19 -34 38 0","#1c1420",3)
        P.form(f"M{x-34*s} {y+66*s}V{y-14*s}Q{x-34*s} {y-56*s} {x} {y-56*s}Q{x+34*s} {y-56*s} {x+34*s} {y-14*s}V{y+66*s}L{x+22*s} {y+54*s}L{x+11*s} {y+66*s}L{x} {y+54*s}L{x-11*s} {y+66*s}L{x-22*s} {y+54*s}Z","#fff",f"M{x+8*s} {y-70*s}H{x+50*s}V{y+70*s}H{x+10*s}Z",.13); [P.el(x+k*12*s,y-18*s,4.6*s,7*s,"#1c1420") for k in (-1,1)]; P.el(x,y-1*s,8*s,7*s,"#7a2530"); [P.c(x+k*21*s,y-5*s,5*s,"#ff8ab0",'opacity=".6"') for k in (-1,1)]
        P.p(f"M{x-26*s} {y-46*s}L{x+4*s} {y-98*s}L{x+24*s} {y-48*s}Z","#8740b5"); P.el(x-1*s,y-47*s,36*s,7*s,"#6a2d92")
    crowd(P,392,"#22102e",6,.4,.8); confetti(P,40,["#ffd75e","#ff8ab0","#7fd0c0"],3,20,260); P.save("pumpkin")

def smiles():
    P=Pic(); sky(P,(0,"#4fb6ff"),(.7,"#bfe9ff"),(1,"#fff3d0")); clouds(P,[(90,60,54,15),(126,48,36,16),(700,70,60,15),(664,58,36,16)])
    for x,w,h,c in [(0,110,190,"#ff8ab0"),(110,96,150,"#ffd75e"),(206,90,180,"#8f7bff"),(504,90,176,"#3fd0b0"),(594,100,150,"#ff9f5a"),(694,110,196,"#5aa8ff")]:
        P.rect(x,316-h,w,h,c); P.rect(x+w*.62,316-h,w*.38,h,"#12082a",0,'opacity=".12"'); P.p(f"M{x-6} {318-h}Q{x+w/2} {270-h} {x+w+6} {318-h}Z","#fff"); [P.rect(x+w*f-12,316-h+34,24,34,"#fff8e2",12) for f in (.28,.72)]; [P.p(f"M{x+k*w/5:.1f} {316-h+86}h{w/5:.1f}v10q0 {w/10:.1f} -{w/10:.1f} {w/10:.1f}t-{w/10:.1f} -{w/10:.1f}Z","#fff" if k%2 else "#e2574c") for k in range(5)]
    P.rect(0,314,800,86,"#8d8fb5"); P.p("M0 330Q400 316 800 330V400H0Z","#a5a8cc"); bunting(P,4,["#ff5f7e","#ffd75e","#3fd0b0","#7f6bff"],22,4,20)
    def puppet(x,y,r,c,dk,kind):
        P.form(f"M{x-r*.8} {y+r*2.4}Q{x-r*.9} {y+r*.8} {x} {y+r*.7}Q{x+r*.9} {y+r*.8} {x+r*.8} {y+r*2.4}Z",dk,f"M{x+r*.2} {y}H{x+r*2}V{y+r*3}H{x+r*.2}Z",.2)
        for k in (-1,1): P.ln(f"M{x+k*r*.7} {y+r*1.3}Q{x+k*r*1.35} {y+r*1.1} {x+k*r*1.32} {y+r*.2}",c,r*.3); P.c(x+k*r*1.32,y+r*.1,r*.23,c)
        if kind==0:
            for k in range(9): a=math.pi*(1+k/9); P.p(f"M{x+math.cos(a)*r*.8:.0f} {y+math.sin(a)*r*.8:.0f}L{x+math.cos(a+.17)*r*1.36:.0f} {y+math.sin(a+.17)*r*1.36:.0f}L{x+math.cos(a+.34)*r*.8:.0f} {y+math.sin(a+.34)*r*.8:.0f}Z",dk)
        if kind==1:
            for k in (-1,1): P.ln(f"M{x+k*r*.4} {y-r*.8}Q{x+k*r*.55} {y-r*1.5} {x+k*r*.85} {y-r*1.5}",dk,5); P.c(x+k*r*.9,y-r*1.5,r*.18,"#ffd75e")
        if kind==2:
            for k in (-1,1): P.el(x+k*r*.42,y-r*1.25,r*.22,r*.55,c); P.el(x+k*r*.42,y-r*1.2,r*.1,r*.36,"#ffc4d8")
        P.form(f"M{x-r} {y}Q{x-r} {y-r} {x} {y-r}Q{x+r} {y-r} {x+r} {y}Q{x+r} {y+r*.95} {x} {y+r*.95}Q{x-r} {y+r*.95} {x-r} {y}Z",c,f"M{x+r*.3} {y-r*2}Q{x+r*.75} {y} {x+r*.2} {y+r*2}H{x+r*2}V{y-r*2}Z",.14)
        for k in (-1,1): P.c(x+k*r*.36,y-r*.42,r*.29,"#fff"); P.c(x+k*r*.3,y-r*.38,r*.12,"#1c1420")
        P.p(f"M{x-r*.68} {y+r*.12}Q{x} {y+r*.36} {x+r*.68} {y+r*.12}Q{x+r*.5} {y+r*.78} {x} {y+r*.78}Q{x-r*.5} {y+r*.78} {x-r*.68} {y+r*.12}Z","#7a2530"); P.el(x,y+r*.62,r*.3,r*.13,"#ff7f96"); P.el(x,y-r*.06,r*.18,r*.15,"#ffd75e" if kind!=2 else "#ff7f96")
    puppet(250,214,50,"#ff9f3c","#c2560c",1); puppet(400,176,66,"#a06bff","#5a2fa8",0); puppet(552,214,50,"#8fdc5a","#3f8a3a",2)
    P.p("M150 376Q146 330 188 330H612Q654 330 650 376Z","#c23d7a"); P.p("M160 330"+"".join("q12 22 24 0" for _ in range(20))+"V326H160Z","#fff"); [star(P,190+i*42,358,9,"#ffd75e") for i in range(11)]; wheels(P,(220,580),380)
    for i,x in enumerate((60,134,672,744)):   # the band
        P.rect(x-17,316,34,84,"#fff",7); P.rect(x-17,316,34,48,"#7f6bff",7); P.rect(x+2,316,15,84,"#12082a",6,'opacity=".15"'); [P.rect(x-11,y,22,3.5,"#ffd75e",2) for y in (326,336,346)]; P.c(x,298,16,"#9c6443" if i%2 else "#eebd98"); P.c(x-5,297,2,"#1c1420"); P.c(x+5,297,2,"#1c1420"); P.ln(f"M{x-5} 303q5 4 10 0","#7a2530",2); P.rect(x-15,264,30,24,"#7f6bff",4); P.rect(x-18,284,36,5,"#ffd75e",2); P.c(x,258,7,"#ff5f7e")
    for x in (60,672): P.p(f"M{x+4} 322L{x+40} 302V346L{x+4} 330Z","#ffd75e"); P.el(x+41,324,6,23,"#e0a63a")
    confetti(P,110,["#ff5f7e","#ffd75e","#3fd0b0","#7f6bff","#fff"],12,0,310); P.save("smiles")

def emerald():
    P=Pic(); sky(P,(0,"#062a2a"),(.6,"#0f6b52"),(1,"#7fe0a0")); stars(P,40,7,150); glow(P,400,180,300,"#7fffb8",.5)
    for x,w,h in [(20,54,190),(84,46,250),(140,60,176),(206,44,270),(556,44,270),(606,60,180),(676,46,254),(732,54,196)]:
        t=340-h; c1,c2=("#0f7a55","#0a5a44") if w<50 else ("#0c6a50","#084d3c"); P.p(f"M{x} 340V{t+40}Q{x} {t+14} {x+w/2} {t}Q{x+w} {t+14} {x+w} {t+40}V340Z",c1); P.p(f"M{x+w/2} {t}Q{x+w} {t+14} {x+w} {t+40}V340H{x+w*.58}Z",c2); P.ln(f"M{x+w/2} {t}v-22","#c9ffdc",3)
        for y in range(t+48,326,28): P.rect(x+w*.22,y,w*.16,13,"#e6ffb0",3); P.rect(x+w*.64,y+8,w*.16,13,"#b8f08a",3)
    P.p("M250 344V190Q256 96 400 84Q544 96 550 190V344H506V210Q500 142 400 134Q300 142 294 210V344Z","#c9a23a"); P.p("M262 344V192Q268 108 400 96Q532 108 538 192V344H518V206Q512 132 400 122Q288 132 282 206V344Z","#0f8a5a")
    P.rect(0,340,800,60,"#0a4a3a"); P.p("M340 340H460L560 400H240Z","#e3c04f"); [P.ln(f"M{340-k*16:.0f} {340+k*9.6:.0f}H{460+k*16:.0f}","#b8932f",2) for k in range(1,6)]; P.rect(388,336,24,20,"#5b3620")
    for k in range(6,-1,-1):
        t=70+k*34; w=26+k*16; P.p(f"M400 {t}L{400+w} {t+62}Q400 {t+76} {400-w} {t+62}Z","#0d6b45" if k%2 else "#0f7a4f"); P.p(f"M400 {t}L{400+w} {t+62}Q{400+w*.5:.0f} {t+70} {400+w*.12:.0f} {t+70}Z","#084d36"); on=k>1
        P.ln(f"M{400-w} {t+62}Q400 {t+76} {400+w} {t+62}","#7dffb0" if on else "#1f7a55",4)
        if on: [P.c(400-w+2*w*j/(6+k),t+62+7*math.sin(math.pi*j/(6+k)),3.8,"#eafff0") for j in range(7+k)]
    glow(P,400,62,70,"#eaffd0",.95); star(P,400,62,23,"#fff6b0")
    for x in (268,532): P.form(f"M{x-22} 384L{x-15} 308H{x+15}L{x+22} 384Z","#0f8a5a",f"M{x+2} 300H{x+30}V390H{x+4}Z",.25); [P.c(x,y,3.4,"#ffd75e") for y in (322,340,358)]; P.c(x,292,13,"#eebd98"); P.c(x-4,290,1.8,"#1c1420"); P.c(x+4,290,1.8,"#1c1420"); P.rect(x-13,250,26,32,"#0a5a44",5); P.rect(x-17,278,34,6,"#ffd75e",3); P.ln(f"M{x-2} 298q-7 -3 -13 2M{x+2} 298q7 -3 13 2","#7a4a26",3.5); P.rect(x+(26 if x>400 else -30),262,4,124,"#ffd75e",2)
    crowd(P,386,"#04241f",9,.3,.8); snow(P,46,11); P.save("emerald-tree")

def nyebeta():
    P=Pic(); sky(P,(0,"#02060f"),(.7,"#06213f"),(1,"#0c4a6e")); B,O="#3fd0ff","#ff8a3c"
    for x,c in [(80,B),(250,O),(550,B),(720,O)]: P.p(f"M{x-5} 320L{x-90} -10H{x-20}Z",c,'opacity=".14"'); P.p(f"M{x+5} 320L{x+90} -10H{x+20}Z",c,'opacity=".14"')
    for i,(x,w,h) in enumerate([(-10,90,210),(90,70,270),(170,80,190),(560,80,196),(648,70,276),(726,90,214)]):
        c=B if i%2==0 else O; P.rect(x,330-h,w,h,"#071626"); P.rect(x+w*.6,330-h,w*.4,h,"#040d18"); P.ln(f"M{x+4} 330V{334-h}H{x+w-4}V330",c,3.5); [P.ln(f"M{x+14} {330-h+30+k*30}H{x+w-14}",c,2.5,f'opacity="{.85 if k%2 else .4}"') for k in range(int(h/30)-1)]
    glow(P,400,140,240,B,.45); P.rect(250,56,300,168,"#04101d",18,f'stroke="{B}" stroke-width="5"'); P.rect(262,68,276,144,"none",11,f'stroke="{B}" stroke-width="1.6" opacity=".6"')
    def dig(x,n):
        seg={"0":"abcdef","1":"bc"}[n]; s={"a":(5,90,37,90),"b":(42,95,42,134),"c":(42,146,42,185),"d":(5,190,37,190),"e":(0,146,0,185),"f":(0,95,0,134),"g":(5,140,37,140)}
        for k,a in s.items(): P.ln(f"M{x+a[0]} {a[1]}L{x+a[2]} {a[3]}","#fff" if k in seg else "#0c2f4a",9)
    dig(278,"0"); dig(340,"0"); P.c(402,124,6,O); P.c(402,156,6,O); dig(420,"1"); dig(482,"0"); P.rect(0,328,800,72,"#030a14"); [P.ln(f"M400 328L{400+k*150} 420",B,2,'opacity=".55"') for k in range(-6,7)]; [P.ln(f"M0 {y}H800",B,1.8,'opacity=".45"') for y in (336,350,374)]
    P.ln("M376 238L346 208M424 238L452 202","#0a1a2a",10); P.p("M366 254Q368 226 388 224H412Q432 226 434 254Z","#0a1a2a"); P.ln("M372 252V238M428 252V238",O,3); P.c(400,208,17,"#0a1a2a",f'stroke="{B}" stroke-width="2"'); P.rect(386,203,28,8,B,4); P.form("M306 306H494L480 250H320Z","#0c2f4a","M410 240H500V310H410Z",.3); P.ln("M306 306H494L480 250H320Z",O,4); [P.c(x,276,13,"#04101d",f'stroke="{B}" stroke-width="3"') for x in (362,438)]
    confetti(P,90,[B,O,"#fff"],15,0,300); crowd(P,364,"#010509",5,.6,1.0); R=random.Random(7); [P.c(R.uniform(0,800),R.uniform(350,372),3.2,R.choice([B,O]),'opacity=".95"') for _ in range(20)]; P.save("nye-beta")

def unite():
    P=Pic(); sky(P,(0,"#070a26"),(.7,"#1b2357"),(1,"#46306e")); stars(P,40,2,140)
    firework(P,150,92,62,["#7fe0ff","#fff"]); firework(P,400,78,84,["#ff5f6e","#fff","#7fa8ff"],20); firework(P,650,96,64,["#ffb03c","#ffe98a"]); firework(P,276,140,34,["#fff","#7fe0ff"],12); firework(P,532,146,36,["#ff8a3c","#fff"],12)
    whitehouse(P,400,306,.98,"#dfe4ff","#a5aee0"); P.rect(174,206,452,100,P.grad((0,"#ff5f6e"),(.5,"#ffffff"),(1,"#5f8bff"),x2=1,y2=0),0,'opacity=".3"'); P.rect(0,306,800,94,"#141a44")
    P.p("M0 306H250Q200 352 222 400H0Z",P.grad((0,"#1f8ca8"),(1,"#0c3f5c")))   # the lagoon
    for x,h in [(34,70),(80,110),(126,140),(172,104)]: P.ln(f"M{x} 330Q{x} {330-h} {x-15} {330-h*.45}M{x} 330Q{x} {330-h} {x+15} {330-h*.45}M{x} 330V{330-h}","#bff4ff",4,'opacity=".9"')
    [P.rect(x,y,w,3,"#9fe8ff",2,'opacity=".6"') for x,y,w in [(20,346,70),(110,356,60),(60,372,90)]]
    for x,w,h in [(640,40,96),(686,48,140),(740,60,110)]: P.rect(x,306-h,w,h+20,"#3a1a26"); P.rect(x+w*.6,306-h,w*.4,h+20,"#260f1a"); [P.rect(x+w*.2,y,w*.2,9,"#ffb03c",2) for y in range(int(318-h),304,22)]
    P.p("M800 306H550Q600 352 578 400H800Z","#2a1420")
    for x,y,s in [(660,212,.8),(710,168,1),(768,198,.9),(616,346,1),(682,352,1.1),(754,350,1.2)]: P.p(f"M{x-13*s} {y}Q{x-20*s} {y-24*s} {x-3*s} {y-52*s}Q{x-1*s} {y-34*s} {x+7*s} {y-40*s}Q{x+20*s} {y-20*s} {x+13*s} {y}Z","#ff6a2a"); P.p(f"M{x-7*s} {y}Q{x-9*s} {y-15*s} {x} {y-28*s}Q{x+10*s} {y-13*s} {x+7*s} {y}Z","#ffd75e")
    P.p("M300 400L372 306H428L500 400Z","#3a3f78"); crowd(P,374,"#080a22",12,.35,.95); P.save("elements-unite")
ALL={f.__name__:f for f in (holiday,nyelands,carnaval,starstripes,pumpkin,smiles,emerald,nyebeta,unite)}
