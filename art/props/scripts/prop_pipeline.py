"""Sequential, GPU-only prop delivery. Run Blender -- <kind> prepare|finish|manual.
Writes only art/props and Unity Art/Props. No scene or prefab mutation.
"""
import bpy,bmesh,sys,json,math,shutil
from pathlib import Path
from mathutils import Vector,Matrix
import numpy as np
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[1]
for skill in ['blender-asset-qa','blender-game-optimization','blender-texture-baking','blender-export-pipelines']:
    sys.path.insert(0,str(REPO/'.agents/skills'/skill/'scripts'))
import qa_check,mesh_stats,bake_maps,export_asset
_device=bake_maps._set_device
def gpu_only(sc,device):
    backend=_device(sc,'GPU')
    if backend not in ('OPTIX','CUDA'):raise RuntimeError('NVIDIA GPU required; CPU baking prohibited')
    assert sc.cycles.device=='GPU'
    return backend
bake_maps._set_device=gpu_only
kind,mode=sys.argv[sys.argv.index('--')+1:][:2]
name={'banc-juge':'BancJuge'}.get(kind,kind.capitalize())
folder=ROOT/kind;review=folder/'review';texdir=folder/'textures';dest=REPO/'unity/Assets/Dubito/Art/Props'/name
for p in [review,texdir,dest]:p.mkdir(parents=True,exist_ok=True)
bpy.context.preferences.filepaths.save_version=0
def write(n,value):(review/n).write_text(json.dumps(value,indent=2),encoding='utf8')
def bounds(obs):
    bpy.context.view_layer.update();pts=[o.matrix_world@v.co for o in obs for v in o.data.vertices]
    return Vector([min(p[k] for p in pts) for k in range(3)]),Vector([max(p[k] for p in pts) for k in range(3)])
def select(obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    bpy.context.view_layer.objects.active=obs[-1]
def cleanup(o):
    bm=bmesh.new();bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7)
    bmesh.ops.dissolve_degenerate(bm,edges=list(bm.edges),dist=1e-8)
    loose=[v for v in bm.verts if not v.link_faces]
    if loose:bmesh.ops.delete(bm,geom=loose,context='VERTS')
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free();o.data.update()
def unwrap(o):
    select([o])
    for layer in list(o.data.uv_layers):o.data.uv_layers.remove(layer)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(76),island_margin=.004,margin_method='FRACTION',area_weight=.25)
    bpy.ops.object.mode_set(mode='OBJECT')
def bake(o,label,high=None,extrusion=.01):
    result=bake_maps.run(low=o.name,high=[high.name] if high else None,maps=['normal','basecolor','roughness','metallic'],
                         res=2048,samples=16,margin_px=16,extrusion=extrusion,out=str(texdir),name=label,device='GPU')
    assert result['device'] in ('OPTIX','CUDA')
    m=bpy.data.materials.new('M_'+label);nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');images={}
    for key,suffix,socket in [('normal','N','Normal'),('basecolor','BC','Base Color'),('roughness','R','Roughness'),('metallic','M','Metallic')]:
        p=texdir/f'T_{label}_{suffix}.png';im=bpy.data.images.load(str(p),check_existing=True);im.colorspace_settings.name='sRGB' if key=='basecolor' else 'Non-Color'
        images[key]=im;node=nt.nodes.new('ShaderNodeTexImage');node.image=im
        if key=='normal':
            nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(node.outputs['Color'],nm.inputs['Color']);nt.links.new(nm.outputs['Normal'],bs.inputs[socket])
        else:nt.links.new(node.outputs['Color'],bs.inputs[socket])
        shutil.copyfile(p,dest/p.name);im.pack();im.filepath='//textures/'+p.name
    # Unity URP metallic R, smoothness A. Linear scalar data throughout.
    arrays={}
    for key in ['metallic','roughness']:
        a=np.empty(2048*2048*4,dtype=np.float32);images[key].pixels.foreach_get(a);arrays[key]=a.reshape(-1,4)[:,0]
    a=np.zeros((2048*2048,4),dtype=np.float32);a[:,0]=arrays['metallic'];a[:,3]=1-arrays['roughness']
    im=bpy.data.images.new('T_'+label+'_MetallicSmoothness',2048,2048,alpha=True,is_data=True);im.pixels.foreach_set(a.ravel())
    im.filepath_raw=str(texdir/(im.name+'.png'));im.file_format='PNG';im.save();shutil.copyfile(im.filepath_raw,dest/Path(im.filepath_raw).name)
    o.data.materials.clear();o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=0
    return result
