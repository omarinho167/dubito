"""Build the first-person arm asset from the exported v3 judge graft.

Blender 5.3: blender -b --factory-startup --python-exit-code 1 -P build.py
Use -- preview to render a quick framing check instead of exporting.
"""
import json
import math
import shutil
import sys
sys.dont_write_bytecode = True
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
GRAFT = HERE.parent / "juge-v3" / "greffe"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(GRAFT))
import graft_hand

SCALE = .64
PLAY = ("Gauche_TenirEventail", "Droite_Repos", "Droite_Pincer", "Droite_Pointer")
FINGERS = ("Thumb", "Index", "Middle", "Ring", "Little")
PARTS = ("Proximal", "Intermediate", "Distal")
UP = Vector((0, 0, 1))
EYE = Vector((0, 0, 1.15))
FAN_Y = Vector((0, 1, .42)).normalized()
FAN_X = Vector((1, 0, 0))
FAN_Z = FAN_X.cross(FAN_Y)
CARD_W, CARD_H, CARD_T = .063, .088, .00032


def basis(axis, hint):
    """Y follows axis; X follows the perpendicular part of hint."""
    y = axis.normalized()
    z = hint.cross(y).normalized()
    x = y.cross(z)
    return Matrix((x, y, z)).transposed()


def rigid(matrix):
    return Matrix.Translation(matrix.translation) @ matrix.to_quaternion().to_matrix().to_4x4()


def material(name, color, roughness, sheen=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    p = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = mat.diffuse_color
    p.inputs['Roughness'].default_value = roughness
    p.inputs['Sheen Weight'].default_value = sheen
    return mat, p


def lace_material():
    """A small tile for the stitched pattern, independent of the judge's body atlas."""
    mat, p = material('M_Bras_Dentelle', (.82, .78, .68), .83, .12)
    size = 256
    v, u = np.mgrid[0:size, 0:size] / size
    weave = .5 + .5 * np.cos(2 * np.pi * 24 * u) * np.cos(2 * np.pi * 24 * v)
    diamond = np.abs(np.sin(2 * np.pi * (u + v)) * np.sin(2 * np.pi * (u - v)))
    petals = np.exp(-28 * (np.sin(2 * np.pi * u) ** 2 + np.sin(2 * np.pi * v) ** 2))
    thread = np.clip(.55 + .17 * weave + .19 * np.exp(-18 * diamond) + .18 * petals, 0, 1)
    rgb = np.stack((thread, thread * .962, thread * .887, np.ones_like(thread)), axis=-1)
    img = bpy.data.images.new('T_Bras_Dentelle.png', size, size, alpha=False)
    img.file_format = 'PNG'
    img.filepath_raw = str(HERE / 'export' / img.name)
    img.pixels.foreach_set(rgb.astype(np.float32).ravel())
    img.save()
    img.pack()
    tree = mat.node_tree
    tex = tree.nodes.new('ShaderNodeTexImage')
    tex.image = img
    tree.links.new(tex.outputs['Color'], p.inputs['Base Color'])
    return mat


def bind(obj, rig):
    obj.parent = rig
    mod = obj.modifiers.new('Skin', 'ARMATURE')
    mod.object = rig


def source_cuff(judge, side, local, lace, collection):
    """Extract the tagged two-sided cuff, including its original wrist weight gradient."""
    bm = bmesh.new()
    bm.from_mesh(judge.data)
    tag = bm.verts.layers.int['cuff_side']
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v[tag] != (2 if side == 'Left' else 1)],
                     context='VERTS')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    uv = bm.loops.layers.uv.active
    for v in bm.verts:
        v.co = local @ judge.matrix_world @ v.co
    # Tile the 192-sample wrist lattice. Give the rolled lip its own narrow strip.
    for face in bm.faces:
        angles = [math.atan2(l.vert.co.z, l.vert.co.x) / math.tau % 1 for l in face.loops]
        if max(angles) - min(angles) > .5:
            angles = [a + (a < .5) for a in angles]
        lip = max(v.co.y for v in face.verts) - min(v.co.y for v in face.verts) < .00004
        inner = bm.verts.layers.int['cuff_inner']
        for loop, angle in zip(face.loops, angles):
            height = 3.2 * (1 + loop.vert.co.y / (.020 * SCALE))
            if lip:
                height = 3.2 + .08 * loop.vert[inner]
            loop[uv].uv = (22 * angle, height)
        face.material_index = 0

    mesh = bpy.data.meshes.new(f'Manchette_{side}')
    bm.to_mesh(mesh)
    bm.free()
    mesh.materials.append(lace)
    obj = bpy.data.objects.new(mesh.name, mesh)
    collection.objects.link(obj)
    for group in judge.vertex_groups:
        obj.vertex_groups.new(name=group.name)
    return obj


