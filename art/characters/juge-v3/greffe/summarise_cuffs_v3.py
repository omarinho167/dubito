"""Summarise measured outputs; never changes the asset or project docs."""
import json,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent; OUT=HERE/'renders/manchettes-v3'
boundary=json.loads((OUT/'boundary-work.json').read_text())
data=json.loads((OUT/'verified-source/clearance.json').read_text())
old=json.loads((HERE/'renders/manchettes-v2/clearance.json').read_text())
qa=json.loads((OUT/'qa.json').read_text())
summary={'poses':len(data['cases']),'renders':len(list((OUT/'verified-source').glob('*.png'))),
         'source_fins_removed':boundary['source_fins_removed'],'sides':{},
         'qa_pass':qa['full_asset']['pass'] and all(q['pass'] for q in qa['local'].values()),
         'white_lining_and_hand_geometry_weights_unchanged':qa['invariants_equal'],
         'qa_warnings':qa['full_asset']['warnings'],
         'export':json.loads((HERE/'export.json').read_text()),
         'fbx_roundtrip':json.loads((OUT/'fbx-reimport.json').read_text()),
         'source_rebuild_proof':json.loads((OUT/'rebuild-proof.json').read_text()),
         'untouched_desktop_app_files':{
             'graft_hand.py':{'review_lines':[77,180,589],'sha256':hashlib.sha256((HERE/'graft_hand.py').read_bytes()).hexdigest()},
             'boundary_rims_v3.py':{'sha256':hashlib.sha256((HERE/'boundary_rims_v3.py').read_bytes()).hexdigest()}},
         'gpu_bake':{'device':'OPTIX','cpu_enabled':False,'completed_sides':['R','L'],
                     'note':'OptiX cache database warning in the default user cache; both GPU bakes completed successfully.'},
         'reproduction':['Blender --python pipeline_manchettes_v3.py -- rebuild',
                         'Blender --python pipeline_manchettes_v3.py -- bake',
                         'Blender --python pipeline_manchettes_v3.py -- qa',
                         'Blender --python verify_cuffs_v3.py -- metrics',
                         'Blender --python pipeline_manchettes_v3.py -- export',
                         'Blender --python pipeline_manchettes_v3.py -- reimport',
                         'Blender --python verify_cuffs_v3.py -- renders',
                         'Blender --python verify_cuffs_v3.py -- before flex+00',
                         'Blender --python verify_cuffs_v3.py -- wire flex+00',
                         'python board_cuffs_v3.py', 'python summarise_cuffs_v3.py'],
         'sources':['https://docs.blender.org/manual/en/5.2/modeling/meshes/editing/vertex/laplacian_smooth.html','https://docs.blender.org/api/current/bmesh.ops.html'],
         'limitations':['Only the white cuff is certified penetration-free; original buried black sleeve geometry still overlaps the skin.',
                        'Meshy UV-split vertices outside the edited wrist regions are retained.',
                        'No Unity Editor work or owner visual validation of v3 was performed.',
                        'Desktop-app additions to graft_hand.py (RIM_* constants, smooth_sleeve_rims, build hook) and boundary_rims_v3.py are untouched. The rebuild bypasses that alternative smoothing hook in memory, then runs smooth_sleeves_v3.py on the freshly built asset.']}
for side in 'RL':
    rows=[(name,case[side]) for name,case in data['cases'].items()]
    worst=min(rows,key=lambda p:p[1]['black']['min_mm'])
    summary['sides'][side]={
        'before':{k:boundary['before'][side][k] for k in ['boundary_edges','shorter_than_1mm','max_turn_deg','p95_turn_deg']},
        'after':{k:boundary['after'][side][k] for k in ['boundary_edges','shorter_than_1mm','max_turn_deg','p95_turn_deg']},
        'worst_posed_turn_deg':max(r['posed_hem_boundary']['max_turn_deg'] for _,r in rows),
        'short_edges_in_all_poses':sum(r['posed_hem_boundary']['edges_under_1mm'] for _,r in rows),
        'loose_shards_before':len(boundary['shards_removed'][side]),
        'loose_shards_after':max(0,list(qa['local'][side]['objects'].values())[0]['islands']-1),
        'hem_return_mm':.7,'movement':boundary['smooth'][side],
        'white_inner_rim_min_mm':min(r['inner_edge_min_mm'] for _,r in rows),
        'white_inner_rim_max_mm':max(r['inner_edge_max_mm'] for _,r in rows),
        'white_negative_samples':sum(r['white']['negative_samples'] for _,r in rows),
        'worst_black_case':worst[0],'worst_black_min_mm':worst[1]['black']['min_mm'],
        'previous_worst_black_min_mm':min(v[side]['black']['min_mm'] for v in old['cases'].values())}
for name in ['greffe.blend','juge-v3-greffe-export.blend','planche-manchettes-v3.png']:
    path=HERE/name; summary.setdefault('files',{})[name]={'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
