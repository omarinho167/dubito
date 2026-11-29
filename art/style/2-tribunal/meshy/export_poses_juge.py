"""Export the judge v2 for Unity with its authored hand poses as one-frame clips (Pose_<name>) and two
card sockets on the right hand (D-110, 3D.1). Blender 5.3 -b --python export_poses_juge.py"""
import bpy, sys
from pathlib import Path
from mathutils import Matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import poses_juge as P   # opens juge-v2-unity.blend and builds the review scene

rig, pb = P.rig, P.pb
ROOT = HERE.parents[3]
OUT = ROOT/'unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx'

def hand_world():
    bpy.context.view_layer.update()
    return rig.matrix_world @ pb['RightHand'].matrix

# 1. Socket offsets relative to the right hand, measured in the two holding poses.
local = {}
for sock, fn in (('CardSocketBas', P.pose_paquet_bas), ('CardSocketLeve', P.pose_paquet_leve)):
    P.reset()
    socket, _ = fn()
    local[sock] = hand_world().inverted() @ socket
P.reset()
rig.location = (0, 0, 0)
bpy.context.view_layer.update()

# 2. Add the socket bones under RightHand at rest (bone Y = along the cards, bone Z = card normal).
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
eb = rig.data.edit_bones
hand_rest = eb['RightHand'].matrix.copy()
for sock, m in local.items():
    b = eb.new(sock)
    b.head = (0, 0, 0); b.tail = (0, 0.03, 0)
    b.matrix = hand_rest @ m
    b.parent = eb['RightHand']
    b.use_deform = True          # kept by the deform-only export; no vertex weights
bpy.ops.object.mode_set(mode='OBJECT')

# 3. One action per pose: every pose bone keyed on frames 0 and 1.
rig.animation_data_create()
names = [n for n in P.POSES]
for name in names:
    P.reset()
    P.POSES[name]()
    rig.location = (0, 0, 0)
    act = bpy.data.actions.new(f'Pose_{name}')
    rig.animation_data.action = act
    for b in pb:
        for f in (0, 1):
            b.keyframe_insert('rotation_euler', frame=f)
            if b.name == 'Hips': b.keyframe_insert('location', frame=f)
    act.use_fake_user = True
rig.animation_data.action = None
P.reset()
rig.location = (0, 0, 0)

# 4. Export rig + mesh with all pose actions.
mesh = bpy.data.objects['CHR_Juge']
for o in bpy.context.scene.objects: o.select_set(False)
rig.select_set(True); mesh.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.export_scene.fbx(filepath=str(OUT), use_selection=True, object_types={'MESH', 'ARMATURE'},
    global_scale=1, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y',
    bake_space_transform=False, use_mesh_modifiers=True, mesh_smooth_type='FACE', use_triangles=True,
    add_leaf_bones=False, use_armature_deform_only=True, bake_anim=True, bake_anim_use_all_actions=True,
    bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True, bake_anim_simplify_factor=0,
    path_mode='STRIP')
print('EXPORTED', OUT, names, {k: [round(x, 3) for x in v.translation] for k, v in local.items()})
