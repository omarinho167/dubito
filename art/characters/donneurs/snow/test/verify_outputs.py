from pathlib import Path
from PIL import Image
import json,hashlib,math
OUT=Path(__file__).resolve().parent
poses=['repos','poing','index','pince','plat']
expected=[f'{p}-{s}-{m}-{a}.png' for p in poses for s in ['L','R'] for m in ['neutre','origine'] for a in ['dessus','dessous','profil']]
images=[]
for name in expected:
 path=OUT/'rendus'/name
 assert path.is_file() and path.stat().st_size>10000,path
 with Image.open(path) as im:assert im.size==(800,800);im.verify()
 images.append(dict(path='rendus/'+name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
measures=json.loads((OUT/'poses-mesures.json').read_text(encoding='utf-8'));assert set(measures)==set(poses)
errors={}
for p,d in measures.items():
 assert d['wrist_max_matrix_error']<1e-6,(p,d['wrist_max_matrix_error'])
 errs=[]
 for finger in ['Thumb','Index']:
  l=d['tips']['L'][finger];r=d['tips']['R'][finger]
  errs.append(math.dist([-l[0],l[1],l[2]],r))
 errors[p]=max(errs)
 assert errors[p]<1e-4,(p,errors[p])
sources=json.loads((OUT/'audit.json').read_text(encoding='utf-8'))
# Use repository location explicitly; the donor lives five levels below it.
judge=OUT.parents[4]/'art/characters/juge-v3/meshy/rig/rigged.fbx'
assert hashlib.sha256(judge.read_bytes()).hexdigest()==sources['judge_sha256']
source=OUT.parent/'snow_v4.2.blend';assert hashlib.sha256(source.read_bytes()).hexdigest()==(OUT/'source-sha256.txt').read_text().split()[0]
for name in ['planche-snow-mains.png']+[f'planche-{p}.png' for p in poses]+[f'snow-pose-{p}.blend' for p in poses]+['snow-intact-travail.blend','RAPPORT.md','verification-blends.json','gpu-rendu.json']:
 assert (OUT/name).is_file() and (OUT/name).stat().st_size>0,name
gpu=json.loads((OUT/'gpu-rendu.json').read_text());assert gpu['engine']=='BLENDER_EEVEE';assert '3070' in gpu['renderer']
result=dict(status='pass',final_images=images,final_images_count=len(images),source_snow_sha256_unchanged=True,source_judge_sha256_unchanged=True,wrist_error_max=max(d['wrist_max_matrix_error'] for d in measures.values()),tip_mirroring_error_max_m=errors,gpu=gpu,blend_copies=json.loads((OUT/'verification-blends.json').read_text()))
(OUT/'verification-finale.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
print('PASS: 60 images; 5 poses; source hashes intact; wrists unchanged; mirrored tips; NVIDIA GPU; 6 intact blend copies')
