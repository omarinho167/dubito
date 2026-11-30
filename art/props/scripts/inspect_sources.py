import bpy, sys, json
from pathlib import Path
from mathutils import Vector
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]; REPO=ROOT.parents[1]
sys.path.insert(0,str(REPO/'.agents/skills/blender-core/scripts'))
import env_report
print('ENV',json.dumps(env_report.run()))
report={}
for kind in ['chaise','banc-juge','marteau','horloge','lampe']:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    path=ROOT/kind/(('meshy-7/'+kind+'-meshy7.glb') if kind in ['chaise','banc-juge'] else kind+'.blend')
    if path.suffix=='.glb':bpy.ops.import_scene.gltf(filepath=str(path))
    else:bpy.ops.wm.open_mainfile(filepath=str(path))
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH' and not o.name.startswith('QA_') and not o.name.startswith('HIGH')]
    entries=[]
    for o in obs:
        pts=[o.matrix_world@v.co for v in o.data.vertices]
        lo=[min(p[k] for p in pts) for k in range(3)];hi=[max(p[k] for p in pts) for k in range(3)]
        mats=[]
        for m in o.data.materials:
            mats.append({'name':m.name,'nodes':[(n.type,n.image.name if n.type=='TEX_IMAGE' and n.image else '') for n in m.node_tree.nodes],'inputs':{i.name:list(i.default_value) if hasattr(i.default_value,'__len__') else i.default_value for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED' for i in n.inputs if i.name in ['Base Color','Roughness','Metallic']}})
        entries.append(dict(name=o.name,tris=sum(len(p.vertices)-2 for p in o.data.polygons),lo=lo,hi=hi,origin=list(o.location),materials=mats))
    report[kind]=entries
    print('ASSET',kind,json.dumps(entries))
    if kind in ['chaise','banc-juge']:
        bpy.context.view_layer.update()
        pts=[o.matrix_world@v.co for o in obs for v in o.data.vertices]
        lo=Vector([min(p[k] for p in pts) for k in range(3)]);hi=Vector([max(p[k] for p in pts) for k in range(3)])
        center=(lo+hi)/2;size=max(hi-lo);sc=bpy.context.scene
        sc.render.engine='BLENDER_EEVEE';sc.render.resolution_x=sc.render.resolution_y=600;sc.render.resolution_percentage=100
        sc.world=bpy.data.worlds.new('World');sc.world.color=(.2,.2,.2)
        cam=bpy.data.objects.new('QA_Camera',bpy.data.cameras.new('Camera'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=size*1.25
        for name,loc in [('Key',(2,-3,4)),('Fill',(-3,1,3))]:
            d=bpy.data.lights.new(name,'AREA');d.energy=800*size*size;d.size=size*3;o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);o.location=center+Vector(loc)*size;o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
        out=ROOT/kind/'review';out.mkdir(exist_ok=True)
        for name,dr in [('source-front',(0,-1,.1)),('source-back',(0,1,.1)),('source-side',(1,0,.1))]:
            cam.location=center+Vector(dr)*size*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
(ROOT/'source-inspection.json').write_text(json.dumps(report,indent=2),encoding='utf8')
