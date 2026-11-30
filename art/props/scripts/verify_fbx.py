"""Compare the actual five FBXs with source geometry and hand origins."""
import bpy,sys,json
from pathlib import Path
from mathutils import Vector
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1];repo=root.parents[1]
for kind in ['chaise','banc-juge','marteau','horloge','lampe']:
    name={'banc-juge':'BancJuge'}.get(kind,kind.capitalize())
    bpy.ops.wm.open_mainfile(filepath=str(root/kind/(kind+'.blend')))
    source=list(bpy.data.collections['EXPORT'].objects)
    expected={o.name:dict(origin=o.matrix_world.translation.copy(),triangles=sum(len(p.vertices)-2 for p in o.data.polygons)) for o in source if o.type=='MESH'}
    def bounds(obs):
        pts=[o.matrix_world@v.co for o in obs for v in o.data.vertices]
        return Vector([min(p[k] for p in pts) for k in range(3)]),Vector([max(p[k] for p in pts) for k in range(3)])
    lo,hi=bounds(source);size=hi-lo
    bpy.ops.wm.read_factory_settings(use_empty=True)
    path=repo/'unity/Assets/Dubito/Art/Props'/name/(name+'.fbx')
    bpy.ops.import_scene.fbx(filepath=str(path));bpy.context.view_layer.update()
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    assert {o.name for o in obs}==set(expected),(kind,'object names')
    lo,hi=bounds(obs);assert (hi-lo-size).length<1e-5,(kind,'bounds',hi-lo,size)
    records=[]
    for o in obs:
        tris=sum(len(p.vertices)-2 for p in o.data.polygons)
        assert tris==expected[o.name]['triangles'],(kind,'triangles')
        assert (o.matrix_world.translation-expected[o.name]['origin']).length<1e-5,(kind,'origin',o.name)
        assert (o.scale-Vector((1,1,1))).length<1e-5,(kind,'scale')
        records.append(dict(name=o.name,triangles=tris,origin=list(o.matrix_world.translation),scale=list(o.scale)))
    assert not bpy.data.actions
    report=dict(pass_=True,file=str(path.relative_to(repo)),triangles=sum(r['triangles'] for r in records),dimensions_blender_m=list(hi-lo),objects=records,animations=0)
    report['pass']=report.pop('pass_')
    (root/kind/'review/fbx-roundtrip.json').write_text(json.dumps(report,indent=2),encoding='utf8');print('ROUNDTRIP',kind,report['triangles'],flush=True)
