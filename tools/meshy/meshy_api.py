"""Minimal Meshy REST client for what the Meshy MCP connector does not expose
(meshy-7.1 multi-view with Ultra geometry and 4K PBR textures, rigging with finger bones).

The key is read from the MESHY_API_KEY environment variable and never printed.
Docs: https://docs.meshy.ai/en/api/multi-image-to-3d , /rigging , /rigging-check , /pricing

  python tools/meshy/meshy_api.py multi <out.json> <front.png> [side.png] [back.png] [--polycount N]
  python tools/meshy/meshy_api.py check <out.json> <input_task_id>
  python tools/meshy/meshy_api.py rig <out.json> <input_task_id> [--height 1.75] [--skeleton unity_humanoid]
  python tools/meshy/meshy_api.py poll <kind> <task_id>          kind: multi | check | rig
  python tools/meshy/meshy_api.py download <kind> <task_id> <dir>

Every create call writes its request (without images) and the task id to <out.json> before polling,
so a lost terminal never leads to paying twice: check that file before creating again.
"""
import base64, json, os, sys, time, urllib.request
from pathlib import Path

BASE = 'https://api.meshy.ai/openapi/v1/'
PATHS = {'multi': 'multi-image-to-3d', 'check': 'rigging/check', 'rig': 'rigging'}


def call(method, path, body=None):
    key = os.environ.get('MESHY_API_KEY')
    if not key:
        sys.exit('MESHY_API_KEY is not set')
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code}: {e.read().decode(errors="replace")[:600]}')


def data_uri(path):
    p = Path(path)
    mime = 'image/png' if p.suffix.lower() == '.png' else 'image/jpeg'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()


def create(kind, out, body, log_body):
    out = Path(out)
    if out.exists():
        sys.exit(f'{out} already exists: a task was already created ({out.read_text()[:200]}). Poll it instead.')
    task = call('POST', PATHS[kind], body)['result']
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({'kind': kind, 'task_id': task, 'request': log_body,
                               'created': time.strftime('%Y-%m-%d %H:%M:%S')}, indent=1))
    print('task', task, flush=True)
    return task


def poll(kind, task):
    while True:
        t = call('GET', f'{PATHS[kind]}/{task}')
        print(t.get('status'), t.get('progress'), flush=True)
        if t.get('status') in ('SUCCEEDED', 'FAILED', 'CANCELED'):
            return t
        time.sleep(15)


def main(a):
    cmd = a[0]
    if cmd == 'multi':
        out, imgs = a[1], [x for x in a[2:] if not x.startswith('--')]
        poly = int(a[a.index('--polycount') + 1]) if '--polycount' in a else 200000
        imgs = [x for x in imgs if not x.isdigit()]
        req = dict(ai_model='meshy-7.1', geometry_resolution='2k', should_texture=True, texture_model='meshy-7',
                   enable_pbr=True, texture_resolution='4k', pose_mode='a-pose', should_remesh=True,
                   target_polycount=poly, topology='triangle', save_pre_remeshed_model=True,
                   target_formats=['glb', 'fbx'], origin_at='bottom')
        task = create('multi', out, dict(req, image_urls=[data_uri(x) for x in imgs]), dict(req, images=imgs))
        print(json.dumps(poll('multi', task), indent=1)[:3000])
    elif cmd == 'check':
        task = create('check', a[1], {'input_task_id': a[2]}, {'input_task_id': a[2]})
        print(json.dumps(poll('check', task), indent=1))
    elif cmd == 'rig':
        h = float(a[a.index('--height') + 1]) if '--height' in a else 1.75
        sk = a[a.index('--skeleton') + 1] if '--skeleton' in a else 'unity_humanoid'
        req = dict(input_task_id=a[2], animation_type='biped', height_meters=h, skeleton_template=sk, include_fingers=True)
        task = create('rig', a[1], req, req)
        print(json.dumps(poll('rig', task), indent=1)[:3000])
    elif cmd == 'poll':
        print(json.dumps(poll(a[1], a[2]), indent=1)[:4000])
    elif cmd == 'download':
        t = call('GET', f'{PATHS[a[1]]}/{a[2]}')
        d = Path(a[3]); d.mkdir(parents=True, exist_ok=True)
        urls = {}
        for k, v in (t.get('model_urls') or {}).items():
            if v: urls[f'model.{k}' if k != 'pre_remeshed_glb' else 'model-pre-remesh.glb'] = v
        for i, tex in enumerate(t.get('texture_urls') or []):
            for k, v in tex.items():
                if v: urls[f'texture{i or ""}_{k}.png'] = v
        res = t.get('result') or {}
        for k in ('rigged_character_fbx_url', 'rigged_character_glb_url'):
            if res.get(k): urls[k.replace('_url', '').replace('rigged_character_', 'rigged.')] = res[k]
        for k, v in (res.get('basic_animations') or {}).items():
            if v: urls[k.replace('_url', '').replace('_glb', '.glb').replace('_fbx', '.fbx')] = v
        if t.get('thumbnail_url'): urls['preview.png'] = t['thumbnail_url']
        for name, url in urls.items():
            urllib.request.urlretrieve(url, d / name); print('saved', d / name, flush=True)
        (d / 'task.json').write_text(json.dumps({k: v for k, v in t.items() if 'url' not in k}, indent=1))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
