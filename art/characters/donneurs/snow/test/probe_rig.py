import bpy,json,math
from pathlib import Path
OUT=Path(r'C:/Users/sleep/Desktop/Dubito/art/characters/donneurs/snow/test')
bpy.ops.wm.open_mainfile(filepath=str(OUT/'snow-intact-travail.blend'))
r=bpy.data.objects['RIG-Snow']
def conv(v):
 if hasattr(v,'to_dict'):return v.to_dict()
 if hasattr(v,'to_list'):return v.to_list()
 return str(v)
d={'props':{p.name:{k:conv(v) for k,v in p.items()} for p in r.pose.bones if p.keys()},'rig':{k:conv(v) for k,v in r.items()},'drivers':[]}
for dr in r.animation_data.drivers:
 if 'Finger' in dr.data_path:
  d['drivers'].append(dict(path=dr.data_path,expression=dr.driver.expression,valid=dr.driver.is_valid,vars=[dict(name=v.name,targets=[dict(path=t.data_path,bone=t.bone_target) for t in v.targets]) for v in dr.driver.variables]))
for name in ['ReadMe.txt','cloudrig.py']:
 (OUT/('source-'+name)).write_text(bpy.data.texts[name].as_string(),encoding='utf-8')
def pos():return list(r.pose.bones['DEF-Finger_Index3.L'].tail)
bpy.context.view_layer.update();d['before']=pos()
r.pose.bones['FK-Finger_Index1.L'].rotation_euler.x=math.radians(65)
bpy.context.view_layer.update();d['after_fk']=pos()
(OUT/'probe-rig.json').write_text(json.dumps(d,indent=2,ensure_ascii=False),encoding='utf-8')
print('PROBE',d['before'],d['after_fk'])
