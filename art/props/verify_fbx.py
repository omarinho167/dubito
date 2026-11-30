import bpy,json,sys
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parent;repo=root.parent.parent
for name in ['Chaise','Lampe']:
 for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
 path=repo/'unity/Assets/Dubito/Art/Props'/name/(name+'.fbx')
 assert path.stat().st_size>0
 bpy.ops.import_scene.fbx(filepath=str(path))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];bpy.context.view_layer.update()
 pts=[o.matrix_world@Vector(c) for o in obs for c in o.bound_box]
 lo=Vector([min(p[k] for p in pts) for k in range(3)]);hi=Vector([max(p[k] for p in pts) for k in range(3)])
 expected=json.loads((root/name.lower()/'review/summary.json').read_text())
 for a,b in zip(hi-lo,expected['dimensions_m']):assert abs(a-b)<1e-5,(a,b)
 report={'pass':True,'file':str(path),'dimensions_m':list(hi-lo),'min':list(lo),'max':list(hi),'objects':[{'name':o.name,'scale':list(o.scale),'rotation':list(o.rotation_euler),'triangles':sum(len(p.vertices)-2 for p in o.data.polygons)} for o in obs],'animations':len(bpy.data.actions)}
 (root/name.lower()/'review/fbx-roundtrip.json').write_text(json.dumps(report,indent=2),encoding='utf8')
 print('ROUNDTRIP',json.dumps(report))
