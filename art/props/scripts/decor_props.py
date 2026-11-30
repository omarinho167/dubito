"""D-114 extension of prop_pipeline.py; sequential, no generation or scene writes.
Blender -- <table|rideaux|banc-public> <inspect|prepare|finish|verify>
"""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
base=Path(__file__).with_name('prop_pipeline.py').read_text(encoding='utf8').split("if mode=='prepare':")[0]
base=base.replace("{'banc-juge':'BancJuge'}", "{'banc-juge':'BancJuge','banc-public':'BancPublic'}")
exec(compile(base,str(Path(__file__).with_name('prop_pipeline.py')),'exec'))

def source():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system='METRIC'
    bpy.ops.import_scene.gltf(filepath=str(folder/'meshy-7'/(kind+'-meshy7.glb')))
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];select(obs)
    if len(obs)>1:bpy.ops.object.join()
    o=bpy.context.object;o.data.transform(o.matrix_world);o.parent=None;o.matrix_world.identity();o.name='HIGH_'+name
    return o

if mode=='inspect':
    sys.path.insert(0,str(REPO/'.agents/skills/blender-core/scripts'));import env_report
    write('environment.json',env_report.run())
    o=source();lo,hi=bounds([o]);a=np.array([v.co[:] for v in o.data.vertices])
    rays=[]
    for x,y in [(0,0),(0,-.1),(0,.1),(.2,0),(-.2,0)]:
        hit,p,n,_=o.ray_cast(Vector((x,y,hi.z+1)),Vector((0,0,-1)))
        rays.append(dict(x=x,y=y,hit=hit,p=list(p),n=list(n)))
    info=dict(tris=sum(len(p.vertices)-2 for p in o.data.polygons),min=list(lo),max=list(hi),quantiles=np.quantile(a,[0,.1,.25,.5,.75,.9,1],axis=0).tolist(),rays=rays)
    write('source-inspection.json',info);print(json.dumps(info),flush=True);render([o])