def qa(obs):
    result=qa_check.run(objects=[o.name for o in obs],eps=.001,tol=.002)
    write('qa.json',result);print('QA',json.dumps({'pass':result['pass'],'errors':result['errors'],'warnings':result['warnings']}),flush=True)
    return result
def render(obs):
    sc=bpy.context.scene
    for o in list(sc.objects):
        if o.name.startswith('QA_'):bpy.data.objects.remove(o,do_unlink=True)
    lo,hi=bounds(obs);center=(lo+hi)/2;size=max(hi-lo)
    sc.render.engine='BLENDER_EEVEE';sc.render.resolution_x=sc.render.resolution_y=768;sc.render.resolution_percentage=100
    sc.eevee.taa_render_samples=48;sc.render.image_settings.file_format='PNG';sc.view_settings.view_transform='AgX'
    if not sc.world:sc.world=bpy.data.worlds.new('World')
    sc.world.use_nodes=True;bg=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs['Color'].default_value=(.22,.22,.22,1);bg.inputs['Strength'].default_value=.5
    cam=bpy.data.objects.new('QA_Camera',bpy.data.cameras.new('QA_Camera'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=size*1.18
    for n,loc,power in [('Key',(2,-3,4),500),('Fill',(-3,-1,2),220),('Rim',(1,3,3),650)]:
        d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=power*size*size;d.shape='DISK';d.size=size*2.5;l=bpy.data.objects.new('QA_'+n,d);sc.collection.objects.link(l);l.location=center+Vector(loc)*size;l.rotation_euler=(center-l.location).to_track_quat('-Z','Y').to_euler()
    views=[('front',(0,-1,0)),('back',(0,1,0)),('right',(1,0,0)),('bottom',(0,-.001,-1)),('three_quarter',(1,-2,.8)),('top',(0,-.001,1))]
    if kind=='lampe':views[4]=('three_quarter',(0,-2,-.65))
    def shot(n,dr):
        cam.location=center+Vector(dr).normalized()*size*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str(review/(n+'.png'));bpy.ops.render.render(write_still=True)
    for n,dr in views:shot(n,dr)
    wires=[];m=bpy.data.materials.new('QA_Wire');bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Base Color'].default_value=(.003,.003,.003,1)
    for o in obs:
        w=o.copy();w.data=o.data.copy();sc.collection.objects.link(w);w.data.materials.clear();w.data.materials.append(m)
        for p in w.data.polygons:p.material_index=0
        md=w.modifiers.new('Wire','WIREFRAME');md.thickness=size*.00055;md.offset=1;wires.append(w)
    shot('wire',(1,-2,.6))
    for w in wires:bpy.data.objects.remove(w,do_unlink=True)
def finish(obs):
    result=qa(obs)
    write('mesh-stats.json',mesh_stats.run(objects=[o.name for o in obs],budget='pc'))
    lo,hi=bounds(obs);write('summary.json',dict(asset=name,triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in obs),dimensions_blender_m=list(hi-lo),min=list(lo),max=list(hi),objects=[dict(name=o.name,origin=list(o.location),materials=[m.name for m in o.data.materials]) for o in obs],qa_pass=result['pass'],qa_errors=result['errors'],qa_warnings=result['warnings']))
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/(kind+'.blend')))
    if not result['pass']:raise RuntimeError('QA failed; export withheld')
    write('export.json',export_asset.run(preset='unity',objects=[o.name for o in obs],out=str(dest/(name+'.fbx')),no_anim=True))
    render(obs);bpy.ops.wm.save_as_mainfile(filepath=str(folder/(kind+'.blend')))
