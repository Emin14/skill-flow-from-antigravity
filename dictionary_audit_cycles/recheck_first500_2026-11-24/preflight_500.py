import json, hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
scope=json.loads((cycle/'scope.json').read_text())
issues=[]
all_words=[]
for i in range(1,26):
    p=cycle/f'batch_{i:02d}'/'input.json'
    rows=json.loads(p.read_text())
    if len(rows)!=20: issues.append(f'batch {i}: {len(rows)} records')
    words=[x['word'] for x in rows]
    all_words.extend(words)
if len(all_words)!=500: issues.append(f'global record count {len(all_words)}')
if all_words != scope['words']: issues.append('batch order differs from scope')
duplicates=sorted({w for w in all_words if all_words.count(w)>1})
result={'batches':25,'records':len(all_words),'distinct_labels':len(set(all_words)),'duplicate_labels':duplicates,'issues':issues,'canonical_sha256':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'status':'passed' if not issues else 'failed'}
(cycle/'deterministic_preflight.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
