import bpy,json,sys
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(HERE/'juge-v3-d124.blend'))
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPTIX'
prefs=bpy.context.preferences.addons['cycles'].preferences; prefs.compute_device_type='OPTIX'; prefs.get_devices()
for d in prefs.devices: d.use=d.type=='OPTIX'
assert any(d.use for d in prefs.devices)
(HERE/'review/d124-render-device.json').write_text(json.dumps({'engine':'CYCLES','device':'GPU','backend':'OPTIX','devices':[d.name for d in prefs.devices if d.use]},indent=2))
sc.render.resolution_x=sc.render.resolution_y=1024; sc.render.resolution_percentage=100
sc.world=bpy.data.worlds.new('ReviewWorld'); sc.world.color=(.2,.2,.2)
for loc,power,size in [((-2,-3,3),200,3),((2,-1,2),120,2),((0,2,3),240,2)]:
    o=bpy.data.objects.new('ReviewLight',bpy.data.lights.new('ReviewLight','AREA')); sc.collection.objects.link(o); o.location=loc; o.data.energy=power; o.data.shape='DISK'; o.data.size=size; o.rotation_euler=(Vector((0,0,1.3))-o.location).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.objects.new('ReviewCamera',bpy.data.cameras.new('ReviewCamera')); sc.collection.objects.link(cam); sc.camera=cam
for name,loc,target,scale in [('face',(0,-1,1.56),(0,0,1.56),.48),('front',(0,-3,1),(0,0,.91),1.95),('side',(3,0,1),(0,0,.91),1.95)]:
    cam.data.type='ORTHO'; cam.data.ortho_scale=scale; cam.location=loc; cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=str(HERE/f'review/d124-{name}.png'); bpy.ops.render.render(write_still=True)
mat=bpy.data.objects['CHR_Juge'].data.materials[0]
bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); bs.inputs['Base Color'].default_value=(.5,.5,.5,1)
for link in list(mat.node_tree.links):
    if link.to_node==bs and link.to_socket.name in ('Base Color','Normal'): mat.node_tree.links.remove(link)
wire=mat.node_tree.nodes.new('ShaderNodeWireframe'); wire.inputs['Size'].default_value=.00015; mat.node_tree.links.new(wire.outputs['Fac'],bs.inputs['Base Color'])
cam.location=(0,-3,1); cam.rotation_euler=(Vector((0,0,.91))-cam.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=str(HERE/'review/d124-wire.png'); bpy.ops.render.render(write_still=True)
# Fresh import of the exported FBX, after all diagnostic renders.
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(HERE.parents[2]/'unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx'))
mesh=next(o for o in bpy.data.objects if o.type=='MESH'); rig=next(o for o in bpy.data.objects if o.type=='ARMATURE'); mesh.data.calc_loop_triangles()
(HERE/'review/d124-roundtrip.json').write_text(json.dumps({'triangles':len(mesh.data.loop_triangles),'bones':len(rig.data.bones),'dimensions':list(mesh.dimensions),'armature_scale':list(rig.scale),'actions':len(bpy.data.actions)},indent=2))
