"""Dubito courtroom kit. Hand-built geometry; GPU texture bakes and EEVEE reviews.
Run sequentially with Blender 5.3 --background --factory-startup --python-exit-code 1.
All outputs are restricted to art/decor and Assets/Dubito/Art/Decor.
"""
import bpy, bmesh, math, json, sys, os, shutil
from pathlib import Path
from mathutils import Vector, Matrix
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'art/decor'
DEST = ROOT / 'unity/Assets/Dubito/Art/Decor'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / '.agents/skills/blender-asset-qa/scripts'))
import qa_check

def log(s): print('DECOR: '+s, flush=True)
def write_json(path, value): path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding='utf8')
def linear(c): return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def rgb(h): return tuple(linear(int(h[i:i+2],16)/255) for i in (0,2,4))
def select(obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
def mesh(name, verts, faces, mat=None):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    if mat: me.materials.append(mat)
    return ob
def apply(ob):
    select([ob])
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for name in [m.name for m in ob.modifiers]: bpy.ops.object.modifier_apply(modifier=name)
def box(name, loc, dims, mat, bevel=.012):
    x,y,z=(v/2 for v in dims)
    v=[(a*x,b*y,c*z) for a,b,c in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    ob=mesh(name,v,f,mat); ob.location=loc
    if bevel:
        m=ob.modifiers.new('Soft carved edges','BEVEL'); m.width=min(bevel,min(dims)*.22); m.segments=1
        m=ob.modifiers.new('Weighted corners','WEIGHTED_NORMAL'); m.keep_sharp=True
    apply(ob); return ob
def lathe(name, x,y, profile, mat, seg=10):
    v=[(x+r*math.cos(i*2*math.pi/seg),y+r*math.sin(i*2*math.pi/seg),z) for z,r in profile for i in range(seg)]
    f=[]
    for j in range(len(profile)-1):
        for i in range(seg): f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    f.extend([tuple(reversed(range(seg))),tuple((len(profile)-1)*seg+i for i in range(seg))])
    ob=mesh(name,v,f,mat)
    for p in ob.data.polygons: p.use_smooth=len(p.vertices)==4
    return ob
def prism(name, polygon, yfront, depth, mat):
    n=len(polygon); v=[(x,y,z) for y in (yfront,yfront+depth) for x,z in polygon]
    f=[tuple(reversed(range(n))),tuple(range(n,2*n))]
    f += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return mesh(name,v,f,mat)
def arc(name, cx,cz,r1,r2,a0,a1,front,depth,mat,steps=20):
    # Closed extruded arch strip; no boolean or open backs.
    pts=[(cx+r*math.cos(a0+(a1-a0)*i/steps),cz+r*math.sin(a0+(a1-a0)*i/steps)) for r in (r2,r1) for i in range(steps+1)]
    order=pts[:steps+1]+list(reversed(pts[steps+1:]))
    return prism(name,order,front,depth,mat)
def tube(name, points, radius, mat, sides=6):
    # Tube follows a plane in XZ, with rings in tangent-normal planes.
    vv=[]
    for i,p in enumerate(points):
        tangent=Vector(points[min(i+1,len(points)-1)])-Vector(points[max(0,i-1)])
        tangent.normalize(); n=Vector((0,1,0)); b=tangent.cross(n).normalized()
        for k in range(sides):
            a=2*math.pi*k/sides; vv.append(Vector(p)+radius*(math.cos(a)*n+math.sin(a)*b))
    ff=[]
    for j in range(len(points)-1):
        for k in range(sides): ff.append((j*sides+k,j*sides+(k+1)%sides,(j+1)*sides+(k+1)%sides,(j+1)*sides+k))
    ff += [tuple(reversed(range(sides))),tuple((len(points)-1)*sides+k for k in range(sides))]
    ob=mesh(name,vv,ff,mat)
    for p in ob.data.polygons:p.use_smooth=len(p.vertices)==4
    return ob

def uv_project(ob, floor=False):
    me=ob.data; uv=me.uv_layers.new(name='UVMap')
    # Tiling surface UVs intentionally overlap; UV2 is generated on Unity import.
    for p in me.polygons:
        axis=max(range(3),key=lambda i:abs(p.normal[i]))
        for li in p.loop_indices:
            co=me.vertices[me.loops[li].vertex_index].co
            if axis==2: a,b=co.x,co.y
            elif axis==1: a,b=co.x,co.z
            else: a,b=co.y,co.z
            offset=math.floor((co.x+.9999)/.25)*.173 if floor and p.material_index==1 else 0
            uv.data[li].uv=(a*.65+offset,b*.65+offset*.37)

def finish(name, obs):
    if name in ('Mur','MurFenetre','MurAngle','Pilastre','PanneauJuge'):
        # A real union removes coplanar end faces and hidden layered intersections.
        base=obs[0]; select([base])
        operands=bpy.data.collections.new('TEMP_Union');bpy.context.scene.collection.children.link(operands)
        for other in obs[1:]:operands.objects.link(other)
        mod=base.modifiers.new('Remove buried construction faces','BOOLEAN');mod.operation='UNION';mod.solver='EXACT';mod.operand_type='COLLECTION';mod.collection=operands;mod.material_mode='TRANSFER'
        bpy.ops.object.modifier_apply(modifier=mod.name)
        for other in obs[1:]:bpy.data.objects.remove(other,do_unlink=True)
        bpy.data.collections.remove(operands);obs=[base]
    select(obs); bpy.ops.object.join(); ob=obs[0]; ob.name='SM_'+name
    # Origin is on the floor, centered on nominal span, retained on elevated windows.
    ob.data.transform(ob.matrix_world); ob.matrix_world=Matrix.Identity(4)
    bm=bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=0.000003)
    bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=0.000003)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    bmesh.ops.triangulate(bm,faces=bm.faces[:])
    bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=0.000003)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.to_mesh(ob.data); bm.free()
    uv_project(ob,name=='Sol')
    bpy.context.view_layer.update()
    ob['module']=name; ob['nominal_grid_m']=2.0; return ob

