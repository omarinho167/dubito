"""Local boundary relaxation of the v2 sleeve cuts. No hand/white-cuff changes.

References: https://docs.blender.org/manual/en/5.2/modeling/meshes/editing/vertex/laplacian_smooth.html
https://docs.blender.org/api/current/bmesh.ops.html
"""
import bpy, bmesh, json, math, sys, shutil
from pathlib import Path
from mathutils import Vector
import numpy as np

HERE=Path(__file__).resolve().parent
OUT=HERE/'renders/manchettes-v3'; OUT.mkdir(parents=True,exist_ok=True)
BASE=OUT/'before.blend'
if not BASE.exists(): shutil.copyfile(HERE/'greffe.blend',BASE)
source=Path(sys.argv[sys.argv.index('--source')+1]) if '--source' in sys.argv else BASE
bpy.ops.wm.open_mainfile(filepath=str(source))
for im in bpy.data.images:
    if im.filepath.startswith('//') and not im.packed_file:
        im.filepath=bpy.path.abspath(im.filepath,start=str(HERE if source==BASE else source.parent))
        if im.source in {'FILE','TILED'} and not im.packed_file: im.reload()
judge=bpy.data.objects['Juge']; arm=next(o for o in bpy.data.objects if o.type=='ARMATURE')
JW=judge.matrix_world; JI=JW.inverted()
bm=bmesh.new(); bm.from_mesh(judge.data); bm.verts.ensure_lookup_table(); bm.edges.ensure_lookup_table()
cuff=bm.verts.layers.int['cuff_side']; lining=bm.verts.layers.int['lining_side']
# The source FBX duplicates vertices at UV seams. Weld coincident black-only
# vertices locally (1 micron); loop UVs remain independent. Metrics use this
# same virtual seam weld on the baseline, so UV splits cannot fake jaggedness.
frames={}
for s,P in [('R','Right'),('L','Left')]:
    bone=arm.data.bones[P+'Hand']; h=arm.matrix_world@bone.head_local
    B=(arm.matrix_world@bone.matrix_local).to_3x3().normalized(); frames[s]=(h,B)
    vs=[]
    for v in bm.verts:
        q=B.transposed()@(JW@v.co-h)
        if -.080<q.y<.050 and q.x*q.x+q.z*q.z<.12**2 and not v[cuff] and not v[lining]: vs.append(v)
    bmesh.ops.remove_doubles(bm,verts=vs,dist=.000001)
bm.verts.ensure_lookup_table(); bm.edges.ensure_lookup_table()

def components(verts, edges):
    adj={v:set() for v in verts}
    for e in edges:
        a,b=e.verts
        if a in adj and b in adj: adj[a].add(b); adj[b].add(a)
    remaining=set(adj); groups=[]
    while remaining:
        todo=[next(iter(remaining))]; group=set()
        while todo:
            v=todo.pop()
            if v in group: continue
            group.add(v); todo.extend(adj[v]-group)
        remaining-=group; groups.append(group)
    return groups,adj

def boundary(side):
    bone=arm.data.bones[('Right' if side=='R' else 'Left')+'Hand']
    h=arm.matrix_world@bone.head_local; B=(arm.matrix_world@bone.matrix_local).to_3x3().normalized()
    local={v:B.transposed()@(JW@v.co-h) for v in bm.verts}
    def near(v):
        q=local[v]
        return -.060<q.y<.045 and q.x*q.x+q.z*q.z<.115**2 and not v[cuff] and not v[lining]
    edges=[e for e in bm.edges if e.is_boundary and all(near(v) for v in e.verts)]
    verts={v for e in edges for v in e.verts}
    groups,adj=components(verts,edges)
    return edges,groups,adj,local,h,B

