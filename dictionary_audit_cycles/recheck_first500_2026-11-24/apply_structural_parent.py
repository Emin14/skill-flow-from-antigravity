import json, shutil, hashlib, re
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); dataset=root/'src/data/oxford_5000.json'; cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
manifest=json.loads((cycle/'structural_parent_manifest.json').read_text()); data=json.loads(dataset.read_text()); by={x['word']:x for x in data}; backup=cycle/'canonical_before_structural_apply.json'; shutil.copy2(dataset,backup)
def parts(path):
    out=[]
    for p in path.split('.'):
        m=re.fullmatch(r'(\w+)\[(\d+)\]',p); out.append((m.group(1),int(m.group(2))) if m else (p,None))
    return out
def get(o,path):
    c=o
    for k,i in parts(path): c=c[k][i] if i is not None else c[k]
    return c
def setv(o,path,v):
    ps=parts(path); c=o
    for k,i in ps[:-1]: c=c[k][i] if i is not None else c[k]
    k,i=ps[-1]
    if i is None: c[k]=v
    else: c[k][i]=v
for c in manifest['changes']:
    if c['op']=='append':
        live=get(by[c['word']],c['path']); assert isinstance(live,list) and len(live)==c['before_count'], (c['word'],len(live))
    else:
        live=get(by[c['word']],c['path']); assert type(live) is type(c['before']) and live==c['before'], (c['word'],c['path'],live,c['before'])
for c in manifest['changes']:
    if c['op']=='append': get(by[c['word']],c['path']).append(c['after'])
    else: setv(by[c['word']],c['path'],c['after'])
# renumber only the appended soon meaning is already id 3; all other IDs untouched.
dataset.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
result={'before_sha256':hashlib.sha256(backup.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(dataset.read_bytes()).hexdigest(),'changes':len(manifest['changes']),'changed_words':sorted({c['word'] for c in manifest['changes']})}
(cycle/'structural_parent_apply_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(result,ensure_ascii=False))