if mode=='prepare':
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1
    bpy.ops.import_scene.gltf(filepath=str(folder/'meshy-7'/(kind+'-meshy7.glb')))
    high=next(o for o in sc.objects if o.type=='MESH');high.data.transform(high.matrix_world);high.parent=None;high.matrix_world.identity();high.name='HIGH_'+name
    lo,hi=bounds([high]);calibration={}
    if kind=='chaise':
        hit,loc,n,idx=high.ray_cast(Vector((0,-.08,hi.z+1)),Vector((0,0,-1)));assert hit and n.z>.7,(hit,loc,n)
        factor=.45/(loc.z-lo.z);pivot=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
        high.data.transform(Matrix.Scale(factor,4)@Matrix.Translation(-pivot));calibration=dict(seat_source_z=loc.z,scale=factor,seat_height_m=.45)
    else:
        # The public side is +Y in the GLB. Rotate 180deg to Blender -Y / Unity +Z.
        # Stage upper surface measured by a ray in the clear left aisle.
        hit,loc,n,idx=high.ray_cast(Vector((.77,0,hi.z+1)),Vector((0,0,-1)));assert hit and n.z>.7,(hit,loc,n)
        stage=loc.z;deskverts=[v.co for v in high.data.vertices if v.co.z>stage+.15]
        deskwidth=max(v.x for v in deskverts)-min(v.x for v in deskverts)
        sx=2.6/deskwidth;sy=sx
        # Calibrated piecewise Z: stage=.30, desk top=1.50 m.
        for v in high.data.vertices:
            v.co.x=-((v.co.x-(lo.x+hi.x)/2)*sx);v.co.y=-((v.co.y-(lo.y+hi.y)/2)*sy)
            v.co.z=(v.co.z-lo.z)*.3/(stage-lo.z) if v.co.z<=stage else .3+(v.co.z-stage)*1.2/(hi.z-stage)
        calibration=dict(stage_source_z=stage,desk_width_source=deskwidth,desk_width_m=2.6,stage_height_m=.3,desk_above_stage_m=1.2,public_side='Blender -Y / Unity +Z')
    high.data.update();cleanup(high);high['source']='Meshy 7 multi-view PBR; original GLB retained unchanged'
    col=bpy.data.collections.new('HIGH');sc.collection.children.link(col)
    for c in list(high.users_collection):c.objects.unlink(high)
    col.objects.link(high)
    low=high.copy();low.data=high.data.copy();low.name='SM_'+name
    export=bpy.data.collections.new('EXPORT');sc.collection.children.link(export);export.objects.link(low)
    # A fine voxel union removes folded/internal scan faces before reduction.
    # 2mm chair / 4mm bench resolution is far below the visible turned profiles.
    select([low]);md=low.modifiers.new('CleanSurface','REMESH');md.mode='VOXEL';md.voxel_size=.002 if kind=='chaise' else .004
    md.use_smooth_shade=True;bpy.ops.object.modifier_apply(modifier=md.name)
    md=low.modifiers.new('GameBudget','DECIMATE');target=8000 if kind=='chaise' else 15000
    md.ratio=target/sum(len(p.vertices)-2 for p in low.data.polygons);md.use_collapse_triangulate=True
    bpy.ops.object.modifier_apply(modifier=md.name);cleanup(low)
    for p in low.data.polygons:p.use_smooth=True
    low.data.materials.clear();low.data.materials.append(bpy.data.materials.new('M_'+name+'_BakeTarget'))
    unwrap(low)
    write('calibration.json',calibration)
    # Preserve a checkpoint before any bake; dense source hidden for reviews only.
    high.hide_render=True;high.hide_set(True)
    qa(low and [low]);bpy.ops.wm.save_as_mainfile(filepath=str(folder/(kind+'.blend')))
    render([low]);print('PREPARED',json.dumps(calibration),flush=True)
