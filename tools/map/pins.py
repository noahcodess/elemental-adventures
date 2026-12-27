"""Joins the finished pieces into one resort map: cuts it into tiles and writes maps.js with every pin.
Run after a render:  python3 pins.py <folder with the .png and .json files> <repo folder>"""
import json,sys,os,cv2,shutil,numpy as np,hashlib
SRC,REPO=sys.argv[1],sys.argv[2]; S=3000/464      # pixels per meter
# The world is the whole resort. BASE is the flat sketch of it (base.py), which gets blurred; the finished pieces go on top and fade softly into the blur
WX,WY,WW,WH=-1620,-820,4220,2780
# piece: file, where its left and top edges are, in meters. Pieces overlap a little and fade into each other over grass, sand or open water
PIECES=[("harbor",110,-560),("west",110-3493/S,-560),("lunar",-140,-104),("eastlot",506,-520),("espn",-1196,448),("meadow",-356,474),("hub",-432,197)]
im={n:cv2.imread(f"{SRC}/{n}.png") for n,_,_ in PIECES}; AT={n:(x,y) for n,x,y in PIECES}; X0=min(x for _,x,_ in PIECES); Y0=min(y for _,_,y in PIECES); px=lambda x,y:(round((x-X0)*S),round((y-Y0)*S))
W=max(px(x,y)[0]+im[n].shape[1] for n,x,y in PIECES); H=max(px(x,y)[1]+im[n].shape[0] for n,x,y in PIECES); full=np.zeros((H,W,3),np.uint8); have=np.zeros((H,W),np.uint8)
ramp=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
def lay(n,weight=None):
    """puts a piece on the map. weight(x,y) says how much of it shows where something is already there; empty ground always takes it whole"""
    (x,y),a=px(*AT[n]),im[n]; h,w=a.shape[:2]; r=full[y:y+h,x:x+w]; hv=have[y:y+h,x:x+w]
    X=(np.arange(w,dtype=np.float32)/S+AT[n][0])[None,:]
    for q in range(0,h,256):
        c=a[q:q+256].astype(np.float32); Y=(np.arange(q,q+c.shape[0],dtype=np.float32)/S+AT[n][1])[:,None]; m=np.ones(c.shape[:2],np.float32) if weight is None else np.broadcast_to(weight(X,Y),c.shape[:2]).astype(np.float32); m=np.where(hv[q:q+256]>0,m,1)[...,None]; r[q:q+256]=(r[q:q+256]*(1-m)+c*m+.5).astype(np.uint8)
    hv[:]=255
def seam(n,x0,x1,y0,y1):
    """the path down the overlap where the two pictures differ least, so no tree or car gets cut in half"""
    a,b=px(x0,y0); c,d=px(x1,y1); u=full[b:d,a:c]; (x,y)=px(*AT[n]); v=im[n][b-y:d-y,a-x:c-x]; k=4; f=cv2.GaussianBlur(np.abs(u.astype(np.int16)-v).sum(2).astype(np.float32),(0,0),5)[::k,::k]+2; C=f.copy()
    for i in range(1,len(C)): p=np.pad(C[i-1],1,constant_values=1e9); C[i]+=np.minimum(np.minimum(p[:-2],p[2:]),p[1:-1])
    o=[int(C[-1].argmin())]
    for i in range(len(C)-2,-1,-1): j=o[-1]; lo=max(0,j-1); o.append(lo+int(C[i][lo:j+2].argmin()))
    xs=x0+np.array(o[::-1])*k/S; ys=y0+np.arange(len(xs))*k/S; return lambda Y:np.interp(Y[:,0],ys,xs)[:,None].astype(np.float32)
