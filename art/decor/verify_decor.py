"""FBX round trip and Unity-coordinate layout verification, no file changes outside decor."""
import bpy, json, math
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'art/decor'
stats=json.loads((OUT/'review/module-stats.json').read_text(encoding='utf8'))
result={'pass':True,'roundTrips':{},'layout':{}}
for name,expected in stats.items():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(ROOT/'unity/Assets/Dubito/Art/Decor'/name/(name+'.fbx')))
    bpy.context.view_layer.update()
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    points=[o.matrix_world@Vector(c) for o in obs for c in o.bound_box]
    dims=[max(p[i] for p in points)-min(p[i] for p in points) for i in range(3)]
    ok=all(abs(a-b)<.0002 for a,b in zip(dims,expected['dimensions_blender_xyz_m']))
    tris=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in obs)
    ok &= tris==expected['triangles']
    result['roundTrips'][name]={'pass':ok,'dimensions_m':dims,'triangles':tris}
    result['pass'] &= ok
bpy.ops.wm.open_mainfile(filepath=str(OUT/'salle-layout.blend'))
layout=json.loads((OUT/'salle-layout.json').read_text(encoding='utf8'))
issues=[]
for rec in layout['placements']:
    ob=bpy.data.objects.get(rec['name'])
    if not ob:issues.append(rec['name']+': missing');continue
    p=rec['position'];target=Vector((-p['x'],-p['z'],p['y']))
    if (ob.location-target).length>.0001:issues.append(rec['name']+': position mismatch')
    if abs(math.degrees(ob.rotation_euler.z)+rec['rotationEuler']['y'])>.001:issues.append(rec['name']+': rotation mismatch')
result['layout']={'pass':not issues,'placements':len(layout['placements']),'emptyCount':sum(r['module'] is None for r in layout['placements']),'issues':issues}
result['pass'] &= not issues
with (OUT/'review/source-vertices.csv').open('w',encoding='utf8') as fp:
    for name in ('Sol','Mur'):
        ob=next(o for o in bpy.context.scene.objects if o.type=='MESH' and o.get('module')==name)
        for v in ob.data.vertices:fp.write(name+','+','.join(str(float(c)) for c in v.co)+'\n')
(OUT/'review/roundtrip.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result,indent=2),flush=True)
if not result['pass']:raise RuntimeError('Roundtrip/layout verification failed')
