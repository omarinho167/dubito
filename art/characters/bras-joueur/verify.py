"""Run mesh, pose and FBX round-trip checks and write renders/qa.json."""
import json
import math
import sys
sys.dont_write_bytecode = True
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / '.agents/skills/blender-asset-qa/scripts'))
import qa_check
from build import EYE, FAN_Y, FAN_Z, PLAY, card_matrix
from review import use_pose


def positions(mesh):
    coords = np.empty(3 * len(mesh.vertices), np.float32)
    mesh.vertices.foreach_get('co', coords)
    return coords.reshape(-1, 3)


def evaluated(obj):
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = ev.to_mesh()
    points = positions(mesh) @ np.array(ev.matrix_world.to_3x3()).T + np.array(ev.matrix_world.translation)
    ev.to_mesh_clear()
    return points


def below_surface(points):
    radius = np.hypot(points[:,0], points[:,1] + 1.05)
    inside = points[radius < .795]
    return None if len(inside) == 0 else round(1000 * (float(inside[:,2].min()) - .75), 2)


def bone_signature(rig):
    return {p.name: [(rig.matrix_world @ p.head).copy(), (rig.matrix_world @ p.tail).copy()]
            for p in rig.pose.bones}


def set_bind_pose(rig):
    rig.animation_data.action = None
    for p in rig.pose.bones:
        p.rotation_quaternion = (1, 0, 0, 0)
        p.location = (0, 0, 0)
    bpy.context.view_layer.update()


