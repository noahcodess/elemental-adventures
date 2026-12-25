"""Joins the finished pieces into one resort map: cuts it into tiles and writes maps.js with every pin.
Run after a render:  python3 pins.py <folder with the .png and .json files> <repo folder>"""
import json,sys,os,cv2,shutil,numpy as np,hashlib
SRC,REPO=sys.argv[1],sys.argv[2]; S=3000/464      # pixels per meter
# piece: file, where its left and top edges are, in meters. A piece to the west overlaps the next one by a few meters of water and is faded in
PIECES=[("harbor",110,-560),("ironworks",110-1948/S,-560)]
im={n:cv2.imread(f"{SRC}/{n}.png") for n,_,_ in PIECES}; X0=min(x for _,x,_ in PIECES); Y0=min(y for _,_,y in PIECES); px=lambda x,y:(round((x-X0)*S),round((y-Y0)*S))
W=max(px(x,y)[0]+im[n].shape[1] for n,x,y in PIECES); H=max(px(x,y)[1]+im[n].shape[0] for n,x,y in PIECES); full=np.zeros((H,W,3),np.uint8)
hx=px(110,-560)[0]; full[:,hx:hx+im["harbor"].shape[1]]=im["harbor"]; iw=im["ironworks"]; ov=iw.shape[1]-hx; a=np.clip(np.linspace(1.15,-.15,ov),0,1).astype(np.float32)[None,:,None]
seam=(iw[:,hx:]*a+full[:,hx:hx+ov]*(1-a)).astype(np.uint8); full[:,:hx]=iw[:,:hx]; full[:,hx:hx+ov]=seam
ver=hashlib.sha1(full[::7,::7].tobytes()).hexdigest()[:8]; shutil.rmtree(f"{REPO}/images/map",ignore_errors=True); out=f"{REPO}/images/map/{ver}"   # a new folder for every version, so nobody sees old tiles next to new ones
T=1024; n=0
for z in (0,1):
    os.makedirs(f"{out}/{z}"); m=full if z==0 else cv2.resize(full,(W//2,H//2),interpolation=cv2.INTER_AREA)
    for y in range(0,m.shape[0],T):
        for x in range(0,m.shape[1],T): cv2.imwrite(f"{out}/{z}/{x//T}_{y//T}.webp",cv2.copyMakeBorder(m[y:y+T+2,x:x+T+2],0,max(0,2-max(0,m.shape[0]-y-T)) if y+T+2>m.shape[0] else 0,0,max(0,2-max(0,m.shape[1]-x-T)) if x+T+2>m.shape[1] else 0,cv2.BORDER_REPLICATE),[cv2.IMWRITE_WEBP_QUALITY,83]); n+=1
cv2.imwrite(f"{out}/small.webp",cv2.resize(full,(W//5,H//5),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,66]); h=full[int(H*.42):int(H*.42)+1150,hx+700:hx+2250]; cv2.imwrite(f"{out}/thumb.webp",cv2.resize(h,(320,round(320*h.shape[0]/h.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,72])
cv2.imwrite(f"{SRC}/seam.jpg",full[600:2400,hx-500:hx+500]); cv2.imwrite(f"{SRC}/Elemental Resort Map.png",full)
f=lambda x,y,z=0:[round((x-X0)*S/W,5),round((y-z*.6745-Y0)*S/H,5)]
P=json.load(open(f"{SRC}/harbor.json"))["pos"]; A=lambda k,z,dx=0,dy=0:f(P[k][0]+dx,P[k][1]+dy,z)
# type, id, how early it wins a spot when pins are crowded (1 first), position
eat=[("starbucks","coffee",6,1),("mcdonalds","burgers2",9,2),("raising-canes","fingers",6,3),("shake-shack","shake",5,3),("galley","shed",14,2),("krakens-cove","kraken",11,1),("bubba-gump","shrimper",8,2),("captains-table","captains",10,1),("anchor-ember","boathouse",8,2),("saltwater","oyster",8,2),("tidepool-tea","boba",8,3),("crumbl","cookies",6,3),("voodoo","donuts",7,3),("ben-jerrys","scoops",7,3),("auntie-annes","pretzel",7,3),("cinnabon","cinnabon",6,3),("cheesecake-factory","cheesecake",12,1),("cantina","cantina",8,2),("nobu","nobu",8,1),("margaritaville","island",12,1),("brass-anchor","piano",8,3),("hard-rock-cafe","steelship",9,1),("fogo","churras",10,2),("mainsail","sails",14,1)]
shop=[("emporium","customs",13,1),("cargo-hold","cargo",17,1),("apple","glassstore",6,2),("nike","sneakers",7,2),("lego","bricks",8,2),("itsugar","candy",9,2),("louis-vuitton","trunkshop",8,2),("tiffany","giftbox",7,3),("rolex","watch",7,3),("message-bottle","bottle",7,3),("build-a-bear","bears",7,3),("sea-glass","seaglass",6,3)]
pins=[["dine",i,p]+A(k,z) for i,k,z,p in eat]+[["shop",i,p]+A(k,z) for i,k,z,p in shop]
pins+=[["shop",i,3]+A("row",6,dx,dy) for i,dx,dy in (("hollister",-16.4,-5.6),("lululemon",-5.4,-5.6),("sephora",5.6,-5.6),("chart-house",16.6,-5.6),("vineyard-vines",-16.4,5.6),("sperry",-5.4,5.6),("ray-ban",5.6,5.6),("pandora",16.6,5.6))]
pins+=[["shop","lighthouse-gifts",3]+f(381,-145,5),["dine","compass-rose",1]+f(262,-384,64),["hotel","mariner",1]+f(232,-370,26),["fun","lz",1]+A("launch",16),["fun","hlights",1]+f(342,-192),
 ["spot","gate",1]+f(342,-326,8),["spot","stands",3]+f(394,-240,0),["spot","dock",1]+f(424,-104),["spot","bus",1]+f(359,-386,1),["spot","pickup",2]+f(415,-386,1),["spot","lot-n",2]+f(392,-474),["spot","lot-e",2]+f(545,-240),["wc","wc-w",2]+f(207,-184),["wc","wc-e",2]+f(475,-177),["spot","pool",2]+f(256,-458),["spot","lighthouse",2]+f(391,-147,22),
 ["hotel","ironworks",1]+f(-73,-398,33),["spot","iw-pool",1]+f(20,-326,8),["spot","iw-bus",2]+f(-139,-420,2),["spot","iw-lot",2]+f(13,-505),["spot","iw-dock",1]+f(-110,-110),["spot","iw-quay",2]+f(-92,-226),["spot","iw-skyway",2]+f(-54,-330,32)]
IW="Ironworks Factory Resort"; HB="Elemental Harbor"
spots={"gate":["Harbor Entrance","in","The glass pavilion everyone comes in through, with the giant hook on the roof. Security is inside, the bus stop is right behind it, and the main walkway starts at the bottom of the steps."],
"stands":["Harbor Lights Stands","seat","Six rows of timber benches that step down to the water all the way around the circle, with five ways in. Seats are first come, first served, and free."],
"dock":["Harbor Boat Dock","boat","Boats from the other resorts tie up here, next to the lighthouse and well away from the fountains."],
"bus":["Bus Stop","bus","Resort buses drop off and pick up right outside the glass entrance."],"pickup":["Rideshare Pickup","car","Uber, Lyft and taxis pick up along the same curb, just past the buses."],
"lot-n":["North Parking","park","The closest parking. Follow the crosswalks past the garden to the entrance. Accessible spaces are in the front row."],"lot-e":["East Parking","park","The Harbor's bigger lot. The sidewalk along the road leads to the entrance. Accessible spaces are in the row closest to the road."],
"wc-w":["Restrooms","wc","West side, between Bubba Gump and The Captain’s Table."],"wc-e":["Restrooms","wc","East side, between Fogo de Chão and Mainsail."],
"pool":["The Mariner Pool","pool","For hotel guests: a big lagoon pool with a swim-up bar, two water slides, a splash pad, hot tubs, cabanas, fire pits and a basketball court.","The Mariner"],"lighthouse":["The Lighthouse","light","A working lighthouse at the mouth of the lagoon, with a gift shop at the bottom."],
"iw-pool":["Ironworks Pool","pool","A pool shaped like a giant cog, up on the terrace between the wings, with a boiler fountain in the middle and a copper pipe slide.",IW],"iw-bus":["Ironworks Bus Stop","bus","Buses have their own lane that runs under the west wing and stops at the front circle.",IW],
"iw-lot":["Ironworks Parking","park","Guest parking. The glass elevator by the corner of the lot goes up into the hotel. Accessible spaces are in the front row.",IW],"iw-dock":["Ironworks Boat Dock","boat","Boats to the Harbor and the parks leave from the lagoon. Some of them head up the canal and pass right under the hotel.",IW],
"iw-quay":["The Dockyard","flag","The timber courtyard along the canal, with an old crane, a steam engine and tables by the water.",IW],"iw-skyway":["The Skyway","flag","A glass walkway high above the canal. It leaves from the lobby, crosses over the top of one wing and comes down by elevator at another.",IW]}
q=lambda o:json.dumps(o,ensure_ascii=False)
places=[[HB]+f(342,-240),["The Mariner"]+f(250,-430),["Ironworks Factory"]+f(-50,-330)]
open(f"{REPO}/maps.js","w").write('/* The resort map: one big picture cut into tiles, and where its pins go (0 to 1 across and down).\n   Made by tools/map/pins.py after a render. Pin: [type, id, priority, x, y]. dine, shop and hotel ids match data.js. */\nwindow.EA_MAPS = {\n  resort: { name: "Elemental Jacksonville Resort", tiles: "images/map/'+ver+'/", small: "images/map/'+ver+'/small.webp", thumb: "images/map/'+ver+f'/thumb.webp", tile: {T}, w: {W}, h: {H}, start: '+q(f(342,-245))+",\n    places: "+q(places)+",\n    pins: [\n      "+",\n      ".join(q(p) for p in pins)+"\n    ],\n    spots: {\n      "+",\n      ".join(q(k)+": "+q(v) for k,v in spots.items())+"\n    } }\n};\n"); print(n,"tiles",len(pins),"pins",W,H)
