"""Summarise measured outputs, including remaining limitations; does not modify the asset."""
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent; OUT=HERE/'renders/manchettes-v2'
data=json.loads((OUT/'clearance.json').read_text())
qa=json.loads((OUT/'qa.json').read_text())
summary={'poses':list(data['cases']),'renders':len(list(OUT.glob('*.png'))),'sides':{},
         'sections_rest':data['sections_rest'],'export':json.loads((HERE/'export.json').read_text()),
         'fbx_roundtrip':json.loads((OUT/'fbx-reimport.json').read_text()),
         'qa_full_pass':qa['full_asset']['pass'],'qa_local_pass':{s:q['pass'] for s,q in qa['local_cuffs'].items()},
         'warnings':qa['full_asset']['warnings'],
         'limitations':['Visible inner white rim measured separately from outer cloth thickness and hidden band.',
                        'Original buried black sleeve geometry still overlaps Snow; global zero intersection is NOT certified.',
                        'Black shape is not absolutely invariant: only colliding tip faces were trimmed; retained vertices were not moved.',
                        'Owner visual validation in Unity remains pending; no Unity editor changes were made.'],
         'sources':['https://docs.blender.org/api/current/mathutils.bvhtree.html',
                    'https://docs.blender.org/manual/en/5.0/modeling/modifiers/deform/shrinkwrap.html']}
for side in 'RL':
    rows=[(name,case[side]) for name,case in data['cases'].items()]
    summary['sides'][side]={
        'inner_rim_min_mm':min(r['inner_edge_min_mm'] for _,r in rows),
        'inner_rim_max_mm':max(r['inner_edge_max_mm'] for _,r in rows),
        'whole_white_band_min_mm':min(r['min_mm'] for _,r in rows),
        'whole_white_band_max_mm':max(r['max_mm'] for _,r in rows),
        'white_negative_samples':sum(r['white']['negative_samples'] for _,r in rows),
        'worst_hidden_black_clearance_mm':min(r['black']['min_mm'] for _,r in rows),
        'worst_rim_gap_pose':max(rows,key=lambda x:x[1]['inner_edge_max_mm'])[0],
        'trimmed_black_faces':qa['black_trim_faces'][side],'black_vertex_displacement_mm':0,
        'hand_weight_at_rim':qa[('Right' if side=='R' else 'Left')+'_rim_hand_weight']}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary['sides'],indent=2))
print('SECTIONS',json.dumps(summary['sections_rest']))
print('EXPORT',json.dumps(summary['export']))
