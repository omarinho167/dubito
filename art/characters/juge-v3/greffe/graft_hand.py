"""Graft Snow's hands (Blender Studio, CC BY 4.0) onto the v3 judge, under the cuffs (3D.1, D-124 follow-up).

Blender 5.3 -b --python graft_hand.py -- build            -> greffe.blend (both hands)
Blender 5.3 -b --python graft_hand.py -- render <pose>    -> renders/<pose>-<side>-<view>.png  (repos|poing|index|pince|plat)

Method (docs/research/2026-11-30-MAINS-3D-RIGGEES-CODEX.md §4, DEFORMATION-DOIGTS-UNITY.md):
1. similarity transform Snow hand frame -> judge hand frame (wrist, palm axis, index-pinky axis, palm length);
2. judge finger bones moved onto Snow's deform bones (3 per finger, same local axes) -> Snow's weights keep their meaning;
3. judge hand vertices removed; Snow hand + a short forearm segment (hidden under the cuff) added as its own mesh on the
   judge armature, Snow vertex groups renamed to the judge's Unity Humanoid bones (carpals/wrist -> <Side>Hand);
4. subdivision 1 before skinning (= what Unity receives).
"""
import bpy, bmesh, sys, json
from pathlib import Path
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
JUDGE_FBX = ROOT / 'art/characters/juge-v3/meshy/rig/rigged.fbx'
SNOW_BLEND = ROOT / 'art/characters/donneurs/snow/test/snow-intact-travail.blend'
OVERLAP = 0.035          # Snow metres of forearm kept behind the wrist plane (goes under the cuff)
SKIN = (0.62, 0.42, 0.36, 1)  # linear approximation of the judge's skin (sRGB ~206,171,156)
SIDES = {'R': 'Right', 'L': 'Left'}

FINGERS = {'Thumb': 'Thumb', 'Index': 'Index', 'Middle': 'Middle', 'Ring': 'Ring', 'Pinky': 'Little'}
SEG = {'1': 'Proximal', '2': 'Intermediate', '3': 'Distal'}

def judge_name(snow, side):
    if not snow.endswith('.' + side):
        return None
    P = SIDES[side]
    n = snow.replace('DEF-', '')[:-2]
    if n.startswith('Finger_') and n[-1] in SEG and '_Carpal' not in n:
        return P + FINGERS[n[7:-1]] + SEG[n[-1]]
    if 'Carpal' in n or n == 'Wrist':
        return P + 'Hand'
    if n.startswith('Forearm'):
        return P + 'LowerArm'
    return None

def M(rows): return Matrix(rows)

def frame(origin, mid, idx, pinky):
    x = (mid - origin).normalized()
    z = x.cross(idx - pinky).normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed().to_4x4(), (mid - origin).length

def snow_frame(sd, side):
    Wm = M(sd['rig_world'])
    p = lambda n: Wm @ Vector(sd['bones'][f'{n}.{side}']['head'])
    return frame(p('DEF-Wrist'), p('DEF-Finger_Middle1'), p('DEF-Finger_Index1'), p('DEF-Finger_Pinky1')), p('DEF-Wrist')

def judge_frame(arm, side):
    A = arm.matrix_world; P = SIDES[side]
    p = lambda n: A @ arm.data.bones[P + n].head_local
    return frame(p('Hand'), p('MiddleProximal'), p('IndexProximal'), p('LittleProximal')), p('Hand')

HAND_SCALE = 1.3056   # Snow -> judge, measured on the judge's right hand (hand length = face length, D-118); same for both

def similarity(sd, arm, side):
    (Rs, ls), os_ = snow_frame(sd, side)
    (Rj, lj), oj = judge_frame(arm, side)
    s = HAND_SCALE
    return Matrix.Translation(oj) @ Rj @ Matrix.Scale(s, 4) @ Rs.inverted() @ Matrix.Translation(-os_), s

def no_scale(m):
    loc, rot, _ = m.decompose()
    return Matrix.Translation(loc) @ rot.to_matrix().to_4x4()

