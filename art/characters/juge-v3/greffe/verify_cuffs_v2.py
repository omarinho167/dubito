"""EEVEE wrist stress renders and signed surface clearances; no asset changes.

Blender -b --factory-startup --python verify_cuffs_v2.py -- metrics|renders [case ...]
Source for radial projection: https://docs.blender.org/api/current/mathutils.bvhtree.html
"""
import bpy, bmesh, sys, json, math, importlib.util
from pathlib import Path
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / 'renders/manchettes-v2'; OUT.mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location('graft', HERE / 'graft_hand.py')
graft = importlib.util.module_from_spec(spec); spec.loader.exec_module(graft)
bpy.ops.wm.open_mainfile(filepath=str(HERE / 'greffe.blend'))
arm = graft.armature(); judge = bpy.data.objects['Juge']
im=bpy.data.images.load(str(HERE.parent/'meshy/multi/texture_base_color.png'))
W,H=im.size; pixels=np.empty(W*H*4,np.float32); im.pixels.foreach_get(pixels); pixels=pixels.reshape(H,W,4)
uv=judge.data.uv_layers.active.data; cols=[[] for _ in judge.data.vertices]
for loop in judge.data.loops:
    q=uv[loop.index].uv
    cols[loop.vertex_index].append(pixels[min(H-1,max(0,int(q.y*H))),min(W-1,max(0,int(q.x*W))),:3])
COLS=[np.mean(cs,axis=0) if cs else np.zeros(3) for cs in cols]
FRAMES = {}
for side, P in graft.SIDES.items():
    b = arm.data.bones[P+'Hand']
    FRAMES[side] = (arm.matrix_world @ b.head_local, (arm.matrix_world @ b.matrix_local).to_3x3().normalized())
CASES = {f'flex{a:+03}': ('aucune',a,0) for a in [0,-30,30,-50,50]}
CASES.update({f'tilt{a:+03}': ('aucune',0,a) for a in [-20,20]})
CASES.update({n:(n,0,0) for n in ['poing','index','pince']})
# Also stress all finger curls at the most extreme wrist bends, not only the open hand.
CASES.update({f'{n}-flex{a:+03}':(n,a,0) for n in ['poing','index','pince'] for a in [-50,50]})

def set_pose(name):
    fingers, flex, tilt = CASES[name]
    graft.pose(fingers)
    for side, P in graft.SIDES.items():
        # Hand local X is transverse (flexion), Z is palm normal (side deviation).
        pb = arm.pose.bones[P+'Hand']; pb.rotation_mode='QUATERNION'
        pb.rotation_quaternion = Quaternion((1,0,0),math.radians(flex)) @ Quaternion((0,0,1),math.radians(tilt))
    bpy.context.view_layer.update()

def evaluated(ob):
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh()
    coords = [ob.matrix_world @ v.co for v in me.vertices]
    me.calc_loop_triangles()
    polys = [list(p.vertices) for p in me.loop_triangles]
    ev.to_mesh_clear()
    return coords, polys

def signed_samples(side, region='fitted'):
    coords, polys = evaluated(bpy.data.objects['MainSnow.'+side])
    tree = BVHTree.FromPolygons(coords, polys)
    jc, jp = evaluated(judge)
    tag = judge.data.attributes.get('cuff_side'); etag = judge.data.attributes.get('cuff_edge')
    if region=='fitted':
        ids = {i for i in range(len(jc)) if tag.data[i].value == (1 if side=='R' else 2)}
    else:
        h,B=FRAMES[side]; ids=set()
        for i,v in enumerate(judge.data.vertices):
            q=B.transposed()@(judge.matrix_world@v.co-h)
            if not (-.035<q.y<.035 and q.x*q.x+q.z*q.z<.085**2): continue
            if (region=='black' and max(COLS[i])<graft.SLEEVE_DARK) or (region=='white' and min(COLS[i])>graft.CUFF_LIGHT and np.ptp(COLS[i])<graft.CUFF_NEUTRAL): ids.add(i)
    edgeids = {i for i in ids if etag.data[i].value}
    inner = judge.data.attributes.get('cuff_inner')
    innerids = {i for i in ids if inner.data[i].value}
    samples = [(jc[i],i in edgeids,i in innerids) for i in ids]
    # Triangle interiors matter as much as vertex clearance.
    for f in jp:
        if all(i in ids for i in f):
            for i,j in zip(f,f[1:]+f[:1]): samples.append(((jc[i]+jc[j])*.5,i in edgeids and j in edgeids,i in innerids and j in innerids))
            samples.append((sum((jc[i] for i in f),Vector())/len(f),False,all(i in innerids for i in f)))
    result=[]
    for q,edge,inside in samples:
        hit,n,_,dist=tree.find_nearest(q)
        signed = dist if (q-hit).dot(n)>=0 else -dist
        result.append((signed,edge,list(q),inside))
    return result

