"""Working hand/arm poses of the judge v3 holding his card packet (D-110, 3D.1); Blender 5.3 -b.
Builds a seated scene at the game's dimensions (ASSETS §2) and renders review images per pose.
Usage: blender -b --python poses_juge.py -- <pose> [<pose> ...]   (poses: see POSES)"""
import bpy, sys, math, os
from pathlib import Path
from mathutils import Vector, Matrix

HERE = Path(__file__).resolve().parent
REVIEW = HERE/'review'/'poses'
REVIEW.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.environ.get('JUGE_BLEND', str(HERE/'juge-v3-unity.blend')))
rig = bpy.data.objects['RIG_Juge']
sc = bpy.context.scene

# --- Scene: character faces -Y; table centre 1.05 m in front of the pelvis (ASSETS §2).
SEAT_H, TABLE_H, TABLE_R, PELVIS_TO_CENTRE = 0.45, 0.75, 0.8, 1.05
CENTRE = Vector((0, -PELVIS_TO_CENTRE, 0))
def box(name, size, loc, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    m = bpy.data.materials.new(name); m.diffuse_color = color
    m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = color
    o.data.materials.append(m); return o
bpy.ops.mesh.primitive_cylinder_add(radius=TABLE_R, depth=0.05, location=(CENTRE.x, CENTRE.y, TABLE_H - 0.025))
table = bpy.context.object; table.name = 'Table'
tm = bpy.data.materials.new('Wood'); tm.use_nodes = True
tm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.36, 0.2, 0.12, 1)
table.data.materials.append(tm)
box('Seat', (0.45, 0.42, 0.05), (0, 0.05, SEAT_H - 0.025), (0.45, 0.08, 0.08, 1))
box('Back', (0.45, 0.05, 0.6), (0, 0.26, SEAT_H + 0.3), (0.3, 0.17, 0.1, 1))
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); bpy.context.object.name = 'Floor'

pb = rig.pose.bones
def reset():
    rig.animation_data_clear()
    rig.location=(0,0,0)
    for b in pb:
        b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (1, 0, 0, 0); b.location = (0, 0, 0)
    for b in pb:
        for c in list(b.constraints): b.constraints.remove(c)

def rest_rot(name):
    return (rig.matrix_world.to_3x3() @ rig.data.bones[name].matrix_local.to_3x3())

def aim(name, along, side, side_rest=None):
    """Rotate bone `name` (world) so its length axis points `along` and the rest-pose direction
    `side_rest` (world, default the bone's local Z) now points `side`."""
    bpy.context.view_layer.update()
    p = pb[name]
    cur = rig.matrix_world @ p.matrix
    R0 = rest_rot(name)
    y0 = R0.col[1].normalized()
    s0 = (side_rest or R0.col[2]).normalized()
    def basis(y, s):
        y = y.normalized(); x = y.cross(s).normalized(); z = x.cross(y)
        return Matrix((x, y, z)).transposed()
    R = basis(along, side) @ basis(y0, s0).inverted()
    M = Matrix.Translation(cur.translation) @ (R @ R0).to_4x4()
    p.matrix = rig.matrix_world.inverted() @ M
    bpy.context.view_layer.update()

def chain_to(upper, lower, target, pole):
    """Two-bone chain: bend upper/lower so the lower bone's tail reaches target, knee/elbow towards pole."""
    bpy.context.view_layer.update()
    a = rig.matrix_world @ pb[upper].head
    l1 = (rig.matrix_world @ pb[upper].tail - a).length
    l2 = (rig.matrix_world @ pb[lower].tail - rig.matrix_world @ pb[lower].head).length
    d = target - a; dist = min(d.length, l1 + l2 - 1e-4)
    cosA = (l1*l1 + dist*dist - l2*l2) / (2*l1*dist)
    ang = math.acos(max(-1, min(1, cosA)))
    dn = d.normalized()
    pn = (pole - a); pn = (pn - dn * pn.dot(dn)).normalized()
    elbow = a + dn * (l1 * math.cos(ang)) + pn * (l1 * math.sin(ang))
    # Keep the joint a hinge in its natural plane (Unity Humanoid only bends elbows/knees that way):
    # at rest the elbow points backwards (+Y), the knee forwards (-Y); map that onto the pole side.
    hinge_rest = Vector((0, 1, 0)) if 'Arm' in upper else Vector((0, -1, 0))
    aim(upper, elbow - a, pn, side_rest=hinge_rest)
    bpy.context.view_layer.update()
    e = rig.matrix_world @ pb[lower].head
    aim(lower, target - e, pn, side_rest=hinge_rest)