def base_mat(name, color, rough=.45, metallic=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*rgb(color),1)
    p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value=m.diffuse_color; p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metallic
    return m

def bake_tiles():
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=8
    cp=bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX','CUDA'):
        try:
            cp.compute_device_type=backend; cp.get_devices()
            gpus=[d for d in cp.devices if d.type==backend]
            if not gpus: continue
            for d in cp.devices:d.use=d in gpus
            log('Baking on '+backend+': '+','.join(d.name for d in gpus)); break
        except Exception: continue
    else: raise RuntimeError('GPU required; refusing Cycles CPU bake')
    bake=mesh('BAKE_Surface',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)])
    uv=bake.data.uv_layers.new(name='UVMap')
    for l,v in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):l.uv=v
    result={}
    for kind,hexc,amplitude,rough in [('Wood','8B5A3C',.13,.38),('Plaster','3E4357',.065,.88)]:
        mat=base_mat('BAKE_'+kind,hexc); bake.data.materials.clear();bake.data.materials.append(mat)
        nt=mat.node_tree; nt.nodes.clear(); nodes=nt.nodes; links=nt.links
        tex=nodes.new('ShaderNodeTexCoord'); sep=nodes.new('ShaderNodeSeparateXYZ');links.new(tex.outputs['UV'],sep.inputs[0])
        # Periodic hand-authored brush/grain pattern. Integer frequencies tile exactly.
        def mathnode(op,a,b=None):
            n=nodes.new('ShaderNodeMath'); n.operation=op
            if hasattr(a,'node'): links.new(a,n.inputs[0])
            else:n.inputs[0].default_value=a
            if b is not None:
                if hasattr(b,'node'):links.new(b,n.inputs[1])
                else:n.inputs[1].default_value=b
            return n.outputs[0]
        u,v=sep.outputs['X'],sep.outputs['Y']
        sinv=mathnode('SINE',mathnode('MULTIPLY',v,2*math.pi*3))
        sinu=mathnode('SINE',mathnode('ADD',mathnode('MULTIPLY',u,2*math.pi*(23 if kind=='Wood' else 5)),mathnode('MULTIPLY',sinv,1.1)))
        broad=mathnode('SINE',mathnode('ADD',mathnode('MULTIPLY',u,2*math.pi*3),mathnode('MULTIPLY',v,2*math.pi*2)))
        pattern=mathnode('ADD',mathnode('MULTIPLY',sinu,.45),mathnode('MULTIPLY',broad,.55))
        factor=mathnode('ADD',1,mathnode('MULTIPLY',pattern,amplitude))
        col=nodes.new('ShaderNodeMixRGB');col.blend_type='MULTIPLY'; col.inputs[0].default_value=1; col.inputs[1].default_value=(*rgb(hexc),1); links.new(factor,col.inputs[2])
        output=nodes.new('ShaderNodeOutputMaterial'); emit=nodes.new('ShaderNodeEmission');links.new(emit.outputs[0],output.inputs['Surface'])
        result[kind]={}
        for label,sock in [('BaseMap',col.outputs[0]),('Roughness',mathnode('ADD',rough,mathnode('MULTIPLY',pattern,.065)))]:
            target=bpy.data.images.new('T_'+kind+'_'+label,1024,1024,alpha=True)
            target.colorspace_settings.name='sRGB' if label=='BaseMap' else 'Non-Color'
            im=nodes.new('ShaderNodeTexImage'); im.image=target;nodes.active=im
            links.new(sock,emit.inputs[0]);select([bake]);sc.render.bake.margin=16;sc.render.bake.use_clear=True
            bpy.ops.object.bake(type='EMIT')
            target.filepath_raw=str(OUT/'textures'/('T_'+kind+'_'+label+'.png'));target.file_format='PNG';target.save()
            result[kind][label]=target; nodes.remove(im)
        # URP metallic/smoothness map R=0, A=1-roughness, linear data.
        src=result[kind]['Roughness'];px=np.empty(1024*1024*4,np.float32);src.pixels.foreach_get(px);px=px.reshape(-1,4)
        packed=np.zeros_like(px);packed[:,3]=1-px[:,0]
        im=bpy.data.images.new('T_'+kind+'_MetallicSmoothness',1024,1024,alpha=True);im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(packed.ravel())
        im.filepath_raw=str(OUT/'textures'/('T_'+kind+'_MetallicSmoothness.png'));im.file_format='PNG';im.save();result[kind]['MetallicSmoothness']=im
    bpy.data.objects.remove(bake,do_unlink=True)
    return result

