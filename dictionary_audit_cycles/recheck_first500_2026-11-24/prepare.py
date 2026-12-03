import json, hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
data=json.loads((root/'src/data/oxford_5000.json').read_text())
rows=sorted(data,key=lambda x:(x['frequency_rank'],x['word']))[:500]
cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
cycle.mkdir(parents=True,exist_ok=True)
(cycle/'canonical_before.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for i in range(0,500,20):
    batch=cycle/f'batch_{i//20+1:02d}'
    batch.mkdir(exist_ok=True)
    selected=rows[i:i+20]
    (batch/'input.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
    (batch/'words.json').write_text(json.dumps([x['word'] for x in selected],ensure_ascii=False,indent=2)+'\n')
scope={'scope':'frequency_sorted_first_500_records','requested_records':500,'batch_count':25,'frequency_min':rows[0]['frequency_rank'],'frequency_max':rows[-1]['frequency_rank'],'words':[x['word'] for x in rows],'canonical_sha256':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest()}
(cycle/'scope.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'cycle':str(cycle),'records':len(rows),'batches':25,'first':rows[0]['word'],'last':rows[-1]['word'],'sha256':scope['canonical_sha256']},ensure_ascii=False))