elif mode=='finish':
    bpy.ops.wm.open_mainfile(filepath=str(folder/(kind+'.blend')))
    low=bpy.data.objects['SM_'+name];high=bpy.data.objects['HIGH_'+name]
    # Source checks deliberately omit pairwise work on the dense source; game mesh gets the complete check.
    write('high-qa.json',qa_check.run(objects=[high.name],max_tris=100000,uv=False))
    high.hide_render=False;high.hide_set(False)
    result=bake(low,name,high,extrusion=.012 if kind=='chaise' else .018);write('bake.json',result)
    high.hide_render=True;high.hide_set(True)
    finish([low])
elif mode=='manual':
    bpy.ops.wm.open_mainfile(filepath=str(folder/(kind+'.blend')))
    if kind=='horloge':
        # Load the external artwork afresh: old packed copies could still be white.
        m=bpy.data.materials['M_Horloge_Cadran'];nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
        im=bpy.data.images.load(str(texdir/'T_Horloge_Cadran.png'),check_existing=False);im.colorspace_settings.name='sRGB';im.pack();im.filepath='//textures/T_Horloge_Cadran.png'
        tx=next(n for n in nt.nodes if n.type=='TEX_IMAGE');tx.image=im;nt.links.new(tx.outputs['Color'],bs.inputs['Base Color'])
        m.diffuse_color=(.8469,.7913,.6584,1)
        shutil.copyfile(texdir/'T_Horloge_Cadran.png',dest/'T_Horloge_Cadran.png')
        objects=[o for o in bpy.data.collections['EXPORT'].objects if o.type=='MESH']
        finish(objects)
    elif kind=='marteau':
        for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
        sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1
        col=bpy.data.collections.get('EXPORT') or bpy.data.collections.new('EXPORT')
        if col.name not in sc.collection.children:sc.collection.children.link(col)
        def linear(v):return v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4
        def color(h):return tuple(linear(int(h[j:j+2],16)/255) for j in (0,2,4))+(1,)
        brass=bpy.data.materials.new('M_Marteau_Laiton_Source');bs=next(n for n in brass.node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Base Color'].default_value=color('C9A24A');bs.inputs['Metallic'].default_value=1;bs.inputs['Roughness'].default_value=.28
        def wood(head):
            m=bpy.data.materials.new('M_Marteau_Wood_Source');nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
            tc=nt.nodes.new('ShaderNodeTexCoord');scale=nt.nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value=(3,48,48) if head else (48,48,3);nt.links.new(tc.outputs['Generated'],scale.inputs[0])
            noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=2.2;noise.inputs['Detail'].default_value=3;noise.inputs['Roughness'].default_value=.7;nt.links.new(scale.outputs['Vector'],noise.inputs['Vector'])
            ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements.remove(ramp.color_ramp.elements[1])
            for i,(pos,h) in enumerate([(.18,'472716'),(.38,'5D341B'),(.52,'6B3F22'),(.66,'7D4D2E'),(.82,'8B5A3C')]):
                e=ramp.color_ramp.elements[0] if i==0 else ramp.color_ramp.elements.new(pos);e.position=pos;e.color=color(h)
            nt.links.new(noise.outputs['Fac'],ramp.inputs[0]);nt.links.new(ramp.outputs['Color'],bs.inputs['Base Color'])
            rough=nt.nodes.new('ShaderNodeMapRange');rough.inputs['To Min'].default_value=.23;rough.inputs['To Max'].default_value=.36;nt.links.new(noise.outputs['Fac'],rough.inputs['Value']);nt.links.new(rough.outputs['Result'],bs.inputs['Roughness'])
            bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.13;bump.inputs['Distance'].default_value=.00014;nt.links.new(noise.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
            bs.inputs['Coat Weight'].default_value=.28;bs.inputs['Coat Roughness'].default_value=.22;m.use_fake_user=True
            return m
        def lathe(n,profile,segments,head):
            verts=[];rows=[];faces=[];indices=[]
            rot=Matrix.Rotation(math.pi/2,4,'Y') if head else Matrix.Identity(4)
            for r,z in profile:
                row=[]
                for i in range(1 if r==0 else segments):
                    a=i*math.tau/segments;v=rot@Vector((r*math.cos(a),r*math.sin(a),z))
                    if head:v.z+=.115
                    row.append(len(verts));verts.append(tuple(v))
                rows.append(row)
            for j,(a,b) in enumerate(zip(rows,rows[1:])):
                for i in range(segments):
                    k=(i+1)%segments;faces.append((a[0],b[i],b[k]) if len(a)==1 else (a[i],b[0],a[k]) if len(b)==1 else (a[i],b[i],b[k],a[k]));indices.append(int(head and j in (11,12,15,16)))
            me=bpy.data.meshes.new(n);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(n,me);col.objects.link(o)
            me.materials.append(wood(head));me.materials.append(brass) if head else None
            for p,i in zip(me.polygons,indices):p.material_index=i;p.use_smooth=True
            cleanup(o)
            bm=bmesh.new();bm.from_mesh(me)
            for e in bm.edges:
                if len(e.link_faces)==2:e.smooth=e.calc_face_angle()<math.radians(48)
            bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free();unwrap(o)
            return o
        head=[(0,-.067),(.039,-.067),(.050,-.064),(.055,-.058),(.055,-.056),(.052,-.055),(.052,-.053),(.055,-.052),(.055,-.050),(.050,-.043),(.044,-.036),(.049,-.031),(.052,-.028),(.054,-.014),(.055,0),(.054,.014),(.052,.028),(.049,.031),(.044,.036),(.050,.043),(.055,.050),(.055,.052),(.052,.053),(.052,.055),(.055,.056),(.055,.058),(.050,.064),(.039,.067),(0,.067)]
        handle=[(0,-.110),(.011,-.110),(.016,-.107),(.018,-.100),(.018,-.099),(.015,-.098),(.015,-.096),(.017,-.095),(.016,-.094),(.012,-.090),(.017,-.075),(.020,-.042),(.019,-.010),(.013,.032),(.018,.039),(.019,.045),(.019,.046),(.015,.047),(.015,.049),(.017,.050),(.014,.052),(.013,.069),(.018,.080),(.020,.086),(.018,.094),(.015,.098),(.014,.118),(0,.118)]
        objects=[lathe('SM_Marteau_Head',head,48,True),lathe('SM_Marteau_Handle',handle,32,False)]
        write('pre-bake-qa.json',qa_check.run(objects=[o.name for o in objects],eps=.001,tol=.002))
        reports=[]
        for o in objects:reports.append(bake(o,'Marteau_'+('Head' if 'Head' in o.name else 'Handle')))
        write('bake.json',reports);finish(objects)
    else:raise ValueError(kind)
elif mode=='verify':
    bpy.ops.wm.open_mainfile(filepath=str(folder/(kind+'.blend')))
    objects=[o for o in bpy.data.collections['EXPORT'].objects if o.type=='MESH']
    result=qa(objects);assert result['pass'],result['errors']
    lo,hi=bounds(objects);write('summary.json',dict(asset=name,triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objects),dimensions_blender_m=list(hi-lo),qa_pass=result['pass'],qa_warnings=result['warnings'],objects=[dict(name=o.name,origin=list(o.location),materials=[m.name for m in o.data.materials]) for o in objects]))
    write('mesh-stats.json',mesh_stats.run(objects=[o.name for o in objects],budget='pc'));render(objects)
else:raise ValueError(mode)
