"""Bake the grafted hands' skin: judge's tone + Snow's skin detail (nails, creases), on a clean 0-1 UV (one texture per hand).

colour = judge_tone * (luminance(Snow diffuse) / mean Snow luminance)   (linear)
Blender 5.3 -b --python bake_skin.py     (uses greffe.blend, writes textures/T_MainSnow_<side>_BC.png, saves greffe.blend)
"""
import bpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SNOW_TEX = ROOT / 'art/characters/donneurs/snow/textures'
TONE = (0.617, 0.413, 0.337)     # sRGB (206,171,156) measured on the judge's texture, in linear
SNOW_MEAN_LUM = 0.106            # mean linear luminance of Snow's hand tiles 1002/1003
RES = 2048
sys.path.insert(0, str(ROOT / '.agents/skills/blender-texture-baking/scripts'))
sys.path.insert(0, str(ROOT / '.agents/skills/blender-core/scripts'))
import bake_maps

bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
snow = bpy.data.images.load(str(SNOW_TEX / 'skin_diffuse.1001.png'))
snow.source = 'TILED'
for t in (1002, 1003):
    if not snow.tiles.get(t): snow.tiles.new(tile_number=t)
snow.reload()
out = HERE / 'textures'; out.mkdir(exist_ok=True)

for side in ('R', 'L'):
    ob = bpy.data.objects[f'MainSnow.{side}']
    me = ob.data
    if 'UV_Jeu' not in me.uv_layers:
        uv = me.uv_layers.new(name='UV_Jeu')
        src = me.uv_layers['UVMap']
        for i, l in enumerate(src.data): uv.data[i].uv = l.uv
    me.uv_layers.active = me.uv_layers['UV_Jeu']
    for o in bpy.context.view_layer.objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.pack_islands(rotate=True, margin=0.01)
    bpy.ops.object.mode_set(mode='OBJECT')
    # bake material: emission of recoloured Snow diffuse (sampled through the original UDIM UVs)
    bake = bpy.data.materials.new(f'BakeSkin_{side}'); bake.use_nodes = True
    nt = bake.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    outn = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); L.new(em.outputs[0], outn.inputs['Surface'])
    uvn = N.new('ShaderNodeUVMap'); uvn.uv_map = 'UVMap'
    tex = N.new('ShaderNodeTexImage'); tex.image = snow; L.new(uvn.outputs['UV'], tex.inputs['Vector'])
    lum = N.new('ShaderNodeRGBToBW'); L.new(tex.outputs['Color'], lum.inputs[0])
    k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 1.0 / SNOW_MEAN_LUM; L.new(lum.outputs[0], k.inputs[0])
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
    mul.inputs['A'].default_value = (*TONE, 1)
    L.new(k.outputs[0], mul.inputs['B'])
    L.new(mul.outputs['Result'], em.inputs['Color'])
    keep = list(me.materials)
    me.materials.clear(); me.materials.append(bake)
    res = bake_maps.run(low=ob.name, maps=['emit'], res=RES, out=str(out), name=f'MainSnow_{side}', uv_layer='UV_Jeu', device='GPU')
    print('bake', side, res.get('device'), res.get('maps'))
    baked = out / f'T_MainSnow_{side}_E.png'
    final = out / f'T_MainSnow_{side}_BC.png'
    if final.exists(): final.unlink()
    baked.rename(final)
    # final material for the hand
    m = bpy.data.materials.new(f'M_MainSnow_{side}'); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(str(final))
    u = m.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map = 'UV_Jeu'
    m.node_tree.links.new(u.outputs['UV'], t.inputs['Vector']); m.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.55
    me.materials.clear(); me.materials.append(m)
    me.uv_layers['UV_Jeu'].active_render = True
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'greffe.blend'))
print('done')
