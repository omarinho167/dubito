"""D-123: solve on disposable crops; copy weights only, forearm blend, never alter asset geometry.
Blender 5.3 -b juge-v3-unity.blend -P reweight_hands.py -- heat|surface [smooth_iterations]
"""
import bpy,sys,os,json,time,numpy as np,bmesh
from pathlib import Path
from mathutils.kdtree import KDTree
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
from hand_common import *
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['heat']
method=args[0]; smooth=int(args[1]) if len(args)>1 else 5
resolution=int(os.environ.get('JUGE_SHD_RESOLUTION','128'))
label=method+('_r'+str(resolution) if method=='surface' and resolution!=128 else '')
mesh=bpy.data.objects['CHR_Juge']; rig=bpy.data.objects['RIG_Juge']
original=weight_array(mesh); result=original.copy(); geometry_before=geometry_hash(mesh)
xyz=coordinates(mesh); masks=regions(mesh,rig); stats={'method':method,'smoothing_iterations':smooth,'sides':{}}
start=time.time()
for side,reg in masks.items():
    # More margin than the final copy region, so no abrupt truncation of the solver at the wrist.
    wrist=np.array(rig.data.bones[side+'Hand'].head_local)
    elbow=np.array(rig.data.bones[side+'LowerArm'].head_local)
    axis=wrist-elbow; axis/=np.linalg.norm(axis); longitudinal=(xyz-wrist)@axis
    crop=(longitudinal>=-.11)&(np.linalg.norm(xyz-wrist,axis=1)<.27)&(xyz[:,0]*np.sign(wrist[0])>abs(wrist[0])-.13)
    faces=[p.vertices[:] for p in mesh.data.polygons if all(crop[v] for v in p.vertices)]
    ids=np.unique(np.array(faces).ravel()); mapping=np.full(len(xyz),-1,dtype=int); mapping[ids]=np.arange(len(ids))
    data=bpy.data.meshes.new('SOLVE_'+side); data.from_pydata(xyz[ids].tolist(),[],[[int(mapping[v]) for v in f] for f in faces]); data.update()
    temp=bpy.data.objects.new('SOLVE_'+side,data); bpy.context.scene.collection.objects.link(temp)
    # FBX seam copies represent one surface; collapse only identical seam coordinates in solver.
    bm=bmesh.new(); bm.from_mesh(data); pre=len(bm.verts)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7); bm.to_mesh(data); bm.free(); data.update()
    kd=KDTree(len(data.vertices))
    for v in data.vertices: kd.insert(v.co,v.index)
    kd.balance(); transfer=np.array([kd.find(xyz[v])[1] for v in ids])
    arm=rig.copy(); arm.data=rig.data.copy(); bpy.context.scene.collection.objects.link(arm)
    arm.name='SOLVE_RIG_'+side; arm.animation_data_clear()
    for b in arm.data.bones:
        b.use_deform=b.name==side+'Hand' or b.name==side+'LowerArm' or any(b.name==side+f+p for f in FINGERS for p in PARTS)
    bpy.ops.object.select_all(action='DESELECT'); temp.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active=arm
    print('SOLVING',method,side,pre,len(data.vertices),len(data.polygons),flush=True)
    if method=='heat':
        status=bpy.ops.object.parent_set(type='ARMATURE_AUTO'); print('HEAT_STATUS',status,flush=True)
    elif method=='surface':
        # Register in this Blender session only; use the add-on's I/O and solver synchronously.
        # Its normal operator requires a UI modal timer, unsuitable for background Blender.
        import importlib, subprocess, types
        addon_dir=Path(os.environ['JUGE_SHD_ADDON'])
        sys.path.insert(0,str(addon_dir.parent))
        shd=importlib.import_module('surface_heat_diffuse_skinning')
        if not hasattr(bpy.types.Scene,'surface_resolution'): shd.register()
        bridge=types.SimpleNamespace(_permulation=[],_selected_indices=[],_selected_group_index_weights=[])
        io=shd.SFC_OT_ModalTimerOperator; work=addon_dir/'data'
        io.write_mesh_data(bridge,[temp],str(work/'untitled-mesh.txt'))
        bpy.context.view_layer.objects.active=arm
        io.write_bone_data(bridge,arm,str(work/'untitled-bone.txt'))
        command=[str(addon_dir/'bin/Windows/x64/shd.exe'),'untitled-mesh.txt','untitled-bone.txt','untitled-weight.txt',str(resolution),'5','64','4','0.2','3','n']
        solved_process=subprocess.run(command,cwd=str(work),capture_output=True,text=True,timeout=300)
        (HERE/(label+'-smooth'+str(smooth)+'-solver-'+side+'.log')).write_text(solved_process.stdout+'\n'+solved_process.stderr)
        print('SURFACE_SOLVER_EXIT',solved_process.returncode,flush=True)
        assert solved_process.returncode==0,solved_process.stderr
        io.read_weight_data(bridge,[temp],str(work/'untitled-weight.txt'))
        status={'FINISHED'}
        stats['addon']={'version':list(shd.bl_info['version']),'archive_sha256':os.environ.get('JUGE_SHD_SHA256'),'parameters':command[4:]}
    else: raise ValueError(method)
    bpy.ops.object.select_all(action='DESELECT'); temp.select_set(True); bpy.context.view_layer.objects.active=temp
    # The native Smooth operator smooths every deform group on the calculation surface.
    for v in data.vertices: v.select=True
    data.use_paint_mask_vertex=True
    bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
    bpy.ops.object.vertex_group_smooth(group_select_mode='ALL',factor=.5,repeat=smooth)
    bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL',limit=4)
    bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL',lock_active=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    solved=weight_array(temp); converted=np.zeros((len(data.vertices),len(mesh.vertex_groups)))
    for g in temp.vertex_groups:
        target=mesh.vertex_groups.get(g.name)
        if target: converted[:,target.index]=solved[:,g.index]
    unweighted=int(np.sum(converted.sum(axis=1)<.5))
    stats['sides'][side]={'solver_input_vertices':pre,'solver_vertices':len(data.vertices),'faces':len(data.polygons),'unweighted':unweighted,'operator':list(status)}
    assert unweighted==0, f'{side}: {unweighted} solver vertices without valid weights'
    alpha=reg['blend'][ids,None]
    result[ids]=original[ids]*(1-alpha)+converted[transfer]*alpha
    bpy.data.objects.remove(temp,do_unlink=True); bpy.data.meshes.remove(data)
    armdata=arm.data; bpy.data.objects.remove(arm,do_unlink=True); bpy.data.armatures.remove(armdata)