# Palm normals and hinge axes are derived from anatomy in the bind pose, not bone Euler X.
def dorsal(side):
    bones=rig.data.bones
    across=bones[f'{side}IndexProximal'].head_local-bones[f'{side}LittleProximal'].head_local
    length=bones[f'{side}MiddleProximal'].head_local-bones[f'{side}Hand'].head_local
    palm=across.cross(length).normalized()
    if palm.y>0: palm.negate()
    return -palm

def curl(side, finger, angles, spread=0.0):
    from mathutils import Quaternion
    palm_in = -dorsal(side)
    for k, part in enumerate(('Proximal','Intermediate','Distal')):
        name=f'{side}{finger}{part}'
        b=pb[name]; rest=rig.data.bones[name].matrix_local.to_3x3()
        along=rest.col[1].normalized()
        if finger=='Thumb':
            # Thumb flexes across the palm towards the little-finger metacarpal.
            across=(rig.data.bones[f'{side}LittleProximal'].head_local-rig.data.bones[name].head_local).normalized()
            direction=(across + palm_in*.35).normalized()
        else:
            direction=palm_in
        hinge=along.cross(direction).normalized()
        local=rest.inverted()@hinge
        b.rotation_mode='QUATERNION'
        b.rotation_quaternion=Quaternion(local,math.radians(angles[k]))
        if k==0 and spread:
            b.rotation_quaternion=Quaternion(rest.inverted()@dorsal(side),math.radians(spread))@b.rotation_quaternion

def seat():
    """Sit: pelvis on the seat, thighs forward, shins down, feet flat; slight forward lean."""
    hips_rest = rig.data.bones['Hips'].head_local   # armature space: independent of the current offset
    rig.location = Vector((0, 0.02, SEAT_H + 0.10 - hips_rest.z))
    bpy.context.view_layer.update()
    for s, x in (('Left', 0.12), ('Right', -0.12)):
        knee = Vector((x, -0.40, SEAT_H + 0.08))
        chain_to(f'{s}UpperLeg', f'{s}LowerLeg', Vector((x, -0.45, 0.10)), knee + Vector((0, -0.5, 0)))
    pb['Spine'].rotation_mode='XYZ'; pb['Spine'].rotation_euler = (math.radians(8), 0, 0)
    pb['Chest'].rotation_mode='XYZ'; pb['Chest'].rotation_euler = (math.radians(6), 0, 0)
    pb['Head'].rotation_mode='XYZ'; pb['Head'].rotation_euler = (math.radians(-8), 0, 0)

# --- Card packet parented to the right hand (CardSocket).
CARD_W, CARD_H, CARD_T = 0.063, 0.088, 0.0012
def make_packet(n=5):
    cards = []
    m = bpy.data.materials.new('Back'); m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.55, 0.08, 0.1, 1)
    for i in range(n):
        bpy.ops.mesh.primitive_cube_add(size=1)
        c = bpy.context.object; c.name = f'Card{i}'; c.scale = (CARD_W, CARD_H, CARD_T)
        bpy.ops.object.transform_apply(scale=True)
        c.data.materials.append(m); cards.append(c)
    return cards

def place_packet(cards, socket_world, fan_deg=14.0):
    """socket_world: 4x4 world matrix of the grip point; packet frame: X across, Y along the cards
    (away from the hand), Z card normal. Cards fan around the grip point."""
    n = len(cards)
    for i, c in enumerate(cards):
        a = math.radians(fan_deg) * (i / (n - 1) - 0.5) if n > 1 else 0
        local = Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, CARD_H * 0.42, i * CARD_T * 1.2))
        c.matrix_world = socket_world @ local
        c.parent = rig; c.parent_type = 'BONE'; c.parent_bone = 'RightHand'
        c.matrix_world = socket_world @ local

def grip_point(side='Right'):
    bpy.context.view_layer.update()
    w = rig.matrix_world
    th = w @ pb[f'{side}ThumbDistal'].tail
    ix = w @ pb[f'{side}IndexProximal'].tail
    return (th + ix) / 2

