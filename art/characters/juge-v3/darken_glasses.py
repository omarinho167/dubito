"""Assign only frame faces to a dark material; no vertex/topology/weight changes."""
import bpy,math,json
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(HERE/'juge-v3-unity.blend'))
mesh=bpy.data.objects['CHR_Juge']
mat=bpy.data.materials.new('M_Juge_Glasses')
def linear(x): return x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4
bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
bs.inputs['Base Color'].default_value=tuple(linear(i/255) for i in (42,36,32))+(1,)
bs.inputs['Roughness'].default_value=.5
mesh.data.materials.append(mat)
selected=[]
for p in mesh.data.polygons:
    x,y,z=p.center
    # Circular rims in the front plane, plus the nose bridge and two temple arms.
    r=math.sqrt(((abs(x)-.061)/.043)**2+((z-1.541)/.041)**2)
    rim=(.91<r<1.10 and y<-.174 and 1.497<z<1.587)
    bridge=(abs(x)<.022 and 1.554<z<1.567 and y<-.196)
    temple=(.096<abs(x)<.119 and 1.548<z<1.563 and y<-.110)
    if rim or bridge or temple:
        p.material_index=len(mesh.data.materials)-1; selected.append(p.index)
(HERE/'review/glasses_faces.json').write_text(json.dumps({'faces':len(selected),'indices':selected}))
sc=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences; prefs.compute_device_type='OPTIX'; prefs.get_devices()
for d in prefs.devices: d.use=d.type=='OPTIX'
cam=sc.camera; cam.data.type='ORTHO'; cam.data.ortho_scale=.5; cam.location=(0,-1,1.56); cam.rotation_euler=(Vector((0,0,1.56))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath=str(HERE/'review/glasses_dark.png'); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'juge-v3-unity.blend'))
print('DARK_FRAME_FACES',len(selected))