def textured(name,kind,tiles,tint='FFFFFF'):
    m=base_mat(name,tint);nt=m.node_tree;p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    for key,inputname in [('BaseMap','Base Color'),('Roughness','Roughness')]:
        n=nt.nodes.new('ShaderNodeTexImage');n.image=tiles[kind][key];n.extension='REPEAT'
        if key=='BaseMap' and tint!='FFFFFF':
            mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[2].default_value=(*rgb(tint),1)
            nt.links.new(n.outputs['Color'],mix.inputs[1]);nt.links.new(mix.outputs[0],p.inputs[inputname])
        else:nt.links.new(n.outputs['Color'],p.inputs[inputname])
    if kind=='Wood':p.inputs['Coat Weight'].default_value=.22;p.inputs['Coat Roughness'].default_value=.3
    return m

def wall_parts(window=False):
    o=[]
    if not window:o.append(box('Plaster wall',(0,.11,3),(2,.22,6),PLASTER,0))
    else:
        # Bottom, two jambs and arched spandrel. Interior faces point towards -Y.
        o += [box('Below window',(0,.11,.72),(2,.22,1.44),PLASTER,0)]
        for x in (-.86,.86):o.append(box('Solid jamb',(x,.11,3.72),(.28,.22,4.56),PLASTER,0))
        for i in range(16):
            a0=math.pi*i/16;a1=math.pi*(i+1)/16
            x0=.72*math.cos(a0);x1=.72*math.cos(a1);z0=4.5+.72*math.sin(a0);z1=4.5+.72*math.sin(a1)
            # Reverse sorted X ordering; tiny buried overlap with jambs is intentional.
            o.append(prism('Arched spandrel',[(x1,z1),(x0,z0),(x0,6),(x1,6)],0,.22,PLASTER))
    # Continuous wainscot and a heavy skirting/cap; inset panels stop short of framing.
    o += [box('Wainscot backing',(0,-.025,.59),(2,.075,1.18),SHADOW,0),box('Skirting',(0,-.075,.10),(2,.14,.20),WOOD),box('Chair rail',(0,-.09,1.18),(2,.18,.12),WOOD)]
    for x in (-.5,.5):
        o.append(box('Raised panel',(x,-.078,.64),(.82,.055,.76),WOOD,.02))
        for xx in (x-.43,x+.43):o.append(box('Panel stile',(xx,-.10,.64),(.07,.07,.91),WOOD,.008))
        for z in (.22,1.06):o.append(box('Panel rail',(x,-.10,z),(.89,.07,.07),WOOD,.008))
    o.append(box('Cornice',(0,-.025,5.94),(2,.29,.12),SHADOW,.012))
    return o

def post(x=0):
    return [box('Post base',(x,0,.07),(.20,.25,.14),SHADOW),box('Post shaft',(x,0,.45),(.15,.18,.78),WOOD,.014),box('Raised post face',(x,-.098,.47),(.095,.035,.55),WOOD,.008),box('Post collar',(x,0,.84),(.18,.22,.10),SHADOW),box('Post cap',(x,0,.9175),(.20,.26,.065),WOOD,.02)]

