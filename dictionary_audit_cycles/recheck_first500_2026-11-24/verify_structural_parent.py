import json,re,hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
b=json.loads((cycle/'canonical_before_structural_apply.json').read_text()); a=json.loads((root/'src/data/oxford_5000.json').read_text()); m=json.loads((cycle/'structural_parent_manifest.json').read_text()); bb={x['word']:x for x in b}; aa={x['word']:x for x in a}
def parts(path):
 out=[]
 for p in path.split('.'):
  z=re.fullmatch(r'(\w+)\[(\d+)\]',p); out.append((z.group(1),int(z.group(2))) if z else (p,None))
 return out
def get(o,p):
 c=o
 for k,i in parts(p): c=c[k][i] if i is not None else c[k]
 return c
for c in m['changes']:
 live=get(bb[c['word']],c['path'])
 if c['op']=='append':
  assert isinstance(live,list) and len(live)==c['before_count']; assert get(aa[c['word']],c['path'])[-1]==c['after']
 else:
  assert live==c['before']; assert get(aa[c['word']],c['path'])==c['after']
res={'records_before':len(b),'records_after':len(a),'verified_changes':len(m['changes']),'sha256_after':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'read_back':'passed'}
(cycle/'structural_parent_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(res,ensure_ascii=False))