def sleeve(side, cuff, elbow, velvet, collection):
    """Sweep a folded velvet tube from the judge's cuff profile to the elbow."""
    end = -.0086
    n = 64
    samples = sorted((math.atan2(v.co.z, v.co.x) % math.tau, math.hypot(v.co.x, v.co.z))
                     for v in cuff.data.vertices if abs(v.co.y + .008) < .0001)
    angles, radii = np.array(samples).T
    around = [math.tau * i / n for i in range(n)]
    wrist_r = np.interp(around, angles, radii, period=math.tau)
    axis = (Vector((0, end, 0)) - elbow).normalized()
    # use a gently rounded velvet cuff at the opening, with an inward return.
    rings = [(end - .006, -.0035), (end - .001, -.0030), (end + .0007, .0010),
             (end, .0042), (end - .003, .0057), (end - .006, .0063)]
    rings += [(end - .009 + (elbow.y - end + .009) * i/34, .0062) for i in range(34)]
    rings.append((elbow.y, .008))
    points, quads, uvs = [], [], []
    for y, trim in rings:
        t = min(1, max(0, (end - y) / (end - elbow.y)))
        center = Vector((elbow.x * t**1.4, y, elbow.z * t**1.4))
        frame = basis(Vector((0, 1, 0)).lerp(axis, t), Vector((1, 0, 0)))
        for theta, r in zip(around, wrist_r):
            ripple = (math.sin(5 * theta + 8*t) + .42 * math.sin(9*theta - 11*t)) * .0012
            fold = math.cos(53*t + 1.75 * math.sin(3*theta)) * .0016 * math.sin(math.pi*t)
            radius = (r + trim) * (1 - t) + (.041 + .005 * math.cos(2*theta)) * t
            radius += (ripple + fold) * min(1, 6*t)
            points.append(center + frame @ Vector((radius * math.cos(theta), 0, radius * math.sin(theta))))
    for row in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n
            quads.append((row*n+j, (row+1)*n+j, (row+1)*n+i, row*n+i))
            uvs.append((((i+1)/n, row), ((i+1)/n, row+1), (i/n, row+1), (i/n, row)))
    mesh = bpy.data.meshes.new(f'Manche_{side}')
    mesh.from_pydata(points, [], quads)
    mesh.update()
    uv = mesh.uv_layers.new()
    for face, coords in zip(mesh.polygons, uvs):
        face.use_smooth = True
        for li, (u, v) in zip(face.loop_indices, coords):
            uv.data[li].uv = (u, v / len(rings))
    mesh.materials.append(velvet)
    obj = bpy.data.objects.new(mesh.name, mesh)
    collection.objects.link(obj)
    obj.vertex_groups.new(name=side + 'LowerArm').add(list(range(len(points))), 1, 'REPLACE')
    return obj


def pose_rotations(src, side, donor):
    """Convert the stored Snow FK poses into the fitted v3 joint frames."""
    rest = donor['base']
    short = side[0]
    fit, _ = graft_hand.similarity(rest, src, short)
    matrices = {}
    for clip, data in donor.items():
        if clip == 'base':
            continue
        donor_world = Matrix(data['rig_world'])
        fitted = {}
        for name, info in data['bones'].items():
            match = graft_hand.judge_name(name, short)
            if match and not match.endswith(('Hand', 'LowerArm')):
                fitted[match] = rigid(fit @ donor_world @ Matrix(info['pose']))
        local = {}
        for name, world in fitted.items():
            b = src.data.bones[name]
            parent_rest = src.matrix_world @ b.parent.matrix_local
            parent_pose = fitted.get(b.parent.name, parent_rest)
            offset = parent_rest.inverted() @ src.matrix_world @ b.matrix_local
            local[name] = (offset.inverted() @ parent_pose.inverted() @ world).to_quaternion()
        matrices[clip] = local
    return matrices


