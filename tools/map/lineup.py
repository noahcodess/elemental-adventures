from places import *; import places, sys
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more()
L=[("gate",60),("launch",66),("cargo",60),("customs",42),("burgers2",42),("fingers",26),("coffee",24),("shake",26),("row",52),("glassstore",26),("sneakers",24),("bricks",22),("candy",20),("trunkshop",20),("giftbox",20),("watch",18),("cinnabon",16),("boba",16),("cookies",16),("bears",20),("donuts",18),("scoops",18),("pretzel",18),("seaglass",18),("bottle",22),("steelship",52),("cheesecake",38),("cantina",34),("island",42),("piano",28),("churras",32),("sails",46),("nobu",36),("shed",50),("kraken",44),("shrimper",36),("captains",56),("boathouse",38),("oyster",26)]
x=10;y=40;W=330;H=52
for n,w in L:
    if x+w>W: x=10;y+=H
    b=B(x+w/2,y); 
    try: getattr(places,n)(b); b.done(n)
    except Exception as e: print("FAIL",n,repr(e)); 
    x+=w
b=B(120,y+66); mariner(b); b.done("mariner"); print("rows to",y)
g=B(0,0); g.face([(-50,-600,-.02),(500,-600,-.02),(500,200,-.02),(-50,200,-.02)],"paver"); g.done()
camera(0,0,W,y+88,1650,samples=10); r=bpy.context.scene.render; r.filepath="/home/claude/work/map3d/lineup.png"; bpy.ops.render.render(write_still=True)