def section_segments(coords, polys, t):
    segments=[]
    for poly in polys:
        hits=[]
        for i,j in zip(poly,poly[1:]+poly[:1]):
            a,b=coords[i],coords[j]
            if (a.y-t)*(b.y-t)<0:
                q=a+(b-a)*((t-a.y)/(b.y-a.y)); hits.append((q.x,q.z))
            elif abs(a.y-t)<1e-7: hits.append((a.x,a.z))
        if len(hits)>=2: segments.append((hits[0],hits[1]))
    return segments

def sections():
    # True triangle/plane cuts every 5 mm, rather than a vertex cloud in a thick slice.
    result={}
    jc,jp=evaluated(judge)
    tag=judge.data.attributes['cuff_side']
    for side in graft.SIDES:
        h,B=FRAMES[side]; inv=B.transposed()
        coords,polys=evaluated(bpy.data.objects['MainSnow.'+side])
        local=[inv@(q-h) for q in coords]
        jlocal=[inv@(q-h) for q in jc]
        white={i for i in range(len(jc)) if tag.data[i].value==(1 if side=='R' else 2)}
        cuffpolys=[p for p in jp if all(i in white for i in p)]
        rows=[]
        for mm in range(-30,21,5):
            t=mm/1000
            if mm==-20: t+=1e-6
            if mm==0: t-=1e-6
            skin=section_segments(local,polys,t)
            cuff=section_segments(jlocal,cuffpolys,t)
            values=[]
            if skin:
                a=np.array([s[0] for s in skin]); b=np.array([s[1] for s in skin]); v=b-a
                for seg in cuff:
                    for f in [0,.25,.5,.75,1]:
                        p=np.array(seg[0])*(1-f)+np.array(seg[1])*f
                        u=np.clip(np.sum((p-a)*v,axis=1)/np.maximum(np.sum(v*v,axis=1),1e-20),0,1)
                        dist=np.linalg.norm(p-(a+u[:,None]*v),axis=1).min()
                        # Ray crossing even/odd determines whether a point is inside the skin section.
                        hits=((a[:,1]>p[1])!=(b[:,1]>p[1])) & (p[0] < a[:,0]+(p[1]-a[:,1])*v[:,0]/np.where(abs(v[:,1])>1e-15,v[:,1],1e-15))
                        values.append(-dist if np.count_nonzero(hits)%2 else dist)
            rows.append({'mm':mm,'min_mm':round(min(values)*1000,3) if values else None,'max_mm':round(max(values)*1000,3) if values else None,
                         'cuff_segments':len(cuff),'skin_segments':len(skin)})
        result[side]=rows
    return result

