"""Export the v3 judge with Snow's grafted hands to Unity (3D.1). Based on ../export_d124.py (glasses, card sockets).
Blender 5.3 -b --factory-startup --python-exit-code 1 --python export_greffe.py
"""
import bpy, sys, json, shutil
import numpy as np
from pathlib import Path
from mathutils import Matrix, Quaternion
HERE = Path(__file__).resolve().parent
JV3 = HERE.parent
ROOT = HERE.parents[3]
DEST = ROOT / 'unity/Assets/Dubito/Art/Characters/Juge'

bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rig.name = 'RIG_Juge'
rig.animation_data_clear()
for pb in rig.pose.bones: pb.matrix_basis = Matrix.Identity(4)
judge = bpy.data.objects['Juge']; judge.name = 'CHR_Juge'
hands = [bpy.data.objects['MainSnow.R'], bpy.data.objects['MainSnow.L']]

# 1. hands: apply the subdivision (before the armature modifier) - Unity receives the subdivided mesh
for h in hands:
    bpy.context.view_layer.objects.active = h
    for o in bpy.context.view_layer.objects: o.select_set(o == h)
    sub = next(m for m in h.modifiers if m.type == 'SUBSURF')
    bpy.ops.object.modifier_apply(modifier=sub.name)
    h.data.uv_layers.active = h.data.uv_layers['UV_Jeu']
    for name in [u.name for u in h.data.uv_layers if u.name != 'UV_Jeu']:
        h.data.uv_layers.remove(h.data.uv_layers[name])

# 2. apply object transforms (as export_d124) : meshes and rig in world space, identity matrices
rw = rig.matrix_world.copy()
for m in [judge] + hands:
    mw = m.matrix_world.copy(); m.parent = None; m.data.transform(mw); m.matrix_world = Matrix.Identity(4)
rig.data.transform(rw); rig.matrix_world = Matrix.Identity(4)
for m in [judge] + hands:
    m.parent = rig; m.matrix_parent_inverse = Matrix.Identity(4)
    arm_mod = next(md for md in m.modifiers if md.type == 'ARMATURE'); arm_mod.object = rig

# 3. dark glasses painted in the judge texture (same mask as export_d124.py)
im = bpy.data.images.load(str(JV3 / 'meshy/multi/texture_base_color.png'))
w, h = im.size
pixels = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(pixels); pixels = pixels.reshape(h, w, 4)
dark = np.array([42, 36, 32], np.float32) / 255
dark = np.where(dark <= .04045, dark / 12.92, ((dark + .055) / 1.055) ** 2.4)
me = judge.data; me.calc_loop_triangles(); uv = me.uv_layers.active.data
painted = 0
for t in me.loop_triangles:
    xyz = np.array([me.vertices[i].co[:] for i in t.vertices])
    if xyz[:, 2].max() < 1.49 or xyz[:, 2].min() > 1.59 or xyz[:, 1].min() > -.105: continue
    coords = np.array([uv[i].uv[:] for i in t.loops]) * [w, h] - .5
    lo = np.maximum(np.floor(coords.min(axis=0)).astype(int), 0); hi = np.minimum(np.ceil(coords.max(axis=0)).astype(int), [w - 1, h - 1])
    if np.any(hi < lo): continue
    xx, yy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1))
    a, b, c = coords; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(den) < 1e-8: continue
    u = ((b[1] - c[1]) * (xx - c[0]) + (c[0] - b[0]) * (yy - c[1])) / den
    v = ((c[1] - a[1]) * (xx - c[0]) + (a[0] - c[0]) * (yy - c[1])) / den
    inside = (u >= -.02) & (v >= -.02) & (u + v <= 1.02)
    pos = u[..., None] * xyz[0] + v[..., None] * xyz[1] + (1 - u - v)[..., None] * xyz[2]
    x, y, z = pos[..., 0], pos[..., 1], pos[..., 2]
    r = np.sqrt(((np.abs(x) - .061) / .043) ** 2 + ((z - 1.541) / .041) ** 2)
    rim = (np.abs(r - 1) < .115) & (y < -.174) & (z > 1.497) & (z < 1.587)
    bridge = (np.abs(x) < .022) & (np.abs(z - (1.565 - np.abs(x) * .25)) < .004) & (y < -.196) & (y > -.218)
    temple = (np.abs(x) > .096) & (np.abs(x) < .119) & (z > 1.548) & (z < 1.563) & (y < -.110)
    mask = inside & (rim | bridge | temple)
    region = pixels[lo[1]:hi[1] + 1, lo[0]:hi[0] + 1, :3]; region[mask] = dark; painted += int(mask.sum())