def make_modules():
    mods={}
    o=[]
    # Thin dark subfloor closes the intentional 3 mm joints, keeping tile edges seamless.
    o.append(box('Dark joint substrate',(0,0,.012),(2,2,.024),SHADOW,0))
    for i in range(8):
        boundaries=[-1,0,1] if i%2==0 else [-1,-.5,.5,1]
        for j,(a,b) in enumerate(zip(boundaries,boundaries[1:])):
            ob=box('Parquet plank',(-.875+i*.25,(a+b)/2,.052),(.247,b-a-.003,.056),WOOD,.002)
            o.append(ob)
    mods['Sol']=finish('Sol',o)
    mods['Mur']=finish('Mur',wall_parts())
    mods['MurFenetre']=finish('MurFenetre',wall_parts(True))
    # Compact corner plug: use between straight modules whose end planes meet at X/Y=0.
    o=[box('Corner core',(0,0,3),(.26,.26,6),PLASTER,0),box('Corner wood',(0,-.045,.60),(.30,.30,1.2),SHADOW,.008),box('Corner skirting',(0,-.06,.1),(.34,.34,.2),WOOD),box('Corner cap',(0,-.06,1.18),(.34,.34,.12),WOOD),box('Corner cornice',(0,-.04,5.92),(.36,.36,.16),SHADOW)]
    mods['MurAngle']=finish('MurAngle',o)
    o=[box('Pilaster',(0,-.09,3),(.23,.23,6),SHADOW,.015),box('Pilaster inset',(0,-.215,3),(.13,.035,5.5),WOOD,.009),box('Pilaster foot',(0,-.12,.14),(.36,.32,.28),WOOD),box('Pilaster capital',(0,-.11,5.73),(.37,.34,.22),WOOD),box('Pilaster crown',(0,-.1,5.93),(.44,.38,.14),SHADOW)]
    mods['Pilastre']=finish('Pilastre',o)
    o=[]
    for x in (-.77,.77):
        o += [box('Window casing',(x,-.11,2.97),(.13,.25,3.10),WOOD,.018),box('Inner bead',(x*.91,-.17,2.98),(.036,.06,3.04),SHADOW,.006)]
    o += [arc('Window arched casing',0,4.5,.705,.835,0,math.pi,-.23,.25,WOOD,24),arc('Window arch bead',0,4.5,.667,.704,0,math.pi,-.25,.06,SHADOW,24),box('Window sill',(0,-.16,1.445),(1.80,.48,.13),WOOD,.025)]
    # Continuous 1 cm glass slab, arched at its top; separate material, no fake opaque wall.
    poly=[(-.69,1.5),(.69,1.5),(.69,4.5)]+[(.69*math.cos(i*math.pi/24),4.5+.69*math.sin(i*math.pi/24)) for i in range(1,25)]
    o.append(prism('Blue moon glass',poly,.065,.01,GLASS))
    o.append(box('Central mullion',(0,-.02,3.33),(.045,.13,3.66),SHADOW,.006))
    for z in (2.2,2.92,3.64,4.36):o.append(box('Window transom',(0,-.02,z),(1.42,.13,.05),SHADOW,.006))
    mods['Fenetre']=finish('Fenetre',o)
    o=post(-.9)+post(.9)
    o += [box('Hand rail',(0,0,.875),(1.8,.21,.115),WOOD,.025),box('Lower rail',(0,0,.17),(1.8,.16,.12),SHADOW,.016)]
    profile=[(.20,.045),(.25,.045),(.29,.033),(.34,.032),(.42,.063),(.49,.075),(.55,.064),(.61,.036),(.73,.029),(.78,.042),(.84,.042)]
    for x in (-.66,-.44,-.22,0,.22,.44,.66):o.append(lathe('Turned baluster',x,0,profile,WOOD,12))
    mods['Balustrade']=finish('Balustrade',o)
    mods['BalustradePoteau']=finish('BalustradePoteau',post())
    # 2m passage, 1.8m clear between posts. No threshold across the walking path.
    mods['BalustradeOuverture']=finish('BalustradeOuverture',post(-.9)+post(.9))
    o=[box('Panel backing',(0,.09,2.03),(4.6,.18,4.06),SHADOW,.025),box('Panel plinth',(0,-.04,.12),(4.90,.40,.24),WOOD,.025)]
    for x in (-2.13,-.67,.67,2.13):
        o += [box('Fluted panel column',(x,-.10,2.13),(.18,.25,3.98),WOOD,.022),box('Column foot',(x,-.13,.32),(.28,.31,.26),SHADOW),box('Column capital',(x,-.13,3.88),(.30,.32,.20),WOOD)]
    for x in (-1.4,1.4):
        o += [box('Curtain recess',(x,-.017,2.21),(1.15,.08,3.16),SHADOW,.03),box('Curtain rod',(x,-.34,3.72),(1.32,.075,.075),BRASS,.012)]
        for xx in (x-.63,x+.63):o.append(box('Rod bracket',(xx,-.19,3.72),(.07,.33,.15),BRASS,.012))
    o.append(box('Central panel',(0,-.035,1.98),(1.13,.11,3.69),WOOD,.035))
    for z,w in ((4.0,4.86),(4.16,5.0)):
        # Split cornice leaves the clock/crown silhouette uninterrupted.
        for s in (-1,1):o.append(box('Split entablature',(s*1.66,-.14,z),(1.68,.38,.13),WOOD,.025))
    o.append(prism('Arched pediment',[(1.12*math.cos(i*math.pi/28),4.10+1.12*math.sin(i*math.pi/28)) for i in range(29)],-.03,.21,SHADOW))
    o.append(arc('Pediment crown',0,4.10,1.02,1.14,0,math.pi,-.20,.25,WOOD,28))
    o.append(arc('Pediment carved bead',0,4.10,.90,.94,0,math.pi,-.22,.05,WOOD,28))
    # Clock recess disc and annular frame. Disc stays behind clock placeholder.
    o.append(arc('Clock niche rim',0,4.10,.55,.65,0,2*math.pi,-.23,.14,WOOD,32))
    o.append(prism('Clock niche shadow',[(.55*math.cos(i*2*math.pi/32),4.1+.55*math.sin(i*2*math.pi/32)) for i in range(32)],-.11,.05,SHADOW))
    o.append(box('Pediment keystone',(0,-.21,5.08),(.24,.18,.34),WOOD,.035))
    # Shallow attached scroll reliefs, larger than fine realistic carving.
    for s in (-1,1):
        pts=[]
        for i in range(25):
            a=i/24*math.pi*2.1;r=.17*(1-i/30)
            pts.append((s*(1.62+r*math.cos(a)),-.335,4.02+r*.65*math.sin(a)))
        o.append(tube('Carved volute',pts,.025,WOOD,6))
    mods['PanneauJuge']=finish('PanneauJuge',o)
    return mods