def metrics(names):
    report={'cases':{},'sections_rest':None}
    for name in names:
        set_pose(name); report['cases'][name]={}
        for side in graft.SIDES:
            samples=signed_samples(side); edge=[s[0] for s in samples if s[1]]
            inneredge=[s[0] for s in samples if s[1] and s[3]]
            result={'min_mm':round(min(s[0] for s in samples)*1000,3),'max_mm':round(max(s[0] for s in samples)*1000,3),
                    'edge_min_mm':round(min(edge)*1000,3) if edge else None,'edge_max_mm':round(max(edge)*1000,3) if edge else None,
                    'negative_samples':sum(s[0]<-.00005 for s in samples),'samples':len(samples),
                    'worst_point':min(samples,key=lambda s:s[0])[2]}
            result['inner_edge_min_mm']=round(min(inneredge)*1000,3)
            result['inner_edge_max_mm']=round(max(inneredge)*1000,3)
            report['cases'][name][side]=result
            for region in ['black','white']:
                others=signed_samples(side,region)
                result[region]={'min_mm':round(min(s[0] for s in others)*1000,3),'max_mm':round(max(s[0] for s in others)*1000,3),
                                'negative_samples':sum(s[0]<-.00005 for s in others)}
        print('METRIC',name,json.dumps(report['cases'][name]),flush=True)
    set_pose('flex+00'); report['sections_rest']=sections()
    print('SECTIONS',json.dumps(report['sections_rest']),flush=True)
    (OUT/'clearance.json').write_text(json.dumps(report,indent=2))

def renders(names):
    sc=graft.setup_render(600); sc.render.image_settings.file_format='PNG'
    sc.render.resolution_percentage=100
    cam=bpy.data.objects.new('ReviewCamera',bpy.data.cameras.new('ReviewCamera')); sc.collection.objects.link(cam); sc.camera=cam
    cam.data.lens=52; cam.data.clip_start=.001
    lights=[]
    for name,power,size in [('Key',12,.25),('Fill',6,.35)]:
        ob=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA')); ob.data.energy=power; ob.data.shape='DISK'; ob.data.size=size
        sc.collection.objects.link(ob); lights.append(ob)
    for case in names:
        set_pose(case)
        for side in graft.SIDES:
            h,B=FRAMES[side]; x,y,z=[B.col[i] for i in range(3)]
            target=h+y*.003
            for view,direction in [('top',z),('side',x if side=='R' else -x),('opening',(y*.9+z*.4).normalized())]:
                cam.location=target+direction*.30
                cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
                for i,light in enumerate(lights):
                    light.location=target+direction*.19+y*(.1 if i==0 else -.12)+z*.10
                    light.rotation_euler=(target-light.location).to_track_quat('-Z','Y').to_euler()
                sc.render.filepath=str(OUT/f'{case}-{side}-{view}.png'); bpy.ops.render.render(write_still=True)
        # Player is in front (-Y), looking at the judge's wrists from ~1.2 m, eye height 1.15 m.
        target=(FRAMES['R'][0]+FRAMES['L'][0])*.5
        cam.location=Vector((0,-1.2,1.15)); cam.data.lens=30
        cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
        for i,light in enumerate(lights):
            light.data.energy=100 if i==0 else 50
            light.location=Vector((-.5 if i==0 else .5,-.7,1.6))
            light.rotation_euler=(target-light.location).to_track_quat('-Z','Y').to_euler()
        sc.render.resolution_x=1400; sc.render.resolution_y=800
        sc.render.filepath=str(OUT/f'{case}-seat.png'); bpy.ops.render.render(write_still=True)
        sc.render.resolution_x=sc.render.resolution_y=600; cam.data.lens=52
        lights[0].data.energy=12; lights[1].data.energy=6
        print('RENDERED',case,flush=True)

args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['metrics']
names=args[1:] or list(CASES)
if args[0]=='debug':
    mat=bpy.data.materials.new('DebugCuff'); mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.03,.5,.08,1)
    judge.data.materials.append(mat); tag=judge.data.attributes['cuff_side']
    for p in judge.data.polygons:
        if all(tag.data[i].value for i in p.vertices): p.material_index=len(judge.data.materials)-1
    OUT=OUT/'debug'; OUT.mkdir(exist_ok=True); renders(names)
elif args[0]=='renders': renders(names)
elif args[0]=='sections':
    set_pose('flex+00'); data=sections(); (OUT/'sections.json').write_text(json.dumps(data,indent=2)); print('SECTIONS',json.dumps(data),flush=True)
else: metrics(names)