# --- Poses -----------------------------------------------------------------------------------
def pose_paquet_bas():
    """Right forearm on the table edge, packet almost flat pinched (thumb under, fingers over),
    cards sticking out towards the centre. Left hand flat on the table."""
    seat()
    edge_y = CENTRE.y + TABLE_R                       # near table edge (y of the rim in front of him)
    chain_to('RightUpperArm', 'RightLowerArm', Vector((-0.17, edge_y - 0.07, TABLE_H + 0.075)),
             Vector((-0.6, 0.05, 0.75)))
    hand_dir = Vector((0.35, -1, -0.12))              # fingers forward and a little inwards
    aim('RightHand', hand_dir, Vector((0, 0, 1)), side_rest=dorsal('Right'))
    for f, a in (('Index', (14, 22, 12)), ('Middle', (15, 24, 12)), ('Ring', (18, 26, 14)), ('Little', (22, 28, 16))):
        curl('Right', f, a)
    curl('Right', 'Thumb', (28, 12, 8))
    chain_to('LeftUpperArm', 'LeftLowerArm', Vector((0.20, edge_y - 0.06, TABLE_H + 0.06)),
             Vector((0.6, 0.05, 0.75)))
    aim('LeftHand', Vector((-0.3, -1, -0.05)), Vector((0, 0, 1)), side_rest=dorsal('Left'))
    for f in ('Index', 'Middle', 'Ring', 'Little'): curl('Left', f, (8, 10, 6))
    bpy.context.view_layer.update()
    g = grip_point()
    hand = rig.matrix_world @ pb['RightHand'].matrix
    fingers = (hand.to_3x3() @ Vector((0, 1, 0))).normalized()
    up = Vector((0, 0, 1))
    y = (fingers - up * fingers.dot(up)).normalized()
    x = y.cross(up).normalized()
    tip = rig.matrix_world @ pb['RightMiddleDistal'].tail
    socket = (Matrix((x, y, up)).transposed() @ Matrix.Rotation(math.radians(-6), 3, 'X')).to_4x4()
    socket.translation = tip - y * 0.012 - up * 0.003   # >=70% of the packet extends beyond the grip
    return socket, 12.0

def pose_paquet_leve():
    """Right fist at chest height, back of the hand outwards, packet standing up out of the fist,
    faces towards him (thumb on the faces, fingers wrapped behind)."""
    seat()
    chain_to('RightUpperArm', 'RightLowerArm', Vector((-0.12, -0.44, 0.88)), Vector((-0.55, 0.1, 0.6)))
    aim('RightHand', Vector((1, -0.25, 0.15)), Vector((0, -1, 0.25)), side_rest=dorsal('Right'))
    for f, a in (('Index', (48, 55, 30)), ('Middle', (52, 58, 30)), ('Ring', (56, 58, 32)), ('Little', (60, 55, 32))):
        curl('Right', f, a)
    curl('Right', 'Thumb', (18, 25, 18))
    chain_to('LeftUpperArm', 'LeftLowerArm', Vector((0.20, CENTRE.y + TABLE_R - 0.06, TABLE_H + 0.06)), Vector((0.6, 0.05, 0.75)))
    aim('LeftHand', Vector((-0.3, -1, -0.05)), Vector((0, 0, 1)), side_rest=dorsal('Left'))
    for f in ('Index', 'Middle', 'Ring', 'Little'): curl('Left', f, (8, 10, 6))
    bpy.context.view_layer.update()
    w = rig.matrix_world
    top = w @ pb['RightIndexDistal'].tail
    upv = Vector((0, 0.15, 1)).normalized()            # cards stand up, leaning slightly towards him
    face = Vector((0, 1, -0.15)).normalized()          # faces look at him
    x = upv.cross(face).normalized()
    socket = Matrix((x, upv, x.cross(upv))).transposed().to_4x4()
    socket.translation = top + upv * 0.018
    return socket, 16.0

def left_fist(index_straight=False):
    for f in ('Middle', 'Ring', 'Little'): curl('Left', f, (60, 65, 40))
    curl('Left', 'Index', (0, 4, 2) if index_straight else (60, 65, 40))
    curl('Left', 'Thumb', (30, 35, 25))

