import json, shutil, hashlib
from pathlib import Path

root=Path('/Users/emin/skill-flow-from-antigravity')
dataset=root/'src/data/oxford_5000.json'
manifest_path=root/'dictionary_audit_cycles/next10_1179_1188_2026-11-24/approved_changes_manifest.json'
backup=root/'dictionary_audit_cycles/next10_1179_1188_2026-11-24/canonical_before_apply.json'
data=json.loads(dataset.read_text())
manifest=json.loads(manifest_path.read_text())
by={x['word']:x for x in data}

def resolve(obj,path):
    import re
    cur=obj
    for token in re.findall(r'([^.\[\]]+)|\[(\d+)\]', path):
        key, idx = token
        cur=cur[int(idx)] if idx else cur[key]
    return cur

before_hash=hashlib.sha256(dataset.read_bytes()).hexdigest()
shutil.copy2(dataset, backup)
for c in manifest['changes']:
    live=resolve(by[c['word']],c['path'])
    if type(live) is not type(c['before']) or live != c['before']:
        raise RuntimeError(f"before mismatch: {c['word']} {c['path']} live={live!r} expected={c['before']!r}")
for c in manifest['changes']:
    import re
    cur=by[c['word']]
    parts=c['path'].split('.')
    for part in parts[:-1]:
        m=re.fullmatch(r'(\w+)\[(\d+)\]',part)
        cur=cur[m.group(1)][int(m.group(2))] if m else cur[part]
    last=parts[-1]
    m=re.fullmatch(r'(\w+)\[(\d+)\]',last)
    if m: cur[m.group(1)][int(m.group(2))]=c['after']
    else: cur[last]=c['after']
dataset.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
after_hash=hashlib.sha256(dataset.read_bytes()).hexdigest()
result={"before_sha256":before_hash,"after_sha256":after_hash,"change_count":len(manifest['changes']),"backup":str(backup)}
(root/'dictionary_audit_cycles/next10_1179_1188_2026-11-24/apply_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
