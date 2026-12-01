"""QA and export wrapper; no Unity Editor operations. Strict GPU bake in v2 wrapper."""
import bpy,bmesh,json,sys,runpy,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[3]; OUT=HERE/'renders/manchettes-v3'
mode=sys.argv[sys.argv.index('--')+1]
bpy.context.preferences.filepaths.save_version=0

def signature():
    result={}
    for ob in bpy.data.objects:
        if ob.type=='MESH' and ob.name.startswith('MainSnow'):
            data={'verts':[list(v.co) for v in ob.data.vertices], 'faces':[list(p.vertices) for p in ob.data.polygons],
                  'weights':[[(ob.vertex_groups[g.group].name,g.weight) for g in v.groups] for v in ob.data.vertices]}
            result[ob.name]=hashlib.sha256(json.dumps(data).encode()).hexdigest()
    ob=bpy.data.objects['Juge']; tag=ob.data.attributes['cuff_side']; lining=ob.data.attributes['lining_side']
    for label,attr in [('white',tag),('lining',lining)]:
        for side in [1,2]:
            data=sorted((tuple(v.co),tuple((ob.vertex_groups[g.group].name,g.weight) for g in v.groups)) for v in ob.data.vertices if attr.data[v.index].value==side)
            result[f'{label}_{side}']=hashlib.sha256(json.dumps(data).encode()).hexdigest()
    return result

if mode=='rebuild':
    import importlib.util
    from mathutils.kdtree import KDTree
    reference={}
    if (HERE/'greffe.blend').exists():
        bpy.ops.wm.open_mainfile(filepath=str(HERE/'greffe.blend'))
        reference={o.name:{'co':[tuple(o.matrix_world@v.co) for v in o.data.vertices],
                       'faces':len(o.data.polygons),'tris':sum(len(p.vertices)-2 for p in o.data.polygons)} for o in bpy.data.objects if o.type=='MESH'}
    spec=importlib.util.spec_from_file_location('graft_rebuild_v3',HERE/'graft_hand.py')
    graft=importlib.util.module_from_spec(spec); spec.loader.exec_module(graft)
    # The desktop app's alternative smoothing is left intact on disk. Bypass
    # just that hook in memory: our pass runs after lining / weight cleanup.
    graft.smooth_sleeve_rims=lambda *args: print('V3_REBUILD: bypassed alternative desktop-app rim hook',flush=True)
    graft.build()
    sys.argv=[str(HERE/'smooth_sleeves_v3.py'),'--','smooth','--source',str(HERE/'greffe.blend')]
    runpy.run_path(str(HERE/'smooth_sleeves_v3.py'),run_name='__main__')
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'working.blend'))
    result={}
    for name,old in reference.items():
        ob=bpy.data.objects[name]; coords=[ob.matrix_world@v.co for v in ob.data.vertices]
        kd=KDTree(len(old['co']))
        for i,p in enumerate(old['co']): kd.insert(p,i)
        kd.balance(); forward=max(kd.find(p)[2] for p in coords)
        kd=KDTree(len(coords))
        for i,p in enumerate(coords): kd.insert(p,i)
        kd.balance(); backward=max(kd.find(p)[2] for p in old['co'])
        result[name]={'max_nearest_mm':max(forward,backward)*1000,
                      'verts_before':len(old['co']),'verts_rebuilt':len(coords),
                      'faces_before':old['faces'],'faces_rebuilt':len(ob.data.polygons),
                      'tris_before':old['tris'],'tris_rebuilt':sum(len(p.vertices)-2 for p in ob.data.polygons)}
        assert result[name]['max_nearest_mm']<.01, (name,result[name])
        assert len(old['co'])==len(coords) and old['faces']==len(ob.data.polygons), (name,result[name])
    (OUT/'rebuild-proof.json').write_text(json.dumps(result,indent=2))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'greffe.blend'))
    print('REBUILD_PROOF',json.dumps(result),flush=True)
elif mode=='qa':
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'before.blend')); before=signature()
    bpy.ops.wm.open_mainfile(filepath=str(HERE/'greffe.blend')); after=signature()
    sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
    import qa_check
    result={'invariant_before':before,'invariant_after':after,'invariants_equal':before==after}
    assert before==after, 'White cuffs / lining / hands changed'
    result['full_asset']=qa_check.run(objects=['Juge','MainSnow.R','MainSnow.L'],profile='game',max_tris=100000)
    ob=bpy.data.objects['Juge']; arm=next(o for o in bpy.data.objects if o.type=='ARMATURE')
    result['local']={}
    for side,P in [('R','Right'),('L','Left')]:
        bone=arm.data.bones[P+'Hand']; h=arm.matrix_world@bone.head_local; B=(arm.matrix_world@bone.matrix_local).to_3x3().normalized()
        bm=bmesh.new(); bm.from_mesh(ob.data)
        hemtag=bm.verts.layers.int['black_hem_v3']; support=bm.verts.layers.int['black_support_v3']; num=1 if side=='R' else 2
        def near(v):
            return v[hemtag]==num or v[support]==num
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not near(v)],context='VERTS')
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        me=bpy.data.meshes.new('QA_Wrist'); bm.to_mesh(me); bm.free()
        local=bpy.data.objects.new('QA_Wrist',me); bpy.context.scene.collection.objects.link(local); local.matrix_world=ob.matrix_world.copy()
        for m in ob.data.materials: me.materials.append(m)
        result['local'][side]=qa_check.run(objects=[local.name],profile='game',max_tris=100000,eps=.00008,tol=.002)
        bpy.data.objects.remove(local,do_unlink=True); bpy.data.meshes.remove(me)
    (OUT/'qa.json').write_text(json.dumps(result,indent=2)); print('QA',json.dumps(result),flush=True)
elif mode=='install':
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'working.blend'))
    # Packed FBX images have absent original paths; their packed data is intact.
    for im in bpy.data.images:
        if im.packed_file and im.filepath.startswith('//'):
            im.filepath=bpy.path.abspath(im.filepath,start=str(HERE))
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'greffe.blend'))
elif mode=='final-sanity':
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'working.blend')); expected=signature()
    bpy.ops.wm.open_mainfile(filepath=str(HERE/'greffe.blend')); actual=signature()
    assert expected==actual, 'Installed geometry or weights differ from QA candidate'
    ob=bpy.data.objects['Juge']; assert ob.data.attributes.get('black_hem_v3')
    for side in 'RL':
        hand=bpy.data.objects['MainSnow.'+side]
        assert hand.data.uv_layers.get('UV_Jeu')
        assert any(n.type=='TEX_IMAGE' and n.image and 'BC' in n.image.name for n in hand.data.materials[0].node_tree.nodes)
    print('FINAL_SANITY',json.dumps({'geometry_matches_candidate':True,'skin_uv_bake_present':True,'hem_present':True}),flush=True)
elif mode=='bake':
    sys.argv=sys.argv[:sys.argv.index('--')+1]+['bake']
    runpy.run_path(str(HERE/'pipeline_manchettes_v2.py'),run_name='__main__')
elif mode=='export':
    runpy.run_path(str(HERE/'export_greffe.py'),run_name='__main__')
elif mode=='reimport':
    source=(HERE/'pipeline_manchettes_v2.py').read_text(encoding='utf-8').replace("OUT=HERE/'renders/manchettes-v2'","OUT=HERE/'renders/manchettes-v3'")
    exec(compile(source,str(HERE/'pipeline_manchettes_v2.py'),'exec'))