def pose_pince():
    """Plays: the left hand comes over the packet held low and pinches cards (thumb and index)."""
    socket, fan = pose_paquet_bas()
    c = socket.translation + socket.to_3x3() @ Vector((0.0, 0.05, 0.0))
    chain_to('LeftUpperArm', 'LeftLowerArm', c + Vector((0.07, 0.10, 0.09)), Vector((0.6, 0.1, 0.8)))
    aim('LeftHand', Vector((-0.6, -1, -0.45)), Vector((0.2, 0.3, 1)), side_rest=dorsal('Left'))
    for f in ('Middle', 'Ring', 'Little'): curl('Left', f, (45, 55, 30))
    curl('Left', 'Index', (25, 30, 18))
    curl('Left', 'Thumb', (20, 25, 15))
    return socket, fan

def pose_pointe():
    """Doubts: the left index points at the accused (here the neighbour on his left)."""
    socket, fan = pose_paquet_bas()
    chain_to('LeftUpperArm', 'LeftLowerArm', Vector((0.26, -0.50, 1.02)), Vector((0.6, 0.0, 0.6)))
    aim('LeftHand', Vector((0.55, -1, 0.12)), Vector((0, 0, 1)), side_rest=dorsal('Left'))
    left_fist(index_straight=True)
    return socket, fan

def pose_poing():
    """Doubts hard: the left fist raised above the table, ready to strike (gavel later)."""
    socket, fan = pose_paquet_bas()
    chain_to('LeftUpperArm', 'LeftLowerArm', Vector((0.16, -0.46, 1.05)), Vector((0.6, 0.1, 0.7)))
    aim('LeftHand', Vector((-0.2, -1, -0.35)), Vector((1, 0, 0.3)), side_rest=dorsal('Left'))
    left_fist()
    return socket, fan

def pose_main_posee():
    """No cards left: both hands flat on the table."""
    pose_paquet_bas()
    edge_y = CENTRE.y + TABLE_R
    aim('RightHand', Vector((0.3, -1, -0.05)), Vector((0, 0, 1)), side_rest=dorsal('Right'))
    for f in ('Index', 'Middle', 'Ring', 'Little'): curl('Right', f, (8, 10, 6))
    curl('Right', 'Thumb', (0, 0, 0))
    return None, 0.0

POSES = {'paquet_bas': pose_paquet_bas, 'paquet_leve': pose_paquet_leve, 'pince': pose_pince,
         'pointe': pose_pointe, 'poing': pose_poing, 'main_posee': pose_main_posee}

# --- Render ------------------------------------------------------------------------------------
def setup_render():
    for light in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(light,do_unlink=True)
    sc.render.engine = 'CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPTIX'
    prefs=bpy.context.preferences.addons['cycles'].preferences; prefs.compute_device_type='OPTIX'; prefs.get_devices()
    for d in prefs.devices: d.use=d.type=='OPTIX'
    assert any(d.use for d in prefs.devices)
    sc.render.resolution_x, sc.render.resolution_y = 1280, 720
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
    sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.25, 0.22, 0.24, 1)
    sc.view_settings.view_transform = 'AgX'
    bpy.ops.object.light_add(type='SPOT', location=(0, -0.9, 2.6)); L = bpy.context.object
    L.data.energy = 70; L.data.spot_size = math.radians(100); L.data.color = (1, 0.92, 0.85)
    bpy.ops.object.light_add(type='SUN', location=(0, 0, 3)); S = bpy.context.object
    S.data.energy = 1.0; S.rotation_euler = (math.radians(40), 0, math.radians(30))
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
    return cam

def shoot(cam, name, loc, target, lens=35):
    cam.location = Vector(loc); cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = str(REVIEW/f'{name}.png'); bpy.ops.render.render(write_still=True)

def main():
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else list(POSES)
    cam = setup_render()
    cards = make_packet()
    for name in args:
        reset()
        socket, fan = POSES[name]()
        for c in cards: c.hide_render = socket is None
        if socket is not None: place_packet(cards, socket, fan)
        bpy.context.view_layer.update()
        seat_view = (CENTRE.x, CENTRE.y - 1.05, 1.15)          # opposite seat, eye height
        shoot(cam, f'{name}_siege', seat_view, (0, -0.25, 0.95), lens=30)
        g = rig.matrix_world @ pb['LeftMiddleProximal'].head if name in ('pointe','poing') else grip_point()
        shoot(cam, f'{name}_proche', (g.x - 0.25, g.y - 0.45, g.z + 0.25), tuple(g), lens=50)
        shoot(cam, f'{name}_profil', (-1.6, -0.3, 1.0), (0, -0.3, 0.9), lens=40)
    print('DONE', args)

if __name__ == '__main__':
    main()