def set_fingers(arm, side, rotations, clip, curl=0, factor=1):
    for finger in FINGERS:
        for part in PARTS:
            name = side + finger + part
            q = rotations[clip][name]
            if finger not in ('Thumb', 'Index') and curl:
                q = q.slerp(rotations['poing'][name], curl)
            p = arm.pose.bones[name]
            p.rotation_mode = 'QUATERNION'
            p.rotation_quaternion = Matrix.Identity(3).to_quaternion().slerp(q, factor)
    bpy.context.view_layer.update()


def skeleton(src, side, change, elbow, collection):
    data = bpy.data.armatures.new(f'Bras_{side}')
    rig = bpy.data.objects.new(f'RIG_Bras_{side}', data)
    collection.objects.link(rig)
    rig.show_in_front = True
    data.display_type = 'STICK'
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    names = [side + 'LowerArm', side + 'Hand'] + [side + f + p for f in FINGERS for p in PARTS]
    for name in names:
        original = src.data.bones[name]
        bone = data.edit_bones.new(name)
        if name.endswith('LowerArm'):
            bone.head = elbow
            bone.tail = change @ src.matrix_world @ src.data.bones[side + 'Hand'].head_local
            bone.align_roll(change.to_3x3() @ src.matrix_world.to_3x3() @ original.matrix_local.to_3x3().col[2])
        else:
            rest = rigid(change @ src.matrix_world @ original.matrix_local)
            bone.head = rest.translation
            bone.tail = bone.head + rest.to_3x3().col[1] * (original.length * SCALE)
            bone.align_roll(rest.to_3x3().col[2])
            bone.parent = data.edit_bones[original.parent.name]
    bpy.ops.object.mode_set(mode='OBJECT')
    return rig


