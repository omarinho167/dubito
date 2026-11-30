"""Meshy -> cleaned static props, QA, Unity FBX. Run in Blender, -- chaise|lampe."""
import bpy,bmesh,sys,json,math,shutil
sys.dont_write_bytecode=True
import numpy as np
from pathlib import Path
from mathutils import Vector,Matrix

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent.parent
kind=sys.argv[sys.argv.index('--')+1]
name=kind.capitalize();folder=ROOT/kind;review=folder/'review'
dest=REPO/'unity/Assets/Dubito/Art/Props'/name
dest.mkdir(parents=True,exist_ok=True);(folder/'textures').mkdir(exist_ok=True)
for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1;sc.unit_settings.length_unit='METERS'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.import_scene.gltf(filepath=str(folder/'meshy'/f'{kind}.glb'))
o=next(o for o in sc.objects if o.type=='MESH');o.data.transform(o.matrix_world);o.matrix_world.identity();o.parent=None;o.name='SM_'+name
source=o.copy();source.data=o.data.copy();source.name='HIGH_'+name
high=bpy.data.collections.new('HIGH');sc.collection.children.link(high);high.objects.link(source);high.hide_render=True;high.hide_viewport=True
source.hide_render=True;source.hide_set(True)
original_tris=sum(len(p.vertices)-2 for p in o.data.polygons)
img=next(n.image for m in o.data.materials for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image)
img=img.copy();img.name='T_'+name+'_BaseColor'
pixels=np.array(img.pixels[:],dtype=np.float32).reshape(img.size[1],img.size[0],4)
# Meshy's painted surface colors are retained, with their median aligned to ASSETS 6.
red=(pixels[:,:,0]>pixels[:,:,1]*1.35)&(pixels[:,:,2]>pixels[:,:,1]*.72)
if kind=='chaise':
    groups=[(~red,np.array([139,90,60])/255),(red,np.array([158,42,43])/255)]
else:groups=[(np.ones(red.shape,dtype=bool),np.array([201,162,74])/255)]
medians=[]
for mask,target in groups:
    median=np.median(pixels[:,:,:3][mask],axis=0);medians.append(median.tolist())
    pixels[:,:,:3][mask]=np.clip(pixels[:,:,:3][mask]*target/np.maximum(median,.01),0,1)
img.pixels.foreach_set(pixels.ravel());img.filepath_raw=str(folder/'textures'/f'T_{name}_BaseColor.png');img.file_format='PNG';img.save()
img.colorspace_settings.name='sRGB'

bm=bmesh.new();bm.from_mesh(o.data)
v0=len(bm.verts)
bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-6)
bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=1e-7)
loose=[v for v in bm.verts if not v.link_faces]
if loose:bmesh.ops.delete(bm,geom=loose,context='VERTS')
bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free()
o.data.update();bpy.context.view_layer.update()
lo=Vector([min(v.co[k] for v in o.data.vertices) for k in range(3)])
hi=Vector([max(v.co[k] for v in o.data.vertices) for k in range(3)])
seat=None
if kind=='chaise':
    hit,loc,n,idx=o.ray_cast(Vector((0,0,2)),Vector((0,0,-1)))
    assert hit and n.z>.8
    seat=float(loc.z);factor=.45/(seat-lo.z);pivot=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
else:
    factor=.45/max(hi.x-lo.x,hi.y-lo.y)
    # Stem axis from its upper vertices, independent of the shade's asymmetric bounds.
    stem=[v.co for v in o.data.vertices if v.co.z>hi.z-.03]
    pivot=Vector((sum(v.x for v in stem)/len(stem),sum(v.y for v in stem)/len(stem),hi.z))
for v in o.data.vertices:v.co=(v.co-pivot)*factor
o.data.update();bpy.context.view_layer.update()

def mat(n,color,metal,rough):
    m=bpy.data.materials.new(n);m.diffuse_color=(*color,1)
    bs=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
    tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=img;m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    return m
o.data.materials.clear()
if kind=='chaise':
    o.data.materials.append(mat('M_Chaise_BoisVerni',(139/255,90/255,60/255),0,.4))
    o.data.materials.append(mat('M_Chaise_VeloursRouge',(158/255,42/255,43/255),0,.83))
    uv=o.data.uv_layers.active.data
    for p in o.data.polygons:
        u=sum((uv[i].uv for i in p.loop_indices),Vector((0,0)))/len(p.loop_indices)
        xx=min(img.size[0]-1,max(0,int(u.x*img.size[0])));yy=min(img.size[1]-1,max(0,int(u.y*img.size[1])))
        p.material_index=int(red[yy,xx])
