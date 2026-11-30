import bpy, sys
exec(open(r'graft_hand.py', encoding='utf8').read())
bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
pose('poing')
arm = armature(); sc = setup_render(700)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 50; cam.data.clip_start = 0.001
key = bpy.data.objects.new('key', bpy.data.lights.new('key', 'AREA')); key.data.energy = 8; key.data.size = 0.4; sc.collection.objects.link(key)
from mathutils import Vector
for side in SIDES:
    (R, l), o = judge_frame(arm, side)
    x, y, z = (R.col[i].xyz for i in range(3))
    for vn, d in {'a': (x * 0.9 + z * 0.4 + y * 0.2), 'b': (x * 0.9 - z * 0.4 - y * 0.2)}.items():
        cam.location = o + d.normalized() * 0.28
        cam.rotation_euler = (o - cam.location).to_track_quat('-Z', 'Y').to_euler()
        key.location = cam.location + Vector((0, 0, 0.2)); key.rotation_euler = cam.rotation_euler
        sc.render.filepath = str(HERE / 'renders' / f'manchette-{side}-{vn}.png'); bpy.ops.render.render(write_still=True)
print('cuff ok')
