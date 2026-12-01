"""Read-only wrist inventory; coordinates and weights in the judge Hand bone frame."""
import bpy, json, sys
from pathlib import Path
from mathutils import Vector
import numpy as np

HERE = Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
judge = bpy.data.objects['Juge']
img = bpy.data.images.load(str(HERE.parent / 'meshy/multi/texture_base_color.png'))
w, h = img.size
pixels = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(pixels)
pixels = pixels.reshape(h, w, 4)
uv = judge.data.uv_layers.active.data
cols = [[] for _ in judge.data.vertices]
for loop in judge.data.loops:
    q = uv[loop.index].uv
    cols[loop.vertex_index].append(pixels[min(h-1,max(0,int(q.y*h))),min(w-1,max(0,int(q.x*w))),:3])
result = {}
for side, prefix in [('R','Right'),('L','Left')]:
    bone = arm.data.bones[prefix+'Hand']
    origin = arm.matrix_world @ bone.head_local
    basis = (arm.matrix_world @ bone.matrix_local).to_3x3().normalized()
    axis = basis.col[1]
    print('FRAME', side, 'head', tuple(origin), 'axes', [tuple(basis.col[i]) for i in range(3)])
    data = []
    for v in judge.data.vertices:
        q = basis.transposed() @ (judge.matrix_world @ v.co - origin)
        if -.07 < q.y < .045 and q.x*q.x+q.z*q.z < .13**2:
            data.append({'id':v.index, 'co':list(q), 'rgb':list(map(float,np.mean(cols[v.index],axis=0))) if cols[v.index] else [0]*3,
                         'weights':{judge.vertex_groups[g.group].name:g.weight for g in v.groups}})
    hand = bpy.data.objects['MainSnow.'+side]
    for pb in arm.pose.bones: pb.matrix_basis.identity()
    bpy.context.view_layer.update()
    ev = hand.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh()
    over = [v for v in me.vertices if len(v.groups)>4]
    print('OVER4', side, len(over), [{hand.vertex_groups[g.group].name:round(g.weight,8) for g in v.groups} for v in over[:12]])
    skin = []
    for v in me.vertices:
        q = basis.transposed() @ (hand.matrix_world @ v.co - origin)
        if -.07 < q.y < .045:
            skin.append({'co':list(q), 'weights':{hand.vertex_groups[g.group].name:g.weight for g in v.groups}})
    ev.to_mesh_clear()
    result[side] = {'cuff':data,'skin':skin}
    for mm in range(-30,21,5):
        cv=[v for v in data if abs(v['co'][1]-mm/1000)<.0025 and min(v['rgb'])>.23]
        sv=[v for v in skin if abs(v['co'][1]-mm/1000)<.0025]
        print('SLICE',side,mm,'white',len(cv),'skin',len(sv), 'white span',[(round(min(v['co'][i] for v in cv)*1000,1),round(max(v['co'][i] for v in cv)*1000,1)) for i in [0,2]] if cv else [],
              'skin span',[(round(min(v['co'][i] for v in sv)*1000,1),round(max(v['co'][i] for v in sv)*1000,1)) for i in [0,2]] if sv else [])
out=HERE/'renders/manchettes-v2'; out.mkdir(parents=True,exist_ok=True)
(out/'diagnostic-original.json').write_text(json.dumps(result))
