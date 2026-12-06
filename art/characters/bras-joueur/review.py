"""Build the Blender review set and render its camera and pose inspection views.

Blender 5.3: blender -b bras-joueur.blend --python-exit-code 1 -P review.py
"""
import math
from pathlib import Path
import sys
sys.dont_write_bytecode = True

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpy
from mathutils import Matrix, Vector

from build import CARD_H, CARD_T, CARD_W, EYE, HERE, PLAY, card_matrix, material


def look(obj, direction):
    obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


def link_review(obj, collection):
    for previous in list(obj.users_collection):
        previous.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def camera(collection, name):
    obj = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    collection.objects.link(obj)
    obj.data.clip_start = .005
    return obj


def area(collection, name, location, target, power, size, color):
    light = bpy.data.lights.new(name, 'AREA')
    light.energy, light.size, light.color = power, size, color
    obj = bpy.data.objects.new(name, light)
    collection.objects.link(obj)
    obj.location = location
    look(obj, Vector(target) - obj.location)
    return obj


def rounded_card_mesh(paper, back):
    radius = .0032
    contour = []
    for corner, (x, z) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(7):
            a = math.radians(90 * corner + 15 * j)
            contour.append((x * (CARD_W/2 - radius) + radius*math.cos(a),
                            z * (CARD_H/2 - radius) + radius*math.sin(a)))
    n = len(contour)
    points = [(x, y, z) for y in (-CARD_T/2, CARD_T/2) for x, z in contour]
    faces = [tuple(range(n)), tuple(reversed(range(n, 2*n)))]
    faces += [(i, n+i, n+(i+1)%n, (i+1)%n) for i in range(n)]
    mesh = bpy.data.meshes.new('Carte_63x88_mm')
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(paper)
    mesh.materials.append(back)
    mesh.polygons[0].material_index = 1
    return mesh


def label(cards, parent, ink, string, size, x, z, invert=False):
    data = bpy.data.curves.new('Indice ' + string, 'FONT')
    data.body = string
    data.size = size
    data.align_x = 'CENTER'
    data.align_y = 'CENTER'
    data.materials.append(ink)
    ob = bpy.data.objects.new(data.name, data)
    cards.objects.link(ob)
    ob.parent = parent
    face = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0))).to_4x4()
    if invert:
        face @= Matrix.Rotation(math.pi, 4, 'Z')
    face.translation = (x, CARD_T/2 + .000006, z)
    ob.matrix_basis = face
    return ob