def armature():
    return next(o for o in bpy.data.objects if o.type == 'ARMATURE')

def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(JUDGE_FBX))
    arm = armature()
    judge = next(o for o in bpy.context.scene.objects if o.type == 'MESH')
    judge.name = 'Juge'
    arm.animation_data_clear()   # the FBX carries a 'rest' action that would override every pose
    sd = json.load(open(HERE / 'snow-intact-travail.json'))
    Wm = M(sd['rig_world']); Ainv = arm.matrix_world.inverted()
    sims = {side: similarity(sd, arm, side) for side in SIDES}
    print('scale snow->judge', {k: round(v[1], 4) for k, v in sims.items()})

    # 1. judge finger bones -> Snow deform bones (rest)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    for side, (Msim, _) in sims.items():
        for sn, b in sd['bones'].items():
            jn = judge_name(sn, side)
            if not jn or jn.endswith(('Hand', 'LowerArm')):
                continue
            e = eb[jn]; e.use_connect = False
            head = Ainv @ Msim @ Wm @ Vector(b['head']); tail = Ainv @ Msim @ Wm @ Vector(b['tail'])
            e.matrix = no_scale(Ainv @ Msim @ Wm @ M(b['rest']))
            e.length = (tail - head).length
            end = eb.get(jn + 'End')
            if end:
                end.use_connect = False
                d = e.tail - e.head
                end.head = e.tail; end.tail = e.tail + d * 0.3
    bpy.ops.object.mode_set(mode='OBJECT')

    # 2. remove the judge's hands
    for side in SIDES:
        P = SIDES[side]
        hand_groups = {g.index for g in judge.vertex_groups if g.name == P + 'Hand' or (g.name.startswith(P) and any(f in g.name for f in ('Thumb', 'Index', 'Middle', 'Ring', 'Little')))}
        bm = bmesh.new(); bm.from_mesh(judge.data)
        dl = bm.verts.layers.deform.active
        kill = [v for v in bm.verts if sum(w for g, w in v[dl].items() if g in hand_groups) > 0.5]
        bmesh.ops.delete(bm, geom=kill, context='VERTS')
        bm.to_mesh(judge.data); bm.free()
        print('judge', P, 'hand vertices removed', len(kill))

    # 3. Snow hand pieces
    mat = bpy.data.materials.new('M_MainsSnow')
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs['Base Color'].default_value = SKIN; bsdf.inputs['Roughness'].default_value = 0.55
    for side, (Msim, _) in sims.items():
        with bpy.data.libraries.load(str(SNOW_BLEND), link=False) as (src, dst):
            dst.objects = ['GEO-snow-body']
        body = dst.objects[0]
        bpy.context.scene.collection.objects.link(body)
        body.parent = None
        for m in list(body.modifiers):
            body.modifiers.remove(m)
        body.shape_key_clear()
        wrist = sd['bones'][f'DEF-Wrist.{side}']
        w0 = Wm @ Vector(wrist['head']); wdir = (Wm @ Vector(wrist['tail']) - w0).normalized()
        keep = {g.name for g in body.vertex_groups if judge_name(g.name, side)}
        gidx = {g.index: g.name for g in body.vertex_groups}
        BW = body.matrix_world.copy()
        sgn = -1 if side == 'R' else 1
        bm = bmesh.new(); bm.from_mesh(body.data)
        dl = bm.verts.layers.deform.active
        def inside(v):
            p = BW @ v.co
            if (p - w0).dot(wdir) < -OVERLAP or p.x * sgn < 0.55:
                return False
            return sum(w for g, w in v[dl].items() if gidx.get(g) in keep) > 0.5
        ins = {v for v in bm.verts if inside(v)}
        keepf = {f for f in bm.faces if all(v in ins for v in f.verts)}
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in keepf], context='FACES')
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        bm.to_mesh(body.data); bm.free()
        for g in list(body.vertex_groups):
            if g.name not in keep: body.vertex_groups.remove(g)
        merged = {}
        for g in body.vertex_groups:
            merged.setdefault(judge_name(g.name, side), []).append(g.name)
        for jn, srcs in merged.items():
            tgt = body.vertex_groups.new(name=jn + '__new')
            for v in body.data.vertices:
                w = sum(ge.weight for ge in v.groups if body.vertex_groups[ge.group].name in srcs)
                if w > 0: tgt.add([v.index], min(w, 1.0), 'REPLACE')
        for g in list(body.vertex_groups):
            if not g.name.endswith('__new'): body.vertex_groups.remove(g)
        for g in body.vertex_groups: g.name = g.name[:-5]
        body.data.transform(Msim @ BW)
        body.matrix_world = Matrix.Identity(4)
        body.data.transform(judge.matrix_world.inverted())
        body.matrix_world = judge.matrix_world.copy()
        body.name = f'MainSnow.{side}'
        body.parent = arm; body.matrix_parent_inverse = arm.matrix_world.inverted()
        mod = body.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
        sub = body.modifiers.new('Subdivision', 'SUBSURF'); sub.levels = sub.render_levels = 1
        body.modifiers.move(1, 0)  # subdivision before skinning, as when exported to Unity
        body.data.materials.clear(); body.data.materials.append(mat)
        for p in body.data.polygons: p.use_smooth = True
        print('snow hand', side, 'faces', len(body.data.polygons), 'groups', len(body.vertex_groups))
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)   # Snow actions pulled in by the append
    bpy.data.orphans_purge(do_recursive=True)
    json.dump({k: v[1] for k, v in sims.items()}, open(HERE / 'greffe.json', 'w'))
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'greffe.blend'))

