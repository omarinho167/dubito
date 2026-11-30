import bpy,sys,json,os
sys.dont_write_bytecode=True
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
bpy.ops.wm.open_mainfile(filepath=os.environ.get('JUGE_BLEND',str(HERE/'juge-v3-unity.blend')))
sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
# Full topology/UV/material/weight checks. Cross-island BVH comparisons use a lower cutoff:
# FBX carries 165092 vertices split at UV seams; the single source shell is connected.
qa=qa_check.run(objects=['CHR_Juge'],profile='game',max_tris=200000)
output=HERE/'review'/os.environ.get('JUGE_METHOD','')
output.mkdir(parents=True,exist_ok=True)
(output/'qa.json').write_text(json.dumps(qa,indent=2))
print(json.dumps(qa))
