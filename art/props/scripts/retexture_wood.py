"""Re-texture baked base color with the Flow walnut tile (D-116).

blender -b --factory-startup --python-exit-code 1 --python retexture_wood.py -- <table|banc-public>
table: wood only on the flat top (normal up, z > 0.735); the rest keeps its bake.
banc-public: wood everywhere (box projection), darkened by ambient occlusion.
Bakes EMIT into a new 2048 image on the existing UV map (GPU OptiX), overwrites
<kind>/textures/T_<Name>_BC.png and the Unity copy, keeps a backup *_BC.before-D116.png.
"""
import bpy, sys, shutil
from pathlib import Path

kind = sys.argv[sys.argv.index('--') + 1]
name = {'table': 'Table', 'banc-public': 'BancPublic'}[kind]
root = Path(__file__).resolve().parents[1]
folder = root / kind
repo = root.parents[1]
tex = folder / 'textures' / f'T_{name}_BC.png'
unity_tex = repo / 'unity/Assets/Dubito/Art/Props' / name / f'T_{name}_BC.png'
wood_path = root / 'textures' / 'T_Noyer_BC.png'

bpy.ops.wm.open_mainfile(filepath=str(folder / f'{kind}.blend'))
low = bpy.data.objects['SM_' + name]
def unhide(lc):
    if lc.collection in low.users_collection or any(unhide(c) for c in lc.children):
        lc.exclude = False; lc.hide_viewport = False
        lc.collection.hide_viewport = False; lc.collection.hide_render = False
        return True
    return False
unhide(bpy.context.view_layer.layer_collection)
low.hide_viewport = False
low.hide_set(False)
for o in bpy.context.view_layer.objects:
    keep = o.name == low.name   # bpy wrappers are not identical objects: compare names
    o.hide_render = not keep
    o.select_set(keep)
bpy.context.view_layer.objects.active = low

backup = tex.with_name(f'T_{name}_BC.before-D116.png')
if not backup.exists():
    shutil.copy(tex, backup)

mat = bpy.data.materials.new('BakeWood')
mat.use_nodes = True
nt = mat.node_tree
N = nt.nodes
L = nt.links
for n in list(N):
    N.remove(n)
out = N.new('ShaderNodeOutputMaterial')
emit = N.new('ShaderNodeEmission')
L.new(emit.outputs[0], out.inputs['Surface'])

coord = N.new('ShaderNodeTexCoord')
mapping = N.new('ShaderNodeMapping')
tile = {'table': 0.9, 'banc-public': 0.6}[kind]          # metres per texture tile
mapping.inputs['Scale'].default_value = (1 / tile, 1 / tile, 1 / tile)
if kind == 'table':
    mapping.inputs['Rotation'].default_value = (0, 0, 1.5708)  # grain along X across the top
L.new(coord.outputs['Object'], mapping.inputs['Vector'])
wood = N.new('ShaderNodeTexImage')
wood.image = bpy.data.images.load(str(wood_path))
wood.projection = 'FLAT' if kind == 'table' else 'BOX'
wood.projection_blend = 0.25
L.new(mapping.outputs['Vector'], wood.inputs['Vector'])
# Darken the Flow tile to the delivered varnished wood (legs, chairs): multiply by a warm tint.
tint = N.new('ShaderNodeMix'); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'
tint.inputs['Factor'].default_value = 1.0
tint.inputs['B'].default_value = (0.55, 0.48, 0.44, 1)
L.new(wood.outputs['Color'], tint.inputs['A'])
wood_out = tint.outputs['Result']

if kind == 'table':
    old = N.new('ShaderNodeTexImage')
    old.image = bpy.data.images.load(str(backup))
    uv = N.new('ShaderNodeUVMap'); uv.uv_map = low.data.uv_layers.active.name
    L.new(uv.outputs['UV'], old.inputs['Vector'])
    geo = N.new('ShaderNodeNewGeometry')
    sep_n = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep_n.inputs[0])
    sep_p = N.new('ShaderNodeSeparateXYZ'); L.new(coord.outputs['Object'], sep_p.inputs[0])
    up = N.new('ShaderNodeMath'); up.operation = 'GREATER_THAN'; up.inputs[1].default_value = 0.95
    L.new(sep_n.outputs['Z'], up.inputs[0])
    high = N.new('ShaderNodeMath'); high.operation = 'GREATER_THAN'; high.inputs[1].default_value = 0.735
    L.new(sep_p.outputs['Z'], high.inputs[0])
    mask = N.new('ShaderNodeMath'); mask.operation = 'MULTIPLY'
    L.new(up.outputs[0], mask.inputs[0]); L.new(high.outputs[0], mask.inputs[1])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(mask.outputs[0], mix.inputs['Factor'])
    L.new(old.outputs['Color'], mix.inputs['A'])
    L.new(wood_out, mix.inputs['B'])
    L.new(mix.outputs['Result'], emit.inputs['Color'])
else:
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.samples = 32; ao.inputs['Distance'].default_value = 0.25
    soft = N.new('ShaderNodeMapRange')
    soft.inputs['To Min'].default_value = 0.55   # AO darkens to 55 % at most
    L.new(ao.outputs['AO'], soft.inputs['Value'])
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
    mul.inputs['Factor'].default_value = 1.0
    L.new(wood_out, mul.inputs['A'])
    L.new(soft.outputs['Result'], mul.inputs['B'])
    L.new(mul.outputs['Result'], emit.inputs['Color'])

low.data.materials.clear(); low.data.materials.append(mat)

# Bake with the shared skill script (GPU device, target node, margins): self-bake of the EMIT pass.
import tempfile
skill = repo / '.agents/skills/blender-texture-baking/scripts'
sys.path.insert(0, str(skill)); sys.path.insert(0, str(repo / '.agents/skills/blender-core/scripts'))
import bake_maps
tmp = Path(tempfile.mkdtemp())
result = bake_maps.run(low=low.name, maps=['emit'], res=2048, samples=64, out=str(tmp), name=name, device='GPU')
baked = next(tmp.glob('*.png'))
shutil.copy(baked, tex)
shutil.copy(tex, unity_tex)
print('baked', tex, 'result', result, flush=True)
if kind == 'banc-public':
    # The baked normal map carried triangular artifacts: replace it with a flat normal (D-116).
    ntex = folder / 'textures' / f'T_{name}_N.png'
    nb = ntex.with_name(f'T_{name}_N.before-D116.png')
    if not nb.exists(): shutil.copy(ntex, nb)
    flat = bpy.data.images.new('flatN', 512, 512); flat.generated_color = (0.5, 0.5, 1, 1)
    flat.filepath_raw = str(ntex); flat.file_format = 'PNG'; flat.save()
    shutil.copy(ntex, repo / 'unity/Assets/Dubito/Art/Props' / name / ntex.name)
# The .blend is not saved: its materials stay as delivered; only the texture changes.
