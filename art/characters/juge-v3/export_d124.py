"""D-124: original Meshy weights/topology, texture glasses, two unweighted sockets.
Run with Blender 5.3 --background --factory-startup --python-exit-code 1.
No Blender hand poses are constructed or exported.
"""
import bpy, sys, json, hashlib, math, shutil
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector, Quaternion
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT/'.agents/skills/blender-core/scripts'))
import env_report
print('ENV', json.dumps(env_report.run()))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(HERE/'meshy/rig/rigged.fbx'))
rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rig.name = 'RIG_Juge'
mesh = next(o for o in bpy.data.objects if o.type == 'MESH'); mesh.name = 'CHR_Juge'
def weights():
    return hashlib.sha256(str([[(mesh.vertex_groups[g.group].name, float(g.weight)) for g in v.groups] for v in mesh.data.vertices]).encode()).hexdigest()
before = weights()
mw = mesh.matrix_world.copy(); rw = rig.matrix_world.copy()
mesh.parent = None; mesh.data.transform(mw); mesh.matrix_world = Matrix.Identity(4)
rig.data.transform(rw); rig.matrix_world = Matrix.Identity(4)
mesh.parent = rig; mesh.matrix_parent_inverse = Matrix.Identity(4)
rig.animation_data_clear()
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
original_bones = {b.name: [list(row) for row in b.matrix_local] for b in rig.data.bones}
# UV-space rasterization of a continuous 3D mask: no per-face material boundaries.
im = bpy.data.images.load(str(HERE/'meshy/multi/texture_base_color.png'))
w,h = im.size
pixels = np.empty(w*h*4, np.float32); im.pixels.foreach_get(pixels); pixels = pixels.reshape(h,w,4)
dark = np.array([42,36,32], np.float32)/255
dark = np.where(dark <= .04045, dark/12.92, ((dark+.055)/1.055)**2.4)
mesh.data.calc_loop_triangles(); uv = mesh.data.uv_layers.active.data
painted = 0
for t in mesh.data.loop_triangles:
    xyz = np.array([mesh.data.vertices[i].co[:] for i in t.vertices])
    if xyz[:,2].max()<1.49 or xyz[:,2].min()>1.59 or xyz[:,1].min()>-.105: continue
    coords = np.array([uv[i].uv[:] for i in t.loops])*[w,h]-.5
    lo = np.maximum(np.floor(coords.min(axis=0)).astype(int),0); hi=np.minimum(np.ceil(coords.max(axis=0)).astype(int),[w-1,h-1])
    if np.any(hi<lo): continue
    xx,yy = np.meshgrid(np.arange(lo[0],hi[0]+1), np.arange(lo[1],hi[1]+1))
    a,b,c=coords; den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(den)<1e-8: continue
    u=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/den
    v=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/den
    inside=(u>=-.02)&(v>=-.02)&(u+v<=1.02)
    pos=u[...,None]*xyz[0]+v[...,None]*xyz[1]+(1-u-v)[...,None]*xyz[2]
    x,y,z=pos[...,0],pos[...,1],pos[...,2]
    r=np.sqrt(((np.abs(x)-.061)/.043)**2+((z-1.541)/.041)**2)
    rim=(np.abs(r-1)<.115)&(y<-.174)&(z>1.497)&(z<1.587)
    bridge=(np.abs(x)<.022)&(np.abs(z-(1.565-np.abs(x)*.25))<.004)&(y<-.196)&(y>-.218)
    temple=(np.abs(x)>.096)&(np.abs(x)<.119)&(z>1.548)&(z<1.563)&(y<-.110)
    mask=inside&(rim|bridge|temple)
    region=pixels[lo[1]:hi[1]+1,lo[0]:hi[0]+1,:3]; region[mask]=dark; painted+=int(mask.sum())
