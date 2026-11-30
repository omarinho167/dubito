"""GPU OptiX diagnostic plates, never substitutes for owner validation."""
import bpy,sys,os,json
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import poses_juge as P
method=os.environ.get('JUGE_METHOD','baseline'); output=HERE/'review'/method/'renders'; output.mkdir(parents=True,exist_ok=True)
P.REVIEW=output; cam=P.setup_render(); sc=P.sc
sc.render.resolution_x=1000; sc.render.resolution_y=800; sc.cycles.samples=48
sc.render.use_persistent_data=True
# Neutral shader prevents the source normal map from concealing geometry folds.
mat=bpy.data.materials.new('Diagnostic_clay')
bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
bs.inputs['Base Color'].default_value=(.48,.29,.18,1); bs.inputs['Roughness'].default_value=.65
sc.view_layers[0].material_override=mat
mesh=bpy.data.objects['CHR_Juge']
def shoot_hand(name,side,rest=False):
    P.sc.view_layers[0].update()
    pts=[P.rig.matrix_world@P.pb[side+'Hand'].head]
    for f in ('Thumb','Index','Middle','Ring','Little'):
        for p in ('Proximal','Intermediate','Distal'): pts.append(P.rig.matrix_world@P.pb[side+f+p].head)
        pts.append(P.rig.matrix_world@P.pb[side+f+'Distal'].tail)
    target=sum(pts,Vector())/len(pts)
    # Orthographic dorsal/oblique view: explicit scale includes the wrist and whole hand.
    cam.data.type='ORTHO'; cam.data.ortho_scale=.265
    if rest: delta=Vector((.12 if side=='Left' else -.12,-.45,.08))
    else: delta=Vector((-.20,-.44,.32))
    P.shoot(cam,name,tuple(target+delta),tuple(target),50)
P.reset(); bpy.context.view_layer.update()
for side in ('Left','Right'): shoot_hand('rest_'+side,side,True)
for name in P.POSES:
    P.reset(); P.POSES[name](); bpy.context.view_layer.update()
    for side in ('Left','Right'): shoot_hand(name+'_'+side,side)
prefs=bpy.context.preferences.addons['cycles'].preferences
(output.parent/'render_device.json').write_text(json.dumps({'engine':sc.render.engine,'device':sc.cycles.device,'backend':prefs.compute_device_type,'samples':sc.cycles.samples,'devices':[{'name':d.name,'type':d.type,'use':d.use} for d in prefs.devices]},indent=2))
print('RENDER_DONE',method,flush=True)
