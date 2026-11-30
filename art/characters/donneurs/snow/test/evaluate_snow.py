import bpy, math, json, sys, re, argparse, warnings
sys.dont_write_bytecode=True
warnings.filterwarnings('ignore',category=DeprecationWarning)
from pathlib import Path
from mathutils import Vector, Matrix
from collections import Counter
ROOT=Path(r'C:/Users/sleep/Desktop/Dubito')
OUT=ROOT/'art/characters/donneurs/snow/test'
args=argparse.ArgumentParser();args.add_argument('--full',action='store_true');args.add_argument('--pose');args=args.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
bpy.ops.wm.open_mainfile(filepath=str(OUT/'snow-intact-travail.blend'))
sc=bpy.context.scene;r=bpy.data.objects['RIG-Snow'];body=bpy.data.objects['GEO-snow-body']
bpy.context.preferences.filepaths.save_version=0
assets=json.loads((OUT/'actions.json').read_text())
for o in bpy.data.objects:
 if o.type in {'MESH','LIGHT'}:o.hide_render=o!=body
for c in bpy.data.collections:c.hide_render=False
body.hide_render=False;body.hide_set(False)
for m in body.modifiers:
 if m.type=='SUBSURF':m.levels=2;m.render_levels=2
source_images={i['name']:i['path'] for i in json.loads((OUT/'inventaire-brut.json').read_text(encoding='utf-8'))['images']}
for im in bpy.data.images:
 if im.source in {'FILE','TILED'}:
  im.filepath=str(OUT.parent/'textures'/source_images[im.name].replace('\\','/').rsplit('/',1)[-1])
  try:im.reload()
  except:pass
sc.render.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=128
sc.render.resolution_x=sc.render.resolution_y=800 if args.full else 500
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.film_transparent=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='None';sc.view_settings.exposure=0
sc.world=bpy.data.worlds.new('TEST-Fond');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.105,.125,.16,1)
sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.5
if hasattr(sc,'compositor_effects'):
 for e in sc.compositor_effects:e.enable_for_render=False
