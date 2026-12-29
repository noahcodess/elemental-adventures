"""The parking lot, three times the size: the same two halves copied twice toward Elemental Harbor. Runs inside cel_plan.py when LOTS=1."""
VIEW=(-430,-60,-120,142); G0=(-462,-92,-88,174); SH=(134,268)     # how far left each copy sits
LCP=[(aff.translate(LA,-d,0),aff.translate(LB,-d,0)) for d in SH]; LNK=[aff.translate(LINK,-d,0) for d in SH]
DRV2=[LineString([(x,97),(x,120)]) for x in (-240,-180,-344,-304)]; DRN2=[aff.translate(DRN,-d,0) for d in SH]
ROAD=LineString([(-600,120),(8,120)]); road_=U([ROAD.buffer(RDW)]+[d.buffer(4.25) for d in DRV+DRV2+[DRN]+DRN2]); lots=U([LA.buffer(1.5),LB.buffer(1.5),LINK]+[z.buffer(1.5) for p in LCP for z in p]+LNK); rd=road_.buffer(6).buffer(-6).difference(U([LA,LB]+[z for p in LCP for z in p]))
SPN=[LineString([(-126,30),(-10,30)])]+[LineString([(-126-d,30),(-141.5-d+134,30)]) for d in SH]
walk_out=U([SPINE_.buffer(4.6,cap_style=2)]+[s.buffer(4.6,cap_style=2) for s in SPN[1:]]+[link(2.2,(-128-268,30),(-140.5-268,30)),LineString([(-700,111.95),(-128,111.95)]).buffer(1.7),PC([(-134,110.25),(-118,108.9),(-118,114.6),(-134,113.65)]),link(3.0,(-117,111.9),(-60,111.9)),link(1.5,(-700,129.4),(-20,129.4))]+[link(1.6,(x+6.6,99),(x+6.6,112)) for x in (-108,-240,-344)])
paths=walk_out.difference(rd.buffer(.3)).difference(lots); FIELD=sbox(-800,-200,-60,400); GARD=U([s.buffer(12.6,cap_style=2) for s in SPN]).difference(lots); LX2=(-108,-44,-240,-180,-344,-304)
