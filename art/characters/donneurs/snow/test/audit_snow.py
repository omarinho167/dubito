import bpy,sys,json,hashlib,math
sys.dont_write_bytecode=True
from pathlib import Path
from mathutils import Vector
from collections import Counter
ROOT=Path(r'C:/Users/sleep/Desktop/Dubito');OUT=ROOT/'art/characters/donneurs/snow/test'
bpy.ops.wm.open_mainfile(filepath=str(OUT/'snow-intact-travail.blend'))
r=bpy.data.objects['RIG-Snow'];body=bpy.data.objects['GEO-snow-body']
source_images={i['name']:i['path'] for i in json.loads((OUT/'inventaire-brut.json').read_text(encoding='utf-8'))['images']}
for im in bpy.data.images:
 if im.source in {'FILE','TILED'}:im.filepath=str(OUT.parent/'textures'/source_images[im.name].replace('\\','/').rsplit('/',1)[-1])
sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
qa=qa_check.run(objects=[body.name],profile='render',no_modifiers=True)
(OUT/'qa-corps-intact.json').write_text(json.dumps(qa,indent=2,default=str),encoding='utf-8')
data=dict(whole_body_faces=len(body.data.polygons),whole_body_face_sizes=dict(Counter(len(p.vertices) for p in body.data.polygons)),armature_bones=len(r.data.bones),skin_materials=[s.material.name if s.material else None for s in body.material_slots],shape_keys=[k.name for k in body.data.shape_keys.key_blocks] if body.data.shape_keys else [],dimensions=list(body.dimensions),deform_bones=[dict(name=b.name,parent=b.parent.name if b.parent else None,length=b.length,bbone_segments=b.bbone_segments) for b in r.data.bones if b.use_deform and ('Finger' in b.name or 'Wrist' in b.name)],texture_missing=[],qa_hands={})
for im in bpy.data.images:
 if im.source=='TILED':
  for tile in im.tiles:
   path=im.filepath.replace('<UDIM>',str(tile.number))
   if not Path(path).exists():data['texture_missing'].append(path)
 elif im.source=='FILE' and not Path(im.filepath).exists():data['texture_missing'].append(im.filepath)
for side in ['L','R']:
 b=r.data.bones['DEF-Wrist.'+side];normal=b.matrix_local.to_3x3().col[1]
 ids={v.index for v in body.data.vertices if (v.co-b.head_local).dot(normal)>=0 and abs(v.co.z-b.head_local.z)<.25 and abs(v.co.y-b.head_local.y)<.25}
 faces=[p for p in body.data.polygons if all(i in ids for i in p.vertices)]
 vids={i for p in faces for i in p.vertices};edges=Counter(tuple(sorted((p.vertices[j],p.vertices[(j+1)%len(p.vertices)]))) for p in faces for j in range(len(p.vertices)))
 adjacency={i:set() for i in vids}
 for a,c in edges:adjacency[a].add(c);adjacency[c].add(a)
 pending=set(vids);components=[]
 while pending:
  stack=[pending.pop()];count=0
  while stack:
   i=stack.pop();count+=1
   for j in adjacency[i]&pending:pending.remove(j);stack.append(j)
  components.append(count)
 xyz=[body.data.vertices[i].co for i in vids]
 data['qa_hands'][side]=dict(components=components,boundary_edges=sum(v==1 for v in edges.values()),nonmanifold_over_2=sum(v>2 for v in edges.values()),degenerate_faces=sum(p.area<1e-12 for p in faces),bounds_min=[min(v[j] for v in xyz) for j in range(3)],bounds_max=[max(v[j] for v in xyz) for j in range(3)],dimensions=[max(v[j] for v in xyz)-min(v[j] for v in xyz) for j in range(3)])
# Separate read-only inspection of target FBX. No export or save of imported data.
fbx=ROOT/'art/characters/juge-v3/meshy/rig/rigged.fbx';data['judge_sha256']=hashlib.sha256(fbx.read_bytes()).hexdigest()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(fbx),use_image_search=False)
data['judge_armatures']=[]
for ob in bpy.data.objects:
 if ob.type!='ARMATURE':continue
 data['judge_armatures'].append(dict(name=ob.name,bones=len(ob.data.bones),all_bone_names=[b.name for b in ob.data.bones],fingers=[dict(name=b.name,parent=b.parent.name if b.parent else None,length_world=(ob.matrix_world.to_3x3()@(b.tail_local-b.head_local)).length) for b in ob.data.bones if any(t in b.name.lower() for t in ['finger','index','middle','ring','pinky','little','thumb','hand'])]))
assert data['judge_sha256']==hashlib.sha256(fbx.read_bytes()).hexdigest()
(OUT/'audit.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
print('AUDIT COMPLETE',flush=True)