def verify():
    arms = bpy.data.collections['Bras joueur | export']
    meshes = [o for o in arms.objects if o.type == 'MESH']
    rigs = {s: bpy.data.objects['RIG_Bras_'+s] for s in ('Left', 'Right')}
    sock = bpy.data.objects['CardSocket']
    sc = bpy.context.scene
    camera = sc.camera
    table = bpy.data.objects['Table | 1.60 m / 0.75 m']
    cards = [o for o in bpy.data.collections['Eventail de revue | 13 cartes'].objects if o.name.startswith('Carte_')]
    assert len(cards) == 13 and all(o.parent == sock for o in cards)
    card_size = np.ptp(positions(cards[0].data), axis=0)
    assert np.allclose(card_size, (.063, .00032, .088), atol=1e-6)
    assert abs(camera.location.y - table.location.y - 1.05) < .00001
    assert (camera.location - EYE).length < 1e-6 and abs(math.degrees(camera.data.angle_y) - 60) < .001
    assert abs(table.dimensions.x - 1.60) < .001 and abs(table.location.z + table.dimensions.z/2 - .75) < .001
    roof = camera.matrix_world.to_quaternion() @ Vector((0,0,-1))
    socket = sock.matrix_world.copy()
    assert socket.to_3x3().col[1].dot(FAN_Y) > .99999
    assert socket.to_3x3().col[2].dot(FAN_Z) > .99999
    assert (EYE - socket.translation).dot(FAN_Y) > 0
    assert abs(math.degrees(math.asin(-roof.z)) - 25) < .001

    result = {
        'dimensions': {'camera_z_m': camera.location.z, 'fov_vertical_deg': math.degrees(camera.data.angle_y),
                       'pitch_deg': math.degrees(math.asin(-roof.z)), 'review_cards': len(cards),
                       'card_width_m': float(card_size[0]), 'card_height_m': float(card_size[2]),
                       'table_top_m': .75, 'card_socket_world_matrix': [list(row) for row in socket]},
        'bones': {s: len(o.data.bones) for s, o in rigs.items()},
    }

    for rig in rigs.values():
        set_bind_pose(rig)
    result['mesh'] = qa_check.run(objects=[ob.name for ob in meshes], profile='game', eps=.00007, tol=.003)
    print('QA MESH', result['mesh']['errors'], result['mesh']['warnings'], flush=True)
    stats = result['skin'] = {}
    for ob in meshes:
        sums = np.array([sum(g.weight for g in v.groups) for v in ob.data.vertices])
        assert np.max(np.abs(sums - 1)) < .00001
        max_influences = max(len(v.groups) for v in ob.data.vertices)
        assert max_influences <= 4
        stats[ob.name] = {'max_weight_error': float(np.max(np.abs(sums-1))), 'max_influences': max_influences}

    poses, signatures = {}, {}
    for name in PLAY:
        side = 'Left' if name == PLAY[0] else 'Right'
        rig = rigs[side]
        use_pose(rig, name)
        signatures[name] = bone_signature(rig)
        hand = bpy.data.objects['Main_' + side]
        base = positions(hand.data)
        posed = evaluated(hand)
        edges = np.empty(2 * len(hand.data.edges), np.int32)
        hand.data.edges.foreach_get('vertices', edges)
        a, b = edges.reshape(-1, 2).T
        rest = np.linalg.norm(base[a] - base[b], axis=1)
        stretched = np.linalg.norm(posed[a] - posed[b], axis=1)
        valid = rest >= .0005
        ratios = stretched[valid] / rest[valid]

        posed_meshes = {o.name: evaluated(o) for o in meshes if o.name.endswith(side)}
        posed_mesh_qa = qa_check.run(objects=list(posed_meshes), profile='game', eps=.00007, tol=.003, uv=False)
        poses[name] = {
            'edge_stretch_max': float(ratios.max()),
            'edge_stretch_p99': float(np.percentile(ratios, 99)),
            'edges_over_1_5x': int(np.sum(ratios > 1.5)),
            'skin_edges_checked': len(ratios),
            'mesh_checks': {k: posed_mesh_qa[k] for k in ('pass', 'errors', 'zfighting', 'floating')},
            'clearance_from_table_mm': {n: below_surface(p) for n, p in posed_meshes.items()},
        }
        if name in (PLAY[0], PLAY[2]):
            tip_bones = ('ThumbDistal', 'IndexDistal')
            world = socket if side == 'Left' else socket @ card_matrix(12)
            inv = world.inverted()
            grip = Vector((0, 0, 0)) if side == 'Left' else Vector((.016, 0, .040))
            distances = {}
            for tip in tip_bones:
                group = hand.vertex_groups[side + tip].index
                mask = [v.index for v in hand.data.vertices if any(g.group == group and g.weight > .7 for g in v.groups)]
                distances[tip] = min((inv @ Vector(posed[i]) - grip).length for i in mask) * 1000
            poses[name]['surface_distance_from_grip_mm'] = distances
        print('QA POSE', name, poses[name], flush=True)
    result['poses'] = poses

    # Read the file structure as well as importing the actual file with the Blender FBX importer.
    from io_scene_fbx import parse_fbx
    fbx_path = HERE / 'export/bras-joueur.fbx'
    root, version = parse_fbx.parse(str(fbx_path))
    objects = next(e for e in root.elems if e.id == b'Objects')
    stacks = [e.props[1].split(b'\x00\x01')[0].decode('utf-8')
              for e in objects.elems if e.id == b'AnimationStack']
    settings = next(e for e in root.elems if e.id == b'GlobalSettings')
    properties = next(e for e in settings.elems if e.id == b'Properties70')
    global_keys = {p.props[0].decode(): p.props[-1] for p in properties.elems}
    assert global_keys['UpAxis'] == 1 and global_keys['UnitScaleFactor'] == 100
    assert sorted(s.split('|')[-1] for s in stacks) == sorted(PLAY), stacks
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(fbx_path), use_anim=True)
    imported = {s: bpy.data.objects['RIG_Bras_'+s] for s in rigs}
    imported_meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    assert len(imported_meshes) == 6 and all(not o.name.startswith('Carte') for o in imported_meshes)
    tris = sum(len(p.vertices) - 2 for ob in imported_meshes for p in ob.data.polygons)
    assert tris == sum(o['tris'] for o in result['mesh']['objects'].values())
    media = [e for e in objects.elems if e.id == b'Video']
    assert len(media) == 3 and all(any(e.id == b'Content' and e.props[0] for e in m.elems) for m in media)
    assert all(len(r.data.bones) == 17 for r in imported.values())
    assert all(max(abs(v-1) for v in o.matrix_world.to_scale()) < 1e-5 for o in imported.values())
    found_actions = {}
    for name in PLAY:
        side = 'Left' if name == PLAY[0] else 'Right'
        rig = imported[side]
        options = [a for a in bpy.data.actions if name in a.name and rig.name in a.name]
        assert len(options) == 1, (name, [a.name for a in bpy.data.actions])
        anim = rig.animation_data_create()
        anim.action = options[0]
        anim.action_slot = options[0].slots[0]
        bpy.context.scene.frame_set(1)
        bpy.context.view_layer.update()
        actual = bone_signature(rig)
        expected = signatures[name]
        # An FBX terminal bone's display length can be reconstructed by the importer.
        error = max((actual[k][0]-expected[k][0]).length for k in expected) * 1000
        assert error < .1, (name, error)
        found_actions[name] = {'imported_action': options[0].name, 'max_joint_position_error_mm': error}
    sock_fbx = bpy.data.objects['CardSocket']
    actual = sock_fbx.matrix_world.copy()
    assert sock_fbx.parent_bone == 'LeftHand'
    assert (actual.translation - socket.translation).length < .0001
    assert actual.to_3x3().col[1].normalized().dot(FAN_Y) > .9999
    assert actual.to_3x3().col[2].normalized().dot(FAN_Z) > .9999

    result['fbx'] = {'version': version, 'stacks': stacks, 'actions': found_actions,
                     'up_axis': 'Y', 'unit_scale_m': global_keys['UnitScaleFactor']/100,
                     'meshes': len(imported_meshes), 'triangles': tris, 'embedded_textures': len(media),
                     'card_socket_axes_match': True}
    (HERE / 'renders/qa.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print('QA FBX', result['fbx'], flush=True)
    assert result['mesh']['pass'], result['mesh']['errors']
    assert all(p['mesh_checks']['pass'] for p in poses.values())
    assert 0 <= poses[PLAY[0]]['clearance_from_table_mm']['Manche_Left'] <= 2
    assert 0 <= poses[PLAY[1]]['clearance_from_table_mm']['Main_Right'] <= 2


if __name__ == '__main__':
    verify()




