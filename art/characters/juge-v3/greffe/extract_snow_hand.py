"""Extract Snow's right-hand deform bones (rest + posed, armature space) to JSON for the graft.
Blender -b --python extract_snow_hand.py -- <blend> <out.json>"""
import bpy, sys, json
src, out = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.open_mainfile(filepath=src)
r = bpy.data.objects['RIG-Snow']
bpy.context.view_layer.update()
names = [b.name for b in r.data.bones if b.use_deform and b.name[-2:] in ('.R', '.L') and ('Finger' in b.name or 'Wrist' in b.name or 'Forearm' in b.name or 'Hand' in b.name)]
data = {'rig_world': [list(row) for row in r.matrix_world], 'bones': {}}
for n in names:
    b = r.data.bones[n]; pb = r.pose.bones[n]
    data['bones'][n] = {'rest': [list(row) for row in b.matrix_local], 'pose': [list(row) for row in pb.matrix],
                        'head': list(b.head_local), 'tail': list(b.tail_local), 'parent': b.parent.name if b.parent else None,
                        'pose_head': list(pb.head), 'pose_tail': list(pb.tail)}
open(out, 'w').write(json.dumps(data, indent=1))
print('bones', len(names), sorted(names))
