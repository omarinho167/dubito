import bpy,sys,json,hashlib,struct
sys.dont_write_bytecode=True
from pathlib import Path
OUT=Path(r'C:/Users/sleep/Desktop/Dubito/art/characters/donneurs/snow/test')
bpy.context.preferences.filepaths.save_version=0
def signature():
 ob=bpy.data.objects['GEO-snow-body'];r=bpy.data.objects['RIG-Snow'];h=hashlib.sha256()
 for v in ob.data.vertices:
  h.update(struct.pack('<3f',*v.co))
  for g in v.groups:h.update(struct.pack('<If',g.group,g.weight))
 for p in ob.data.polygons:h.update(struct.pack('<'+'I'*len(p.vertices),*p.vertices))
 for b in r.data.bones:
  h.update(b.name.encode());h.update(struct.pack('<16f',*[v for row in b.matrix_local for v in row]))
 for key in ob.data.shape_keys.key_blocks:
  h.update(key.name.encode())
  for v in key.data:h.update(struct.pack('<3f',*v.co))
 return h.hexdigest()
checks={};ref=None
for path in [OUT/'snow-intact-travail.blend']+sorted(OUT.glob('snow-pose-*.blend')):
 bpy.ops.wm.open_mainfile(filepath=str(path))
 sig=signature()
 if ref is None:ref=sig
 assert sig==ref,('Geometry/weights/bind pose/shape keys changed',path)
 missing=[]
 for im in bpy.data.images:
  if im.source not in {'FILE','TILED'}:continue
  actual=bpy.path.abspath(im.filepath)
  # Relative paths make the reviewed copy portable with ../textures/.
  im.filepath=bpy.path.relpath(actual,start=str(OUT))
  for tile in im.tiles if im.source=='TILED' else [None]:
   target=actual.replace('<UDIM>',str(tile.number)) if tile else actual
   if not Path(target).exists():missing.append(target)
 assert not missing,missing
 checks[path.name]=dict(geometry_weights_bind_and_shape_keys_sha256=sig,bytes_before_save=path.stat().st_size,missing_textures=missing)
 bpy.ops.wm.save_as_mainfile(filepath=str(path))
source=OUT.parent/'snow_v4.2.blend';expected=(OUT/'source-sha256.txt').read_text().split()[0]
assert hashlib.sha256(source.read_bytes()).hexdigest()==expected
checks['source_unchanged']=True
(OUT/'verification-blends.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print('VERIFIED',len(checks)-1,'blend copies; source unchanged',flush=True)
