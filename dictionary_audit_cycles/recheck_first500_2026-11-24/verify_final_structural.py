import json,hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'; d=json.loads((root/'src/data/oxford_5000.json').read_text()); b=json.loads((cycle/'canonical_before_final_structural_apply.json').read_text()); m=json.loads((cycle/'final_structural_apply_manifest.json').read_text()); by={x['word']:x for x in d}; bb={x['word']:x for x in b}
# exact structural assertions
assert len(by['get']['meanings'])==24
assert [x['id'] for x in by['get']['meanings']]==list(range(1,25))
assert by['design']['meanings'][-1]['translation']=='проектировать, быть конструктором'
assert len(by['film']['meanings'])==10 and by['film']['meanings'][-1]['translation']=='быть фотогеничным'
assert by['talk']['meanings'][-1]['translation']=='связываться (по радио)'
assert by['catch']['meanings'][-1]['translation']=='ударить; попасть'
assert [x['id'] for x in by['catch']['meanings']]==list(range(1,19))
assert len(by['will']['meanings'])==11 and by['will']['meanings'][-1]['translation']=='выражать привычное действие'
# no nulls and all meaning IDs sequential per changed record
for w in ['get','design','film','talk','catch','will']:
 assert all(isinstance(x.get('id'),int) for x in by[w]['meanings'])
 assert [x['id'] for x in by[w]['meanings']]==list(range(1,len(by[w]['meanings'])+1))
res={'records':len(d),'verified_structural_operations':len(m['changes']),'changed_words':sorted({c['word'] for c in m['changes']}),'sha256':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'read_back':'passed'}
(cycle/'final_structural_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(res,ensure_ascii=False))
