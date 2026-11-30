"""Validate current evidence, Unity imports, texture payloads and LFS attributes."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image
root=Path(__file__).resolve().parents[1];repo=root.parents[1]
def read(p):
    raw=p.read_bytes();s=raw.decode('utf-16') if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else raw.decode('utf-8-sig')
    try:return json.loads(s)
    except json.JSONDecodeError:return [json.loads(line) for line in s.splitlines() if line.strip()]
def write(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf8')
imports=read(root/'unity-import-current.json') if (root/'unity-import-current.json').exists() else read(root/'unity-import.json')
assert len(imports)==5
console=read(root/'unity-console-current.json') if (root/'unity-console-current.json').exists() else read(root/'unity-console.json')
errors=read(root/'unity-errors-current.json') if (root/'unity-errors-current.json').exists() else read(root/'unity-errors.json')
assert console['groundTruth']['consoleErrors']==0 and errors['entries']==[]
assert not console['groundTruth']['compilationFailed'] and not console['groundTruth']['compiling']
records=[];files=[]
for kind in ['chaise','banc-juge','marteau','horloge','lampe']:
    name={'banc-juge':'BancJuge'}.get(kind,kind.capitalize());folder=root/kind;dest=repo/'unity/Assets/Dubito/Art/Props'/name
    qa=read(folder/'review/qa.json');summary=read(folder/'review/summary.json');rt=read(folder/'review/fbx-roundtrip.json')
    u=next(a for a in imports if a['asset'].endswith('/'+name+'.fbx'))
    assert qa['pass'] and summary['qa_pass'] and rt['pass']
    assert u['triangles']==summary['triangles']==rt['triangles']
    dims=summary['dimensions_blender_m'];ud=u['dimensions']
    assert all(abs(a-b)<1e-5 for a,b in zip(dims,[ud['x'],ud['z'],ud['y']]))
    assert all(m['hasNormals'] and m['hasUV'] for m in u['meshes'])
    assert all(m['shader']=='Universal Render Pipeline/Lit' for m in u['materials'])
    if name in ['Chaise','BancJuge','Marteau']:
        for m in u['materials']:
            for key in ['baseMap','normalMap','metallicSmoothnessMap']:
                p=repo/'unity'/m[key];assert p.exists() and Image.open(p).size==(2048,2048)
    if name=='Chaise':assert u['guid']=='5c4fc9bbb8504ab489a835eef3f1b164'
    if name=='Marteau':assert u['guid']=='db65b2a8b2b33b342b5dabd268543ceb'
    if name=='Horloge':
        assert u['guid']=='4e21fa27a674dae4aa746b6225287562'
        assert len(u['hands'])==2 and all(h['independentRotationTest'] for h in u['hands'])
        assert Image.open(dest/'T_Horloge_Cadran.png').getpixel((1024,1024))[:3]==(232,220,192)
    if name=='Lampe':assert u['guid']=='21323b01db72dde438fc7682d3e15952'
    for p in dest.iterdir():
        if p.is_file() and p.suffix!='.meta':assert p.with_name(p.name+'.meta').exists(),p
        if p.suffix=='.meta':assert p.with_suffix('').exists(),p
    for leaf in ['comparison.png','technical-sheet.png']:
        assert (folder/'review'/leaf).stat().st_size>1000
    write(folder/'review/unity-import.json',u)
    records.append(dict(asset=name,triangles=u['triangles'],dimensions_unity_m=ud,guid=u['guid'],qa_pass=True,roundtrip_pass=True,warnings=qa['warnings']))
for base in [root,repo/'unity/Assets/Dubito/Art/Props']:
    files.extend(p for p in base.rglob('*') if p.is_file() and p.suffix.lower() in ['.blend','.fbx','.glb','.png','.jpg','.jpeg'])
paths=[p.relative_to(repo).as_posix() for p in files]
data=subprocess.run(['git','check-attr','-z','filter','--',*paths],cwd=repo,capture_output=True,check=True).stdout.split(b'\0')
assert all(data[i+2]==b'lfs' for i in range(0,len(data)-1,3))
manifest=dict(date='2026-11-30',assets=records,console_errors=0,console_warnings=console['groundTruth']['consoleWarnings'],new_meshy_spend=0,reported_daily_meshy_credits=120,reported_meshy_balance=895,lfs_files=len(files),files=[dict(path=s,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p,s in zip(files,paths)])
write(root/'delivery-manifest.json',manifest)
for leaf,value in [('unity-import.json',imports),('unity-console.json',console),('unity-errors.json',errors)]:write(root/leaf,value)
for p in root.glob('*-current.json'):p.unlink()
print(json.dumps(dict(pass_=True,assets=5,lfs_files=len(files),console_errors=0,triangles={r['asset']:r['triangles'] for r in records})))
