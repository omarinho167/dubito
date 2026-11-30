"""Graft Snow's right hand (Blender Studio, CC BY 4.0) onto the v3 judge, under the cuff (prototype, 3D.1).

Blender 5.3 -b --python graft_hand.py -- build            -> greffe.blend
Blender 5.3 -b --python graft_hand.py -- render <pose>    -> renders/<pose>-<view>.png  (pose: avant|repos|poing|index|pince|plat)

Method (docs/research/2026-11-30-MAINS-3D-RIGGEES-CODEX.md §4, DEFORMATION-DOIGTS-UNITY.md):
1. similarity transform Snow hand frame -> judge hand frame (wrist, palm axis, index-pinky axis, palm length);
2. judge finger bones moved onto Snow's deform bones (3 per finger, same local axes) -> Snow's weights keep their meaning;
3. judge right-hand vertices removed; Snow hand + a short forearm segment (hidden under the cuff) added as its own
   mesh on the judge armature, Snow vertex groups renamed to the judge's Unity Humanoid bones (carpals/wrist -> RightHand).
"""
import bpy, bmesh, sys, json, math
from pathlib import Path
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
JUDGE_FBX = ROOT / 'art/characters/juge-v3/meshy/rig/rigged.fbx'
SNOW_BLEND = ROOT / 'art/characters/donneurs/snow/test/snow-intact-travail.blend'
OVERLAP = 0.035          # Snow metres of forearm kept behind the wrist plane (goes under the cuff)
SKIN = (0.80, 0.60, 0.50, 1)  # flat test colour close to the judge's skin

args = sys.argv[sys.argv.index('--') + 1:]
mode = args[0]

FINGERS = {'Thumb': 'Thumb', 'Index': 'Index', 'Middle': 'Middle', 'Ring': 'Ring', 'Pinky': 'Little'}
SEG = {'1': 'Proximal', '2': 'Intermediate', '3': 'Distal'}
def judge_name(snow):
    n = snow.replace('DEF-', '').replace('.R', '')
    if n.startswith('Finger_') and n[-1] in SEG and '_Carpal' not in n:
        return 'Right' + FINGERS[n[7:-1]] + SEG[n[-1]]
    if 'Carpal' in n or n == 'Wrist':
        return 'RightHand'
    if n.startswith('Forearm'):
        return 'RightLowerArm'
    return None

def M(rows): return Matrix(rows)

def frame(origin, mid, idx, pinky):
    x = (mid - origin).normalized()
    lat = (idx - pinky)
    z = x.cross(lat).normalized()
    y = z.cross(x).normalized()
    R = Matrix((x, y, z)).transposed().to_4x4()
    return R, (mid - origin).length

def snow_frame(sd):
    w = sd['rig_world']; Wm = M(w)
    p = lambda n: Wm @ Vector(sd['bones'][n]['head'])
    return frame(p('DEF-Wrist.R'), p('DEF-Finger_Middle1.R'), p('DEF-Finger_Index1.R'), p('DEF-Finger_Pinky1.R')), p('DEF-Wrist.R')

def judge_frame(arm):
    A = arm.matrix_world
    p = lambda n: A @ arm.data.bones[n].head_local
    return frame(p('RightHand'), p('RightMiddleProximal'), p('RightIndexProximal'), p('RightLittleProximal')), p('RightHand')

def similarity(sd, arm):
    (Rs, ls), os_ = snow_frame(sd)
    (Rj, lj), oj = judge_frame(arm)
    s = lj / ls
    return Matrix.Translation(oj) @ Rj @ Matrix.Scale(s, 4) @ Rs.inverted() @ Matrix.Translation(-os_), s

def no_scale(m):
    loc, rot, _ = m.decompose()
    return Matrix.Translation(loc) @ rot.to_matrix().to_4x4()