lay("west"); lay("harbor",lambda X,Y:ramp(X,111,117)); sm=seam("eastlot",524,573,-519,-79); lay("eastlot",lambda X,Y:ramp(X-sm(Y),-.7,.7)*ramp(Y,-518,-510))
lay("lunar",lambda X,Y:np.maximum(ramp(X,-3.8,-1),np.clip((Y-201.5+6.5*ramp(11.5-np.abs(X+60),0,1))/(4-2*ramp(11.5-np.abs(X+60),0,1)),0,1))*np.clip((Y+82.6+1.5*ramp(26-np.abs(X-142),0,3))/3,0,1)); hx=px(110,-560)[0]
lay("espn"); s1=seam("meadow",-350,-324,476,946); s2=seam("meadow",-262,-232,952,1128); lay("meadow",lambda X,Y:np.where(X<-222,ramp(X-s1(Y),-.7,.7)*(1-ramp(Y,946,950))+ramp(X-s2(Y),-.7,.7)*ramp(Y,946,950),1)*ramp(Y,476,489))   # the drive to ESPN
s3=seam("hub",-10,0,312,340)   # the double lot and The Hub. Lunar Dunes keeps its own half of the top lot, the roundabout and the far side of the main road
def hubw(X,Y):
    old=np.maximum(ramp(X,-119.9,-119.3)*(1-ramp(Y,310.2,310.9)),np.maximum(ramp(X-s3(Y),-.6,.6)*(1-ramp(Y,340.2,341)),ramp(X,30.9,31.4)))   # where the older picture stays
    return (1-old)*ramp(Y,208.5,212.5)*(1-ramp(Y-(481+43*ramp(X,-199,-192)-27*ramp(X,-1.5,1.5)),-.5,np.where(X>-1.5,.6,3)))
