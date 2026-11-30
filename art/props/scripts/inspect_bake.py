import bpy,sys
from pathlib import Path
from mathutils import Vector
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
for kind,name in [('chaise','Chaise'),('banc-juge','BancJuge')]:
    bpy.ops.wm.open_mainfile(filepath=str(root/kind/(kind+'.blend')))
    sc=bpy.context.scene;cam=sc.camera;low=bpy.data.objects['SM_'+name];high=bpy.data.objects['HIGH_'+name]
    pts=[v.co for v in low.data.vertices];lo=Vector([min(p[k] for p in pts) for k in range(3)]);hi=Vector([max(p[k] for p in pts) for k in range(3)]);center=(lo+hi)/2;size=max(hi-lo)
    for label,dr in [('right',(1,0,0)),('back',(0,1,0))]:
        cam.location=center+Vector(dr)*size*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
        low.hide_render=True;high.hide_render=False;sc.render.filepath=str(root/kind/'review'/('high-'+label+'.png'));bpy.ops.render.render(write_still=True)
        low.hide_render=False;high.hide_render=True
        bs=next(n for n in low.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');nt=low.data.materials[0].node_tree
        link=bs.inputs['Normal'].links[0];socket=link.from_socket;nt.links.remove(link)
        sc.render.filepath=str(root/kind/'review'/('no-normal-'+label+'.png'));bpy.ops.render.render(write_still=True)
        nt.links.new(socket,bs.inputs['Normal'])
