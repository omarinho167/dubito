"""Geometric boundary QA after welding a measurement copy (10 microns); never saves the asset.

Source: https://docs.blender.org/api/current/bmesh.ops.html (remove_doubles, smooth_vert).
Blender -b --factory-startup --python boundary_rims_v3.py -- before|after
"""
import bpy, bmesh, json, math, sys
from pathlib import Path
from mathutils import Vector

HERE=Path(__file__).resolve().parent; OUT=HERE/'renders/manchettes-v3'
OUT.mkdir(parents=True,exist_ok=True)

def measure(judge,arm,side):
    P='Right' if side=='R' else 'Left'
    h=arm.matrix_world@arm.data.bones[P+'Hand'].head_local
    B=(arm.matrix_world@arm.data.bones[P+'Hand'].matrix_local).to_3x3().normalized()
    bm=bmesh.new(); bm.from_mesh(judge.data); bm.transform(judge.matrix_world)
    cuff=bm.verts.layers.int.get('cuff_side'); lining=bm.verts.layers.int.get('lining_side')
    def inside(v):
        q=B.transposed()@(v.co-h)
        return -.100<q.y<.060 and q.x*q.x+q.z*q.z<.095**2 and not v[cuff] and not v[lining]
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not inside(v)],context='VERTS')
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00001)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bm.verts.index_update(); bm.edges.index_update()
    edges={e for e in bm.edges if e.is_boundary and all((v.co-h).dot(B.col[1])>-.070 for v in e.verts)}
    adjacency={}
    for e in edges:
        for v in e.verts: adjacency.setdefault(v,[]).append(e)
    components=[]; pending=set(edges)
    while pending:
        first=pending.pop(); stack=[first]; group={first}
        while stack:
            e=stack.pop()
            for v in e.verts:
                for nxt in adjacency[v]:
                    if nxt in pending: pending.remove(nxt); group.add(nxt); stack.append(nxt)
        vs={v for e in group for v in e.verts}; angles=[]
        for v in vs:
            es=adjacency[v]
            if len(es)!=2: continue
            a=(es[0].other_vert(v).co-v.co).normalized(); b=(es[1].other_vert(v).co-v.co).normalized()
            angles.append(180-math.degrees(math.acos(max(-1,min(1,a.dot(b))))))
        coords=[B.transposed()@(v.co-h) for v in vs]
        components.append({'edges':len(group),'closed':all(len(adjacency[v])==2 for v in vs),
                           'length_mm':round(sum(e.calc_length() for e in group)*1000,3),
                           'max_turn_deg':round(max(angles,default=0),3),
                           'short_edges_under_1mm':sum(e.calc_length()<.001 for e in group),
                           't_span_mm':[round(min(q.y for q in coords)*1000,3),round(max(q.y for q in coords)*1000,3)],
                           'segments':[[list(e.verts[0].co),list(e.verts[1].co)] for e in group]})
    islands=[]; pending=set(bm.verts)
    while pending:
        v=pending.pop(); group={v}; stack=[v]
        while stack:
            v=stack.pop()
            for e in v.link_edges:
                n=e.other_vert(v)
                if n in pending: pending.remove(n); group.add(n); stack.append(n)
        fs={f for v in group for f in v.link_faces}
        area=sum(f.calc_area() for f in fs)
        islands.append({'verts':len(group),'faces':len(fs),'area_mm2':round(area*1e6,3),
                        't_max_mm':round(max((v.co-h).dot(B.col[1]) for v in group)*1000,3)})
    bm.free()
    summary={'boundary_edges':sum(c['edges'] for c in components),'components':len(components),
             'max_turn_deg':max((c['max_turn_deg'] for c in components),default=0),
             'short_edges_under_1mm':sum(c['short_edges_under_1mm'] for c in components),
             'loose_islands_under_4mm2':sum(i['area_mm2']<4 for i in islands),
             'boundary_components':sorted(components,key=lambda x:-x['length_mm']),
             'mesh_islands':sorted(islands,key=lambda x:-x['area_mm2'])}
    return summary

if __name__=='__main__':
    label=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'before'
    bpy.ops.wm.open_mainfile(filepath=str(HERE/'greffe.blend'))
    arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); judge=bpy.data.objects['Juge']
    result={s:measure(judge,arm,s) for s in 'RL'}
    (OUT/f'boundary-{label}.json').write_text(json.dumps(result,indent=2))
    for side,data in result.items():
        print('BOUNDARY',side,json.dumps({k:v for k,v in data.items() if k not in ['boundary_components','mesh_islands']}))
        print('LOOPS',side,json.dumps([{k:v for k,v in c.items() if k!='segments'} for c in data['boundary_components']]))
        print('ISLANDS',side,json.dumps(data['mesh_islands']))
