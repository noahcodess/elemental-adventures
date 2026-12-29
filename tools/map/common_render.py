# camera and render, whole, one BORDER, or in STRIPS
sc_=bpy.context.scene; camera(*VIEW,PX,samples=SPP); bpy.data.lights["s"].energy=2.85; vl=sc_.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_object_index=True; sc_.render.resolution_y=round(PX*VH/VW)
BD=os.environ.get("BORDER")
if BD: u0,v0,u1,v1=map(float,BD.split(",")); rr=sc_.render; rr.use_border=True; rr.use_crop_to_border=bool(os.environ.get('CROP')); rr.border_min_x,rr.border_max_x=max(0,(u0-VIEW[0])/VW),min(1,(u1-VIEW[0])/VW); rr.border_min_y,rr.border_max_y=max(0,1-(v1-VIEW[1])/VH),min(1,1-(v0-VIEW[1])/VH)
ims=sc_.render.image_settings
try: ims.media_type="MULTI_LAYER_IMAGE"
except Exception as ex: print("media",ex)
ims.file_format="OPEN_EXR_MULTILAYER"; ims.color_depth="16"; sc_.render.filepath=os.path.abspath(OUT)+".exr"; print("objects",len(bpy.data.objects)); NS=int(os.environ.get("STRIPS","0")); rr=sc_.render
if NS:   # a big picture needs less memory in strips: OUT_0.exr, OUT_1.exr ... each a little taller than it has to be, joined by strips.py
    rr.use_border=True; rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x=0,1; ry=rr.resolution_y; rows=[]
    for i in range(NS):
        a0,a1=max(0,round(ry*i/NS)-24),min(ry,round(ry*(i+1)/NS)+24); rows.append((a0,a1)); json.dump(rows,open(OUT+"_rows.json","w")); rr.border_min_y,rr.border_max_y=1-a1/ry,1-a0/ry; rr.filepath=os.path.abspath(OUT)+f"_{i}.exr"
        if os.path.exists(rr.filepath) and os.environ.get("KEEP"): continue
        t0=time.time(); bpy.ops.render.render(write_still=True); print("strip",i,round(time.time()-t0),"s",flush=True)
elif os.environ.get("BORDERS"):   # several patches of one picture from a single build: name:x0,y0,x1,y1;name:...
    rr.use_border=True; rr.use_crop_to_border=True
    for q_ in os.environ["BORDERS"].split(";"):
        nm_,bb_=q_.split(":"); u0,v0,u1,v1=map(float,bb_.split(",")); rx,ry=PX,rr.resolution_y; c0,c1=round((u0-VIEW[0])/VW*rx),round((u1-VIEW[0])/VW*rx); a0,a1=round((v0-VIEW[1])/VH*ry),round((v1-VIEW[1])/VH*ry)
        rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=c0/rx,c1/rx,1-a1/ry,1-a0/ry; rr.filepath=os.path.abspath(nm_)+".exr"; t0=time.time(); bpy.ops.render.render(write_still=True); print("patch",nm_,c0,a0,c1,a1,round(time.time()-t0),"s",flush=True)
else: t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
