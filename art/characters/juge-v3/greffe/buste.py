import bpy, sys
from mathutils import Vector
sys.argv += []
exec(open(r'graft_hand.py', encoding='utf8').read().split("if mode == 'build':")[0].replace("args = sys.argv[sys.argv.index('--') + 1:]\nmode = args[0]", "args=['x'];mode='x'"))
bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
pose('index')
arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
A = arm.matrix_world
head = A @ arm.data.bones['Head'].head_local; hand = A @ arm.data.bones['RightHand'].head_local
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x = 900; sc.render.resolution_y = 1100
sc.view_settings.view_transform = 'AgX'
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.4
c = (head + hand) / 2; c.z = (head.z + hand.z) / 2 + 0.05
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.15
cam.location = c + Vector((0, -2.5, 0)); cam.rotation_euler = (1.5708, 0, 0)
key = bpy.data.objects.new('key', bpy.data.lights.new('key', 'SUN')); key.data.energy = 3; key.rotation_euler = (0.9, 0, -0.3); sc.collection.objects.link(key)
sc.render.filepath = str(HERE / 'renders' / 'buste-index.png'); bpy.ops.render.render(write_still=True)
print('ok head', head, 'hand', hand)