lay("hub",hubw)
# the blurred surroundings, 0.4 pixels per meter. Just outside a finished piece its own colors carry on for a bit, so there is no line where it stops
B=.4; bw,bh=round(WW*B),round(WH*B); sk=cv2.resize(cv2.imread(f"{SRC}/base.png"),(bw,bh),interpolation=cv2.INTER_AREA); sk=cv2.GaussianBlur(sk,(0,0),10).astype(np.float32)
gr=np.clip((sk[...,1]-np.maximum(sk[...,0],sk[...,2]))/45,0,1)[...,None]; sk=sk*(1-gr)+(sk*.62+np.float32([66,146,108])*.38)*gr   # the sketch's greens, moved toward the finished woods
k=B/S; ox,oy=(X0-WX)*B,(Y0-WY)*B; pad=lambda m:cv2.warpAffine(cv2.GaussianBlur(m,(0,0),.42/k),np.float32([[k,0,ox],[0,k,oy]]),(bw,bh),flags=cv2.INTER_LINEAR).astype(np.float32)
hv=pad(have)/255; fp=pad(full); inn=(hv>.98).astype(np.float32); num=cv2.GaussianBlur(fp*inn[...,None],(0,0),7); den=cv2.GaussianBlur(inn,(0,0),7); ext=num/np.maximum(den,1e-4)[...,None]
dist=cv2.distanceTransform((1-inn).astype(np.uint8),cv2.DIST_L2,5); wt=np.where(den>2e-3,np.exp(-(dist/11)**2),0)[...,None]; blur=sk*(1-wt)+ext*wt; blur=cv2.GaussianBlur(blur,(0,0),3)
M=np.float32([[1/k,0,-ox/k],[0,1/k,-oy/k]]); up=cv2.warpAffine(blur.astype(np.uint8),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hp=cv2.copyMakeBorder(have,1,1,1,1,cv2.BORDER_CONSTANT,value=0); d=cv2.distanceTransform(hp,cv2.DIST_L2,5)[1:-1,1:-1]; t=np.clip((d-6)/110,0,1); t=(t*t*(3-2*t)).astype(np.float32)
for y in range(0,H,512): full[y:y+512]=(full[y:y+512]*t[y:y+512,:,None]+up[y:y+512]*(1-t[y:y+512,:,None])).astype(np.uint8)
edge=np.median(np.concatenate([blur[0],blur[-1],blur[:,0],blur[:,-1]]),0); yy,xx=np.mgrid[0:bh,0:bw]; e=np.clip(np.minimum(np.minimum(xx,bw-1-xx),np.minimum(yy,bh-1-yy))/85,0,1).astype(np.float32); e=(e*e*(3-2*e))[...,None]   # the forest fades to one flat green at the very edge, the same green the app shows past it
base=blur*e+edge*(1-e); m=pad((t*255).astype(np.uint8))[...,None]/255; base=(base*(1-m)+pad(full)*m).astype(np.uint8)
ver=hashlib.sha1(full[::7,::7].tobytes()+base[::9,::9].tobytes()).hexdigest()[:8]; shutil.rmtree(f"{REPO}/images/map",ignore_errors=True); out=f"{REPO}/images/map/{ver}"   # a new folder for every version, so nobody sees old tiles next to new ones
T=1024; n=0; tiles=[]
for z in (0,1,2):
    os.makedirs(f"{out}/{z}"); m=full if z==0 else cv2.resize(full,(-(-W>>z),-(-H>>z)),interpolation=cv2.INTER_AREA); keep=cv2.resize((t>0).astype(np.uint8),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_NEAREST); L=[]
    for y in range(0,m.shape[0],T):
        for x in range(0,m.shape[1],T):
            if keep[y:y+T,x:x+T].any(): cv2.imwrite(f"{out}/{z}/{x//T}_{y//T}.webp",m[y:y+T,x:x+T],[cv2.IMWRITE_WEBP_QUALITY,83]); L.append(f"{x//T}_{y//T}"); n+=1
    tiles.append(L)
cv2.imwrite(f"{out}/base.webp",base,[cv2.IMWRITE_WEBP_QUALITY,95]); h=full[int(3116*.42):int(3116*.42)+1150,hx+700:hx+2250]; cv2.imwrite(f"{out}/thumb.webp",cv2.resize(h,(320,round(320*h.shape[0]/h.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,72])
cv2.imwrite(f"{SRC}/seam.jpg",full[600:2400,hx-500:hx+500]); cv2.imwrite(f"{SRC}/base.jpg",base); cv2.imwrite(f"{SRC}/Elemental Resort Map.png",full); bg="#%02x%02x%02x"%tuple(int(round(v)) for v in edge[::-1])
f=lambda x,y,z=0:[round((x-WX)/WW,5),round((y-z*.6745-WY)/WH,5)]
P=json.load(open(f"{SRC}/harbor.json"))["pos"]; A=lambda k,z,dx=0,dy=0:f(P[k][0]+dx,P[k][1]+dy,z)
# type, id, how early it wins a spot when pins are crowded (1 first), position
eat=[("starbucks","coffee",6,1),("mcdonalds","burgers2",9,2),("raising-canes","fingers",6,3),("shake-shack","shake",5,3),("galley","shed",14,2),("krakens-cove","kraken",11,1),("bubba-gump","shrimper",8,2),("captains-table","captains",10,1),("anchor-ember","boathouse",8,2),("saltwater","oyster",8,2),("tidepool-tea","boba",8,3),("crumbl","cookies",6,3),("voodoo","donuts",7,3),("ben-jerrys","scoops",7,3),("auntie-annes","pretzel",7,3),("cinnabon","cinnabon",6,3),("cheesecake-factory","cheesecake",12,1),("cantina","cantina",8,2),("nobu","nobu",8,1),("margaritaville","island",12,1),("brass-anchor","piano",8,3),("hard-rock-cafe","steelship",9,1),("fogo","churras",10,2),("mainsail","sails",14,1)]
shop=[("emporium","customs",13,1),("cargo-hold","cargo",17,1),("apple","glassstore",6,2),("nike","sneakers",7,2),("lego","bricks",8,2),("itsugar","candy",9,2),("louis-vuitton","trunkshop",8,2),("tiffany","giftbox",7,3),("rolex","watch",7,3),("message-bottle","bottle",7,3),("build-a-bear","bears",7,3),("sea-glass","seaglass",6,3)]
pins=[["dine",i,p]+A(k,z) for i,k,z,p in eat]+[["shop",i,p]+A(k,z) for i,k,z,p in shop]
pins+=[["shop",i,3]+A("row",6,dx,dy) for i,dx,dy in (("hollister",-16.4,-5.6),("lululemon",-5.4,-5.6),("sephora",5.6,-5.6),("chart-house",16.6,-5.6),("vineyard-vines",-16.4,5.6),("sperry",-5.4,5.6),("ray-ban",5.6,5.6),("pandora",16.6,5.6))]
pins+=[["shop","lighthouse-gifts",3]+f(381,-145,5),["dine","compass-rose",1]+f(262,-384,64),["hotel","mariner",1]+f(232,-370,26),["fun","lz",1]+A("launch",16),["fun","hlights",1]+f(342,-192),
 ["spot","gate",1]+f(342,-326,8),["spot","stands",3]+f(394,-240,0),["spot","dock",1]+f(424,-104),["spot","bus",1]+f(359,-386,1),["spot","pickup",2]+f(415,-386,1),["spot","lot-n",2]+f(392,-474),["spot","lot-e",2]+f(608,-240),["wc","wc-w",2]+f(207,-184),["wc","wc-e",2]+f(475,-177),["spot","pool",2]+f(256,-458),["spot","lighthouse",2]+f(391,-147,22),
 ["hotel","ironworks",1]+f(-74,-404,33),["spot","iw-pool",1]+f(16,-304,8),["spot","iw-pool2",2]+f(35,-368,8),["spot","iw-bus",1]+f(-146,-385,1),["spot","iw-pickup",2]+f(-104,-405,1),["spot","iw-lot",1]+f(-279.5,-346),["spot","iw-lot-n",2]+f(19,-505),
 ["spot","iw-quay",2]+f(-122,-224),["spot","iw-b1",2]+f(-64,-347,4),["spot","iw-b4",1]+f(-116,-111,5),
 ["hotel","azure",1]+f(-289,38,22),["spot","az-pool",1]+f(-180,70),["spot","az-inf",1]+f(-190,138),["spot","az-beach",2]+f(-255,-36),["spot","az-dock",1]+f(-34,-67,4),["spot","az-bus",1]+f(-345,62,1),["spot","az-pickup",2]+f(-352,18,1),["spot","az-spa",2]+f(-349,108,6),["spot","az-stage",2]+f(-359,-24,4),
 ["hotel","lunar",1]+f(230,298,12),["spot","ld-lob2",1]+f(142,-10,10),["spot","ld-pool",1]+f(230,100),["spot","ld-moon",2]+f(230,166),["spot","ld-south",1]+f(230,406),["spot","ld-ring",2]+f(148.5,160,1),["spot","ld-bus",1]+f(214,351,2),["spot","ld-pickup",2]+f(230,321,7),["spot","ld-dock",1]+f(142,-72,4),["spot","ld-garage",1]+f(48,87,22),["spot","ld-lot",1]+f(-190,302,8),["spot","hub",1]+f(-94,420,12)]
e=lambda x,y,z=0:f(x-518,y-92,z)   # the stadium keeps its own coordinates, and so does the hotel, which is turned 30 degrees
eh=lambda x,y,z=0:f(.866025*x+.5*y-875.971,-.5*x+.866025*y+76.408,z)
pins+=[["hotel","espn",1]+eh(-80,942,30),["fun","stadium",1]+e(-352,832,8),["spot","es-pool",1]+eh(-53,836),["spot","es-bus",1]+eh(-158,1086,1),["spot","es-pickup",2]+eh(-80,966,11),["spot","es-lot1",1]+eh(-77,1174),["spot","es-lot2",2]+eh(-233,980),["spot","es-bus2",1]+e(-292,1086,1),["spot","es-gar",1]+e(-205,768,13),["spot","es-lots",1]+e(-562,726)]
LD="Lunar Dunes Resort"; AZ="Azure Palms Resort"; IW="Ironworks Factory Resort"; HB="Elemental Harbor"
spots={"gate":["Harbor Entrance","in","The glass pavilion everyone comes in through, with the ship’s anchor on the roof. Security is inside, the bus stop is right behind it, and the main walkway starts at the bottom of the steps."],
"stands":["Harbor Lights Stands","seat","Six rows of timber benches that step down to the water all the way around the circle, with five ways in. Seats are first come, first served, and free."],
"dock":["Harbor Boat Dock","boat","Boats from the other resorts tie up here, next to the lighthouse and well away from the fountains."],
"bus":["Bus Stop","bus","Resort buses drop off and pick up right outside the glass entrance."],"pickup":["Rideshare Pickup","car","Uber, Lyft and taxis pick up along the same curb, just past the buses."],
"lot-n":["North Parking","park","The closest parking. Follow the crosswalks past the garden to the entrance. Accessible spaces are in the front row."],"lot-e":["East Parking","park","The big lot for Elemental Harbor and The Mariner, with two ways in from the main road and sidewalks straight through it. Accessible spaces are in the row closest to the road."],
"wc-w":["Restrooms","wc","West side, between Bubba Gump and The Captain’s Table."],"wc-e":["Restrooms","wc","East side, between Fogo de Chão and Mainsail."],
"pool":["The Mariner Pool","pool","For hotel guests: a big lagoon pool with a swim-up bar, two water slides, a splash pad, hot tubs, cabanas, fire pits and a basketball court.","The Mariner"],"lighthouse":["The Lighthouse","light","A working lighthouse at the mouth of the lagoon, with a gift shop at the bottom."],
"iw-pool":["The Cog Pool","pool","A big pool shaped like a giant gear, up on the terrace between the wings, with a copper pipe slide and lounge chairs all the way around.",IW],"iw-pool2":["The Boiler Pool","pool","The second pool on the same terrace. It is long and calmer, better for laps and for sitting around.",IW],
"iw-bus":["Ironworks Bus Stop","bus","Buses drive in under the north wing, go around the loop and stop on the left side, a few steps from the lobby.",IW],"iw-pickup":["Ironworks Pickup","car","Uber, Lyft and taxis use the other side of the same loop, so they never mix with the buses.",IW],
"iw-lot":["Ironworks Main Parking","park","The big guest lot, with about 1,100 spaces. Sidewalks lead straight to the west wing and the lobby loop. Accessible spaces are in the row closest to the hotel.",IW],"iw-lot-n":["Ironworks North Parking","park","A second lot along the main road, right behind the north wing.",IW],
"iw-quay":["The Dockyard","flag","The timber courtyard along the canal, with an old crane, a steam engine and tables by the water.",IW],
"iw-b1":["Lobby Boat Landing","boat","The stop on the canal right by the lobby, under a curved glass and copper roof. This is the one to use with luggage.",IW],"iw-b4":["Ironworks Boat Dock","boat","The big dock on the lagoon, with a clock, benches and covered lines. Boats to the Harbor, the other hotels and the parks leave from here.",IW],
"az-pool":["The Lagoon Pool","pool","The main pool, winding through the middle of the resort with palm islands, a splash corner for kids and loungers the whole way around.",AZ],"az-inf":["The Infinity Pool","pool","A long, straight pool on two levels with a glass edge between them. Big daybeds sit right in the shallow water, and a wall of tall jungle grows along the far side.",AZ],
"az-beach":["The Beach","flag","White sand with thatched umbrellas, lifeguards and a swimming area. Lines of floats keep the boats well away from it.",AZ],"az-dock":["Azure Palms Boat Dock","boat","Past the far end of the beach, with its own walkway from the resort and the parking lot. Water taxis to the parks, the Harbor and the other hotels leave from here.",AZ],
"az-bus":["Azure Palms Bus Stop","bus","On the arrival loop, right across from the lobby doors.",AZ],"az-pickup":["Azure Palms Pickup","car","Uber, Lyft and taxis pull up along the top of the arrival loop, away from the buses.",AZ],"az-stage":["The Bandstand","flag","Live reggae and steel drums most evenings, with benches on a wood deck right by the beach.",AZ],"az-spa":["The Spa","flag","A quiet courtyard behind the gardens, with its own pavilions and a long reflecting pool.",AZ],
"ld-pool":["The Crater Pool","pool","The big one, in the very center of the rings, with two water slides and a white moon standing on an island.",LD],"ld-moon":["The Crescent Pool","pool","A calmer pool shaped like a crescent moon, just below the Crater Pool, with a hot tub on each side.",LD],"ld-south":["The Eclipse Pool","pool","The south pool, tucked between the smaller buildings a short walk from the round lobby.",LD],
"ld-lob2":["The Lagoon Lobby","in","The second lobby, right by the boat dock and the garage. You can check in here too.",LD],"ld-ring":["The Garden Walks","flag","Every pair of buildings has an outdoor walk between them, with neat rows of little bushes on both sides. Ground floor rooms open right onto it, and each building has a grand entrance with lifts.",LD],
"ld-bus":["Lunar Dunes Bus Stop","bus","On the loop in front of the round lobby.",LD],"ld-pickup":["Lunar Dunes Pickup","car","Uber, Lyft, taxis and check-in, under the white canopy at the round lobby.",LD],"ld-dock":["Lunar Dunes Boat Dock","boat","Right behind the Lagoon Lobby. Water taxis go to the back entrances of Element Water and Element Fire.",LD],
"ld-garage":["Shared Garage","park","Seven levels and about 3,100 spaces for Lunar Dunes and Azure Palms, with solar shades and a garden on the roof. A path leads through the jungle to Azure Palms.",LD],"ld-lot":["South Parking","park","Two big lots, one on each side of the road, with about 1,780 spaces for Azure Palms and Lunar Dunes. Two bridges go over the road between them, with stairs and an elevator at both ends, so nobody has to cross traffic.","Azure Palms and Lunar Dunes"],
"hub":["The Hub","help","Elemental’s support center. Guest support, the resort’s operations center and the employee lounge are all here, in a glass crescent around a round pool. The first one opened in 2010 and closed in 2020, when support moved online and nobody liked it. This one is new from the ground up, in a new spot, and opened in 2023.","Elemental Jacksonville Resort"]}
ES="Elemental ESPN Sports Resort"
spots.update({"es-pool":["The Football Pool","pool","A big pool shaped like a football, laces and all, behind the hotel inside the red running track. There are two hot tubs and a bar next to it.",ES],
"es-bus":["ESPN Resort Bus Stop","bus","Only for the hotel, right at the front of the resort and a short walk from the lobby.",ES],"es-bus2":["ESPN Stadium Bus Stop","bus","Buses stop on both sides of the road, right below the main plaza and the front gate.","ESPN Stadium"],"es-pickup":["ESPN Pickup","car","Uber, Lyft, taxis and check-in, under the red canopy.",ES],
"es-lot1":["Guest Parking","park","The main lot, only for hotel guests, right across from the entrance. About 400 spaces, with accessible ones in the row closest to the hotel.",ES],"es-lot2":["Small Guest Parking","park","A smaller lot next to the hotel, also only for hotel guests.",ES],
"es-gar":["ESPN Stadium Garage","park","Four low levels that curve around the stadium, with about 930 spaces, solar shades and a garden on the roof. A covered walk goes straight to the east gate.","ESPN Stadium"],
"es-lots":["Stadium Parking","park","Five lots with about 1,600 spaces, trees through every row and garden walks to the gates. Stadium traffic has its own road in, so it never passes the hotel.","ESPN Stadium"]})
q=lambda o:json.dumps(o,ensure_ascii=False)
places=[[HB]+f(342,-240),["The Mariner"]+f(250,-430),["Ironworks Factory"]+f(-50,-330),["Azure Palms"]+f(-180,60),["Lunar Dunes"]+f(230,115),["Lunar Dunes"]+f(230,350),["ESPN Sports Resort"]+eh(-80,980),["ESPN Stadium"]+e(-352,860),["The Hub"]+f(-94,452)]
D=f"images/map/{ver}/"; j=json.dumps
open(f"{REPO}/maps.js","w").write('/* The resort map: the whole resort blurred (base), with the finished places on top cut into tiles at three sizes, and where the pins go (0 to 1 across and down).\n   Made by tools/map/pins.py after a render. Pin: [type, id, priority, x, y]. dine, shop and hotel ids match data.js. */\nwindow.EA_MAPS = {\n  resort: { name: "Elemental Jacksonville Resort", dir: '+j(D)+', base: '+j(D+"base.webp")+', thumb: '+j(D+"thumb.webp")+f', bg: "{bg}", tile: {T}, ppm: {S:.4f},\n    w: {round(WW*S)}, h: {round(WH*S)}, ox: {round((X0-WX)*S)}, oy: {round((Y0-WY)*S)}, fw: {W}, fh: {H},\n    tiles: '+j(tiles)+",\n    start: "+q(f(342,-245))+", wide: "+q(f(120,-60))+", wideW: 7644"+",\n    places: "+q(places)+",\n    pins: [\n      "+",\n      ".join(q(p) for p in pins)+"\n    ],\n    spots: {\n      "+",\n      ".join(q(k)+": "+q(v) for k,v in spots.items())+"\n    } }\n};\n"); print(n,"tiles",len(pins),"pins",W,H,bg)
