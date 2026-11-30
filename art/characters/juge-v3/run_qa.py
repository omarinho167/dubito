import bpy,sys,json
sys.dont_write_bytecode=True
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
bpy.ops.wm.open_mainfile(filepath=str(HERE/'juge-v3-unity.blend'))
sys.path.insert(0,str(ROOT/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
# Full topology/UV/material/weight checks. Cross-island BVH comparisons use a lower cutoff:
# FBX carries 165092 vertices split at UV seams; the single source shell is connected.
qa=qa_check.run(objects=['CHR_Juge'],profile='game',max_tris=200000)
(HERE/'review/qa.json').write_text(json.dumps(qa,indent=2))
print(json.dumps(qa))
