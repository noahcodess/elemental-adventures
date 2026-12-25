# the painted ground becomes a 3D surface with water cut into it
q=3; shp=(int((G0[3]-G0[1])*q),int((G0[2]-G0[0])*q))
def ras(p,q=3):
    m=np.zeros(shp,np.uint8); [cv2.fillPoly(m,[((np.array(z.exterior.coords)-(G0[0],G0[1]))*q).astype(np.int32)],255) for z in polys(p)]; [cv2.fillPoly(m,[((np.array(h.coords)-(G0[0],G0[1]))*q).astype(np.int32)],0) for z in polys(p) for h in z.interiors]; return m
Hm=np.zeros(shp,np.float32)
for p,h in PLAT: Hm=np.maximum(Hm,h*np.clip(cv2.distanceTransform(ras(p),cv2.DIST_L2,5)/q/1.7,0,1))
dw=cv2.distanceTransform(255-ras(water),cv2.DIST_L2,5)/q; Hm=WL+(Hm-WL)*np.clip(dw/9,0,1)
zat=lambda x,y,q=3:float(Hm[max(0,min(shp[0]-1,int((y-G0[1])*q))),max(0,min(shp[1]-1,int((x-G0[0])*q)))])
st=1.0; nx,ny=int((G0[2]-G0[0])/st)+1,int((G0[3]-G0[1])/st)+1; ix=np.clip((np.arange(nx)*st*q).astype(int),0,shp[1]-1); iy=np.clip((np.arange(ny)*st*q).astype(int),0,shp[0]-1); Z=Hm[np.ix_(iy,ix)]
gx,gy=np.meshgrid(G0[0]+np.arange(nx)*st,G0[1]+np.arange(ny)*st); V=np.stack([gx,-gy,Z],2).reshape(-1,3); i0=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); F=np.stack([i0,i0+nx,i0+nx+1,i0+1],1)
me=bpy.data.meshes.new("g"); me.from_pydata(V.tolist(),[],F.tolist()); uv=me.uv_layers.new(); vi=F.ravel(); UV=np.stack([(V[vi,0]-G0[0])/(G0[2]-G0[0]),1-(-V[vi,1]-G0[1])/(G0[3]-G0[1])],1).astype(np.float32); uv.data.foreach_set("uv",UV.ravel()); me.polygons.foreach_set("use_smooth",[True]*len(F))
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; KK=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/"+GN+"_col.jpg"); KK.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/"+GN+"_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.22; KK.new(w.outputs[0],mp.inputs[0]); KK.new(mp.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
