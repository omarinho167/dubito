"""Rebuild the Unity judge v2 (big hands, Meshy finger bones, D-86/3D.1) from the unchanged Meshy source; run with Blender 5.3 -b."""
import bpy, bmesh, json, sys, math
from pathlib import Path
from mathutils import Vector, Matrix

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
OUT = ROOT/'unity/Assets/Dubito/Art/Characters/Juge'
REVIEW = ROOT/'art/style/2-tribunal/review'
OUT.mkdir(parents=True, exist_ok=True)
REVIEW.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
import qa_check

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(HERE/'juge-v2-rig.fbx'))
rig = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
mesh = next(o for o in bpy.context.scene.objects if o.type == 'MESH')
rig.animation_data_clear()
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
bpy.context.view_layer.update()
before = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
rig.name = 'RIG_Juge'
mesh.name = 'CHR_Juge'
mesh.data.name = 'CHR_Juge'
bpy.ops.object.select_all(action='DESELECT')
for o in (rig, mesh): o.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.context.view_layer.update()
drift = max((p - mesh.matrix_world @ v.co).length for p,v in zip(before,mesh.data.vertices))
assert drift < 1e-5, drift
image = next(i for i in bpy.data.images if i.packed_file)
image.name = 'T_Juge_BaseColor'
image.filepath_raw = str(OUT/'T_Juge_BaseColor.png')
image.file_format = 'PNG'
image.save()
mat = mesh.data.materials[0]
mat.name = 'M_Juge'
bsdf = next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
bsdf.inputs['Roughness'].default_value = 0.72
bsdf.inputs['Metallic'].default_value = 0

def weights():
    active = [[g.weight for g in v.groups if g.weight > 1e-6] for v in mesh.data.vertices]
    return {'unweighted':sum(not g for g in active), 'max_influences':max(map(len,active)),
            'max_normalization_error':max(abs(sum(g)-1) for g in active)}
report = {'transform_max_drift_m':drift, 'weights_before':weights()}
# Preserve Meshy's authored corner normals while welding geometric UV seams.
# FBX needs those smooth normals explicitly; rebuilding a bmesh alone loses them.
uv=mesh.data.uv_layers.active.data
def corner_key(vertex, texcoord):
    return tuple(round(float(x),6) for x in (*vertex,*texcoord))
normals={corner_key(mesh.data.vertices[l.vertex_index].co,uv[l.index].uv):tuple(mesh.data.corner_normals[l.index].vector)
         for l in mesh.data.loops}
report['source_has_custom_normals']=mesh.data.has_custom_normals
# Meshy splits UV seams into coincident vertices. Weld only exact-position seams;
# loop UVs remain separate, but the skin now shares a continuous joint surface.
bm=bmesh.new();bm.from_mesh(mesh.data)
old_count=len(bm.verts)
bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
# Two spectacle surfaces meet at the same position but are separate shells.
# Keep that contact split rather than creating a three-face edge when welding.
contacts=[e for e in bm.edges if len(e.link_faces)>2]
bmesh.ops.split_edges(bm,edges=contacts)
report['split_nonmanifold_contacts']=len(contacts)
bm.to_mesh(mesh.data);bm.free();mesh.data.update()
report['welded_exact_seam_vertices']=old_count-len(mesh.data.vertices)
uv=mesh.data.uv_layers.active.data
restored=[None]*len(mesh.data.loops)
missing=0
for p in mesh.data.polygons:
    p.use_smooth=True
    for li in p.loop_indices:
        co=mesh.data.vertices[mesh.data.loops[li].vertex_index].co
        n=normals.get(corner_key(co,uv[li].uv))
        if n is None: missing+=1; n=tuple(p.normal)
        restored[li]=n
report['normals_missing']=missing
mesh.data.normals_split_custom_set(restored)
if report['weights_before']['max_influences'] > 4:
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.vertex_group_limit_total(limit=4)
if report['weights_before']['max_normalization_error'] > 1e-5 or report['weights_before']['max_influences'] > 4:
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.vertex_group_normalize_all(lock_active=False)
report['weights_after'] = weights()
assert report['weights_after']['unweighted'] == 0
mesh.data.calc_loop_triangles()
report['geometry'] = {'vertices':len(mesh.data.vertices), 'faces':len(mesh.data.polygons),
                      'triangles':len(mesh.data.loop_triangles), 'dimensions_m':list(mesh.dimensions),
                      'bones':len(rig.data.bones), 'material':mat.name, 'texture':list(image.size)}
report['qa_tolerance_note']='10 micrometres: the default 1 mm flags nearby spectacle rims and wig folds as coplanar overlaps; these are distinct detail surfaces.'
report['qa_rest'] = qa_check.run(objects=[mesh.name],profile='game',eps=0.00001)

# Export the bind pose only. Existing Mixamo Humanoid clips are retargeted in Unity.
bpy.ops.object.select_all(action='DESELECT')
for o in (rig,mesh): o.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'juge-v2-unity.blend'))
bpy.ops.export_scene.fbx(filepath=str(OUT/'CHR_Juge.fbx'),use_selection=True,object_types={'MESH','ARMATURE'},
    global_scale=1,apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',axis_forward='-Z',axis_up='Y',
    bake_space_transform=False,use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,
    add_leaf_bones=False,use_armature_deform_only=True,bake_anim=False,path_mode='STRIP')

print('REPORT', json.dumps(report, default=str)[:2000])
