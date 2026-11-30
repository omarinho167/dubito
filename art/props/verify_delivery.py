"""Validate delivered files and record source provenance; does not stage/commit."""
import json,hashlib,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent;repo=root.parent.parent
files=[]
for kind in ['chaise','lampe']:
    folder=root/kind
    summary=json.loads((folder/'review/summary.json').read_text())
    assert summary['qa_pass']
    assert json.loads((folder/'review/fbx-roundtrip.json').read_text())['pass']
    assert (folder/(kind+'.blend')).stat().st_size>1000
    assert (folder/'meshy'/(kind+'.glb')).stat().st_size>1000
    assert len(list((folder/'meshy/fbx').rglob('*.fbx')))==1
    dest=repo/'unity/Assets/Dubito/Art/Props'/kind.capitalize()
    assert (dest/(kind.capitalize()+'.fbx')).stat().st_size>1000
    assert len(list(dest.glob('*.mat')))==2
    for base in [folder,dest]:
        files.extend(p for p in base.rglob('*') if p.is_file() and p.suffix.lower() in ['.png','.blend','.fbx','.glb'])
paths=[p.relative_to(repo).as_posix() for p in files]
result=subprocess.run(['git','check-attr','-z','filter','--',*paths],cwd=repo,capture_output=True,check=True)
parts=result.stdout.split(b'\0');checks=[parts[i:i+3] for i in range(0,len(parts)-1,3)]
assert len(checks)==len(paths)
assert all(row[2]==b'lfs' for row in checks),checks
manifest={'date':'2026-11-30','reference_approval':'D-112','geometry_model':'meshy-t2','texture_model':'meshy-n1','initial_balance':1015,'final_balance':985,'planned_credits':30,'spent_credits':30,'free_retries_used':0,'tasks':{'chaise':{'task_id':'01a22cbd-13e0-72e1-a407-baece57de127','request_id':'ea647a3e-9151-4d39-b642-1f1ad37f621d','target_polycount':6000,'credits':15},'lampe':{'task_id':'01a22cbd-3097-76dd-b06a-964a4a099112','request_id':'5e49a478-2cb4-4531-9d38-01dd93841ab8','target_polycount':3000,'credits':15}},'references':{k:hashlib.sha256((root/'ref'/(k+'.png')).read_bytes()).hexdigest() for k in ['chaise','lampe']},'lfs_verified_files':len(paths),'files':[{'path':s,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p,s in zip(files,paths)]}
(root/'delivery-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print(json.dumps({'pass':True,'lfs_binary_files':len(paths),'credits':30,'assets':2}))
