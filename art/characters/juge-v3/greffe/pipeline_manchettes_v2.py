"""Read-only QA / strict OptiX bake / existing FBX exporter, with bounded output paths.

Blender -b --factory-startup --python-exit-code 1 --python pipeline_manchettes_v2.py -- qa|bake|export|reimport
"""
import bpy, bmesh, sys, json, runpy
from pathlib import Path
from mathutils import Matrix

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[3]
OUT=HERE/'renders/manchettes-v2'; OUT.mkdir(parents=True,exist_ok=True)
mode=sys.argv[sys.argv.index('--')+1]
bpy.context.preferences.filepaths.save_version=0 if mode=='export' else 1

def weights(ob, evaluated=False):
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()) if evaluated else None
    me=ev.to_mesh() if ev else ob.data
    sums=[sum(g.weight for g in v.groups) for v in me.vertices]
    result={'max_influences':max(len(v.groups) for v in me.vertices),'unweighted':sum(s<=0 for s in sums),
            'max_normalisation_error':max(abs(s-1) for s in sums)}
    if ev: ev.to_mesh_clear()
    return result

if mode=='bake':
    sys.path.insert(0,str(ROOT/'.agents/skills/blender-texture-baking/scripts'))
    sys.path.insert(0,str(ROOT/'.agents/skills/blender-core/scripts'))
    import bake_maps
    def optix_only(sc, device):
        prefs=bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type='OPTIX'; prefs.refresh_devices()
        assert any(d.type=='OPTIX' for d in prefs.devices), 'OptiX GPU is required'
        for d in prefs.devices: d.use=d.type=='OPTIX'
        sc.cycles.device='GPU'
        print('STRICT_GPU',[(d.name,d.type,d.use) for d in prefs.devices],flush=True)
        return 'OPTIX'
    bake_maps._set_device=optix_only
    runpy.run_path(str(HERE/'bake_skin.py'),run_name='__main__')
elif mode=='export':
    runpy.run_path(str(HERE/'export_greffe.py'),run_name='__main__')
elif mode=='qa':
    bpy.ops.wm.open_mainfile(filepath=str(HERE/'greffe.blend'))
    obs=[bpy.data.objects[n] for n in ['Juge','MainSnow.R','MainSnow.L']]
    result={'weights':{o.name:weights(o,True) for o in obs},
            'black_trim_faces':{s:obs[0].get('black_trim_faces_'+s,0) for s in 'RL'},'black_vertex_displacement':0}
    judge=obs[0]; side=judge.data.attributes['cuff_side']; edge=judge.data.attributes['cuff_edge']
    for P,num in [('Right',1),('Left',2)]:
        hg=judge.vertex_groups[P+'Hand'].index
        ws=[next((g.weight for g in v.groups if g.group==hg),0) for v in judge.data.vertices if side.data[v.index].value==num and edge.data[v.index].value]
        result[P+'_rim_hand_weight']=[min(ws),max(ws)]
    sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
    import qa_check
    result['full_asset']=qa_check.run(objects=[o.name for o in obs],profile='game',max_tris=100000)
    result['local_cuffs']={}
    for name,num in [('R',1),('L',2)]:
        bm=bmesh.new(); bm.from_mesh(judge.data); tag=bm.verts.layers.int['cuff_side']
        lining=bm.verts.layers.int.get('lining_side')
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if v[tag]!=num and (not lining or v[lining]!=num)],context='VERTS')
        me=bpy.data.meshes.new('QA_Cuff'+name); bm.to_mesh(me); bm.free()
        ob=bpy.data.objects.new('QA_Cuff'+name,me); bpy.context.scene.collection.objects.link(ob)
        ob.matrix_world=judge.matrix_world.copy()
        for mat in judge.data.materials: me.materials.append(mat)
        result['local_cuffs'][name]=qa_check.run(objects=[ob.name],profile='game',eps=.0001,tol=.002,max_tris=100000)
        bpy.data.objects.remove(ob,do_unlink=True)
    (OUT/'qa.json').write_text(json.dumps(result,indent=2))
    print('QA',json.dumps(result),flush=True)
elif mode=='reimport':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    path=ROOT/'unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx'
    bpy.ops.import_scene.fbx(filepath=str(path))
    result={'file_bytes':path.stat().st_size,'objects':{}}
    for ob in bpy.data.objects:
        if ob.type=='MESH':
            result['objects'][ob.name]={'dimensions':list(ob.dimensions),'triangles':sum(len(p.vertices)-2 for p in ob.data.polygons),**weights(ob)}
        elif ob.type=='ARMATURE': result['armature']={'scale':list(ob.scale),'bones':len(ob.data.bones)}
    (OUT/'fbx-reimport.json').write_text(json.dumps(result,indent=2)); print('FBX_REIMPORT',json.dumps(result),flush=True)