def measure(side):
    edges,groups,adj,local,h,B=boundary(side)
    angles=[]
    for v,ns in adj.items():
        if len(ns)!=2: continue
        a,b=list(ns); u=JW.to_3x3()@(v.co-a.co); w=JW.to_3x3()@(b.co-v.co)
        if u.length>1e-10 and w.length>1e-10: angles.append(math.degrees(u.angle(w)))
    return {'boundary_edges':len(edges),'shorter_than_1mm':sum((JW.to_3x3()@(e.verts[0].co-e.verts[1].co)).length<.001 for e in edges),
        'max_turn_deg':max(angles,default=0),'p95_turn_deg':float(np.percentile(angles,95)) if angles else 0,
        'components':[{'verts':len(g),'ends':sum(len(adj[v])==1 for v in g),'branch':sum(len(adj[v])>2 for v in g),
                       'min_mm':[min(local[v][i] for v in g)*1000 for i in range(3)],'max_mm':[max(local[v][i] for v in g)*1000 for i in range(3)]} for g in sorted(groups,key=len,reverse=True)]}

report={'before':{s:measure(s) for s in 'RL'}}
if '--' in sys.argv and 'inspect' in sys.argv:
    (OUT/'boundary-inspect.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report),flush=True)
else:
    # Coincident source fins share an edge with both sides of the cloth after
    # welding. They are sub-mm² third faces, not a useful fabric layer.
    fins={min(e.link_faces,key=lambda f:f.calc_area()) for e in bm.edges if len(e.link_faces)>2}
    assert all(f.calc_area()<.000001 for f in fins)
    report['source_fins_removed']=len(fins)
    bmesh.ops.delete(bm,geom=list(fins),context='FACES_ONLY')
    # Edge-connected components distinguish actual detached shards from UV islands.
    unseen=set(bm.faces); shards={s:[] for s in 'RL'}; removed=[]
    while unseen:
        todo=[next(iter(unseen))]; fs=set()
        while todo:
            f=todo.pop()
            if f in fs: continue
            fs.add(f); todo.extend(g for e in f.edges for g in e.link_faces if g not in fs)
        unseen-=fs
        vs={v for f in fs for v in f.verts}
        for side,(h,B) in frames.items():
            qs=[B.transposed()@(JW@v.co-h) for v in vs]
            if not all(-.055<q.y<.045 and q.x*q.x+q.z*q.z<.115**2 for q in qs): continue
            if any(v[cuff] or v[lining] for v in vs): continue
            area=sum(f.calc_area() for f in fs)
            extent=(Vector(tuple(max(q[i] for q in qs) for i in range(3)))-Vector(tuple(min(q[i] for q in qs) for i in range(3)))).length
            if area<.00012 or extent<.012:
                shards[side].append({'faces':len(fs),'area_mm2':area*1e6,'diagonal_mm':extent*1000}); removed.extend(fs)
    bmesh.ops.delete(bm,geom=removed,context='FACES_ONLY')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    report['shards_removed']=shards
    report['after_cleanup']={s:measure(s) for s in 'RL'}
    report['smooth']={}
    uv=bm.loops.layers.uv.active; dl=bm.verts.layers.deform.active
    hem=bm.verts.layers.int.get('black_hem_v3') or bm.verts.layers.int.new('black_hem_v3')
    support=bm.verts.layers.int.get('black_support_v3') or bm.verts.layers.int.new('black_support_v3')
    for side in 'RL':
        edges,groups,adj,local,h,B=boundary(side)
        patch=next(l[uv].uv.copy() for f in bm.faces if all(v[lining]==(1 if side=='R' else 2) for v in f.verts) for l in f.loops)
        def dark_uv(f):
            for l,p in zip(f.loops,[(0,0),(1,0),(1,1),(0,1)]): l[uv].uv=patch+Vector(p)*.0004
            f.smooth=True
        # A tiny needle-shaped hole, rather than a detached shard, remains in L.
        for g in groups:
            if len(g)<20 and all(len(adj[v])==2 for v in g):
                es=[e for e in edges if all(v in g for v in e.verts)]
                for f in bmesh.ops.holes_fill(bm,edges=es,sides=0)['faces']: dark_uv(f)
        edges,groups,adj,local,h,B=boundary(side)
        g=max(groups,key=len)
        assert all(len(adj[v])==2 for v in g), (side,'branched main rim')
        start=min(g,key=lambda v:v.index); ring=[start]; prev=None; cur=start
        while True:
            nxt=next(v for v in adj[cur] if v!=prev)
            if nxt==start: break
            ring.append(nxt); prev,cur=cur,nxt
        orig=np.array([list(JW@v.co) for v in ring]); n=len(ring)
        # Local Laplacian fairing preserves vertex correspondence: an arclength
        # reparameterisation would drag UVs and support triangles around the rim.
        pts=orig.copy()
        for _ in range(35): pts=.50*pts+.25*np.roll(pts,1,axis=0)+.25*np.roll(pts,-1,axis=0)
        # Spread only crowded nodes along the already smooth curve. Pairwise
        # spacing projection retains correspondence and avoids global rephasing.
        closed=np.vstack([pts,pts[0]]); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(closed,axis=0),axis=1))]
        spaced=t[:-1].copy(); gap=.0012
        for _ in range(600):
            for i in range(n-1):
                missing=gap-(spaced[i+1]-spaced[i])
                if missing>0:
                    if i==0: spaced[i+1]+=missing
                    else: spaced[i]-=missing*.5; spaced[i+1]+=missing*.5
            spaced[-1]=min(spaced[-1],t[-1]-gap)
        pts=np.array([np.interp(spaced,t,closed[:,i]) for i in range(3)]).T
        # Solve a local displacement field into two support rings. Everything
        # farther from the cut, including the broad outer fold, remains fixed.
        delta={v:Vector(tuple(pts[i]-orig[i])) for i,v in enumerate(ring)}
        touched=set(ring); frontier=set(ring)
        for level,factor in [(1,.45),(2,.15)]:
            new={w for v in frontier for e in v.link_edges for w in e.verts if w not in touched and not w[cuff] and not w[lining]}
            for v in new:
                ds=[delta[w] for e in v.link_edges for w in e.verts if w in frontier]
                if ds: delta[v]=sum(ds,Vector())/len(ds)*factor
            touched|=new; frontier=new
        for v,dv in delta.items(): v.co=JI@(JW@v.co+dv)
        # Source white transition texels survived on the black cut triangles.
        # Sample the existing dark lining patch for the narrow edited strip.
        for f in {f for v in touched for f in v.link_faces}:
            if not any(v[cuff] or v[lining] for v in f.verts): dark_uv(f)
        # A two-step 0.7 mm inward return gives fabric thickness without changing
        # the broad silhouette or using a runtime Solidify modifier.
        rows=[ring]; newfaces=[]
        for inset,back in [(.00035,.00020),(.0007,.0007)]:
            row=[]
            for old in ring:
                q=B.transposed()@(JW@old.co-h); radial=Vector((q.x,0,q.z)).normalized()
                v=bm.verts.new(JI@(h+B@(q-radial*inset-Vector((0,back,0)))))
                for gi,w in old[dl].items(): v[dl][gi]=w
                v[hem]=1 if side=='R' else 2; row.append(v)
            rows.append(row)
        for a,b in zip(rows,rows[1:]):
            for i in range(n):
                j=(i+1)%n; f=bm.faces.new([a[i],a[j],b[j],b[i]]); dark_uv(f); newfaces.append(f)
        for v in ring: v[hem]=1 if side=='R' else 2
        for v in touched: v[support]=1 if side=='R' else 2
        bmesh.ops.recalc_face_normals(bm,faces=list({f for v in ring for f in v.link_faces}|set(newfaces)))
        report['smooth'][side]={'rim_vertices':n,'max_movement_mm':float(np.linalg.norm(pts-orig,axis=1).max()*1000),
                                'mean_movement_mm':float(np.linalg.norm(pts-orig,axis=1).mean()*1000),'support_vertices':len(delta)-n,'hem_faces':len(newfaces)}
    bm.normal_update()
    report['nonmanifold']=[{'co':[list(JW@v.co) for v in e.verts],'faces':len(e.link_faces),'area_mm2':[f.calc_area()*1e6 for f in e.link_faces]} for e in bm.edges if len(e.link_faces)>2]
    report['after']={s:measure(s) for s in 'RL'}
    (OUT/'boundary-work.json').write_text(json.dumps(report,indent=2))
    bm.to_mesh(judge.data); bm.free()
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'working.blend'))
    print(json.dumps({k:v for k,v in report.items() if k!='before'}),flush=True)
