import json, hashlib, re
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
cycle=root/'dictionary_audit_cycles/next10_1179_1188_2026-11-24'
manifest=json.loads((cycle/'approved_changes_manifest.json').read_text())
before=json.loads((cycle/'canonical_before_apply.json').read_text())
after=json.loads((root/'src/data/oxford_5000.json').read_text())
byb={x['word']:x for x in before}; bya={x['word']:x for x in after}
def get(obj,path):
    cur=obj
    for key,idx in re.findall(r'([^.\[\]]+)|\[(\d+)\]',path):
        cur=cur[int(idx)] if idx else cur[key]
    return cur
changed=[]
for c in manifest['changes']:
    b=get(byb[c['word']],c['path']); a=get(bya[c['word']],c['path'])
    if b!=c['before'] or a!=c['after']:
        raise SystemExit(f'mismatch {c["word"]} {c["path"]}: {b!r}->{a!r}')
    changed.append(c['word'])
# Verify all non-target words are byte-equivalent as objects and target differences are exactly manifest paths.
expected={(c['word'],c['path']) for c in manifest['changes']}
for word in byb:
    if word not in bya: raise SystemExit(f'missing word {word}')
    if word not in {c['word'] for c in manifest['changes']} and byb[word]!=bya[word]: raise SystemExit(f'unintended change {word}')
for word in {c['word'] for c in manifest['changes']}:
    def diff(x,y,p=''):
        if isinstance(x,dict) and isinstance(y,dict):
            for k in set(x)|set(y): yield from diff(x.get(k),y.get(k),f'{p}.{k}' if p else k)
        elif isinstance(x,list) and isinstance(y,list):
            for i in range(min(len(x),len(y))): yield from diff(x[i],y[i],f'{p}[{i}]')
            for i in range(min(len(x),len(y)),len(x)): yield f'{p}[{i}]'
            for i in range(min(len(x),len(y)),len(y)): yield f'{p}[{i}]'
        elif x!=y: yield p
    actual=set((word,p) for p in diff(byb[word],bya[word]))
    allowed_paths=[c['path'] for c in manifest['changes'] if c['word']==word]
    if not all(any(p==a or p.startswith(a+'[') for a in allowed_paths) for _,p in actual):
        raise SystemExit(f'diff mismatch {word}: {actual}')
result={'verified_changes':len(changed),'changed_words':sorted(set(changed)),'entries_before':len(before),'entries_after':len(after),'after_sha256':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'read_back':'passed'}
(cycle/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
