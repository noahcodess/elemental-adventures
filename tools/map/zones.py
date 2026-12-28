"""The shape of every park, for the color filter on the map: hugs its walkways and buildings, not the woods around it. Writes out/zones.json (resort meters)"""
import json,sys,subprocess,numpy as np
from shapely.geometry import Polygon,box,Point,LineString
from shapely import affinity as aff
from shapely.ops import unary_union as U
if len(sys.argv)>1:
    m=__import__(sys.argv[1]); ps=[getattr(m,k) for k in sys.argv[2].split(",") if hasattr(m,k)]; q=U([p.buffer(0) for p in ps]); print(json.dumps([list(map(list,z.exterior.coords)) for z in getattr(q,"geoms",[q]) if z.geom_type=="Polygon"])); sys.exit()
def plan(mod,keys,dx,dy): return aff.translate(U([Polygon(p).buffer(0) for p in json.loads(subprocess.run([sys.executable,"zones.py",mod,keys],capture_output=True,text=True).stdout.strip().split("\n")[-1])]),dx,dy)
def shape(q,grow,close): z=q.buffer(grow+close).buffer(-close); z=max(getattr(z,"geoms",[z]),key=lambda s:s.area); return Polygon(z.exterior)
B=lambda *a:[box(*b) for b in a]
E=plan("earth_plan","paths",0,400); W=plan("water_plan","paths",380,-18); F=plan("fire_plan","paths",918,-82)
print(E.bounds,W.bounds,F.bounds)
# buildings, rides and water that belong to each park, on top of its walkways
o=lambda b:box(b[0]+340,b[1]-120,b[2]+340,b[3]-120); P=lambda *p:Polygon([(x+340,y-120) for x,y in p])
Wx=[o(b) for b in ((98,83,214,188),(204,140,300,212),(355,112,512,268),(506,133,572,187),(278,228,324,274),(46,470,140,545),(140,470,265,590),(400,352,512,470),(410,470,492,548),(318,430,396,503),(272,522,397,610),(322,40,445,80))]+[P((66,212),(120,202),(268,214),(276,330),(240,402),(150,432),(78,424),(62,300)),P((355,262),(330,330),(345,372),(270,470),(168,474),(164,420),(270,330),(330,262)),P((500,352),(530,372),(562,470),(550,548),(500,572),(440,540))]
Fx=[o(b) for b in ((637,62,748,158),(596,155,648,202),(630,185,690,245),(580,238,742,470),(755,222,822,295),(700,332,815,400),(572,498,628,528),(540,535,645,582),(645,520,728,560),(762,38,880,78))]+[P((572,466),(640,470),(672,480),(640,502),(576,500)),P((700,480),(784,474),(796,560),(730,576),(708,540))]
Ex=[o(b) for b in ((108,642,200,735),(290,662,505,745),(252,742,345,818),(362,735,428,828),(122,778,314,1002),(328,825,462,925),(558,742,716,826),(293,1118,497,1252),(500,848,742,922),(150,1005,300,1112))]+[P((50,790),(118,780),(130,960),(52,976)),P((52,985),(100,974),(136,1040),(134,1098),(52,1096)),P((60,1096),(290,1100),(250,1130),(180,1160),(80,1150)),P((490,920),(738,900),(738,980),(600,1000),(490,950)),Point(395+340,1032-120).buffer(79)]
pw=[json.load(open(f"out/prom{s}.json"))["core"] for s in "we"]; PR=U([Polygon(r).buffer(0) for q in pw for z in q for r in z])
RINGX=889; cutW=box(300,-200,RINGX,506); cutF=box(RINGX,-200,1400,508); cutE=box(300,506,1090,1140)
near=box(300,-200,RINGX,506)
w=shape(U([W]+Wx+[PR]).intersection(box(300,-200,1400,560)),4,11).intersection(cutW); f=shape(U([F.intersection(box(RINGX,-200,1400,560))]+Fx+[PR.intersection(box(860,0,1000,560))]),4,11).intersection(cutF); e=shape(U([E.intersection(box(300,470,1100,1136)),PR]+Ex),4,12).intersection(cutE)
def fin(z):
    z=max(getattr(z,"geoms",[z]),key=lambda s:s.area); z=Polygon(z.exterior).buffer(-6).buffer(13).buffer(-7).simplify(.6); return [[round(x,1),round(y,1)] for x,y in z.exterior.coords[:-1]]
Z={"earth":fin(e),"water":fin(w),"fire":fin(f)}
# no overlaps, and a hair of space where two parks meet
json.dump(Z,open("out/zones.json","w")); print({k:len(v) for k,v in Z.items()})
