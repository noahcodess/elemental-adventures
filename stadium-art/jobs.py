import json
ev=['football','classic','flag','soccer','womens','miami','kickball','bananas','ultimate','lacrosse','rugby','trucks','moto','horses','concert','band','sky','fireworks','cup','guests','practice','work']
J=[[e,{"dump":1},f"dumps/{e}.json"] for e in ev]
x={"dump":1,"cam":[-232,158,268],"look":[40,8,4],"fov":35.5,"w":1400,"h":860};J+=[["ext",x,"dumps/ext.json"],["ext",{**x,"mode":"night"},"dumps/extn.json"]]
r={"dump":1,"cam":[-120,62,164],"look":[0,9,-2],"fov":36,"w":1300,"h":800};J+=[["resort",r,"dumps/resort.json"],["resort",{**r,"mode":"night"},"dumps/resortn.json"]]
print(json.dumps(J))
