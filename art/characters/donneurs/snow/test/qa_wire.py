import bpy,sys
sys.dont_write_bytecode=True
from pathlib import Path
from mathutils import Vector,Matrix
OUT=Path(r'C:/Users/sleep/Desktop/Dubito/art/characters/donneurs/snow/test')
bpy.ops.wm.open_mainfile(filepath=str(OUT/'snow-pose-repos.blend'))
sc=bpy.context.scene;body=bpy.data.objects['GEO-snow-body'];cam=sc.camera
# Display-only base cage. No mesh/weight edit, no blend saved by this script.
for m in body.modifiers:
 if m.type=='SUBSURF':m.render_levels=0
mat=bpy.data.materials.new('TEST-Arêtes-base');tree=mat.node_tree;tree.nodes.clear()
out=tree.nodes.new('ShaderNodeOutputMaterial');bs=tree.nodes.new('ShaderNodeBsdfPrincipled');wire=tree.nodes.new('ShaderNodeWireframe');mix=tree.nodes.new('ShaderNodeMixRGB')
wire.use_pixel_size=True;wire.inputs['Size'].default_value=.65
mix.inputs[1].default_value=(.55,.62,.7,1);mix.inputs[2].default_value=(.015,.025,.04,1)
tree.links.new(wire.outputs[0],mix.inputs[0]);tree.links.new(mix.outputs[0],bs.inputs['Base Color']);tree.links.new(bs.outputs[0],out.inputs[0]);bs.inputs['Roughness'].default_value=.8
sc.view_layers[0].material_override=mat;sc.eevee.taa_render_samples=64
for side in ['L','R']:
 sign=1 if side=='L' else -1;center=Vector((.775*sign,-.005,1.302))
 for angle,offset in [('dessus',(0,.13,1)),('dessous',(0,-.13,-1))]:
  z=Vector(offset).normalized();up=Vector((sign,0,0));right=up.cross(z).normalized();up=z.cross(right).normalized()
  cam.matrix_world=Matrix(((right.x,up.x,z.x,0),(right.y,up.y,z.y,0),(right.z,up.z,z.z,0),(0,0,0,1)));cam.location=center+z*.55
  for ob in sc.objects:
   if ob.type=='LIGHT' and ob.name.startswith('TEST-'):
    # Keep the presentation light rig centered on the measured hand.
    presets={'TEST-Principal':(.18,-.22,.35),'TEST-Remplissage':(-.12,.2,.12),'TEST-Paume':(.02,-.05,-.3)}
    off=Vector(presets[ob.name]);off.x*=sign;ob.location=center+off;ob.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler()
  sc.render.filepath=str(OUT/f'qa-base-{side}-{angle}.png');bpy.ops.render.render(write_still=True)
print('QA WIRE COMPLETE',flush=True)