allowed=np.maximum(masks['Left']['blend'],masks['Right']['blend'])>0
for i in np.where(allowed)[0]:
    # Drop beyond 4 only in the authorised region; preserve the rest byte-for-byte.
    row=result[i]; keep=np.argsort(row)[-4:]; clean=np.zeros_like(row); clean[keep]=row[keep]; clean[clean<1e-6]=0
    clean/=clean.sum(); result[i]=clean
    for g in mesh.vertex_groups:
        if original[i,g.index]>0: g.remove([int(i)])
    for j in np.where(clean>0)[0]: mesh.vertex_groups[int(j)].add([int(i)],float(clean[j]),'REPLACE')
actual=weight_array(mesh)
assert np.array_equal(actual[~allowed],original[~allowed])
stats.update({'geometry_before':geometry_before,'geometry_after':geometry_hash(mesh),'changed_vertices':int(np.sum(np.max(abs(actual-original),axis=1)>1e-7)),
              'outside_region_changed':int(np.sum(np.max(abs(actual[~allowed]-original[~allowed]),axis=1)>0)),
              'max_influences':int(np.max(np.sum(actual>0,axis=1))),'unweighted':int(np.sum(actual.sum(axis=1)<.5)),
              'max_normalization_error':float(np.max(abs(actual.sum(axis=1)-1))),'elapsed_seconds':time.time()-start})
assert stats['geometry_before']==stats['geometry_after']
assert stats['max_influences']<=4 and stats['unweighted']==0
output=HERE/'review'/(label+'_smooth'+str(smooth)); output.mkdir(exist_ok=True,parents=True)
(output/'weights.json').write_text(json.dumps(stats,indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/('juge-v3-'+label+'-smooth'+str(smooth)+'.blend')))
print('WEIGHT_RESULT',json.dumps(stats),flush=True)
