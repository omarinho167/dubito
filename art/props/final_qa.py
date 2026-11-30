import bpy,sys,json
from pathlib import Path
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent.parent/'.agents/skills/blender-asset-qa/scripts'))
import qa_check
name=sys.argv[sys.argv.index('--')+1]
qa=qa_check.run(objects=['SM_'+name.capitalize()],eps=.001,tol=.002)
folder=root/name/'review'
(folder/'qa.json').write_text(json.dumps(qa,indent=2),encoding='utf8')
summary=json.loads((folder/'summary.json').read_text())
summary.update(qa_pass=qa['pass'],qa_errors=qa['errors'],qa_warnings=qa['warnings'],qa_eps_m=.001,qa_contact_tolerance_m=.002)
(folder/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
assert qa['pass'];print('QA_PASS',name)