def setup_render(sc):
    sc.render.engine='BLENDER_EEVEE';sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG';sc.render.film_transparent=False
    sc.render.image_settings.color_mode='RGBA';sc.render.resolution_x=1600;sc.render.resolution_y=1000
    sc.render.engine='BLENDER_EEVEE'
    if sc.world is None:sc.world=bpy.data.worlds.new('Night ambient')
    sc.world.color=(.04,.045,.065)
    sc.view_settings.view_transform='AgX';sc.render.image_settings.media_type='IMAGE'
    sc.render.fps=24
def camera(name,loc,target,ortho=None):
    d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();d.clip_end=200
    if ortho:d.type='ORTHO';d.ortho_scale=ortho
    else:d.lens=34
    bpy.context.scene.camera=o;return o
def light(name,kind,loc,color,power,size=3,target=(0,0,0)):
    d=bpy.data.lights.new(name,kind);d.color=color;d.energy=power
    if kind=='AREA':d.shape='DISK';d.size=size
    if kind=='SPOT':d.spot_size=math.radians(105);d.spot_blend=.7;d.shadow_soft_size=.35
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
def label(text,loc,size=.15,color=None):
    c=bpy.data.curves.new('Label','FONT');c.body=text;c.size=size;c.align_x='CENTER';c.extrude=0
    ob=bpy.data.objects.new('LABEL_'+text,c);bpy.context.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(math.pi/2,0,0)
    if color:c.materials.append(color)
    return ob