# 3b. jacket in its own material M_Veste (3D.5, D-103): dark faces of the torso and arms (shoes are below 0.2 m,
# glasses above 1.49 m, hands are separate objects). Their texels become light grey, shading kept, so that
# Unity can tint the jacket per seat with _BaseColor.
lin = pixels[..., :3]
nf = len(me.polygons); nl = len(me.loops)
loop_uv = np.empty(nl * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', loop_uv); loop_uv = loop_uv.reshape(nl, 2)
loop_vert = np.empty(nl, np.int32); me.loops.foreach_get('vertex_index', loop_vert)
loop_start = np.empty(nf, np.int32); me.polygons.foreach_get('loop_start', loop_start)
loop_total = np.empty(nf, np.int32); me.polygons.foreach_get('loop_total', loop_total)
centers = np.empty(nf * 3, np.float32); me.polygons.foreach_get('center', centers); centers = centers.reshape(nf, 3)
lx = np.clip((loop_uv[:, 0] * w).astype(int), 0, w - 1); ly = np.clip((loop_uv[:, 1] * h).astype(int), 0, h - 1)
loop_lum = lin[ly, lx].mean(1)
face_of_loop = np.repeat(np.arange(nf), loop_total)
face_lum = np.bincount(face_of_loop, loop_lum, nf) / loop_total
jacket = (face_lum < .035) & (centers[:, 2] > .6) & (centers[:, 2] < 1.45)
nv = len(me.vertices)
for _ in range(2):  # majority vote through shared vertices: no speckles at the jacket border
    vs = np.bincount(loop_vert, jacket[face_of_loop].astype(float), nv) / np.maximum(np.bincount(loop_vert, None, nv), 1)
    jacket = ((np.bincount(face_of_loop, vs[loop_vert], nf) / loop_total) > .5) & (centers[:, 2] > .6) & (centers[:, 2] < 1.45)
veste = me.materials[0].copy(); veste.name = 'M_Veste'; me.materials.append(veste)
mat_index = np.zeros(nf, np.int32); mat_index[jacket] = 1; me.polygons.foreach_set('material_index', mat_index)
lightened = 0
for t in me.loop_triangles:
    if not jacket[t.polygon_index]: continue
    coords = np.array([uv[i].uv[:] for i in t.loops]) * [w, h] - .5
    lo = np.maximum(np.floor(coords.min(axis=0)).astype(int), 0); hi = np.minimum(np.ceil(coords.max(axis=0)).astype(int), [w - 1, h - 1])
    if np.any(hi < lo): continue
    xx, yy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1))
    a, b, c = coords; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(den) < 1e-8: continue
    u = ((b[1] - c[1]) * (xx - c[0]) + (c[0] - b[0]) * (yy - c[1])) / den
    v = ((c[1] - a[1]) * (xx - c[0]) + (a[0] - c[0]) * (yy - c[1])) / den
    region = pixels[lo[1]:hi[1] + 1, lo[0]:hi[0] + 1, :3]
    lum = region.mean(axis=2)
    mask = (u >= -.05) & (v >= -.05) & (u + v <= 1.05) & (lum < .08)
    region[mask] = np.clip(.6 + (lum[mask] - .012) * 6, .4, .85)[:, None]; lightened += int(mask.sum())
print('JACKET faces', int(jacket.sum()), 'texels', lightened)

(JV3 / 'textures').mkdir(exist_ok=True)
im.pixels.foreach_set(pixels.ravel()); im.filepath_raw = str(JV3 / 'textures/T_Juge_BaseColor.png'); im.file_format = 'PNG'; im.save()
mat = me.materials[0]; mat.name = 'M_Juge'
for hnd, side in zip(hands, 'RL'):
    hnd.data.materials[0].name = f'M_MainSnow_{side}'

# 4. card sockets under RightHand (values calibrated by Codex for D-124; to re-check with the new fingers)
bpy.context.view_layer.objects.active = rig
for o in bpy.context.view_layer.objects: o.select_set(o == rig)
bpy.ops.object.mode_set(mode='EDIT')
hand = rig.data.edit_bones['RightHand']; hm = hand.matrix.copy()
for name, q in {'CardSocketBas': (.05523, .96436, -.00602, .25870), 'CardSocketLeve': (-.13210, -.20549, .68134, .69000)}.items():
    x, y, z, wq = q
    local = Quaternion((wq, -x, -y, z)).normalized().to_matrix().to_4x4()
    local.translation = (-.07251, .10235, .00540)
    b = rig.data.edit_bones.new(name); b.head = (0, 0, 0); b.tail = (0, .03, 0); b.matrix = hm @ local; b.parent = hand; b.use_deform = True
bpy.ops.object.mode_set(mode='OBJECT')

bpy.context.scene.unit_settings.system = 'METRIC'; bpy.context.scene.unit_settings.scale_length = 1
bpy.context.view_layer.update()
stats = {'judge_triangles': sum(len(p.vertices) - 2 for p in me.polygons), 'hand_triangles': [sum(len(p.vertices) - 2 for p in hh.data.polygons) for hh in hands],
         'bones': len(rig.data.bones), 'painted_texels': painted,
         'jacket_faces': int(jacket.sum()), 'jacket_texels': lightened,
         'max_influences': max(max(len(v.groups) for v in o.data.vertices) for o in [judge] + hands)}
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'juge-v3-greffe-export.blend'))
for o in bpy.context.scene.objects: o.select_set(o in [rig, judge] + hands)
bpy.ops.export_scene.fbx(filepath=str(DEST / 'CHR_Juge.fbx'), use_selection=True, object_types={'MESH', 'ARMATURE'}, global_scale=1,
                         apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', bake_space_transform=False,
                         use_mesh_modifiers=False, mesh_smooth_type='FACE', use_triangles=True, add_leaf_bones=False,
                         use_armature_deform_only=False, bake_anim=False, path_mode='STRIP')
for f in ['T_Juge_BaseColor.png', 'T_Juge_Normal.png', 'T_Juge_MetallicSmoothness.png']:
    shutil.copyfile(JV3 / 'textures' / f, DEST / f)
for side in 'RL':
    shutil.copyfile(HERE / 'textures' / f'T_MainSnow_{side}_BC.png', DEST / f'T_MainSnow_{side}_BC.png')
(HERE / 'export.json').write_text(json.dumps(stats, indent=2))
print('EXPORT', json.dumps(stats))