def pip(cards, parent, ink, suit, x, z, size):
    if suit == 0:
        contour = [(0, 1), (-.75, .24), (0, -1), (.75, .24)]
    elif suit == 1:
        contour = [
            (16*math.sin(t)**3/17, (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17)
            for t in (math.tau*i/28 for i in range(28))]
    elif suit == 2:
        contour = [(0, 1), (-.75, .12), (-.68, -.42), (-.28, -.57), (-.12, -.37),
                   (-.29, -.95), (.29, -.95), (.12, -.37), (.28, -.57), (.68, -.42), (.75, .12)]
    else:
        contour = [(0, .98), (-.44, .75), (-.50, .40), (-.26, .18), (-.7, .20), (-.94, -.16),
                   (-.76, -.57), (-.36, -.62), (-.10, -.39), (-.27, -.95), (.27, -.95),
                   (.10, -.39), (.36, -.62), (.76, -.57), (.94, -.16), (.7, .20),
                   (.26, .18), (.50, .40), (.44, .75)]
    mesh = bpy.data.meshes.new('Embleme')
    mesh.from_pydata([(x + size*u, CARD_T/2 + .000008, z + size*v) for u, v in contour],
                     [], [list(range(len(contour)))])
    mesh.materials.append(ink)
    ob = bpy.data.objects.new('Embleme', mesh)
    cards.objects.link(ob)
    ob.parent = parent


def make_scene(sc, sock):
    col = bpy.data.collections.new('Scene de revue | hors FBX')
    sc.collection.children.link(col)
    cards = bpy.data.collections.new('Eventail de revue | 13 cartes')
    col.children.link(cards)
    paper, _ = material('MAT_Revue_Ivoire', (.86, .79, .65), .70)
    red, _ = material('MAT_Revue_Encre_Rouge', (.27, .012, .028), .83)
    black, _ = material('MAT_Revue_Encre_Noire', (.021, .016, .014), .83)
    back, _ = material('MAT_Revue_Dos', (.20, .026, .035), .70)
    mesh = rounded_card_mesh(paper, back)
    for i, rank in enumerate(('A','2','3','4','5','6','7','8','9','10','J','Q','K')):
        ob = bpy.data.objects.new(f'Carte_{i+1:02d}_{rank}', mesh)
        cards.objects.link(ob)
        ob.parent = sock
        ob.matrix_basis = card_matrix(i)
        suit = (0, 3, 1, 2)[i % 4]
        ink = red if suit in (0, 1) else black
        x, z = CARD_W/2 - .0058, CARD_H/2 - .0088
        type_size = .0077 if rank == '10' else .0098
        label(cards, ob, ink, rank, type_size, x, z)
        pip(cards, ob, ink, suit, x, z - .009, .0030)
        label(cards, ob, ink, rank, type_size, -x, -z, True)
        pip(cards, ob, ink, suit, -x, -z + .009, .0030)
        pip(cards, ob, ink, suit, 0, 0, .0107)

    wood, p = material('MAT_Revue_Noyer', (.13, .051, .022), .46)
    tree = wood.node_tree
    tex = tree.nodes.new('ShaderNodeTexNoise')
    tex.inputs['Scale'].default_value = 5.7
    tex.inputs['Detail'].default_value = 4
    coords = tree.nodes.new('ShaderNodeTexCoord')
    stretch = tree.nodes.new('ShaderNodeVectorMath')
    stretch.operation = 'MULTIPLY'
    stretch.inputs[1].default_value = (1.3, 28, 4)
    tree.links.new(coords.outputs['Generated'], stretch.inputs[0])
    tree.links.new(stretch.outputs[0], tex.inputs['Vector'])
    ramp = tree.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .13
    ramp.color_ramp.elements[0].color = (.066, .025, .013, 1)
    ramp.color_ramp.elements[1].position = .87
    ramp.color_ramp.elements[1].color = (.23, .102, .042, 1)
    tree.links.new(tex.outputs['Fac'], ramp.inputs[0])
    tree.links.new(ramp.outputs[0], p.inputs['Base Color'])
    bpy.ops.mesh.primitive_cylinder_add(vertices=192, radius=.8, depth=.052, location=(0, -1.05, .724))
    table = link_review(bpy.context.object, col)
    table.name = 'Table | 1.60 m / 0.75 m'
    table.data.materials.append(wood)
    bevel = table.modifiers.new('Bord arrondi', 'BEVEL')
    bevel.width, bevel.segments = .006, 4
    table.modifiers.new('Normales du plateau', 'WEIGHTED_NORMAL')

    floor_mat, _ = material('MAT_Revue_Sol', (.017, .024, .031), .86)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, .00))
    floor = link_review(bpy.context.object, col)
    floor.name = 'Sol de revue'
    floor.data.materials.append(floor_mat)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -2.35, 1.15))
    wall = link_review(bpy.context.object, col)
    wall.name = 'Fond de revue'
    wall.dimensions = (9, .18, 2.3)
    wall.data.materials.append(floor_mat)

    area(col, 'Key | warm overhead', (-.28, -.63, 1.74), (0, -.40, .79), 105, .52, (1, .77, .57))
    area(col, 'Fill | soft', (.38, .08, 1.39), (0, -.42, .84), 28, .58, (.71, .82, 1))
    area(col, 'Rim | warm', (.51, -.91, 1.29), (0, -.37, .82), 33, .45, (1, .84, .70))
    view = camera(col, 'Oeil_joueur')
    view.location = EYE
    view.data.sensor_fit = 'VERTICAL'
    view.data.lens = view.data.sensor_height / (2 * math.tan(math.radians(30)))
    look(view, Vector((0, -math.cos(math.radians(25)), -math.sin(math.radians(25)))))
    sc.camera = view
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'GPU'
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.view_settings.exposure = -1.50
    sc.world = bpy.data.worlds.new('Studio | ambient')
    sc.world.use_nodes = True
    bg = next(node for node in sc.world.node_tree.nodes if node.type == 'BACKGROUND')
    bg.inputs[0].default_value = (.31, .37, .51, 1)
    bg.inputs[1].default_value = .25
    return table, cards


def select_gpu(sc):
    sc.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = backend
            prefs.refresh_devices()
        except (TypeError, RuntimeError):
            continue
        selected = [d for d in prefs.devices if d.type == backend and 'NVIDIA' in d.name.upper()]
        if selected:
            for d in prefs.devices:
                d.use = d in selected
            print('RENDER GPU', backend, [d.name for d in selected], flush=True)
            sc.cycles.device = 'GPU'
            return
    sc.render.engine = 'BLENDER_EEVEE'
    print('RENDER GPU EEVEE', flush=True)


