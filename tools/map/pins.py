"""Joins the finished pieces into one resort map: cuts it into tiles and writes maps.js with every pin.
Run after a render:  python3 pins.py <folder with the .png and .json files> <repo folder>"""
import json,sys,os,cv2,shutil,numpy as np,hashlib
SRC,REPO=sys.argv[1],sys.argv[2]; S=3000/464      # pixels per meter
# The world is the whole resort. BASE is the flat sketch of it (base.py), which gets blurred; the finished pieces go on top and fade softly into the blur
WX,WY,WW,WH=-760,-820,3360,2780
# piece: file, where its left and top edges are, in meters. A piece to the west overlaps the next one by a few meters of water and is faded in
PIECES=[("harbor",110,-560),("west",110-3493/S,-560)]
im={n:cv2.imread(f"{SRC}/{n}.png") for n,_,_ in PIECES}; X0=min(x for _,x,_ in PIECES); Y0=min(y for _,_,y in PIECES); px=lambda x,y:(round((x-X0)*S),round((y-Y0)*S))
W=max(px(x,y)[0]+im[n].shape[1] for n,x,y in PIECES); H=max(px(x,y)[1]+im[n].shape[0] for n,x,y in PIECES); full=np.zeros((H,W,3),np.uint8); have=np.zeros((H,W),np.uint8)
hb,iw=im["harbor"],im["west"]; hx=px(110,-560)[0]; full[:hb.shape[0],hx:hx+hb.shape[1]]=hb; have[:hb.shape[0],hx:hx+hb.shape[1]]=255; have[:iw.shape[0],:iw.shape[1]]=255
ov=iw.shape[1]-hx; hh=hb.shape[0]; a=np.clip(np.linspace(1.15,-.15,ov),0,1).astype(np.float32)[None,:,None]; full[:iw.shape[0],:hx]=iw[:,:hx]
full[:hh,hx:hx+ov]=(iw[:hh,hx:]*a+full[:hh,hx:hx+ov]*(1-a)).astype(np.uint8); full[hh:iw.shape[0],hx:hx+ov]=iw[hh:,hx:]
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
 ["spot","gate",1]+f(342,-326,8),["spot","stands",3]+f(394,-240,0),["spot","dock",1]+f(424,-104),["spot","bus",1]+f(359,-386,1),["spot","pickup",2]+f(415,-386,1),["spot","lot-n",2]+f(392,-474),["spot","lot-e",2]+f(545,-240),["wc","wc-w",2]+f(207,-184),["wc","wc-e",2]+f(475,-177),["spot","pool",2]+f(256,-458),["spot","lighthouse",2]+f(391,-147,22),
 ["hotel","ironworks",1]+f(-74,-404,33),["spot","iw-pool",1]+f(16,-304,8),["spot","iw-pool2",2]+f(35,-368,8),["spot","iw-bus",1]+f(-146,-385,1),["spot","iw-pickup",2]+f(-104,-405,1),["spot","iw-lot",1]+f(-284,-338),["spot","iw-lot-n",2]+f(19,-505),
 ["spot","iw-quay",2]+f(-122,-224),["spot","iw-b1",2]+f(-64,-347),["spot","iw-b2",2]+f(-104,-268),["spot","iw-b3",2]+f(-55,-240),["spot","iw-b4",1]+f(-109,-110),
 ["hotel","azure",1]+f(-289,38,20),["spot","az-pool",1]+f(-180,70),["spot","az-inf",1]+f(-182,146),["spot","az-beach",2]+f(-255,-36),["spot","az-dock",1]+f(-198,-66),["spot","az-bus",1]+f(-345,62,1),["spot","az-pickup",2]+f(-352,18,1),["spot","az-lot",1]+f(27,82),["spot","az-spa",2]+f(-330,115,6)]
