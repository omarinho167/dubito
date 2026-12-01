"""Graft Snow's hands (Blender Studio, CC BY 4.0) onto the v3 judge, under the cuffs (3D.1, D-124 follow-up).

Blender 5.3 -b --python graft_hand.py -- build            -> greffe.blend (both hands)
Blender 5.3 -b --python graft_hand.py -- render <pose>    -> renders/<pose>-<side>-<view>.png  (repos|poing|index|pince|plat)

Method (docs/research/2026-11-30-MAINS-3D-RIGGEES-CODEX.md §4, DEFORMATION-DOIGTS-UNITY.md):
1. similarity transform Snow hand frame -> judge hand frame (wrist, palm axis, index-pinky axis, palm length);
2. judge finger bones moved onto Snow's deform bones (3 per finger, same local axes) -> Snow's weights keep their meaning;
3. judge hand vertices removed; Snow hand + a short forearm segment (hidden under the cuff) added as its own mesh on the
   judge armature, Snow vertex groups renamed to the judge's Unity Humanoid bones (carpals/wrist -> <Side>Hand);
4. subdivision 1 before skinning (= what Unity receives).
5. white cuff band radially fitted to the evaluated wrist, planar rim, shared wrist weights,
   dark annular lining where the opening view exposes the sleeve; four normalised influences.

Radial projection API: https://docs.blender.org/api/current/mathutils.bvhtree.html
Offset / local selection reference: https://docs.blender.org/manual/en/5.0/modeling/modifiers/deform/shrinkwrap.html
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

CUFF_END = {'R': 0.0, 'L': 0.0}     # Hand-axis metres: stop before Snow's palm widens (5 mm sections, 2026-12-01)
CUFF_SOURCE_END = {'R': 0.015, 'L': 0.02}  # original forearm-axis cut, before straightening just the white band
CUFF_BAND = 0.020                    # final white band is 20 mm long; the outer black fold keeps its shape
CUFF_REPLACE_START = -0.030         # source band starts here because the scanned cuff/return is oblique
CUFF_CLEARANCE = 0.0018              # 1.8 mm inner clearance leaves 0.2 mm for triangle interpolation (2 mm maximum)
CUFF_THICKNESS = 0.00025             # keep inner/outer white surfaces apart after the radial fit
CUFF_SEGMENTS = 192                 # dense local rim samples avoid chords across Snow's concave wrist section
CUFF_RINGS = 9                      # rings across the last white band; no reduction of the judge elsewhere
CUFF_LIGHT = 0.23                   # minimum linear RGB component identifies white shirt, not black sleeve
CUFF_NEUTRAL = 0.16                 # reject warm judge-skin remnants when selecting the light shirt band
SLEEVE_DARK = 0.12                  # maximum linear RGB component identifies the black fold near the wrist
SLEEVE_CLEARANCE = 0.0005           # trim only colliding black tips, with 0.5 mm margin around the tested skin envelope
SLEEVE_TRIM_START = -0.005          # trim only colliding black tips ahead of this plane; retain the fold's coordinates
RIM_WELD = 0.00005                 # sew coincident imported garment seams within 50 microns, locally only
RIM_SHARD_AREA = 0.000030          # discard detached rim face islands under 30 square millimetres
RIM_SHARD_DIAMETER = 0.030         # only small islands under 30 mm across qualify as loose shards
RIM_SMOOTH_STEPS = 60              # tangent-plane boundary relaxation removes the sawtooth left by trimming
RIM_SMOOTH_FACTOR = 0.45           # conservative relaxation step on the source cloth surface
RIM_MAX_MOVE = 0.008               # limit rim cleanup to 8 mm; preserve the wide turnback away from its edge
LINING_DEPTH = -0.012              # dark annular lining, only behind the shirt rim (opening-view hole, 2026-12-01)
LINING_OVERLAP = 0.001             # tuck the lining's outside edge 1 mm into the black fold
CUFF_HAND = 0.25                    # Hand influence at the opening, fading to LowerArm over 15 mm
CUFF_WEIGHT_BAND = 0.015            # white cuff / skin use the same wrist blend over these 15 mm
WRIST_PLATEAU = (-0.005, 0.010)     # constant cuff-edge weight keeps the subdivision stencil from changing its clearance
CUFF_RIM = 0.0                        # inward rim of the cut cuff (0 = none; 4 mm made jagged teeth)
WRIST_BLEND = (-0.020, 0.025)         # judge Hand-axis metres: forearm before, Hand after; 25% at the cuff edge
HAND_SCALE = 1.3056   # Snow -> judge, measured on the judge's right hand (hand length = face length, D-118); same for both

def smooth(f):
    f = min(1.0, max(0.0, f))
    return f * f * (3 - 2 * f)

def wrist_weight(t, side):
    end = CUFF_END[side]
    a, b = (end + x for x in WRIST_PLATEAU)
    if t <= a:
        return CUFF_HAND * smooth((t - a + CUFF_WEIGHT_BAND) / CUFF_WEIGHT_BAND)
    if t <= b: return CUFF_HAND
    return CUFF_HAND + (1 - CUFF_HAND) * smooth((t - b) / (WRIST_BLEND[1] - b))

def limit_weights(ob):
    # BMesh deform dictionaries remove zero memberships as well as truncating and normalising.
    bm = bmesh.new(); bm.from_mesh(ob.data); dl = bm.verts.layers.deform.active
    for v in bm.verts:
        weights = sorted(((g, w) for g, w in v[dl].items() if w > 1e-6), key=lambda x: -x[1])[:4]
        total = sum(w for _, w in weights)
        if total <= 0: raise RuntimeError(f'{ob.name}: unweighted vertex {v.index}')
        v[dl].clear()
        for g, w in weights: v[dl][g] = w / total
    bm.to_mesh(ob.data); bm.free()

def limit_subdivision_weights(ob):
    # Catmull-Clark unions neighbouring groups: also check the mesh that FBX will actually receive.
    from mathutils.kdtree import KDTree
    kd = KDTree(len(ob.data.vertices))
    for v in ob.data.vertices: kd.insert(v.co, v.index)
    kd.balance(); removed = 0
    for _ in range(12):
        bpy.context.view_layer.update()
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh()
        over = [(v.co.copy(), min(v.groups, key=lambda g: g.weight).group) for v in me.vertices if len(v.groups) > 4]
        ev.to_mesh_clear()
        if not over:
            print('SUBDIV_WEIGHTS', ob.name, 'max 4, removed memberships', removed)
            return
        for co, gi in over:
            # Only the small palm junctions with a fifth influence need this cleanup.
            for _, vi, _ in kd.find_n(co, 24):
                v = ob.data.vertices[vi]
                if any(g.group == gi for g in v.groups):
                    ob.vertex_groups[gi].remove([vi]); removed += 1
        limit_weights(ob)
    raise RuntimeError(f'{ob.name}: subdivision still exceeds four influences')

def clear_sleeve_intersections(judge, arm, px):
    # Trim intersecting end faces, rather than pulling individual vertices into long black spikes.
    from mathutils.bvhtree import BVHTree
    from mathutils import Quaternion
    import math, numpy as np
    H, W = px.shape[:2]; JW = judge.matrix_world; Jinv = JW.inverted()
    for side in SIDES:
        P = SIDES[side]; pb = arm.pose.bones[P + 'Hand']; trees = []
        h = arm.matrix_world @ pb.bone.head_local
        d = (arm.matrix_world @ pb.bone.matrix_local).to_3x3().normalized().col[1]
        hand = bpy.data.objects['MainSnow.' + side]
        for axis, angle in [('X', 0), ('X', -50), ('X', 50), ('Z', -20), ('Z', 20)]:
            pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = Quaternion((1, 0, 0) if axis == 'X' else (0, 0, 1), math.radians(angle))
            bpy.context.view_layer.update()
            ev = hand.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh(); me.calc_loop_triangles()
            trees.append(BVHTree.FromPolygons([hand.matrix_world @ v.co for v in me.vertices], [list(t.vertices) for t in me.loop_triangles], all_triangles=True))
            ev.to_mesh_clear()
        pb.matrix_basis = Matrix.Identity(4); bpy.context.view_layer.update()
        def distance(q):
            values = []
            for tree in trees:
                hit, n, _, dist = tree.find_nearest(q)
                values.append(dist if (q-hit).dot(n) >= 0 else -dist)
            return min(values)
        bm = bmesh.new(); bm.from_mesh(judge.data); uv = bm.loops.layers.uv.active
        tag = bm.verts.layers.int.get('cuff_side')
        colliding = set()
        for v in bm.verts:
            if v[tag]: continue
            q = JW @ v.co; t = (q-h).dot(d)
            if not (SLEEVE_TRIM_START < t < .035 and (q-h-d*t).length < .085): continue
            cs = [px[min(H-1,max(0,int(l[uv].uv.y*H))),min(W-1,max(0,int(l[uv].uv.x*W))),:3] for l in v.link_loops]
            if not cs or max(np.mean(cs, axis=0)) > SLEEVE_DARK: continue
            if distance(q) < SLEEVE_CLEARANCE: colliding.add(v)
        faces = {f for v in colliding for f in v.link_faces}
        count = len(faces)
        bmesh.ops.delete(bm,geom=list(faces),context='FACES_ONLY')
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        bm.to_mesh(judge.data); bm.free()
        judge['black_trim_faces_' + side] = count
        print('BLACK_CLEARANCE', side, 'colliding tip faces trimmed', count, 'retained black vertices moved: 0')

def smooth_sleeve_rims(judge, arm):
    # Local seam sewing + face-island cleanup + tangent-plane boundary fairing (no decimation).
    # https://docs.blender.org/api/current/bmesh.ops.html : remove_doubles / vertex averaging.
    JW = judge.matrix_world; Jinv = JW.inverted()
    for side in SIDES:
        P = SIDES[side]; bone = arm.data.bones[P + 'Hand']
        h = arm.matrix_world @ bone.head_local
        B = (arm.matrix_world @ bone.matrix_local).to_3x3().normalized()
        bm = bmesh.new(); bm.from_mesh(judge.data); bm.transform(JW)
        cuff = bm.verts.layers.int.get('cuff_side'); lining = bm.verts.layers.int.get('lining_side')
        tag = bm.verts.layers.int.get('black_rim_side') or bm.verts.layers.int.new('black_rim_side')
        def source(v):
            q = B.transposed() @ (v.co-h)
            return -.100 < q.y < .060 and q.x*q.x+q.z*q.z < .095**2 and not v[cuff] and (not lining or not v[lining])
        selected = {v for v in bm.verts if source(v)}
        bmesh.ops.remove_doubles(bm,verts=list(selected),dist=RIM_WELD)
        selected = {v for v in bm.verts if source(v)}
        faces = {f for f in bm.faces if all(v in selected for v in f.verts)}
        pending = set(faces); shards = []; shard_count = 0
        while pending:
            first = pending.pop(); group = {first}; stack = [first]
            while stack:
                f = stack.pop()
                for e in f.edges:
                    for nxt in e.link_faces:
                        if nxt in pending: pending.remove(nxt); group.add(nxt); stack.append(nxt)
            vs = {v for f in group for v in f.verts}
            lo = Vector(tuple(min(v.co[i] for v in vs) for i in range(3)))
            hi = Vector(tuple(max(v.co[i] for v in vs) for i in range(3)))
            if sum(f.calc_area() for f in group) < RIM_SHARD_AREA and (hi-lo).length < RIM_SHARD_DIAMETER:
                shards.extend(group); shard_count += 1
        bmesh.ops.delete(bm,geom=shards,context='FACES_ONLY')
        # Peel needle triangles attached at a point or along a very narrow strip.
        peeled = 0
        for _ in range(6):
            needles = []
            for f in bm.faces:
                if len(f.verts)!=3 or not all(source(v) for v in f.verts): continue
                if sum(e.is_boundary for e in f.edges) < 2: continue
                length = max(e.calc_length() for e in f.edges)
                if length > .004 and 2*f.calc_area() / (length*length) < .05: needles.append(f)
            if not needles: break
            peeled += len(needles); bmesh.ops.delete(bm,geom=needles,context='FACES_ONLY')
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if source(v) and not v.link_faces],context='VERTS')
        bm.normal_update()
        selected = {v for v in bm.verts if source(v)}
        boundary = {v for v in selected if any(e.is_boundary for e in v.link_edges) and (v.co-h).dot(B.col[1]) > -.070}
        neighbours = {v:[e.other_vert(v) for e in v.link_edges if e.is_boundary] for v in boundary}
        original = {v:v.co.copy() for v in boundary}
        normals = {v:v.normal.copy() for v in boundary}
        for _ in range(RIM_SMOOTH_STEPS):
            targets = {}
            for v, ns in neighbours.items():
                if len(ns)!=2: continue
                delta = ((ns[0].co+ns[1].co)*.5-v.co)*RIM_SMOOTH_FACTOR
                delta -= normals[v]*delta.dot(normals[v])
                q = v.co+delta; move = q-original[v]
                if move.length > RIM_MAX_MOVE: q = original[v]+move.normalized()*RIM_MAX_MOVE
                targets[v] = q
            for v,q in targets.items(): v.co = q
        for v in boundary: v[tag] = 1 if side=='R' else 2
        moved = max(((v.co-original[v]).length for v in boundary),default=0)
        bm.transform(Jinv); bm.to_mesh(judge.data); bm.free()
        judge['rim_removed_islands_'+side] = shard_count
        judge['rim_removed_needles_'+side] = peeled
        judge['rim_max_move_'+side] = moved
        print('RIM_CLEAN',side,'shards',shard_count,'needles',peeled,'max move metres',moved)

def add_cuff_lining(judge, arm, px):
    # A dark annulus hides the gap behind the white tube without covering the wrist opening.
    from mathutils.bvhtree import BVHTree
    import math, numpy as np
    H, W = px.shape[:2]; JW = judge.matrix_world; Jinv = JW.inverted()
    for side in SIDES:
        P = SIDES[side]; bone = arm.data.bones[P + 'Hand']
        h = arm.matrix_world @ bone.head_local
        B = (arm.matrix_world @ bone.matrix_local).to_3x3().normalized()
        bm = bmesh.new(); bm.from_mesh(judge.data); uv = bm.loops.layers.uv.active
        dl = bm.verts.layers.deform.active
        tag = bm.verts.layers.int.get('lining_side') or bm.verts.layers.int.new('lining_side')
        hg = judge.vertex_groups[P + 'Hand'].index; lg = judge.vertex_groups[P + 'LowerArm'].index
        sample = None
        for v in bm.verts:
            q = B.transposed() @ (JW @ v.co - h)
            if not (-.04 < q.y < .03 and q.x*q.x + q.z*q.z < .085**2): continue
            for l in v.link_loops:
                ix, iy = int(l[uv].uv.x*W), int(l[uv].uv.y*H)
                patch = px[max(0,iy-4):min(H,iy+5), max(0,ix-4):min(W,ix+5), :3]
                if patch.shape == (9,9,3) and np.max(patch) < .035:
                    sample = Vector(((ix+.5)/W, (iy+.5)/H)); break
            if sample is not None: break
        if sample is None: raise RuntimeError('No black sleeve patch for lining UVs')
        judge.data.calc_loop_triangles()
        coords = [B.transposed() @ (JW @ v.co - h) for v in judge.data.vertices]
        shell = BVHTree.FromPolygons(coords, [list(t.vertices) for t in judge.data.loop_triangles], all_triangles=True)
        hand = bpy.data.objects['MainSnow.' + side]
        ev = hand.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh(); me.calc_loop_triangles()
        skin = BVHTree.FromPolygons([B.transposed() @ (hand.matrix_world @ v.co - h) for v in me.vertices],
                                   [list(t.vertices) for t in me.loop_triangles], all_triangles=True)
        ev.to_mesh_clear()
        rows = [[], [], []]; faces = []
        for i in range(CUFF_SEGMENTS):
            angle = 2*math.pi*i/CUFF_SEGMENTS; radial = Vector((math.cos(angle),0,math.sin(angle)))
            centre = Vector((0,LINING_DEPTH,0)); start = centre + radial*.15
            inner, _, _, _ = skin.ray_cast(start,-radial,.15)
            outer, _, _, _ = shell.ray_cast(start,-radial,.15)
            if inner is None or outer is None: raise RuntimeError(f'Lining section missing: {side} {i}')
            inner += radial*.003
            outer -= radial*LINING_OVERLAP
            # The lining must stay outside the shirt even where the source fold is narrow.
            if (outer-centre).length < (inner-centre).length + .001: outer = inner + radial*.001
            for ring,f in enumerate((0,.5,1)):
                q = inner.lerp(outer,f); v = bm.verts.new(Jinv @ (h + B @ q)); rows[ring].append(v)
                v[tag] = 1 if side == 'R' else 2
                wh = wrist_weight(LINING_DEPTH,side)*(1-f)
                if wh > 1e-6: v[dl][hg] = wh
                v[dl][lg] = 1-wh
        for ring in range(2):
            for i in range(CUFF_SEGMENTS):
                j = (i+1)%CUFF_SEGMENTS
                f = bm.faces.new([rows[ring][i],rows[ring+1][i],rows[ring+1][j],rows[ring][j]])
                faces.append(f); f.smooth = True
                for l,(u,vv) in zip(f.loops,[(i/CUFF_SEGMENTS,ring/2),(i/CUFF_SEGMENTS,(ring+1)/2),
                                          ((i+1)/CUFF_SEGMENTS,(ring+1)/2),((i+1)/CUFF_SEGMENTS,ring/2)]):
                    l[uv].uv = sample + Vector(((u-.5)*8/W,(vv-.5)*8/H))
        bmesh.ops.recalc_face_normals(bm,faces=faces)
        bm.normal_update()
        for f in faces:
            normal = JW.to_3x3().inverted().transposed() @ f.normal
            if normal.dot(B.col[1]) < 0: f.normal_flip()
        bm.to_mesh(judge.data); bm.free()
        print('CUFF_LINING',side,len(faces),'faces, depth',LINING_DEPTH)

def fit_cuffs(judge, arm, px):
    # Radial projection onto the subdivided Snow skin; applied geometry, no runtime modifier.
    from mathutils.bvhtree import BVHTree
    from mathutils.geometry import barycentric_transform
    import numpy as np
    H, W = px.shape[:2]; JW = judge.matrix_world; Jinv = JW.inverted()
    for side in SIDES:
        P = SIDES[side]; bone = arm.data.bones[P + 'Hand']
        h = arm.matrix_world @ bone.head_local
        B = (arm.matrix_world @ bone.matrix_local).to_3x3().normalized(); d = B.col[1]
        old_d = (h - arm.matrix_world @ arm.data.bones[P + 'LowerArm'].head_local).normalized()
        hand = bpy.data.objects['MainSnow.' + side]
        ev = hand.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh()
        coords = [B.transposed() @ (hand.matrix_world @ v.co - h) for v in me.vertices]
        me.calc_loop_triangles(); triangles = [list(p.vertices) for p in me.loop_triangles]
        hand_group = hand.vertex_groups[P + 'Hand'].index
        weights = [next((g.weight for g in v.groups if g.group == hand_group), 0.0) for v in me.vertices]
        tree = BVHTree.FromPolygons(coords, triangles, all_triangles=True)
        ev.to_mesh_clear()
        bm = bmesh.new(); bm.from_mesh(judge.data); bm.normal_update()
        dl = bm.verts.layers.deform.active; uv = bm.loops.layers.uv.active
        tag = bm.verts.layers.int.get('cuff_side') or bm.verts.layers.int.new('cuff_side')
        edge_tag = bm.verts.layers.int.get('cuff_edge') or bm.verts.layers.int.new('cuff_edge')
        inner_tag = bm.verts.layers.int.get('cuff_inner') or bm.verts.layers.int.new('cuff_inner')
        hg = judge.vertex_groups[P + 'Hand'].index; lg = judge.vertex_groups[P + 'LowerArm'].index
        def light(v):
            cs = [px[min(H-1,max(0,int(l[uv].uv.y*H))), min(W-1,max(0,int(l[uv].uv.x*W))), :3] for l in v.link_loops]
            return max((min(rgb) for rgb in cs if max(rgb) - min(rgb) < CUFF_NEUTRAL), default=0)
        selected = []
        for v in bm.verts:
            q = JW @ v.co - h; old_t = q.dot(old_d)
            if not (CUFF_REPLACE_START < old_t < CUFF_SOURCE_END[side] + .005): continue
            if (q - old_d * old_t).length > .085 or light(v) < CUFF_LIGHT: continue
            selected.append((v, q.copy(), old_t))
        # The scanned band contains an inward return and torn, folded triangles. Resample only
        # that white band as two clean radial surfaces; retain every black vertex in place.
        white = {v for v, _, _ in selected}
        # A small existing white texture patch supplies nonzero-area UVs (no extra material/texture).
        sample = None
        for v in sorted(white, key=lambda v: v.index):
            for l in v.link_loops:
                u, vv = l[uv].uv; ix, iy = int(u*W), int(vv*H)
                patch = px[max(0,iy-4):min(H,iy+5), max(0,ix-4):min(W,ix+5), :3]
                if patch.shape == (9,9,3) and np.min(patch) > .5 and np.max(np.ptp(patch,axis=2)) < CUFF_NEUTRAL:
                    sample = Vector(((ix+.5)/W, (iy+.5)/H)); break
            if sample is not None: break
        if sample is None: raise RuntimeError('No white shirt texture patch for cuff UVs')
        # Include seam triangles touching the old white band, otherwise one-vertex shreds survive.
        old_faces = {f for v in white for f in v.link_faces}
        bmesh.ops.delete(bm, geom=list(old_faces), context='FACES_ONLY')
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        import math
        rings = [[], []]; new_faces = []
        def add_face(vs, coords):
            f = bm.faces.new(vs); new_faces.append(f); f.smooth = True
            for l, (u, v) in zip(f.loops, coords): l[uv].uv = sample + Vector(((u-.5)*8/W, (v-.5)*8/H))
            return f
        for outer in range(2):
            for ring in range(CUFF_RINGS):
                t = CUFF_END[side] - CUFF_BAND * (1 - ring / (CUFF_RINGS - 1))
                row = []; rings[outer].append(row)
                for i in range(CUFF_SEGMENTS):
                    angle = 2 * math.pi * i / CUFF_SEGMENTS
                    radial = Vector((math.cos(angle), 0, math.sin(angle)))
                    origin = Vector((0, t, 0))
                    hit, normal, face, dist = tree.ray_cast(origin + radial * .15, -radial, .15)
                    if hit is None: raise RuntimeError(f'No Snow wrist surface: {side} {t}')
                    clearance = CUFF_CLEARANCE + CUFF_THICKNESS * outer
                    lo, hi = 0.0, .010
                    for _ in range(16):
                        mid = (lo + hi) * .5; target = hit + radial * mid
                        _, _, _, distance = tree.find_nearest(target)
                        if distance < clearance: lo = mid
                        else: hi = mid
                    target = hit + radial * ((lo + hi) * .5)
                    v = bm.verts.new(Jinv @ (h + B @ target)); row.append(v)
                    v[tag] = 1 if side == 'R' else 2
                    v[edge_tag] = int(ring == CUFF_RINGS - 1); v[inner_tag] = int(not outer)
                    tri = triangles[face]
                    wh = barycentric_transform(hit, *(coords[j] for j in tri), *(Vector((weights[j], 0, 0)) for j in tri)).x
                    if wh > 1e-6: v[dl][hg] = wh
                    v[dl][lg] = 1 - wh
            for ring in range(CUFF_RINGS - 1):
                for i in range(CUFF_SEGMENTS):
                    j = (i + 1) % CUFF_SEGMENTS
                    vs = [rings[outer][ring][i], rings[outer][ring][j], rings[outer][ring+1][j], rings[outer][ring+1][i]]
                    coords_uv = [(i/CUFF_SEGMENTS, ring/(CUFF_RINGS-1)), ((i+1)/CUFF_SEGMENTS, ring/(CUFF_RINGS-1)),
                                 ((i+1)/CUFF_SEGMENTS, (ring+1)/(CUFF_RINGS-1)), (i/CUFF_SEGMENTS, (ring+1)/(CUFF_RINGS-1))]
                    if not outer: vs.reverse(); coords_uv.reverse()
                    add_face(vs, coords_uv)
        for i in range(CUFF_SEGMENTS):
            j = (i + 1) % CUFF_SEGMENTS
            add_face([rings[0][-1][i], rings[1][-1][i], rings[1][-1][j], rings[0][-1][j]],
                 [(i/CUFF_SEGMENTS,0),(i/CUFF_SEGMENTS,1),((i+1)/CUFF_SEGMENTS,1),((i+1)/CUFF_SEGMENTS,0)])
        bmesh.ops.recalc_face_normals(bm, faces=new_faces)
        bm.to_mesh(judge.data); bm.free()
        print('CUFF_FIT', side, len(new_faces), 'faces, end', CUFF_END[side], 'inner clearance', CUFF_CLEARANCE)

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

    # 2. remove the judge's hands: only SKIN vertices (texture colour), so the white cuff and the sleeve stay intact
    import numpy as np
    img = bpy.data.images.load(str(ROOT / 'art/characters/juge-v3/meshy/multi/texture_base_color.png'))
    W, H = img.size; px = np.empty(W * H * 4, np.float32); img.pixels.foreach_get(px); px = px.reshape(H, W, 4)
    def is_skin(rgb):
        r, g, b = rgb
        return r > 0.25 and (r - b) > 0.08 and r > g          # linear values: warm skin; cuff (grey-white) and sleeve (black) excluded
    for side in SIDES:
        P = SIDES[side]
        hand_groups = {g.index for g in judge.vertex_groups if g.name == P + 'Hand' or (g.name.startswith(P) and any(f in g.name for f in ('Thumb', 'Index', 'Middle', 'Ring', 'Little')))}
        bm = bmesh.new(); bm.from_mesh(judge.data)
        dl = bm.verts.layers.deform.active; uvl = bm.loops.layers.uv.active
        def colour(v):
            cs = [px[min(H - 1, max(0, int(l[uvl].uv[1] * H))), min(W - 1, max(0, int(l[uvl].uv[0] * W))), :3] for l in v.link_loops]
            return np.mean(cs, axis=0) if cs else np.zeros(3)
        kill = [v for v in bm.verts if sum(w for g, w in v[dl].items() if g in hand_groups) > 0.3 and is_skin(colour(v))]
        bmesh.ops.delete(bm, geom=kill, context='VERTS')
        bm.to_mesh(judge.data); bm.free()
        print('judge', P, 'hand vertices removed', len(kill))

    # 2b. clean cuff edge: planar cut across the wrist (the shreds left by the skin removal go), then a thin inward rim
    JW = judge.matrix_world; Jinv = JW.inverted(); Nmat = Jinv.to_3x3().inverted().transposed()
    for side in SIDES:
        P = SIDES[side]
        h = arm.matrix_world @ arm.data.bones[P + 'Hand'].head_local
        d = (h - arm.matrix_world @ arm.data.bones[P + 'LowerArm'].head_local).normalized()
        bm = bmesh.new(); bm.from_mesh(judge.data)
        def near(v):
            q = JW @ v.co - h; t = q.dot(d)
            return -0.05 < t < 0.10 and (q - d * t).length < 0.08
        geom = [f for f in bm.faces if all(near(v) for v in f.verts)]
        geom = list({e for f in geom for e in f.edges}) + list({v for f in geom for v in f.verts}) + geom
        res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=Jinv @ (h + d * CUFF_SOURCE_END[side]),
                                     plane_no=(Nmat @ d).normalized(), clear_outer=True)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        cut = [e for e in res['geom_cut'] if isinstance(e, bmesh.types.BMEdge) and e.is_valid and e.is_boundary]
        ext = bmesh.ops.extrude_edge_only(bm, edges=cut) if CUFF_RIM else {'geom': []}
        for v in [g for g in ext['geom'] if isinstance(g, bmesh.types.BMVert)]:
            p = JW @ v.co; q = p - h; t = q.dot(d); radial = (q - d * t)
            p = p - radial.normalized() * CUFF_RIM - d * CUFF_RIM
            v.co = Jinv @ p
        bmesh.ops.recalc_face_normals(bm, faces=[g for g in ext['geom'] if isinstance(g, bmesh.types.BMFace)])
        bm.to_mesh(judge.data); bm.free()
        print('judge', P, 'cuff cut edges', len(cut))
        # the sleeve and the shirt cuff stay on the forearm (their Hand weights go to LowerArm)
        hg = judge.vertex_groups[P + 'Hand']; lg = judge.vertex_groups[P + 'LowerArm']; moved = 0
        for v in judge.data.vertices:
            wh = next((ge.weight for ge in v.groups if ge.group == hg.index), 0.0)
            if wh <= 0: continue
            q = JW @ v.co - h; t = q.dot(d)
            if not (-0.20 < t < 0.10 and (q - d * t).length < 0.10): continue
            wl = next((ge.weight for ge in v.groups if ge.group == lg.index), 0.0)
            hg.remove([v.index]); lg.add([v.index], wl + wh, 'REPLACE'); moved += 1
        print('judge', P, 'sleeve weights moved to forearm', moved)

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
        # inside the sleeve the skin follows the forearm; it bends with the hand only past the cuff edge
        # (otherwise the hidden overlap swings through the sleeve when the wrist bends)
        P = SIDES[side]
        hg = body.vertex_groups.get(P + 'Hand'); lg = body.vertex_groups.get(P + 'LowerArm') or body.vertex_groups.new(name=P + 'LowerArm')
        moved = 0
        for v in body.data.vertices:
            h = arm.matrix_world @ arm.data.bones[P + 'Hand'].head_local
            d = (arm.matrix_world @ arm.data.bones[P + 'Hand'].matrix_local).to_3x3().normalized().col[1]
            t = (Msim @ BW @ v.co - h).dot(d)
            if t >= WRIST_BLEND[1]: continue
            # Same Hand-axis gradient as the shirt: a radial offset keeps its clearance when bent.
            f = wrist_weight(t, side)
            for gi in [ge.group for ge in v.groups]: body.vertex_groups[gi].remove([v.index])
            if f > 1e-6: hg.add([v.index], f, 'REPLACE')
            lg.add([v.index], 1 - f, 'REPLACE'); moved += 1
        print('snow hand', side, 'wrist weights moved to forearm', moved)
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
        limit_weights(body)
        limit_subdivision_weights(body)
    bpy.context.view_layer.update()
    fit_cuffs(judge, arm, px)
    clear_sleeve_intersections(judge, arm, px)
    smooth_sleeve_rims(judge, arm)
    add_cuff_lining(judge, arm, px)
    limit_weights(judge)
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
