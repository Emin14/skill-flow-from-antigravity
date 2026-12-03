import json, re, hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
before=json.loads((cycle/'canonical_before_parent_apply.json').read_text()); after=json.loads((root/'src/data/oxford_5000.json').read_text()); manifest=json.loads((cycle/'parent_approved_manifest.json').read_text())
bb={x['word']:x for x in before}; aa={x['word']:x for x in after}
def parts(path):
    out=[]
    for p in path.split('.'):
        m=re.fullmatch(r'(\w+)\[(\d+)\]',p); out.append((m.group(1),int(m.group(2))) if m else (p,None))
    return out
def get(o,path):
    c=o
    for k,i in parts(path): c=c[k][i] if i is not None else c[k]
    return c
for c in manifest['changes']:
    if c['op']=='remove':
        live=get(bb[c['word']],c['path'])
        if live!=c['before']: raise SystemExit(f'before mismatch {c}')
    else:
        if get(bb[c['word']],c['path'])!=c['before'] or get(aa[c['word']],c['path'])!=c['after']: raise SystemExit(f'value mismatch {c}')
# Compare all non-target records exactly; target records differ only at declared paths or descendants of removed list item.
changed_words={c['word'] for c in manifest['changes']}
def diff(x,y,p=''):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in set(x)|set(y): yield from diff(x.get(k),y.get(k),f'{p}.{k}' if p else k)
    elif isinstance(x,list) and isinstance(y,list):
        for i in range(min(len(x),len(y))): yield from diff(x[i],y[i],f'{p}[{i}]')
        for i in range(min(len(x),len(y)),max(len(x),len(y))): yield f'{p}[{i}]'
    elif x!=y: yield p
for w in bb:
    if w not in changed_words and bb[w]!=aa[w]: raise SystemExit(f'unintended change {w}')
    if w in changed_words:
        actual=list(diff(bb[w],aa[w])); allowed=[c['path'] for c in manifest['changes'] if c['word']==w]
        if not all(any(p==a or p.startswith(a+'[') for a in allowed) for p in actual): raise SystemExit(f'unexpected diff {w}: {actual}')
result={'records_before':len(before),'records_after':len(after),'verified_changes':len(manifest['changes']),'changed_words':sorted(changed_words),'sha256_after':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'read_back':'passed'}
(cycle/'parent_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(result,ensure_ascii=False))