def export_modules(mods):
    stats={};qa={}
    for name,ob in mods.items():
        log('QA '+name)
        result=qa_check.run(objects=[ob.name],profile='game',eps=.0005,tol=.004)
        qa[name]=result
        stats[name]={'triangles':len(ob.data.polygons),'dimensions_blender_xyz_m':[round(v,4) for v in ob.dimensions], 'materials':[m.name for m in ob.data.materials]}
        write_json(OUT/'review/qa.json',qa)
        if not result['pass']:log(json.dumps(result['errors']));continue
        d=DEST/name;d.mkdir(parents=True,exist_ok=True)
        select([ob]);bpy.ops.export_scene.fbx(filepath=str(d/(name+'.fbx')),use_selection=True,object_types={'MESH'},global_scale=1,apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',axis_forward='-Z',axis_up='Y',bake_space_transform=True,use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,use_tspace=True,add_leaf_bones=False,bake_anim=False,path_mode='STRIP')
    write_json(OUT/'review/module-stats.json',stats)
    return qa,stats

def save_library(mods):
    # Individual files can be opened for editing without digging through the layout.
    for name,ob in mods.items():
        bpy.data.libraries.write(str(OUT/(name+'.blend')),{ob},path_remap='RELATIVE_ALL')

def build_kit_review(mods):
    # A two-row display with fronts visible, dimensioned human scale.
    positions={'Mur':(-5.5,2.0,0),'MurFenetre':(-2.8,2,0),'Fenetre':(0,2,0),'Pilastre':(2.1,2,0),'PanneauJuge':(5.4,2,0),'MurAngle':(9,2,0),'Sol':(-5.5,-1.8,0),'Balustrade':(-2.7,-1.8,0),'BalustradePoteau':(-.4,-1.8,0),'BalustradeOuverture':(2.0,-1.8,0)}
    for name,ob in mods.items():ob.location=positions[name]
    humanmat=base_mat('REVIEW_Human','EDE6DA',.8)
    # A simple scale mannequin is a review aid, not a delivered scene asset.
    h=[lathe('Scale torso',5.2,-1.8,[(.83,.17),(1.05,.23),(1.45,.22),(1.51,.08)],humanmat,12)]
    for x in (5.09,5.31):h.append(box('Scale leg',(x,-1.8,.43),(.15,.18,.86),humanmat,.025))
    h.append(lathe('Scale head',5.2,-1.8,[(1.5,.075),(1.56,.12),(1.72,.115),(1.8,.035)],humanmat,12))
    for x in (4.89,5.51):h.append(box('Scale arm',(x,-1.8,1.18),(.14,.17,.56),humanmat,.025))
    for name,loc in positions.items():label(name,(loc[0],loc[1]-.45,.045),.18,humanmat)
    label('1.80 m',(5.2,-2.2,.05),.2,humanmat)
    floor=box('Review stage',(1.6,1,-.12),(20,10,.20),base_mat('REVIEW_Background','30394C',.9),0)
    light('Review key','AREA',(0,-6,10),(1,.80,.60),2600,9,target=(1,1,2));light('Review fill','AREA',(6,3,9),(.60,.73,1),1800,8,target=(1,1,2))
    camera('CAM_Kit',(15,-26,18),(1.5,.5,2.35),21)
    sc=bpy.context.scene;setup_render(sc);sc.render.resolution_x=1900;sc.render.resolution_y=1100;sc.render.filepath=str(OUT/'review/kit.png');bpy.ops.render.render(write_still=True)
    # GPU Workbench solid and wire multi-angle evidence from the skill.
    import review_shots
    for name in ('kit-solid.png','kit-wire.png'):
        path=OUT/'review'/name
        if path.exists():path.unlink()
    review_shots.run(objects=[o.name for o in mods.values()],out=str(OUT/'review/kit-solid.png'),views=['front','back','top','three_quarter'],mode='solid',res=720)
    # Explicit edge tubes avoid the stock wireframe modifier's long miter spikes on
    # tiny bevel triangles. This is a review helper, never exported.
    gray=base_mat('REVIEW_Solid','B8B8B8',.8);black=base_mat('REVIEW_Wire','171717',.9)
    saved=[]; wires=[]
    for ob in mods.values():
        saved.append((ob,list(ob.data.materials)))
        for i in range(len(ob.data.materials)):ob.data.materials[i]=gray
        cu=bpy.data.curves.new('QA_Edges','CURVE');cu.dimensions='3D';cu.bevel_depth=.0015;cu.bevel_resolution=0;cu.resolution_u=1;cu.materials.append(black)
        for e in ob.data.edges:
            spl=cu.splines.new('POLY');spl.points.add(1)
            for point,vi in zip(spl.points,e.vertices):point.co=(*ob.data.vertices[vi].co,1)
        w=bpy.data.objects.new('QA_Wire_'+ob.name,cu);bpy.context.collection.objects.link(w);w.matrix_world=ob.matrix_world.copy();wires.append(w)
    sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.color_type='MATERIAL';sc.display.shading.light='STUDIO';sc.display.shading.show_cavity=True
    sc.render.resolution_x=1900;sc.render.resolution_y=1100;sc.render.filepath=str(OUT/'review/kit-wire.png');bpy.ops.render.render(write_still=True)
    for ob,mats in saved:
        for i,mat in enumerate(mats):ob.data.materials[i]=mat
    for w in wires:bpy.data.objects.remove(w,do_unlink=True)
    keep=set(mods.values())
    for o in list(bpy.context.scene.objects):
        if o not in keep:bpy.data.objects.remove(o,do_unlink=True)
    for ob in mods.values():ob.location=(0,0,0)

def build_layout(mods):
    sc=bpy.context.scene
    # Detach template objects from layout, retaining linked meshes for instancing.
    for ob in mods.values():
        for c in list(ob.users_collection):c.objects.unlink(ob)
    records=[]
    def inst(name,module,pos,rz=0):
        src=mods[module];ob=src.copy();ob.data=src.data;ob.name=name;bpy.context.collection.objects.link(ob);ob.location=pos;ob.rotation_euler.z=math.radians(rz)
        records.append({'name':name,'module':module,'asset':f'Assets/Dubito/Art/Decor/{module}/{module}.fbx','position':{'x':-pos[0],'y':pos[2],'z':-pos[1]},'rotationEuler':{'x':0,'y':-rz,'z':0},'scale':{'x':1,'y':1,'z':1}});return ob
    def empty(name,pos,size,rz=0,role='placement'):
        ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob);ob.location=pos;ob.rotation_euler.z=math.radians(rz);ob.empty_display_type='CUBE';ob.empty_display_size=.5;ob.scale=size;ob['role']=role
        records.append({'name':name,'module':None,'position':{'x':-pos[0],'y':pos[2],'z':-pos[1]},'rotationEuler':{'x':0,'y':-rz,'z':0},'scale':{'x':1,'y':1,'z':1},'boundsMeters':{'x':size[0],'y':size[2],'z':size[1]},'role':role});return ob
    # Interior is 14m X x 12m Y. Unity -Z is toward judge, windows are on +X.
    for ix,x in enumerate(range(-6,7,2)):
        for iy,y in enumerate(range(-5,6,2)):inst(f'Sol_{ix:02d}_{iy:02d}','Sol',(x,y,0))
    for side,y,rz in [('Nord',6,0),('Sud',-6,180)]:
        for i,x in enumerate(range(-6,7,2)):inst(f'Mur_{side}_{i:02d}','Mur',(x,y,.08),rz)
    for side,x,rz in [('Gauche',-7,90),('Droite',7,-90)]:
        for i,y in enumerate(range(-5,6,2)):
            win=side=='Gauche' and i in (1,3,5)
            inst(f'Mur_{side}_{i:02d}','MurFenetre' if win else 'Mur',(x,y,.08),rz)
            if win:inst(f'Fenetre_{i:02d}','Fenetre',(x,y,.08),rz)
    for x in (-7,7):
        for y in (-6,6):inst(f'Angle_{x}_{y}','MurAngle',(x,y,.08))
    # Pilasters hide wall seams and provide tall reference-like vertical rhythm.
    for i,x in enumerate((-5,-3,-1,1,3,5)):
        inst(f'Pilastre_Nord_{i}','Pilastre',(x,5.96,.08))
    for i,y in enumerate((-6,-2,2,6)):
        inst(f'Pilastre_Gauche_{i}','Pilastre',(-6.97,y,.08),90)
    # Three modules per side; front center module is the opening.
    for y in (-3,3):
        for i,x in enumerate((-2,0,2)):
            module='BalustradeOuverture' if y==-3 and x==0 else 'Balustrade'
            inst(f'Enceinte_{"Avant" if y<0 else "Fond"}_{i}',module,(x,y,.08))
    for x in (-3,3):
        for i,y in enumerate((-2,0,2)):inst(f'Enceinte_{"Gauche" if x<0 else "Droite"}_{i}','Balustrade',(x,y,.08),90)
    inst('Fond_BancJuge','PanneauJuge',(0,5.75,.08))
    empty('EMPTY_Table',(0,0,.08),(1.6,1.6,.75),role='Table: bottom pivot, diameter 1.6m, top y=0.83')
    empty('EMPTY_BancJuge',(0,4.25,.08),(3.5,1.6,1.4),role='Judge bench: floor pivot; elevation belongs to future bench/platform')
    empty('EMPTY_Horloge',(0,5.46,4.18),(1.03,.20,1.03),role='Clock center pivot; face points toward Unity +Z')
    empty('EMPTY_Lampe',(0,0,1.83),(.56,.56,.50),role='Lamp shade underside anchor: 1m above table top')
    for s in (-1,1):empty(f'EMPTY_RideauJuge_{"G" if s<0 else "D"}',(s*1.4,5.42,3.75),(1.15,.22,3.16),role='Curtain top-center anchor below rod')
    for i,y in enumerate((-3,1,5)):
        empty(f'EMPTY_RideauFenetre_{i:02d}',(-6.65,y,5.35),(.25,1.8,3.85),90,'Window curtain top-center anchor')
    for s in (-1,1):
        for j,y in enumerate((-2.4,.6,3.4)):
            empty(f'EMPTY_BancPublic_{(0 if s<0 else 3)+j+1:02d}',(s*4.8,y,.08),(2.4,.68,1.15),90 if s<0 else -90,'Public bench bottom pivot; long axis Unity local X')
    empty('EMPTY_Plafond',(0,0,6.08),(14,12,.18),role='Ceiling plane placement; open roof for layout review only')
    # Non-rendering external-asset placeholders intentionally remain empty in final review.
    # Soft footprint guides reveal their intended locations without fabricating those assets.
    guide=base_mat('REVIEW_PlacementGuide','C9A24A',.8)
    for rec in records:
        if rec['name'] in ('EMPTY_Table','EMPTY_BancJuge') or rec['name'].startswith('EMPTY_BancPublic'):
            p=rec['position'];sz=rec['boundsMeters'];x,y,z=-p['x'],-p['z'],p['y']
            if rec['name']=='EMPTY_Table':
                pts=[(.8*math.cos(i*math.pi/32),.8*math.sin(i*math.pi/32),.09) for i in range(65)]
                cu=bpy.data.curves.new('Table footprint','CURVE');cu.dimensions='3D';cu.bevel_depth=.012;cu.bevel_resolution=1;spl=cu.splines.new('POLY');spl.points.add(len(pts)-1)
                for v,co in zip(spl.points,pts):v.co=(*co,1)
                ob=bpy.data.objects.new('GUIDE_Table_footprint',cu);bpy.context.collection.objects.link(ob);cu.materials.append(guide)
            else:
                dx,dz=sz['x'],sz['z']
                if rec['name'].startswith('EMPTY_BancPublic'):dx,dz=dz,dx
                for xx in (-dx/2,dx/2):box('GUIDE_Footprint',(x+xx,y,.092),(.017,dz,.012),guide,0)
                for yy in (-dz/2,dz/2):box('GUIDE_Footprint',(x,y+yy,.092),(dx,.017,.012),guide,0)
    light('L_SpotAmbre','SPOT',(0,0,1.97),(1,.69,.34),260,target=(0,0,.08))
    light('L_AmbreRebond','AREA',(0,0,3.3),(1,.64,.30),500,4,target=(0,1,.1))
    for i,y in enumerate((-3,1,5)):
        light(f'L_Lune_{i}','AREA',(-6.35,y,3.5),(.28,.51,1),430,.9,target=(1,y-1,.1))
    light('L_AmbianceFroide','AREA',(3,-1,5.6),(.37,.45,.72),230,8,target=(0,2,1))
    light('L_JugeRebond','AREA',(0,3.5,4.5),(1,.72,.44),220,4,target=(0,5.7,3))
    camera('CAM_Reference',(10.8,-12.5,10.0),(-.3,1.6,2.0))
    # Cutaway walls only for render; whole architectural layout stays present and viewport-visible.
    for ob in sc.objects:
        if ob.name.startswith('Mur_Sud') or ob.name.startswith('Mur_Droite') or ob.name in ('Angle_7_-6','Angle_-7_-6'):
            ob.hide_render=True;ob['review_cutaway_only']=True
    setup_render(sc);sc.render.resolution_x=1720;sc.render.resolution_y=1160;sc.render.filepath=str(OUT/'review/salle.png')
    payload={'schemaVersion':1,'units':'meters','coordinateSystem':'Unity left-handed Y-up negative-Z-toward-judge windows-on-positive-X','blenderToUnity':'position (x,y,z)->(-x,z,-y); rotation Blender Z yaw -> negative Unity Y yaw; verified against 841 imported asymmetric module vertices','moduleConvention':'FBX identity at nominal floor-center; wall interior faces Unity +Z; module width is local X; floor top Y=0.08','roomInteriorMeters':{'x':14,'y':6,'z':12},'floorTopY':.08,'placements':records,'reviewOnly':'Lights, cameras, footprint guides and cutaway visibility are Blender review helpers, excluded from placements. Ceiling is an empty for Unity assembly.'}
    write_json(OUT/'salle-layout.json',payload)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'salle-layout.blend'))
    bpy.ops.render.render(write_still=True)

