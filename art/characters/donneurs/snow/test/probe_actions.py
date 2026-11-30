import bpy,json
from pathlib import Path
OUT=Path(r'C:/Users/sleep/Desktop/Dubito/art/characters/donneurs/snow/test')
bpy.ops.wm.open_mainfile(filepath=str(OUT/'snow-intact-travail.blend'))
r=bpy.data.objects['RIG-Snow']; b=bpy.data.objects['GEO-snow-body']
d={}
for a in bpy.data.actions:
 curves=[]
 for layer in a.layers:
  for strip in layer.strips:
   for cb in strip.channelbags:
    for f in cb.fcurves:
     curves.append(dict(path=f.data_path,index=f.array_index,keys=[list(k.co) for k in f.keyframe_points]))
 d[a.name]=dict(asset=bool(a.asset_data),slots=[s.identifier for s in a.slots],curves=curves)
(OUT/'actions.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
print('ACTIONS',[(k,v['asset'],len(v['curves'])) for k,v in d.items()])
print('BBONES',[(p.name,p.bone.bbone_segments) for p in r.pose.bones if p.name.startswith('DEF-Finger')])
print('MASKS',[(m.name,m.show_render,m.show_viewport,getattr(m,'vertex_group','')) for m in b.modifiers])
print('MATS',[s.material.name if s.material else None for s in b.material_slots])
print('POS',[(n,list(r.pose.bones[n].head),list(r.pose.bones[n].tail)) for n in ['DEF-Wrist.L','DEF-Finger_Index1.L','DEF-Finger_Pinky1.L']])
