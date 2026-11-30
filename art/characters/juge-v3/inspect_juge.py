import bpy, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.import_scene.fbx(filepath=str(HERE/'meshy/rig/rigged.fbx'))
out={'objects':[],'bones':[]}
for o in bpy.data.objects:
    d={'name':o.name,'type':o.type,'matrix':[list(r) for r in o.matrix_world],'dimensions':list(o.dimensions)}
    if o.type=='MESH':
        o.data.calc_loop_triangles()
        d.update(vertices=len(o.data.vertices),tris=len(o.data.loop_triangles),materials=[m.name for m in o.data.materials],groups=[v.name for v in o.vertex_groups])
    out['objects'].append(d)
    if o.type=='ARMATURE':
        for b in o.data.bones:
            out['bones'].append({'name':b.name,'parent':b.parent.name if b.parent else None,'head':list(o.matrix_world@b.head_local),'tail':list(o.matrix_world@b.tail_local),'matrix':[list(r) for r in (o.matrix_world@b.matrix_local)]})
(HERE/'inspection.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out))
