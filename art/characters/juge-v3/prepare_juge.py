"""Preserve Meshy topology/weights, prepare PBR and diagnostic renders. Blender 5.3."""
import bpy, sys, json, hashlib, math
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
REVIEW=HERE/'review'; REVIEW.mkdir(exist_ok=True)
OUT=HERE/'textures'; OUT.mkdir(exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.import_scene.fbx(filepath=str(HERE/'meshy/rig/rigged.fbx'))
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE'); rig.name='RIG_Juge'
mesh=next(o for o in bpy.data.objects if o.type=='MESH'); mesh.name='CHR_Juge'
def weight_hash():
    h=hashlib.sha256()
    for v in mesh.data.vertices:
        h.update(str([(mesh.vertex_groups[g.group].name,round(g.weight,8)) for g in v.groups]).encode())
    return h.hexdigest()
initial_weights=weight_hash()
# Bake the FBX coordinate conversion into the datablocks, without changing topology/weights.
mw=mesh.matrix_world.copy(); rw=rig.matrix_world.copy()
mesh.parent=None; mesh.data.transform(mw); mesh.matrix_world=Matrix.Identity(4)
rig.data.transform(rw); rig.matrix_world=Matrix.Identity(4)
mesh.parent=rig; mesh.matrix_parent_inverse=Matrix.Identity(4)
rig.animation_data_clear()
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
mat=mesh.data.materials[0]; mat.name='M_Juge'
nodes=mat.node_tree.nodes; nodes.clear(); links=mat.node_tree.links
bs=nodes.new('ShaderNodeBsdfPrincipled'); output=nodes.new('ShaderNodeOutputMaterial'); links.new(bs.outputs['BSDF'],output.inputs['Surface'])
def texture(file,space):
    im=bpy.data.images.load(str(HERE/'meshy/multi'/file),check_existing=True); im.colorspace_settings.name=space
    n=nodes.new('ShaderNodeTexImage'); n.image=im
    return n
base=texture('texture_base_color.png','sRGB'); links.new(base.outputs['Color'],bs.inputs['Base Color'])
rough=texture('texture_roughness.png','Non-Color'); links.new(rough.outputs['Color'],bs.inputs['Roughness'])
metal=texture('texture_metallic.png','Non-Color'); links.new(metal.outputs['Color'],bs.inputs['Metallic'])
normal=texture('texture_normal.png','Non-Color'); nm=nodes.new('ShaderNodeNormalMap'); links.new(normal.outputs['Color'],nm.inputs['Color']); links.new(nm.outputs['Normal'],bs.inputs['Normal'])
# Source maps are copied byte-for-byte; the URP data map is packed in Blender's raw data space.
import shutil
shutil.copyfile(HERE/'meshy/multi/texture_base_color.png',OUT/'T_Juge_BaseColor.png')
shutil.copyfile(HERE/'meshy/multi/texture_normal.png',OUT/'T_Juge_Normal.png')
w,h=rough.image.size; assert (w,h)==tuple(metal.image.size)
r=np.empty(w*h*4,dtype=np.float32); rough.image.pixels.foreach_get(r)
m=np.empty(w*h*4,dtype=np.float32); metal.image.pixels.foreach_get(m)
rgba=np.zeros((w*h,4),dtype=np.float32); rgba[:,0]=m.reshape(-1,4)[:,0]; rgba[:,3]=1-r.reshape(-1,4)[:,0]
if (w,h)==(2048,2048):
    rgba=rgba.reshape(h,w,4).repeat(2,axis=0).repeat(2,axis=1); w=h=4096
packed=bpy.data.images.new('T_Juge_MetallicSmoothness',width=w,height=h,alpha=True,is_data=True)
packed.pixels.foreach_set(rgba.ravel()); packed.filepath_raw=str(OUT/'T_Juge_MetallicSmoothness.png'); packed.file_format='PNG'; packed.save()
mesh.data.calc_loop_triangles(); bpy.context.view_layer.update()
stats={'triangles':len(mesh.data.loop_triangles),'vertices':len(mesh.data.vertices),'source_bones':len(rig.data.bones),'dimensions':list(mesh.dimensions),'weights_sha256_before':initial_weights,'weights_sha256_after':weight_hash(),'max_influences':max(len(v.groups) for v in mesh.data.vertices),'unweighted':sum(not v.groups for v in mesh.data.vertices)}
assert stats['triangles']==206427 and stats['weights_sha256_before']==stats['weights_sha256_after']
(REVIEW/'preservation.json').write_text(json.dumps(stats,indent=2))
sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=32; sc.cycles.use_denoising=True
prefs=bpy.context.preferences.addons['cycles'].preferences; prefs.compute_device_type='OPTIX'; prefs.get_devices()
for d in prefs.devices: d.use=d.type=='OPTIX'
assert any(d.use and d.type=='OPTIX' for d in prefs.devices)
sc.cycles.denoiser='OPTIX'; sc.render.resolution_x=1024; sc.render.resolution_y=1024; sc.render.resolution_percentage=100
sc.world.color=(0.22,0.22,0.22)
sc.view_settings.view_transform='AgX'
for name,loc,power,size in [('Key',(-2,-3,3),200,3),('Fill',(2,-1,2),120,2),('Rim',(0,2,3),240,2)]:
    l=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA')); sc.collection.objects.link(l); l.location=loc; l.data.energy=power; l.data.shape='DISK'; l.data.size=size
    l.rotation_euler=(Vector((0,0,1))-l.location).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.objects.new('ReviewCamera',bpy.data.cameras.new('ReviewCamera')); sc.collection.objects.link(cam); sc.camera=cam
def shoot(name,loc,target,lens):
    cam.location=loc; cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens
    sc.render.filepath=str(REVIEW/(name+'.png')); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'juge-v3-unity.blend'))
shoot('source_face',(0,-0.75,1.58),(0,-0.02,1.57),60)
shoot('source_front',(0,-3.3,1.1),(0,0,0.91),60)
print('PRESERVED',json.dumps(stats))
