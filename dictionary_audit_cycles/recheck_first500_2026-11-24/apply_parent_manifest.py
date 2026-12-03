import json, shutil, hashlib, re
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
dataset=root/'src/data/oxford_5000.json'
cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
manifest=json.loads((cycle/'parent_approved_manifest.json').read_text())
data=json.loads(dataset.read_text())
by={x['word']:x for x in data}
backup=cycle/'canonical_before_parent_apply.json'
shutil.copy2(dataset,backup)

def parts(path):
    out=[]
    for p in path.split('.'):
        m=re.fullmatch(r'(\w+)\[(\d+)\]',p)
        out.append((m.group(1),int(m.group(2))) if m else (p,None))
    return out

def get(rootobj,path):
    cur=rootobj
    for key,idx in parts(path): cur=cur[key][idx] if idx is not None else cur[key]
    return cur

def parent(rootobj,path):
    ps=parts(path); cur=rootobj
    for key,idx in ps[:-1]: cur=cur[key][idx] if idx is not None else cur[key]
    return cur,ps[-1]
for c in manifest['changes']:
    live=get(by[c['word']],c['path'])
    if type(live) is not type(c['before']) or live!=c['before']:
        raise RuntimeError(f'before mismatch {c["word"]} {c["path"]}: {live!r} != {c["before"]!r}')
for c in manifest['changes']:
    obj,last=parent(by[c['word']],c['path'])
    key,idx=last
    if c['op']=='remove':
        if idx is None: raise RuntimeError('remove requires indexed path')
        del obj[key][idx]
    else:
        if idx is None: obj[key]=c['after']
        else: obj[key][idx]=c['after']
dataset.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
result={'before_sha256':hashlib.sha256(backup.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(dataset.read_bytes()).hexdigest(),'changes':len(manifest['changes']),'changed_words':sorted({c['word'] for c in manifest['changes']})}
(cycle/'parent_apply_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
