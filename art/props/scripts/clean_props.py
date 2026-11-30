"""Remove superseded local scripts/logs with resolved-path containment checks."""
from pathlib import Path
import shutil,json
root=Path(__file__).resolve().parents[1]
def safe(p):
    p=p.resolve();assert p.is_relative_to(root.resolve()) and p!=root.resolve(),p
    return p
def remove(p):
    p=safe(p)
    if p.is_dir():shutil.rmtree(p)
    elif p.exists():p.unlink()
# Keep the dial authoring tool, updated for its new location, and run it separately.
p=root/'draw_dial.py'
if p.exists():
    text=p.read_text(encoding='utf8').replace("Path(__file__).resolve().parent/'horloge'", "Path(__file__).resolve().parents[1]/'horloge'")
    (root/'scripts/draw_dial.py').write_text(text,encoding='utf8')
for p in list(root.glob('*.py'))+list(root.glob('*.cs')):remove(p)
for p in list(root.rglob('*.log'))+list(root.rglob('*.blend1')):remove(p)
for p in list(root.rglob('__pycache__')):remove(p)
remove(root/'banc-juge/meshy-t2-abandon/duplicate-turn')
remove(root/'banc-juge/meshy-t2-abandon/prepare_banc_juge.py')
archive=root/'banc-juge/meshy-t2-abandon/meshy'
if (archive/'banc-juge.glb').exists() and list((archive/'fbx').rglob('*.fbx')):
    remove(archive/'banc-juge.zip')
for f in ['repair_mesh.py','repair_source_normals.py'] :remove(root/'scripts'/f)
for kind in ['chaise','banc-juge','marteau','horloge','lampe']:
    folder=root/kind;review=folder/'review'
    for p in list(review.glob('no-normal-*.png'))+list(review.glob('high-geometric-*.png'))+list(review.glob('source-*.png')):remove(p)
    for label,out in [('high-back.png','source-back.png'),('high-right.png','source-profile.png')]:
        p=review/label
        if p.exists():p.rename(review/out)
    remove(review/'source-normal-repair.json')
    if kind=='marteau':remove(review/'baking.json')
    if (folder/'asset-brief.md').exists():
        (folder/'asset-brief.md').write_text('# '+kind+'\n\nÉtat technique courant : [REPORT.md](../REPORT.md).\nSource éditable : `'+kind+'.blend`. Contrôles et planches : `review/`.\nScripts de cette reprise : `../scripts/`.\n',encoding='utf8')
    if kind=='marteau':
        for p in list((folder/'textures').glob('T_Marteau_Tete_*.png'))+list((folder/'textures').glob('T_Marteau_Manche_*.png')):remove(p)
for f in ['turned-delivery-manifest.json','quality-upload-session.json','source-inspection.json','unity-import-turned.json','unity-console-turned.json','unity-errors-turned.json']:
    remove(root/f)
print('Local cleanup complete; source GLBs and t2 results retained.')
