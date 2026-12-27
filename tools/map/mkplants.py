import re
o=open('old1/e_plants.py').read()
i=o.index('SQ=[q.buffer(.2)'); head=o[:i]; j=o.index('# the fountain: flowers'); defs=o[i:j]
j2=o.index('# trees and beds along'); fount=o[j:j2]; k1=o.index('# south lawn of the White House'); k2=o.index('# deep green on both sides'); lawn=o[k1:k2]
a='hard=U([paths,pst,cirw,inP,yardN,yards,SPL])'; assert a in defs; defs=defs.replace(a,'hard=U([paths,pst,paths_g,inP,SPL])')
a=defs.index('LOW=prep('); b=defs.index('north_=lambda'); defs=defs[:a]+'LOW=prep(U([slawn.buffer(3),sbox(680,386,790,412),sbox(672,404,798,436),Point(GLOBE[:2]).buffer(20),sbox(676,196,794,206)])); '+defs[b:]
defs=defs.replace('.union(TRAM.buffer(4))','').replace('for q in SQ if q.area>60]','for q in SQ if q.area>60 and q.convex_hull.area<q.area*3]'); assert 'area*3' in defs
open('e_plants.py','w').write(head+open('pl_a.txt').read()+defs+fount+open('pl_b.txt').read()+lawn+open('pl_c.txt').read())