else:
    o.data.materials.append(mat('M_Lampe_Laiton',(201/255,162/255,74/255),1,.38))
    bulb=bpy.data.materials.new('M_Lampe_Ampoule');bs=next(x for x in bulb.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value=(1,.72,.32,1);bs.inputs['Roughness'].default_value=.3
    bs.inputs['Emission Color'].default_value=(1,.57,.17,1);bs.inputs['Emission Strength'].default_value=1.5
    o.data.materials.append(bulb)
    for p in o.data.polygons:
        c=p.center
        # The central lower bulb is part of Meshy's mesh, not a new external asset.
        p.material_index=int(math.hypot(c.x,c.y)<.057 and c.z<(-.452696-.17)*factor)
for p in o.data.polygons:p.use_smooth=True

# Meshy can orient a whole disconnected closed part inward. Recalc only guarantees
# consistency, so check each component's signed volume independently.
bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();seen=set()
uv=bm.loops.layers.uv.active
repairs=[]
for v in bm.verts:
    if v.index in seen:continue
    stack=[v];vs=[]
    while stack:
        q=stack.pop()
        if q.index in seen:continue
        seen.add(q.index);vs.append(q);stack.extend(e.other_vert(q) for e in q.link_edges)
    fs=set(f for v in vs for f in v.link_faces)
    if kind=='chaise' and len(vs)==408 and min(v.co.z for v in vs)>1:
        # Give the crest a 5 mm overhang beyond the posts: their original side
        # faces almost coincided and flickered after fixing the flipped crest.
        for q in vs:q.co.x*=1.025
        repairs.append('separated crest side faces from back posts')
    if all(len(e.link_faces)==2 for v in vs for e in v.link_edges):
        ref=vs[0].co
        volume=sum((f.verts[0].co-ref).dot((f.verts[1].co-ref).cross(f.verts[2].co-ref))/6 for f in fs)
        if volume<0:bmesh.ops.reverse_faces(bm,faces=list(fs));repairs.append('reversed closed component normals')
    if kind=='chaise' and len(vs)==18 and min(v.co.z for v in vs)>.98 and max(v.co.z for v in vs)<1.01:
        # Restore the small upper back rail omitted by Meshy: stretch that existing
        # timber to meet the cushion and crest, retaining its original footprint.
        zmin=min(v.co.z for v in vs);zmax=max(v.co.z for v in vs)
        for q in vs:
            q.co.z=.964+(q.co.z-zmin)/(zmax-zmin)*.051
            q.co.y-=.003
        # Use a wood sample from the same Meshy atlas rather than its grey artifact.
        wood=np.argwhere((~red)&(pixels[:,:,0]>.35)&(pixels[:,:,0]<.65)&(pixels[:,:,1]>.15)&(pixels[:,:,1]<.45))
        yy,xx=wood[len(wood)//2];cx=(xx+.5)/img.size[0];cy=(yy+.5)/img.size[1]
        for f in fs:
            f.material_index=0
            for j,l in enumerate(f.loops):l[uv].uv=(cx+(j%2)*.001,cy+(j//2)*.001)
        repairs.append('restored upper back wood rail from existing Meshy component')
for f in bm.faces:
    pts=[l[uv].uv for l in f.loops]
    area=abs(sum(pts[i].x*pts[(i+1)%len(pts)].y-pts[(i+1)%len(pts)].x*pts[i].y for i in range(len(pts))))
    if area<1e-12:
        # Local foot cap / solid-colored face: a tiny valid atlas triangle suffices.
        base=f.loops[0][uv].uv.copy()
        for j,l in enumerate(f.loops):l[uv].uv=base+Vector(((j==1)*.0002,(j==2)*.0002))
        repairs.append('repaired collapsed UV triangle')
bm.to_mesh(o.data);bm.free();o.data.update()

# Smooth small triangles while keeping deliberate hard edges.
bm=bmesh.new();bm.from_mesh(o.data)
for e in bm.edges:
    if len(e.link_faces)==2:e.smooth=e.calc_face_angle()<math.radians(48)
bm.to_mesh(o.data);bm.free();o.data.update()
bpy.context.view_layer.update()
if kind=='lampe':
    # The reference is a turned brass object. Meshy's irregular triangulation
    # makes azimuth-dependent normal dents: average only normals at nearby
    # (radius,height) positions on the same side of the profile. Preserve the
    # original geometry, lip silhouette and hard-edge normal groups.
    coords=np.array([o.data.vertices[l.vertex_index].co[:] for l in o.data.loops])
    normals=np.array([n.vector[:] for n in o.data.corner_normals])
    rr=np.linalg.norm(coords[:,:2],axis=1)
    radial=coords[:,:2]/np.maximum(rr[:,None],1e-8)
    nr=np.sum(normals[:,:2]*radial,axis=1);nz=normals[:,2]
    rz=np.stack([rr,coords[:,2]],axis=1);out=[]
    for i in range(len(normals)):
        d2=np.sum((rz-rz[i])**2,axis=1)
        keep=(d2<.035**2)&((nr*nr[i]+nz*nz[i])>.85)
        if not np.any(keep):
            out.append(tuple(normals[i]));continue
        w=np.exp(-d2[keep]/(2*.015**2))
        rmean=np.sum(nr[keep]*w)/np.sum(w);zmean=np.sum(nz[keep]*w)/np.sum(w)
        v=Vector((radial[i,0]*rmean,radial[i,1]*rmean,zmean)).normalized();out.append(tuple(v))
    assert np.isfinite(out).all()
    o.data.normals_split_custom_set(out)
    repairs.append('smoothed brass revolution-profile normals without changing geometry')
sys.path.insert(0,str(REPO/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
qa=qa_check.run(objects=[o.name],eps=.001,tol=.002)
(review/'qa.json').write_text(json.dumps(qa,indent=2),encoding='utf8')
sys.path.insert(0,str(REPO/'.agents/skills/blender-game-optimization/scripts'))
import mesh_stats
stats=mesh_stats.run(objects=[o.name],budget='pc')
(review/'mesh-stats.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
summary={'asset':name,'original_triangles':original_tris,'triangles':stats['total_tris'],'dimensions_m':list(o.dimensions),'pivot':'floor center' if kind=='chaise' else 'top of vertical stem','seat_height_m':.45 if seat else None,'shade_diameter_m':.45 if kind=='lampe' else None,'materials':[m.name for m in o.data.materials],'scale':list(o.scale),'qa_pass':qa['pass'],'qa_errors':qa['errors'],'qa_warnings':qa['warnings'],'source_texture_medians':medians,'cleanup_merged_vertices':v0-len(o.data.vertices),'repairs':repairs,'mesh_source':'Meshy meshy-t2 + meshy-n1','credits':15}
(review/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
print('SUMMARY',json.dumps(summary))

# Review rig only; no lights/cameras are exported to Unity.
sc.render.engine='BLENDER_EEVEE';sc.render.resolution_x=sc.render.resolution_y=768;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.world.color=(.15,.15,.15)
sc.view_settings.view_transform='AgX'
lo=Vector([min(v.co[k] for v in o.data.vertices) for k in range(3)]);hi=Vector([max(v.co[k] for v in o.data.vertices) for k in range(3)])
center=(lo+hi)/2;size=max(hi-lo)
cam=bpy.data.objects.new('QA_Camera',bpy.data.cameras.new('QA_Camera'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.type='ORTHO';cam.data.ortho_scale=size*1.22
for n,loc,power in [('QA_Key',(2,-3,4),260),('QA_Fill',(-3,-1,2),90),('QA_Rim',(1,3,3),350)]:
    d=bpy.data.lights.new(n,'AREA');d.energy=power*size*size;d.shape='DISK';d.size=size*2
    l=bpy.data.objects.new(n,d);sc.collection.objects.link(l);l.location=center+Vector(loc)*size;l.rotation_euler=(center-l.location).to_track_quat('-Z','Y').to_euler()
views=[('front',(0,-1,.05)),('right',(1,0,.05)),('back',(0,1,.05)),('three_quarter',(1,-2,.8)),('top',(0,-.001,1)),('bottom',(0,-.001,-1))]
for n,dr in views:
    cam.location=center+Vector(dr).normalized()*size*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str(review/(n+'.png'));bpy.ops.render.render(write_still=True)
# EEVEE wire overlay, rendered over the same mesh.
wiremat=bpy.data.materials.new('QA_Wire');bs=next(x for x in wiremat.node_tree.nodes if x.type=='BSDF_PRINCIPLED');bs.inputs['Base Color'].default_value=(.005,.005,.005,1)
wire=o.copy();wire.data=o.data.copy();wire.name='QA_Wire';sc.collection.objects.link(wire);wire.data.materials.clear();wire.data.materials.append(wiremat)
for p in wire.data.polygons:p.material_index=0
md=wire.modifiers.new('Wire','WIREFRAME');md.thickness=size*.0007;md.offset=1
cam.location=center+Vector((1,-2,.8)).normalized()*size*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str(review/'wire.png');bpy.ops.render.render(write_still=True)
bpy.data.objects.remove(wire,do_unlink=True)
img.pack();img.filepath='//textures/'+f'T_{name}_BaseColor.png'
bpy.ops.wm.save_as_mainfile(filepath=str(folder/f'{kind}.blend'))
shutil.copyfile(folder/'textures'/f'T_{name}_BaseColor.png',dest/f'T_{name}_BaseColor.png')
img.filepath=str(dest/f'T_{name}_BaseColor.png')
if qa['pass']:
    sys.path.insert(0,str(REPO/'.agents/skills/blender-export-pipelines/scripts'))
    import export_asset
    r=export_asset.run(preset='unity',objects=[o.name],out=str(dest/f'{name}.fbx'),no_anim=True)
    (review/'export.json').write_text(json.dumps(r,indent=2),encoding='utf8');assert r['ok']
else:print('EXPORT BLOCKED: fix QA errors first')
