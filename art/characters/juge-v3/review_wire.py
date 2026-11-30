import bpy,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import poses_juge as P
P.reset(); P.pose_poing(); cam=P.setup_render()
mesh=bpy.data.objects['CHR_Juge']
wire=bpy.data.materials.new('QA_Wire'); nodes=wire.node_tree.nodes; links=wire.node_tree.links
bs=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
n=nodes.new('ShaderNodeWireframe'); n.use_pixel_size=False; n.inputs['Size'].default_value=.00025
mix=nodes.new('ShaderNodeMixRGB'); mix.inputs[1].default_value=(.5,.5,.5,1); mix.inputs[2].default_value=(.015,.015,.015,1)
links.new(n.outputs['Fac'],mix.inputs[0]); links.new(mix.outputs[0],bs.inputs['Base Color'])
bs.inputs['Roughness'].default_value=.8
mesh.data.materials.clear(); mesh.data.materials.append(wire)
for p in mesh.data.polygons: p.material_index=0
g=P.rig.matrix_world@P.pb['LeftMiddleProximal'].head
P.shoot(cam,'poing_wire',(g.x-.25,g.y-.45,g.z+.25),tuple(g),50)