def skin_copy(src, change, rig, side, collection):
    skin = src.copy()
    skin.data = src.data.copy()
    skin.name = 'Main_' + side
    collection.objects.link(skin)
    skin.parent = None
    skin.matrix_world = Matrix.Identity(4)
    skin.data.transform(change @ src.matrix_world)
    skin.modifiers.clear()
    bind(skin, rig)
    mat = skin.data.materials[0]
    tex = next(n for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE')
    path = HERE / 'export' / f'T_MainSnow_{side[0]}_BC.png'
    shutil.copyfile(GRAFT / 'textures' / path.name, path)
    tex.image = bpy.data.images.load(str(path), check_existing=True)
    tex.image.pack()
    return skin


def trim_groups(obj, arm):
    """Remove unused source bones and keep four normalised influences."""
    deform = set(arm.data.bones.keys())
    for group in list(obj.vertex_groups):
        if group.name not in deform:
            obj.vertex_groups.remove(group)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    layer = bm.verts.layers.deform.active
    for v in bm.verts:
        w = v[layer]
        entries = sorted(((i, value) for i, value in w.items() if value > 1e-7),
                         key=lambda item: -item[1])[:4]
        total = sum(value for _, value in entries)
        assert total > 0, (obj.name, v.index)
        w.clear()
        for i, value in entries:
            w[i] = value / total
    bm.to_mesh(obj.data)
    bm.free()


def relax_finger_weights(hand, wrist):
    """Soften the discontinuities left by the donor's collapsed carpal groups.

    Diffuse along the connected skin only. Keep the fitted wrist/cuff gradient.
    """
    mesh = hand.data
    weights = np.zeros((len(mesh.vertices), len(hand.vertex_groups)), np.float64)
    for vertex in mesh.vertices:
        for group in vertex.groups:
            weights[vertex.index, group.group] = group.weight
    fingers = [group.index for group in hand.vertex_groups
               if any(f in group.name for f in FINGERS)]
    total_finger = np.sum(weights[:, fingers], axis=1)
    to_wrist = wrist.inverted()
    longitudinal = np.array([(to_wrist @ v.co).y for v in mesh.vertices])
    palm = np.clip((longitudinal - .015) / .026, 0, 1)
    envelope = np.clip(total_finger * 4, 0, 1) * palm * palm * (3 - 2 * palm)
    verts = np.array([v.co[:] for v in mesh.vertices])
    directed = np.array([e.vertices[:] for e in mesh.edges])
    a, b = np.concatenate((directed, directed[:, ::-1])).T
    dist = np.linalg.norm(verts[a] - verts[b], axis=1)
    influence = 1 / np.maximum(dist, .0014)
    total = np.bincount(a, weights=influence, minlength=len(verts))
    for _ in range(20):
        averaged = np.zeros_like(weights)
        np.add.at(averaged, a, influence[:, None] * weights[b])
        weights += .63 * envelope[:, None] * (averaged / total[:, None] - weights)

    bm = bmesh.new()
    bm.from_mesh(mesh)
    layer = bm.verts.layers.deform.active
    for vertex in bm.verts:
        if envelope[vertex.index] == 0:
            continue
        row = weights[vertex.index]
        keep = np.argsort(row)[-4:]
        normalized = row[keep] / row[keep].sum()
        vertex[layer].clear()
        for index, value in zip(keep, normalized):
            if value > 0:
                vertex[layer][int(index)] = float(value)
    bm.to_mesh(mesh)
    bm.free()


def palm_axes(rig, side):
    b = rig.data.bones
    wrist = b[side + 'Hand'].head_local
    along = b[side + 'MiddleProximal'].head_local - wrist
    across = b[side + 'IndexProximal'].head_local - b[side + 'LittleProximal'].head_local
    dorsal = across.cross(along).normalized() * (1 if side == 'Left' else -1)
    return along, dorsal


def pinch_frame(rig, side):
    """Approximate the opposing pads near the middle of the distal phalanges."""
    b = rig.pose.bones
    thumb = b[side + 'ThumbDistal'].head.lerp(b[side + 'ThumbDistal'].tail, .70)
    index = b[side + 'IndexDistal'].head.lerp(b[side + 'IndexDistal'].tail, .75)
    contact = index.lerp(thumb, .52)
    wrist = b[side + 'Hand'].head
    print(side, 'grip pad center span in mm', round((thumb-index).length * 1000, 2))

    return contact, basis(thumb - index, contact - wrist)


def set_pose_matrix(rig, name, matrix):
    p = rig.pose.bones[name]
    p.rotation_mode = 'QUATERNION'
    p.matrix = matrix
    bpy.context.view_layer.update()


def action(rig, name):
    anim = rig.animation_data_create()
    clip = bpy.data.actions.new(name)
    clip.use_fake_user = True
    anim.action = clip
    for pb in rig.pose.bones:
        for frame in (1, 2):
            pb.keyframe_insert('rotation_quaternion', frame=frame, group=pb.name)
            pb.keyframe_insert('location', frame=frame, group=pb.name)
    return clip


def card_matrix(index):
    angle = math.radians(49 - 98 * index / 12)
    return Matrix.Rotation(angle, 4, 'Y') @ Matrix.Translation((0, (index - 6) * .00048, .029))


def build():
    for subdir in ('export', 'renders'):
        (HERE / subdir).mkdir(exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=str(GRAFT / 'juge-v3-greffe-export.blend'))
    bpy.context.preferences.filepaths.save_version = 0
    sc = bpy.context.scene
    sc.name = 'Bras du joueur'
    judge = bpy.data.objects['CHR_Juge']
    source = bpy.data.objects['RIG_Juge']
    source.hide_render = True
    parts = bpy.data.collections.new('Bras joueur | export')
    sc.collection.children.link(parts)
    donor = {'base': json.loads((GRAFT / 'snow-intact-travail.json').read_text())}
    donor.update({n: json.loads((GRAFT / f'snow-pose-{n}.json').read_text())
                  for n in ('pince', 'plat', 'repos', 'poing', 'index')})
    lace = lace_material()
    velvet, _ = material('M_Bras_Velours', (.115, .0080, .016), .84, .19)
    actors, meshes = {}, []
    fan_anchor = Vector((.030, -.400, .823))
    fan = Matrix((FAN_X, FAN_Y, FAN_Z)).transposed().to_4x4()
    fan.translation = fan_anchor

    for side in ('Left', 'Right'):
        source_wrist = source.matrix_world @ source.data.bones[side + 'Hand'].matrix_local
        to_local = Matrix.Scale(SCALE, 4) @ source_wrist.inverted()
        rotations = pose_rotations(source, side, donor)

        # Calibrate with the extracted finger poses before laying out the final bind rig.
        test = skeleton(source, side, to_local, Vector((0, -.25, 0)), parts)

        set_fingers(test, side, rotations, 'pince')
        contact, pinch = pinch_frame(test, side)
        along, dorsal = palm_axes(test, side)
        if side == 'Left':
            r = basis(FAN_Y, Vector((-.63, -.14, .78))) @ pinch.inverted()
            wrist = fan_anchor - r @ contact
            elbow = Vector((.255, -.055, .731))
        else:
            r = basis(Vector((.22, -1, -.075)), UP) @ basis(along, dorsal).inverted()
            wrist = Vector((-.152, -.366, .785))
            elbow = Vector((-.227, -.114, .785))
        bpy.data.objects.remove(test, do_unlink=True)

        change = Matrix.Translation(wrist) @ r.to_4x4() @ to_local
        rig = skeleton(source, side, change, elbow, parts)
        cuff = source_cuff(judge, side, to_local, lace, parts)
        local_elbow = r.inverted() @ (elbow - wrist)
        # Sweep in wrist-local coordinates, then carry the sleeve and cuff into the same bind pose.
        assert local_elbow.y < -.16, (side, local_elbow)
        cloth = sleeve(side, cuff, local_elbow, velvet, parts)
        mount = Matrix.Translation(wrist) @ r.to_4x4()
        for obj in (cuff, cloth):
            obj.data.transform(mount)
            bind(obj, rig)
        hand = skin_copy(bpy.data.objects['MainSnow.' + side[0]], change, rig, side, parts)
        for obj in (hand, cuff, cloth):
            trim_groups(obj, rig)
        source_hand = bpy.data.objects['MainSnow.' + side[0]]
        relax_finger_weights(hand, rig.data.bones[side + 'Hand'].matrix_local)
        expected = change @ source_hand.matrix_world
        assert len(hand.data.polygons) == len(source_hand.data.polygons)
        assert len(hand.data.vertices) == len(source_hand.data.vertices)
        assert max((v.co - expected @ s.co).length for v, s in
                   zip(hand.data.vertices, source_hand.data.vertices)) < .000001
        meshes.extend((hand, cuff, cloth))
        actors[side] = rig

        if side == 'Left':
            sock = bpy.data.objects.new('CardSocket', None)
            parts.objects.link(sock)
            sock.empty_display_type = 'ARROWS'
            sock.empty_display_size = .037
            sock.parent, sock.parent_type, sock.parent_bone = rig, 'BONE', 'LeftHand'
            sock.matrix_world = fan
            set_fingers(rig, side, rotations, 'pince', .47)
            action(rig, PLAY[0])
        else:
            set_fingers(rig, side, rotations, 'plat')
            action(rig, PLAY[1])
            rig.animation_data.action = None
            forearm = rig.data.bones['RightLowerArm']
            length = forearm.length
            # Grip the upper edge of an exposed face near the right side of the fan.
            target_card = fan @ card_matrix(12)
            target = target_card @ Vector((.016, .0004, CARD_H/2 - .004))
            best = None
            for degrees in range(-65, 81):
                theta = math.radians(degrees)
                aim = FAN_X * math.cos(theta) + FAN_Z * math.sin(theta)
                rotate = basis(FAN_Y, aim) @ pinch.inverted()
                proposed = target - rotate @ contact
                score = abs((proposed - elbow).length - length) + abs(degrees - 13) * .000025
                if best is None or score < best[0]:
                    best = score, rotate, proposed, degrees
            _, rotate, proposed, degrees = best
            aim = (proposed - elbow).normalized()
            natural = (wrist - elbow).rotation_difference(aim)
            twisted = (basis(aim, rotate @ dorsal) @ basis(wrist - elbow, r @ dorsal).inverted()).to_quaternion()
            forearm_change = natural.slerp(twisted, .76).to_matrix().to_4x4()
            set_pose_matrix(rig, 'RightLowerArm', Matrix.Translation(elbow) @ forearm_change @
                            Matrix.Translation(-elbow) @ forearm.matrix_local)
            result_wrist = elbow + aim * length
            set_pose_matrix(rig, 'RightHand', Matrix.Translation(result_wrist) @ rotate.to_4x4())
            set_fingers(rig, side, rotations, 'pince', .18)
            print('Right grip angle', degrees, 'placement residual mm', (result_wrist - proposed).length*1000)
            rig.animation_data.action = None
            action(rig, PLAY[2])
            rig.animation_data.action = None
            for pb in rig.pose.bones:
                pb.matrix_basis = Matrix.Identity(4)
            bpy.context.view_layer.update()
            # Point slightly forward and across the table with the original Snow pointing fingers.
            aim = Vector((.48, -.87, .15))
            palm = basis(aim, Vector((.23, .10, 1))) @ basis(along, dorsal).inverted()
            lift = Matrix.Rotation(math.radians(-7), 4, 'X')
            set_pose_matrix(rig, 'RightLowerArm', Matrix.Translation(elbow) @ lift @
                            Matrix.Translation(-elbow) @ forearm.matrix_local)
            lifted_wrist = rig.pose.bones['RightLowerArm'].tail.copy()
            set_pose_matrix(rig, 'RightHand', Matrix.Translation(lifted_wrist) @ palm.to_4x4())
            set_fingers(rig, side, rotations, 'index', factor=.79)
            action(rig, PLAY[3])

    for ob in (source, judge, bpy.data.objects['MainSnow.L'], bpy.data.objects['MainSnow.R']):
        bpy.data.objects.remove(ob, do_unlink=True)
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 1
    sc.frame_start, sc.frame_end, sc.render.fps = 1, 2, 30
    actors['Right'].animation_data.action = bpy.data.actions[PLAY[2]]
    sc.frame_set(1)
    bpy.context.view_layer.update()
    # Preview geometry and lighting live in a separate collection and are excluded by selection.
    from review import make_scene, render_camera
    make_scene(sc, sock)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    bpy.context.view_layer.update()
    sc.render.filepath = '//renders/vue-joueur.png'
    for area in bpy.context.screen.areas if bpy.context.screen else ():
        if area.type == 'VIEW_3D':
            area.spaces.active.region_3d.view_perspective = 'CAMERA'
    bpy.ops.object.select_all(action='DESELECT')
    for obj in [*actors.values(), *meshes, sock]:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = actors['Left']
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'bras-joueur.blend'))
    args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if 'preview' in args:
        render_camera(sc, HERE / 'renders' / '_preview.png', 1000, 560, 16)
        return
    bpy.ops.export_scene.fbx(
        filepath=str(HERE / 'export' / 'bras-joueur.fbx'), use_selection=True,
        object_types={'MESH', 'ARMATURE', 'EMPTY'}, global_scale=1,
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y',
        bake_space_transform=False, use_mesh_modifiers=False, mesh_smooth_type='FACE',
        use_triangles=True, add_leaf_bones=False, use_armature_deform_only=False,
        bake_anim=True, bake_anim_use_nla_strips=False, bake_anim_use_all_actions=True,
        bake_anim_simplify_factor=0, path_mode='COPY', embed_textures=True)


if __name__ == '__main__':
    build()