AZ="Azure Palms Resort"; IW="Ironworks Factory Resort"; HB="Elemental Harbor"
spots={"gate":["Harbor Entrance","in","The glass pavilion everyone comes in through, with the giant hook on the roof. Security is inside, the bus stop is right behind it, and the main walkway starts at the bottom of the steps."],
"stands":["Harbor Lights Stands","seat","Six rows of timber benches that step down to the water all the way around the circle, with five ways in. Seats are first come, first served, and free."],
"dock":["Harbor Boat Dock","boat","Boats from the other resorts tie up here, next to the lighthouse and well away from the fountains."],
"bus":["Bus Stop","bus","Resort buses drop off and pick up right outside the glass entrance."],"pickup":["Rideshare Pickup","car","Uber, Lyft and taxis pick up along the same curb, just past the buses."],
"lot-n":["North Parking","park","The closest parking. Follow the crosswalks past the garden to the entrance. Accessible spaces are in the front row."],"lot-e":["East Parking","park","The Harbor's bigger lot. The sidewalk along the road leads to the entrance. Accessible spaces are in the row closest to the road."],
"wc-w":["Restrooms","wc","West side, between Bubba Gump and The Captain’s Table."],"wc-e":["Restrooms","wc","East side, between Fogo de Chão and Mainsail."],
"pool":["The Mariner Pool","pool","For hotel guests: a big lagoon pool with a swim-up bar, two water slides, a splash pad, hot tubs, cabanas, fire pits and a basketball court.","The Mariner"],"lighthouse":["The Lighthouse","light","A working lighthouse at the mouth of the lagoon, with a gift shop at the bottom."],
"iw-pool":["The Cog Pool","pool","A big pool shaped like a giant gear, up on the terrace between the wings, with a copper pipe slide and lounge chairs all the way around.",IW],"iw-pool2":["The Boiler Pool","pool","The second pool on the same terrace. It is long and calmer, better for laps and for sitting around.",IW],
"iw-bus":["Ironworks Bus Stop","bus","Buses drive in under the north wing, go around the loop and stop on the left side, a few steps from the lobby.",IW],"iw-pickup":["Ironworks Pickup","car","Uber, Lyft and taxis use the other side of the same loop, so they never mix with the buses.",IW],
"iw-lot":["Ironworks Main Parking","park","The big guest lot. Sidewalks lead straight to the west wing and the lobby loop. Accessible spaces are in the row closest to the hotel.",IW],"iw-lot-n":["Ironworks North Parking","park","A second lot along the main road, right behind the north wing.",IW],
"iw-quay":["The Dockyard","flag","The timber courtyard along the canal, with an old crane, a steam engine and tables by the water.",IW],
"iw-b1":["Lobby Boat Landing","boat","The first stop up the canal, right by the lobby. This is the one to use with luggage.",IW],"iw-b2":["Dockyard Boat Stop","boat","The canal stop in the middle of the resort, next to the crane and the south wing.",IW],"iw-b3":["Pool Boat Stop","boat","Gets off at the bottom of the steps to both pools.",IW],"iw-b4":["Ironworks Boat Dock","boat","The big dock on the lagoon. Boats to the Harbor, Azure Palms and the parks leave from here, and the canal boats turn around here too.",IW],
"az-pool":["The Lagoon Pool","pool","The main pool, winding through the middle of the resort with palm islands, a splash corner for kids and loungers the whole way around.",AZ],"az-inf":["The Infinity Pool","pool","A long curved pool on two levels with a glass edge between them. Big daybeds sit right in the shallow water.",AZ],
"az-beach":["The Beach","flag","White sand along the lagoon, with thatched umbrellas, fire pits and a view of the Ironworks across the water.",AZ],"az-dock":["Azure Palms Boat Dock","boat","Water taxis to the parks, the Harbor and the Ironworks leave from the end of the pier.",AZ],
"az-bus":["Azure Palms Bus Stop","bus","On the arrival loop, right across from the lobby doors.",AZ],"az-pickup":["Azure Palms Pickup","car","Uber, Lyft and taxis pull up along the top of the arrival loop, away from the buses.",AZ],"az-lot":["Azure Palms Parking","park","Guest parking behind the east wing, with a sidewalk into the resort. Accessible spaces are in the row closest to the hotel.",AZ],"az-spa":["The Spa","flag","A quiet courtyard behind the gardens, with its own pavilions and a long reflecting pool.",AZ]}
q=lambda o:json.dumps(o,ensure_ascii=False)
places=[[HB]+f(342,-240),["The Mariner"]+f(250,-430),["Ironworks Factory"]+f(-50,-330),["Azure Palms"]+f(-180,60)]
D=f"images/map/{ver}/"; j=json.dumps
open(f"{REPO}/maps.js","w").write('/* The resort map: the whole resort blurred (base), with the finished places on top cut into tiles at three sizes, and where the pins go (0 to 1 across and down).\n   Made by tools/map/pins.py after a render. Pin: [type, id, priority, x, y]. dine, shop and hotel ids match data.js. */\nwindow.EA_MAPS = {\n  resort: { name: "Elemental Jacksonville Resort", dir: '+j(D)+', base: '+j(D+"base.webp")+', thumb: '+j(D+"thumb.webp")+f', bg: "{bg}", tile: {T}, ppm: {S:.4f},\n    w: {round(WW*S)}, h: {round(WH*S)}, ox: {round((X0-WX)*S)}, oy: {round((Y0-WY)*S)}, fw: {W}, fh: {H},\n    tiles: '+j(tiles)+",\n    start: "+q(f(342,-245))+", wide: "+q(f(72,-172))+",\n    places: "+q(places)+",\n    pins: [\n      "+",\n      ".join(q(p) for p in pins)+"\n    ],\n    spots: {\n      "+",\n      ".join(q(k)+": "+q(v) for k,v in spots.items())+"\n    } }\n};\n"); print(n,"tiles",len(pins),"pins",W,H,bg)