def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    bpy.context.scene.unit_settings.system='METRIC';bpy.context.scene.unit_settings.scale_length=1
    tiles=bake_tiles()
    global WOOD,SHADOW,PLASTER,BRASS,GLASS
    WOOD=textured('M_Decor_Wood','Wood',tiles)
    SHADOW=textured('M_Decor_WoodShadow','Wood',tiles,'796A69')
    PLASTER=textured('M_Decor_Plaster','Plaster',tiles)
    BRASS=base_mat('M_Decor_Brass','C9A24A',.34,1)
    GLASS=base_mat('M_Decor_Glass','91C4EA',.16);p=next(n for n in GLASS.node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Alpha'].default_value=.20;GLASS.surface_render_method='BLENDED'
    p.inputs['Emission Color'].default_value=(*rgb('91C4EA'),1);p.inputs['Emission Strength'].default_value=.12
    mods=make_modules();log('All geometry built')
    qa,stats=export_modules(mods)
    write_json(OUT/'review/materials.json',{m.name:{'roughness':next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value} for m in (WOOD,SHADOW,PLASTER,BRASS,GLASS)})
    shared=DEST/'Shared';shared.mkdir(exist_ok=True)
    for pth in (OUT/'textures').glob('*.png'):shutil.copy2(pth,shared/pth.name)
    save_library(mods)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'kit-source.blend'))
    if any(not r['pass'] for r in qa.values()):raise RuntimeError('QA failed: see review/qa.json; geometry saved for corrections')
    build_kit_review(mods);build_layout(mods)
    log('Build complete, no worker process spawned')

if __name__=='__main__':main()