elif mode=='prepare':
    high=source();lo,hi=bounds([high]);cal={}
    center=(lo+hi)/2
    if kind=='table':
        for v in high.data.vertices:
            v.co.x=(v.co.x-center.x)*1.6/(hi.x-lo.x);v.co.y=(v.co.y-center.y)*1.6/(hi.y-lo.y);v.co.z=(v.co.z-lo.z)*.75/(hi.z-lo.z)
    elif kind=='rideaux':
        for v in high.data.vertices:
            # Uniform scale (keeps the drape proportions): rod-to-floor 3.67 m = layout anchor 3.75 - floor 0.08.
            f=3.67/(hi.z-lo.z);v.co.x=(v.co.x-center.x)*f;v.co.y=(v.co.y-center.y)*f;v.co.z=(v.co.z-hi.z)*f
        f=3.67/(hi.z-lo.z);cal=dict(width=(hi.x-lo.x)*f,height=3.67,uniformScale=f,pivot='rod center, top',layoutAnchorY=3.75,layoutFloorY=.08,note='wider than the 1.32 m panel rods: the drape covers the rod ends; adjust at assembly (3D.5)')
    else:
        hit,p,n,_=high.ray_cast(Vector((0,-.1,hi.z+1)),Vector((0,0,-1)))
        assert hit and n.z>.7,(p,n)
        seat=p.z
        # Source front is Blender -Y, retained as Unity +Z.
        for v in high.data.vertices:
            v.co.x=(v.co.x-center.x)*2.4/(hi.x-lo.x);v.co.y=(v.co.y-center.y)*2.4/(hi.x-lo.x)
            v.co.z=(v.co.z-lo.z)*.45/(seat-lo.z) if v.co.z<=seat else .45+(v.co.z-seat)*.55/(hi.z-seat)
        cal=dict(sourceSeat=seat,seatHeight=.45,backHeight=1.,forward='Blender -Y / Unity +Z')
    high.data.update();cleanup(high)
    col=bpy.data.collections.new('HIGH');bpy.context.scene.collection.children.link(col)
    for c in list(high.users_collection):c.objects.unlink(high)
    col.objects.link(high)
    low=high.copy();low.data=high.data.copy();low.name='SM_'+name
    col=bpy.data.collections.new('EXPORT');bpy.context.scene.collection.children.link(col);col.objects.link(low)
    select([low]);md=low.modifiers.new('CleanSurface','REMESH');md.mode='VOXEL';md.voxel_size={'table':.002,'rideaux':.006,'banc-public':.003}[kind];md.use_smooth_shade=True
    bpy.ops.object.modifier_apply(modifier=md.name)
    if kind=='table':
        # Retain the scanned turned pedestal and four curved feet, replace the
        # entire tabletop with concentric exact rings. Flat central disk z=.75.
        bm=bmesh.new();bm.from_mesh(low.data)
        bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=1e-7,plane_co=(0,0,.635),plane_no=(0,0,1),clear_outer=True)
        boundary=[e for e in bm.edges if e.is_boundary]
        bmesh.ops.holes_fill(bm,edges=boundary,sides=0);bm.to_mesh(low.data);bm.free()
    target={'table':8000-3584,'rideaux':6000,'banc-public':5000}[kind]
    md=low.modifiers.new('GameBudget','DECIMATE');md.ratio=target/sum(len(p.vertices)-2 for p in low.data.polygons);md.use_collapse_triangulate=True;bpy.ops.object.modifier_apply(modifier=md.name);cleanup(low)
    if kind=='table':
        profile=[(0,.632),(.735,.632),(.747,.635),(.751,.640),(.748,.648),(.738,.652),(.738,.695),(.744,.704),(.787,.710),(.8,.720),(.8,.731),(.794,.741),(.780,.746),(.773,.75),(0,.75)]
        verts=[];faces=[];rows=[];seg=128
        for r,z in profile:
            row=[]
            for i in range(seg if r else 1):
                a=i*math.tau/seg;row.append(len(verts));verts.append((r*math.cos(a),r*math.sin(a),z))
            rows.append(row)
        for a,b in zip(rows,rows[1:]):
            for i in range(seg):
                j=(i+1)%seg
                faces.append((a[0],b[j],b[i]) if len(a)==1 else (a[i],a[j],b[0]) if len(b)==1 else (a[i],a[j],b[j],b[i]))
        me=bpy.data.meshes.new('RoundFlatTop');me.from_pydata(verts,[],faces);me.update();top=bpy.data.objects.new('RoundFlatTop',me);col.objects.link(top)
        select([top,low]);bpy.ops.object.join();cleanup(low)
    # Drop tiny islands left by decimation (QA: floating/detached parts).
    bm=bmesh.new();bm.from_mesh(low.data);bm.verts.ensure_lookup_table();seen=set();drop=[]
    for v in bm.verts:
        if v in seen:continue
        stack=[v];island=[]
        while stack:
            w=stack.pop()
            if w in seen:continue
            seen.add(w);island.append(w);stack.extend(e.other_vert(w) for e in w.link_edges)
        if len(island)<60:drop.extend(island)
    bmesh.ops.delete(bm,geom=drop,context='VERTS');bm.to_mesh(low.data);bm.free();print('dropped tiny-island verts',len(drop),flush=True)
    # Lock the exact lowest contact to the ground after voxel reconstruction.
    if kind!='rideaux':
        lower,_=bounds([low])
        for v in low.data.vertices:
            if v.co.z<.015:v.co.z=max(0,v.co.z-lower.z)
    for p in low.data.polygons:p.use_smooth=not(kind=='table' and all(abs(low.data.vertices[i].co.z-.75)<1e-6 for i in p.vertices))
    bm=bmesh.new();bm.from_mesh(low.data)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-5)
    bmesh.ops.dissolve_degenerate(bm,edges=list(bm.edges),dist=2e-5)
    bmesh.ops.triangulate(bm,faces=list(bm.faces));bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(low.data);bm.free()
    low.data.materials.clear();low.data.materials.append(bpy.data.materials.new('M_'+name+'_BakeTarget'));unwrap(low)
    high.hide_render=True;high.hide_set(True);write('calibration.json',cal)
    report=qa([low]);bpy.ops.wm.save_as_mainfile(filepath=str(folder/(kind+'.blend')))
    assert report['pass'],report['errors']
    render([low])
elif mode=='finish':
    bpy.ops.wm.open_mainfile(filepath=str(folder/(kind+'.blend')))
    low=bpy.data.objects['SM_'+name];high=bpy.data.objects['HIGH_'+name]
    write('high-qa.json',qa_check.run(objects=[high.name],max_tris=100000,uv=False))
    high.hide_render=False;high.hide_set(False)
    result=bake(low,name,high,extrusion={'table':.012,'rideaux':.026,'banc-public':.018}[kind]);write('bake.json',result)
    high.hide_render=True;high.hide_set(True);finish([low])
elif mode=='render':
    # Re-render review views only (after a texture-only change such as retexture_wood.py).
    bpy.ops.wm.open_mainfile(filepath=str(folder/(kind+'.blend')))
    low=bpy.data.objects['SM_'+name];bpy.data.images.foreach(lambda i:None) if False else None
    for im in bpy.data.images:
        if im.source=='FILE':im.reload()
    render([low])
elif mode=='verify':
    code=Path(__file__).with_name('verify_fbx.py').read_text(encoding='utf8')
    code=code.replace("['chaise','banc-juge','marteau','horloge','lampe']","[kind]").replace("{'banc-juge':'BancJuge'}","{'banc-public':'BancPublic'}")
    exec(compile(code,'verify_fbx.py','exec'))
else:raise ValueError(mode)