im.pixels.foreach_set(pixels.ravel()); im.filepath_raw=str(HERE/'textures/T_Juge_BaseColor.png'); im.file_format='PNG'; im.save()
mat=mesh.data.materials[0]; mat.name='M_Juge'; nodes=mat.node_tree.nodes; nodes.clear(); links=mat.node_tree.links
bs=nodes.new('ShaderNodeBsdfPrincipled'); out=nodes.new('ShaderNodeOutputMaterial'); links.new(bs.outputs['BSDF'],out.inputs['Surface'])
for file,socket,space in [('T_Juge_BaseColor.png','Base Color','sRGB'),('T_Juge_Normal.png','Normal','Non-Color'),('T_Juge_MetallicSmoothness.png','Metallic','Non-Color')]:
    image=im if socket=='Base Color' else bpy.data.images.load(str(HERE/'textures'/file)); image.colorspace_settings.name=space
    n=nodes.new('ShaderNodeTexImage'); n.image=image
    if socket=='Normal':
        normal=nodes.new('ShaderNodeNormalMap'); links.new(n.outputs['Color'],normal.inputs['Color']); links.new(normal.outputs['Normal'],bs.inputs['Normal'])
    elif socket=='Base Color': links.new(n.outputs['Color'],bs.inputs[socket])
bs.inputs['Roughness'].default_value=.65
# The socket axes are calibrated in Unity from the Humanoid poses. Bone-local offsets
# can be supplied as Unity local transforms after inspecting the actual grip.
bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
hand=rig.data.edit_bones['RightHand']; hm=hand.matrix.copy()
socket_rotations={'CardSocketBas':(.05523,.96436,-.00602,.25870),'CardSocketLeve':(-.13210,-.20549,.68134,.69000)}
for name,q in socket_rotations.items():
    # Unity FBX bone-local frame is reflected on Z relative to Blender.
    x,y,z,w=q
    local=Quaternion((w,-x,-y,z)).normalized().to_matrix().to_4x4()
    local.translation=(-.07251,.10235,.00540)
    b=rig.data.edit_bones.new(name); b.head=(0,0,0); b.tail=(0,.03,0); b.matrix=hm @ local; b.parent=hand; b.use_deform=True
bpy.ops.object.mode_set(mode='OBJECT')
assert before==weights()
bone_delta=max(float(np.abs(np.array(original_bones[b.name])-np.array(b.matrix_local)).max()) for b in rig.data.bones if b.name in original_bones)
assert bone_delta < 2e-5, bone_delta  # edit-mode orthogonalization of FBX float matrices
bpy.context.scene.unit_settings.system='METRIC'
bpy.context.scene.unit_settings.scale_length=1
bpy.context.view_layer.update()
stats={'triangles':len(mesh.data.loop_triangles),'vertices':len(mesh.data.vertices),'source_bones':66,'bones':len(rig.data.bones),'source_bone_max_roundoff':bone_delta,'weights_before':before,'weights_after':weights(),'dimensions':list(mesh.dimensions),'painted_texels':painted,'unweighted':sum(not v.groups for v in mesh.data.vertices),'max_influences':max(len(v.groups) for v in mesh.data.vertices)}
(HERE/'review/d124-preservation.json').write_text(json.dumps(stats,indent=2))
sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
(HERE/'review/d124-qa.json').write_text(json.dumps(qa_check.run(objects=['CHR_Juge'],profile='game',max_tris=200000),indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'juge-v3-d124.blend'))
for o in bpy.context.scene.objects: o.select_set(False)
rig.select_set(True); mesh.select_set(True)
dest=ROOT/'unity/Assets/Dubito/Art/Characters/Juge'
bpy.ops.export_scene.fbx(filepath=str(dest/'CHR_Juge.fbx'),use_selection=True,object_types={'MESH','ARMATURE'},global_scale=1,apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',axis_forward='-Z',axis_up='Y',bake_space_transform=False,use_mesh_modifiers=False,mesh_smooth_type='FACE',use_triangles=True,add_leaf_bones=False,use_armature_deform_only=False,bake_anim=False,path_mode='STRIP')
for file in ['T_Juge_BaseColor.png','T_Juge_Normal.png','T_Juge_MetallicSmoothness.png']: shutil.copyfile(HERE/'textures'/file,dest/file)
print('D124',json.dumps(stats))