def render_camera(sc, path, width, height, samples):
    if sc.render.engine == 'CYCLES':
        select_gpu(sc)
        sc.cycles.samples = samples
    sc.render.resolution_x, sc.render.resolution_y = width, height
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def use_pose(rig, name):
    action = bpy.data.actions[name]
    rig.animation_data.action = action
    rig.animation_data.action_slot = action.slots[0]
    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()


def wire_material():
    mat = bpy.data.materials.new('QA | filaire')
    tree = mat.node_tree
    tree.nodes.clear()
    edge = tree.nodes.new('ShaderNodeWireframe')
    edge.use_pixel_size = True
    edge.inputs['Size'].default_value = .82
    colors = tree.nodes.new('ShaderNodeMixRGB')
    colors.inputs[1].default_value = (.025, .049, .072, 1)
    colors.inputs[2].default_value = (.45, .68, .84, 1)
    emit = tree.nodes.new('ShaderNodeEmission')
    out = tree.nodes.new('ShaderNodeOutputMaterial')
    tree.links.new(edge.outputs['Fac'], colors.inputs[0])
    tree.links.new(colors.outputs[0], emit.inputs[0])
    tree.links.new(emit.outputs[0], out.inputs['Surface'])
    return mat


def render_review():
    sc = bpy.context.scene
    out = HERE / 'renders'
    actors = {s: bpy.data.objects['RIG_Bras_' + s] for s in ('Left', 'Right')}
    use_pose(actors['Right'], PLAY[2])
    render_camera(sc, out/'vue-joueur.png', 1920, 1080, 56)
    review = bpy.data.collections['Scene de revue | hors FBX']
    view = camera(review, 'QA_Macro')
    fill = area(review, 'QA | follow camera', (0, 0, 0), (0, -1, 0), 9, .45, (1, .95, .88))
    wire = wire_material()
    sc.camera = view
    view.data.type = 'ORTHO'
    cards = bpy.data.collections['Eventail de revue | 13 cartes']
    cards.hide_render = True
    bpy.data.objects['Table | 1.60 m / 0.75 m'].hide_render = True
    for name in PLAY:
        side = 'Left' if name == PLAY[0] else 'Right'
        rig = actors[side]
        use_pose(rig, name)
        for obj in bpy.data.collections['Bras joueur | export'].objects:
            if obj.type == 'MESH':
                obj.hide_render = not obj.name.endswith(side)
        pb = rig.pose.bones
        wrist = pb[side + 'Hand'].head
        across = pb[side + 'IndexProximal'].head - pb[side + 'LittleProximal'].head
        length = pb[side + 'MiddleProximal'].head - wrist
        dorsal = across.cross(length).normalized() * (1 if side == 'Left' else -1)
        center = wrist + length.normalized() * ({PLAY[0]: .037, PLAY[2]: .057}.get(name, .071))
        view.data.ortho_scale = {PLAY[0]: .248, PLAY[2]: .286}.get(name, .313)
        for label, direction in [('dos', dorsal), ('paume', -dorsal), ('profil', across.normalized())]:
            view.location = center + direction * .55
            z = direction.normalized()
            x = length.cross(z).normalized()
            view.rotation_euler = Matrix((x, z.cross(x), z)).transposed().to_euler()
            fill.location = view.location + Vector((.1, 0, .13))
            look(fill, center - fill.location)
            render_camera(sc, out/f'_{name}-{label}.png', 480, 390, 24)
        # Use the same geometry and evaluated pose as the material views.
        facing = (.77 * dorsal + .63 * across.normalized()).normalized()
        view.location = center + facing * .55
        side_axis = length.cross(facing).normalized()
        view.rotation_euler = Matrix((side_axis, facing.cross(side_axis), facing)).transposed().to_euler()
        sc.view_layers[0].material_override = wire
        for ob in (bpy.data.objects['Sol de revue'], bpy.data.objects['Fond de revue']):
            ob.hide_render = True
        render_camera(sc, out/f'_{name}-fil.png', 480, 390, 20)
        sc.view_layers[0].material_override = None
        for ob in (bpy.data.objects['Sol de revue'], bpy.data.objects['Fond de revue']):
            ob.hide_render = False


if __name__ == '__main__':
    render_review()





