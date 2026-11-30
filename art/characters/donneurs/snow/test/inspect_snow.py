import bpy, sys, json, hashlib, shutil
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(r'C:/Users/sleep/Desktop/Dubito')
OUT=ROOT/'art/characters/donneurs/snow/test'
SRC=OUT.parent/'snow_v4.2.blend'
OUT.mkdir(exist_ok=True)
copy=OUT/'snow-intact-travail.blend'
shutil.copy2(SRC,copy)
(OUT/'source-sha256.txt').write_text(hashlib.sha256(SRC.read_bytes()).hexdigest()+'  snow_v4.2.blend\n')
bpy.ops.wm.open_mainfile(filepath=str(copy))
sys.path.insert(0,str(ROOT/'.agents/skills/blender-core/scripts'))
import env_report
rig=bpy.data.objects['RIG-Snow']; body=bpy.data.objects['GEO-snow-body']
def bone_info(p):
 b=p.bone
 return dict(name=p.name,deform=b.use_deform,parent=p.parent.name if p.parent else None,head=list(b.head_local),tail=list(b.tail_local),axes=[list(b.matrix_local.to_3x3().col[i]) for i in range(3)],rotation_mode=p.rotation_mode,rotation=list(p.rotation_euler),properties={k:str(v) for k,v in p.items()},constraints=[dict(name=c.name,type=c.type,influence=c.influence,target=getattr(getattr(c,'target',None),'name',None),subtarget=getattr(c,'subtarget',None)) for c in p.constraints])
info=dict(env=env_report.run(),rig_bones=len(rig.data.bones),bones=[bone_info(p) for p in rig.pose.bones if any(t in p.name.lower() for t in ['finger','hand','wrist'])],rig_props={k:str(v) for k,v in rig.items()},meshes=[dict(name=o.name,faces=len(o.data.polygons),verts=len(o.data.vertices),modifiers=[dict(name=m.name,type=m.type,levels=getattr(m,'levels',None),render_levels=getattr(m,'render_levels',None),preserve_volume=getattr(m,'use_deform_preserve_volume',None)) for m in o.modifiers]) for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('GEO')],images=[dict(name=i.name,path=i.filepath,source=i.source,packed=bool(i.packed_file)) for i in bpy.data.images],body_groups=[v.name for v in body.vertex_groups],texts=[t.name for t in bpy.data.texts])
for i in bpy.data.images:
 if i.source in {'FILE','TILED'}:
  i.filepath=str(OUT.parent/'textures'/i.filepath.replace('\\','/').rsplit('/',1)[-1])
  try:i.reload()
  except:pass
(OUT/'inventaire-brut.json').write_text(json.dumps(info,indent=2,ensure_ascii=False),encoding='utf-8')
print('INVENTORY',json.dumps(info['env']),flush=True)
print('MESHES',info['meshes'],flush=True)
print('TEXTS',info['texts'],flush=True)
print('FINGER NAMES',[p.name for p in rig.pose.bones if 'Finger' in p.name],flush=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(copy))
