"""Snow right hand: Blender-native deformation vs what Unity can reproduce (D-124 follow-up).

Variants, same pose and camera:
  complet    : native rig (B-Bones, Preserve Volume, CorrectiveSmooth, FingerBend shape keys, subdivision after skinning)
  rigide     : Unity-like linear skinning on rigid bones (B-Bone segments = 1, no Preserve Volume, no CorrectiveSmooth,
               FingerBend keys muted, subdivision level 1 moved BEFORE the armature = mesh exported subdivided)
  correctifs : rigide + FingerBend correctives still driven by the finger angles (reproducible in Unity by a script)
Blender 5.3 -b --python unity_proxy_test.py -- <poing|index>   (EEVEE GPU)
"""
import bpy, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
pose = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.open_mainfile(filepath=str(OUT / f'snow-pose-{pose}.blend'))
sc = bpy.context.scene
r = bpy.data.objects['RIG-Snow']; body = bpy.data.objects['GEO-snow-body']
cam = sc.camera
sc.render.resolution_x = sc.render.resolution_y = 600
sc.view_layers[0].material_override = bpy.data.materials.get('TEST-Neutre')
from mathutils import Vector, Matrix
lights = [(o, None) for o in bpy.data.objects if o.name.startswith('TEST-') and o.type == 'LIGHT']
offsets0 = {'TEST-Principal': Vector((.18, -.22, .35)), 'TEST-Remplissage': Vector((-.12, .2, .12)), 'TEST-Paume': Vector((.02, -.05, -.3))}

def view(angle):
    sign = -1  # right hand
    center = Vector((.775 * sign, -.005, 1.302))
    offs = {'dessus': Vector((0, .13, 1)), 'dessous': Vector((0, -.13, -1)), 'profil': Vector((0, -1, .10))}
    z = offs[angle].normalized(); up = Vector((sign, 0, 0)); right = up.cross(z).normalized(); up = z.cross(right).normalized()
    cam.matrix_world = Matrix(((right.x, up.x, z.x, 0), (right.y, up.y, z.y, 0), (right.z, up.z, z.z, 0), (0, 0, 0, 1)))
    cam.location = center + z * .55; cam.data.ortho_scale = .265
    for ob, _ in lights:
        off = offsets0.get(ob.name)
        if off is None: continue
        off = Vector((off.x * sign, off.y, off.z)); ob.location = center + off; ob.rotation_euler = (-off).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.view_layer.update()

hand_bones = [b for b in r.data.bones if b.use_deform and b.name.endswith('.R') and ('Finger' in b.name or 'Wrist' in b.name or 'Hand' in b.name)]
segs = {b.name: b.bbone_segments for b in hand_bones}
arm = next(m for m in body.modifiers if m.type == 'ARMATURE')
smooth = [m for m in body.modifiers if m.type == 'CORRECTIVE_SMOOTH']
sub = next((m for m in body.modifiers if m.type == 'SUBSURF'), None)
keys = [k for k in body.data.shape_keys.key_blocks if k.name.startswith('FingerBend')] if body.data.shape_keys else []

def variant(name):
    rigid = name != 'complet'
    for b in hand_bones: b.bbone_segments = 1 if rigid else segs[b.name]
    arm.use_deform_preserve_volume = not rigid
    for m in smooth: m.show_render = m.show_viewport = not rigid
    for k in keys: k.mute = (name == 'rigide')
    if sub:
        sub.levels = sub.render_levels = 1 if rigid else 2
        idx = list(body.modifiers).index(sub)
        target = 0 if rigid else len(body.modifiers) - 1
        if idx != target:
            with bpy.context.temp_override(object=body):
                bpy.ops.object.modifier_move_to_index(modifier=sub.name, index=target)
    bpy.context.view_layer.update()

for v in ['complet', 'rigide', 'correctifs']:
    variant(v)
    for angle in ['dessus', 'dessous', 'profil']:
        view(angle)
        sc.render.filepath = str(OUT / 'unity-proxy' / f'{pose}-{v}-{angle}.png')
        bpy.ops.render.render(write_still=True)
print('done', pose, 'keys', len(keys), 'bones', len(hand_bones), 'smooth', len(smooth))