def pose(name):
    arm = armature(); arm.animation_data_clear()
    for pb in arm.pose.bones: pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()
    if name == 'aucune':
        return
    sd0 = json.load(open(HERE / 'snow-intact-travail.json'))
    sp = json.load(open(HERE / f'snow-pose-{name}.json'))
    Ainv = arm.matrix_world.inverted(); Wm = M(sp['rig_world'])
    for side in SIDES:
        Msim, _ = similarity(sd0, arm, side)
        for seg in '123':
            for sn, b in sp['bones'].items():
                jn = judge_name(sn, side)
                if not jn or jn.endswith(('Hand', 'LowerArm')) or not sn.endswith(seg + '.' + side):
                    continue
                arm.pose.bones[jn].matrix = no_scale(Ainv @ Msim @ Wm @ M(b['pose']))
                bpy.context.view_layer.update()

def setup_render(res=700):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x = sc.render.resolution_y = res
    sc.view_settings.view_transform = 'AgX'
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
    sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.11, 0.13, 0.17, 1)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.35
    return sc

def render(name):
    bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
    pose(name)
    arm = armature(); sc = setup_render()
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'; cam.data.clip_start = 0.001
    key = bpy.data.objects.new('key', bpy.data.lights.new('key', 'AREA')); key.data.energy = 10; key.data.size = 0.4
    sc.collection.objects.link(key)
    out = HERE / 'renders'; out.mkdir(exist_ok=True)
    for side in SIDES:
        (R, l), o = judge_frame(arm, side)
        x, y, z = (R.col[i].xyz for i in range(3))
        centre = o + x * l * 1.25; cam.data.ortho_scale = l * 3.4
        for vn, d in {'dos': z, 'paume': -z, 'profil': y}.items():
            cam.location = centre + d * 1.0
            cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'X').to_euler()
            key.location = centre + d * 0.6 + x * 0.2
            key.rotation_euler = (centre - key.location).to_track_quat('-Z', 'Y').to_euler()
            sc.render.filepath = str(out / f'{name}-{side}-{vn}.png')
            bpy.ops.render.render(write_still=True)
    print('rendered', name)

if __name__ == '__main__' or True:
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if args and args[0] == 'build':
        build()
    elif args and args[0] == 'render':
        render(args[1])
