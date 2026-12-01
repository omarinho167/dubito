"""Reuse the v2 16-pose harness and cameras, plus under-rim and rim-side views.

Use -- metrics|renders|before [case ...]. All view distances are 0.30 m.
"""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
source=(HERE/'verify_cuffs_v2.py').read_text(encoding='utf-8')
source=source.replace("OUT = HERE / 'renders/manchettes-v2'", "OUT = HERE / 'renders/manchettes-v3/verified-source'")
source=source.replace("('opening',(y*.9+z*.4).normalized())", "('opening',(y*.9+z*.4).normalized()),('under-rim',(y*.45-z).normalized()),('rim-side',(y*.55+(x if side=='R' else -x)).normalized())")
source=source.replace("ob.data.energy=power;", "ob.data.energy=power*.08;")
source=source.replace("light.data.energy=100 if i==0 else 50", "light.data.energy=8 if i==0 else 4")
source=source.replace("lights[0].data.energy=12; lights[1].data.energy=6", "lights[0].data.energy=.96; lights[1].data.energy=.48")
source=source.replace("if region=='fitted':", "if region=='hem': tag=judge.data.attributes.get('black_hem_v3')\n    if region in ['fitted','hem']:")
source=source.replace("for region in ['black','white']:","for region in ['black','white','hem']:")
extra='''
def posed_hem_boundary(side):
    coords,_=evaluated(judge)
    bm=bmesh.new(); bm.from_mesh(judge.data); bm.verts.ensure_lookup_table()
    tag=bm.verts.layers.int['black_hem_v3']; num=1 if side=='R' else 2
    edges=[e for e in bm.edges if e.is_boundary and all(v[tag]==num for v in e.verts)]
    adj={}
    for e in edges:
        a,b=[v.index for v in e.verts]; adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    angles=[]
    for i,ns in adj.items():
        if len(ns)==2:
            a,b=ns; angles.append(math.degrees((coords[i]-coords[a]).angle(coords[b]-coords[i])))
    lengths=[(coords[e.verts[0].index]-coords[e.verts[1].index]).length for e in edges]
    bm.free()
    return {'max_turn_deg':max(angles),'edges_under_1mm':sum(d<.001 for d in lengths),'boundary_edges':len(lengths)}

'''
source=source.replace('def metrics(names):',extra+'def metrics(names):')
source=source.replace("result['inner_edge_max_mm']=round(max(inneredge)*1000,3)","result['inner_edge_max_mm']=round(max(inneredge)*1000,3)\n            result['posed_hem_boundary']=posed_hem_boundary(side)")
if 'before' in sys.argv:
    sys.argv[sys.argv.index('before')]='renders'
    source=source.replace("str(HERE / 'greffe.blend')", "str(HERE / 'renders/manchettes-v3/before.blend')")
    source=source.replace("OUT = HERE / 'renders/manchettes-v3/verified-source'", "OUT = HERE / 'renders/manchettes-v3/verified-source/before'")
if 'wire' in sys.argv:
    sys.argv[sys.argv.index('wire')]='renders'
    source=source.replace("OUT = HERE / 'renders/manchettes-v3/verified-source'", "OUT = HERE / 'renders/manchettes-v3/verified-source/wire'")
    wirecode='''
def add_wire_overlay():
    bm=bmesh.new(); bm.from_mesh(judge.data)
    hem=bm.verts.layers.int['black_hem_v3']; support=bm.verts.layers.int['black_support_v3']
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v[hem] and not v[support]],context='VERTS')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    me=bpy.data.meshes.new('WireQA'); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new('WireQA',me); bpy.context.scene.collection.objects.link(ob); ob.matrix_world=judge.matrix_world.copy()
    mat=bpy.data.materials.new('WireQA'); nt=mat.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(.03,.6,.8,1)
    nt.links.new(em.outputs[0],out.inputs[0]); me.materials.append(mat)
    for p in me.polygons: p.material_index=0
    wire=ob.modifiers.new('WireQA','WIREFRAME'); wire.thickness=.00015; wire.use_replace=True
add_wire_overlay()
'''
    source=source.replace("args=sys.argv[",wirecode+"\nargs=sys.argv[")
exec(compile(source,str(HERE/'verify_cuffs_v2.py'),'exec'))