def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(JUDGE_FBX))
    arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
    judge = next(o for o in bpy.context.scene.objects if o.type == 'MESH')
    arm.animation_data_clear()   # the FBX carries a 'rest' action that would override every pose
    sd = json.load(open(HERE / 'snow-intact-travail.json'))
    Msim, s = similarity(sd, arm)
    Ainv = arm.matrix_world.inverted()
    print('scale snow->judge', round(s, 4))

    # 1. judge finger bones -> Snow deform bones (rest)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    Wm = M(sd['rig_world'])
    for sn, b in sd['bones'].items():
        jn = judge_name(sn)
        if not jn or jn in ('RightHand', 'RightLowerArm'):
            continue
        e = eb[jn]; e.use_connect = False
        target = no_scale(Ainv @ Msim @ Wm @ M(b['rest']))
        length = (Ainv @ Msim @ Wm @ Vector(b['tail']) - Ainv @ Msim @ Wm @ Vector(b['head'])).length
        e.matrix = target
        e.length = length
        end = eb.get(jn + 'End')
        if end:
            end.use_connect = False
            d = e.tail - e.head
            end.head = e.tail; end.tail = e.tail + d * 0.3
    bpy.ops.object.mode_set(mode='OBJECT')

    # 2. remove the judge's right hand (vertices mainly weighted to the hand and fingers)
    hand_groups = {g.index for g in judge.vertex_groups if g.name == 'RightHand' or (g.name.startswith('Right') and any(f in g.name for f in ('Thumb', 'Index', 'Middle', 'Ring', 'Little')))}
    bm = bmesh.new(); bm.from_mesh(judge.data)
    dl = bm.verts.layers.deform.active
    kill = [v for v in bm.verts if sum(w for g, w in v[dl].items() if g in hand_groups) > 0.5]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bm.to_mesh(judge.data); bm.free()
    print('judge hand vertices removed', len(kill))

    # 3. Snow hand piece
    with bpy.data.libraries.load(str(SNOW_BLEND), link=False) as (src, dst):
        dst.objects = ['GEO-snow-body']
    body = dst.objects[0]
    bpy.context.scene.collection.objects.link(body)
    body.parent = None
    for m in list(body.modifiers):
        body.modifiers.remove(m)
    body.shape_key_clear()
    wrist = sd['bones']['DEF-Wrist.R']
    w0 = Wm @ Vector(wrist['head']); wdir = (Wm @ Vector(wrist['tail']) - w0).normalized()
    keep_groups = {g.name for g in body.vertex_groups if judge_name(g.name)}
    bm = bmesh.new(); bm.from_mesh(body.data)
    BW = body.matrix_world
    dl = bm.verts.layers.deform.active
    gidx = {g.index: g.name for g in body.vertex_groups}
    def handside(v):
        p = BW @ v.co
        if (p - w0).dot(wdir) < -OVERLAP or p.x > -0.55:   # distal of the plane and on the right arm (-X)
            return False
        return sum(w for g, w in v[dl].items() if gidx.get(g) in keep_groups) > 0.5
    inside = {v for v in bm.verts if handside(v)}
    faces_keep = [f for f in bm.faces if all(v in inside for v in f.verts)]
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in set(faces_keep)], context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    bm.to_mesh(body.data); bm.free()
    for g in list(body.vertex_groups):
        if g.name not in keep_groups:
            body.vertex_groups.remove(g)
    # merge groups into judge bone names
    merged = {}
    for g in body.vertex_groups:
        merged.setdefault(judge_name(g.name), []).append(g.name)
    for jn, srcs in merged.items():
        tgt = body.vertex_groups.new(name=jn + '__new')
        for v in body.data.vertices:
            w = 0.0
            for ge in v.groups:
                if body.vertex_groups[ge.group].name in srcs: w += ge.weight
            if w > 0: tgt.add([v.index], min(w, 1.0), 'REPLACE')
    for g in list(body.vertex_groups):
        if not g.name.endswith('__new'): body.vertex_groups.remove(g)
    for g in body.vertex_groups:
        g.name = g.name[:-5]
    # transform into the judge, parent to its armature
    body.data.transform(Msim @ BW)
    body.matrix_world = Matrix.Identity(4)
    body.data.transform(judge.matrix_world.inverted())
    body.matrix_world = judge.matrix_world.copy()
    body.name = 'MainSnow.R'
    body.parent = arm; body.matrix_parent_inverse = arm.matrix_world.inverted()
    mod = body.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
    sub = body.modifiers.new('Subdivision', 'SUBSURF'); sub.levels = sub.render_levels = 1
    body.modifiers.move(1, 0)  # subdivision before skinning, as when exported to Unity
    mat = bpy.data.materials.new('M_MainSnow_Test'); mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs['Base Color'].default_value = SKIN; bsdf.inputs['Roughness'].default_value = 0.55
    body.data.materials.clear(); body.data.materials.append(mat)
    for p in body.data.polygons: p.use_smooth = True
    print('snow hand faces', len(body.data.polygons), 'groups', [g.name for g in body.vertex_groups])
    for a in list(bpy.data.actions):   # Snow actions pulled in by the append
        bpy.data.actions.remove(a)
    bpy.data.orphans_purge(do_recursive=True)
    json.dump({'scale': s}, open(HERE / 'greffe.json', 'w'))
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'greffe.blend'))

def pose(name):
    arm = bpy.data.objects[next(o.name for o in bpy.data.objects if o.type == 'ARMATURE')]
    arm.animation_data_clear()
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()
    if name in ('avant', 'repos_meshy'):
        return
    sd0 = json.load(open(HERE / 'snow-intact-travail.json'))
    sp = json.load(open(HERE / f'snow-pose-{name}.json'))
    Msim, s = similarity(sd0, arm)
    Ainv = arm.matrix_world.inverted(); Wm = M(sp['rig_world'])
    order = ['1', '2', '3']
    for seg in order:
        for sn, b in sp['bones'].items():
            jn = judge_name(sn)
            if not jn or jn in ('RightHand', 'RightLowerArm') or not sn.endswith(seg + '.R'):
                continue
            arm.pose.bones[jn].matrix = no_scale(Ainv @ Msim @ Wm @ M(b['pose']))
            bpy.context.view_layer.update()

def render(name):
    if name == 'avant':
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.fbx(filepath=str(JUDGE_FBX))
    else:
        bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
        pose(name)
    arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x = sc.render.resolution_y = 700
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
    sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.11, 0.13, 0.17, 1)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.35
    sc.view_settings.view_transform = 'AgX'
    (R, l), o = judge_frame(arm)
    x, y, z = (R.col[i].xyz for i in range(3))
    centre = o + x * l * 1.25
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = l * 3.4; cam.data.clip_start = 0.001
    key = bpy.data.objects.new('key', bpy.data.lights.new('key', 'AREA')); key.data.energy = 10; key.data.size = 0.4
    sc.collection.objects.link(key)
    views = {'dos': z, 'paume': -z, 'profil': y}
    out = HERE / 'renders'; out.mkdir(exist_ok=True)
    for vn, d in views.items():
        cam.location = centre + d * 1.0
        cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'X').to_euler()
        key.location = centre + d * 0.6 + x * 0.2
        key.rotation_euler = (centre - key.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = str(out / f'{name}-{vn}.png')
        bpy.ops.render.render(write_still=True)
    print('rendered', name)

if mode == 'build':
    build()
elif mode == 'render':
    render(args[1])