cam=bpy.data.objects.new('TEST-Camera',bpy.data.cameras.new('TEST-Camera'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.type='ORTHO';cam.data.lens=60;cam.data.clip_start=.01;cam.data.clip_end=20
neutral=bpy.data.materials.new('TEST-Neutre');neutral.use_nodes=True
bs=next(n for n in neutral.node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Base Color'].default_value=(.36,.40,.45,1);bs.inputs['Roughness'].default_value=.52
lights=[]
for n,offset,power,size in [('Principal',(.18,-.22,.35),3.3,.30),('Remplissage',(-.12,.2,.12),1.95,.25),('Paume',(.02,-.05,-.3),1.8,.25)]:
 ld=bpy.data.lights.new('TEST-'+n,'AREA');ld.energy=power;ld.shape='DISK';ld.size=size
 ob=bpy.data.objects.new('TEST-'+n,ld);sc.collection.objects.link(ob);lights.append((ob,Vector(offset)))
controls=[p for p in r.pose.bones if p.name.startswith('FK-Finger') or p.name.startswith('PalmCurl')]
baseline={p.name:p.matrix_basis.copy() for p in controls}
wrists={s:r.pose.bones['DEF-Wrist.'+s].matrix.copy() for s in ['L','R']}
S=Matrix.Diagonal((-1,1,1))
def reset():
 for p in controls:p.matrix_basis=baseline[p.name].copy()
 bpy.context.view_layer.update()
def asset(name):
 for c in assets[name]['curves']:
  match=re.match(r'pose.bones\["([^\"]+)"\]\.([a-z_]+)$',c['path'])
  if not match:continue
  bn,prop=match.groups()
  if prop not in {'rotation_euler','location','scale'}:continue
  getattr(r.pose.bones[bn],prop)[c['index']]=c['keys'][0][1]
 bpy.context.view_layer.update()
def mirror():
 for p in controls:
  if not p.name.endswith('.L'):continue
  q=r.pose.bones[p.name[:-1]+'R']
  orient=q.bone.matrix_local.to_3x3().inverted() @ S @ p.bone.matrix_local.to_3x3()
  q.matrix_basis=orient.to_4x4() @ p.matrix_basis @ orient.inverted().to_4x4()
 bpy.context.view_layer.update()
def pose(name):
 reset()
 if name!='pince':asset({'repos':'Hand Relaxed','poing':'Hand Fist','index':'Hand Point','plat':'Hand Flat'}[name])
 else:
  asset('Hand Relaxed')
  for j,v in enumerate([32,47,24],1):r.pose.bones[f'FK-Finger_Index{j}.L'].rotation_euler=(math.radians(v),0,0)
  for j,v in enumerate([10,25,18],1):r.pose.bones[f'FK-Finger_Thumb{j}.L'].rotation_euler=(math.radians(v),0,0)
  bpy.context.view_layer.update()
  # Optimise only the thumb FK controls; no joint translation, wrist or weights change.
  params=[('FK-Finger_Thumb1.L',i) for i in range(3)]+[('FK-Finger_Thumb2.L',0),('FK-Finger_Thumb3.L',0)]
  target=r.pose.bones['DEF-Finger_Index3.L'].tail.copy()+Vector((0,-.010,0))
  def cost():
   tip=r.pose.bones['DEF-Finger_Thumb3.L'].tail
   return (tip-target).length_squared
  for step in [20,10,5,2,1,.5]:
   step=math.radians(step)
   for iteration in range(6):
    improved=False
    for bn,axis in params:
     pb=r.pose.bones[bn];old=pb.rotation_euler[axis];best=cost();choice=old
     for v in [old-step,old+step]:
      if abs(v)>math.radians(90):continue
      pb.rotation_euler[axis]=v;bpy.context.view_layer.update();score=cost()
      if score<best:best=score;choice=v;improved=True
     pb.rotation_euler[axis]=choice;bpy.context.view_layer.update()
    if not improved:break
 mirror()

# Base-mesh inventory: whole faces distal to plane through DEF-Wrist head, normal its Y axis.
inventory={}
hand_verts={}
for side in ['L','R']:
 bone=r.data.bones['DEF-Wrist.'+side];normal=bone.matrix_local.to_3x3().col[1]
 ids={v.index for v in body.data.vertices if (v.co-bone.head_local).dot(normal)>=0}
 # Restrict to corresponding limb, excluding unrelated body vertices beyond an oblique plane.
 ids={i for i in ids if abs(body.data.vertices[i].co.z-bone.head_local.z)<.25 and abs(body.data.vertices[i].co.y-bone.head_local.y)<.25}
 faces=[p for p in body.data.polygons if all(i in ids for i in p.vertices)]
 vids=sorted({i for p in faces for i in p.vertices});hand_verts[side]=vids
 hist=Counter();sums=[];used=Counter();allhist=Counter()
 for i in vids:
  weights=[g for g in body.data.vertices[i].groups if g.weight>1e-6 and body.vertex_groups[g.group].name in r.data.bones and r.data.bones[body.vertex_groups[g.group].name].use_deform]
  hist[len(weights)]+=1;sums.append(sum(g.weight for g in weights));allhist[sum(g.weight>1e-6 for g in body.data.vertices[i].groups)]+=1
  for g in weights:used[body.vertex_groups[g.group].name]+=1
 inventory[side]=dict(plane_origin=list(bone.head_local),plane_normal=list(normal),faces=len(faces),quads=sum(len(p.vertices)==4 for p in faces),triangles=sum(len(p.vertices)-2 for p in faces),vertices=len(vids),influences_histogram=dict(hist),max_influences=max(hist),all_groups_max=max(allhist),weight_sum_min=min(sums),weight_sum_max=max(sums),weighted_bones=dict(used),subdivision_1_quads=sum(len(p.vertices) for p in faces),subdivision_2_quads=4*sum(len(p.vertices) for p in faces),bbones={b.name:b.bbone_segments for b in r.data.bones if b.use_deform and b.name.endswith('.'+side) and 'Finger' in b.name})
(OUT/'inventaire-mains.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
def view(side,angle):
 sign=1 if side=='L' else -1
 # Fixed physical frame for all poses, crop is intentionally unchanged.
 center=Vector((.775*sign,-.005,1.302))
 offsets={'dessus':Vector((0,.13,1)),'dessous':Vector((0,-.13,-1)),'profil':Vector((0,-1,.10))}
 z=offsets[angle].normalized();up=Vector((sign,0,0));right=up.cross(z).normalized();up=z.cross(right).normalized()
 cam.matrix_world=Matrix(((right.x,up.x,z.x,0),(right.y,up.y,z.y,0),(right.z,up.z,z.z,0),(0,0,0,1)))
 cam.location=center+z*.55;cam.data.ortho_scale=.265
 for ob,off in lights:
  off=Vector((off.x*sign,off.y,off.z));ob.location=center+off;ob.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler()
 bpy.context.view_layer.update()

pose_data={};render_list=[]
poses=[args.pose] if args.pose else ['repos','poing','index','pince','plat']
for name in poses:
 pose(name)
 pose_data[name]=dict(controls={p.name:dict(location=list(p.location),rotation_euler=list(p.rotation_euler),scale=list(p.scale)) for p in controls},active_correctives={k.name:k.value for k in body.data.shape_keys.key_blocks if k.value>1e-6},wrist_max_matrix_error=max(max(abs(r.pose.bones['DEF-Wrist.'+s].matrix[i][j]-wrists[s][i][j]) for i in range(4) for j in range(4)) for s in ['L','R']),tips={s:{f:list(r.pose.bones[f'DEF-Finger_{f}3.{s}'].tail) for f in ['Thumb','Index']} for s in ['L','R']})
 for side in ['L','R'] if args.full else ['L']:
  for mat in ['neutre','origine'] if args.full else ['neutre']:
   sc.view_layers[0].material_override=neutral if mat=='neutre' else None
   for angle in ['dessus','dessous','profil']:
    view(side,angle)
    rel=f'rendus/{name}-{side}-{mat}-{angle}.png' if args.full else f'apercus/{name}-{side}-{mat}-{angle}.png'
    sc.render.filepath=str(OUT/rel);(OUT/rel).parent.mkdir(exist_ok=True)
    bpy.ops.render.render(write_still=True);render_list.append(rel)
 if args.full:
  view('L','dessus');sc.view_layers[0].material_override=None
  bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'snow-pose-{name}.blend'))
(OUT/('poses-mesures.json' if args.full else 'apercus-mesures.json')).write_text(json.dumps(pose_data,indent=2),encoding='utf-8')
(OUT/('rendus.json' if args.full else 'apercus.json')).write_text(json.dumps(render_list,indent=2),encoding='utf-8')
import gpu
(OUT/'gpu-rendu.json').write_text(json.dumps(dict(engine=sc.render.engine,samples=sc.eevee.taa_render_samples,renderer=gpu.platform.renderer_get(),vendor=gpu.platform.vendor_get(),version=gpu.platform.version_get()),indent=2),encoding='utf-8')
print('COMPLETE',len(render_list),json.dumps(inventory),flush=True)
