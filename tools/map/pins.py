"""Writes maps.js: where every pin sits on the finished picture. Run after the final render: python3 pins.py final.json ../../maps.js"""
import json,sys,re
J=json.load(open(sys.argv[1])); V=J["view"]; P=J["pos"]; f=lambda x,y,z=0:[round((x-V[0])/(V[2]-V[0]),4),round((y-z*.6745-V[1])/(V[3]-V[1]),4)]
A=lambda k,z,dx=0,dy=0:f(P[k][0]+dx,P[k][1]+dy,z)
# type, id, how early it wins a spot when pins are crowded (1 first), position
eat=[("starbucks","coffee",6,1),("mcdonalds","burgers2",9,2),("raising-canes","fingers",6,3),("shake-shack","shake",5,3),("galley","shed",14,2),("krakens-cove","kraken",11,1),("bubba-gump","shrimper",8,2),("captains-table","captains",10,1),("anchor-ember","boathouse",8,2),("saltwater","oyster",8,2),("tidepool-tea","boba",8,3),("crumbl","cookies",6,3),("voodoo","donuts",7,3),("ben-jerrys","scoops",7,3),("auntie-annes","pretzel",7,3),("cinnabon","cinnabon",6,3),("cheesecake-factory","cheesecake",12,1),("cantina","cantina",8,2),("nobu","nobu",8,1),("margaritaville","island",12,1),("brass-anchor","piano",8,3),("hard-rock-cafe","steelship",9,1),("fogo","churras",10,2),("mainsail","sails",14,1)]
shop=[("emporium","customs",13,1),("cargo-hold","cargo",17,1),("apple","glassstore",6,2),("nike","sneakers",7,2),("lego","bricks",8,2),("itsugar","candy",9,2),("louis-vuitton","trunkshop",8,2),("tiffany","giftbox",7,3),("rolex","watch",7,3),("message-bottle","bottle",7,3),("build-a-bear","bears",7,3),("sea-glass","seaglass",6,3)]
pins=[["dine",i,p]+A(k,z) for i,k,z,p in eat]+[["shop",i,p]+A(k,z) for i,k,z,p in shop]
pins+=[["shop",i,3]+A("row",6,dx,dy) for i,dx,dy in (("hollister",-16.4,-5.6),("lululemon",-5.4,-5.6),("sephora",5.6,-5.6),("chart-house",16.6,-5.6),("vineyard-vines",-16.4,5.6),("sperry",-5.4,5.6),("ray-ban",5.6,5.6),("pandora",16.6,5.6))]
pins+=[["shop","lighthouse-gifts",3]+f(381,-145,5),["dine","compass-rose",1]+f(262,-384,64),["hotel","mariner",1]+f(232,-370,26),["fun","lz",1]+A("launch",16),["fun","hlights",1]+f(342,-192),
 ["spot","gate",1]+f(342,-326,8),["spot","stands",3]+f(394,-240,0),["spot","dock",1]+f(424,-104),["spot","bus",1]+f(359,-386,1),["spot","pickup",2]+f(415,-386,1),["spot","lot-n",2]+f(392,-474),["spot","lot-e",2]+f(545,-240),
 ["wc","wc-w",2]+A("restroom",0,207-P["restroom"][0],-184-P["restroom"][1]),["wc","wc-e",2]+A("restroom",0,475-P["restroom"][0],-177-P["restroom"][1]),
 ["spot","pool",2]+f(256,-458),["spot","lighthouse",2]+f(391,-147,22)]
spots={"gate":["Harbor Entrance","in","The glass pavilion everyone comes in through, with the giant hook on the roof. Security is inside, the bus stop is right behind it, and the main walkway starts at the bottom of the steps."],
"stands":["Harbor Lights Stands","seat","Six rows of timber benches that step down to the water all the way around the circle, with five ways in. Seats are first come, first served, and free."],
"dock":["Harbor Boat Dock","boat","Boats from the other resorts tie up here, next to the lighthouse and well away from the fountains."],
"bus":["Bus Stop","bus","Resort buses drop off and pick up right outside the glass entrance."],
"pickup":["Rideshare Pickup","car","Uber, Lyft and taxis pick up along the same curb, just past the buses."],
"lot-n":["North Parking","park","The closest parking. Follow the crosswalks past the garden to the entrance. Accessible spaces are in the front row."],
"lot-e":["East Parking","park","The Harbor's bigger lot. The sidewalk along the road leads to the entrance. Accessible spaces are in the row closest to the road."],
"wc-w":["Restrooms","wc","West side, between Bubba Gump and The Captain’s Table."],"wc-e":["Restrooms","wc","East side, between Fogo de Chão and Mainsail."],
"pool":["The Mariner Pool","pool","For hotel guests: a big lagoon pool with a swim-up bar, two water slides, a splash pad, hot tubs, cabanas, fire pits and a basketball court."],
"lighthouse":["The Lighthouse","light","A working lighthouse at the mouth of the lagoon, with a gift shop at the bottom."]}
W,H=int(sys.argv[3]) if len(sys.argv)>3 else 3000,0; H=round(W*(V[3]-V[1])/(V[2]-V[0])); S=round(W/(V[2]-V[0]),4)
q=lambda o:json.dumps(o,ensure_ascii=False)
open(sys.argv[2],"w").write("/* The resort map: one finished picture per place, and where its pins go (0 to 1 across and down).\n   Made by tools/map/pins.py after a render. Pin: [type, id, priority, x, y]. dine, shop and hotel ids match data.js. */\nwindow.EA_MAPS = {\n  harbor: { name: \"Elemental Harbor\", img: \"images/map/harbor.webp\", small: \"images/map/harbor-small.webp\", w: "+f"{W}, h: {H}"+", start: [0.5, "+str(f(342,-245)[1])+"],\n    pins: [\n      "+",\n      ".join(q(p) for p in pins)+"\n    ],\n    spots: {\n      "+",\n      ".join(q(k)+": "+q(v) for k,v in spots.items())+"\n    } }\n};\n"); print(len(pins),W,H)
