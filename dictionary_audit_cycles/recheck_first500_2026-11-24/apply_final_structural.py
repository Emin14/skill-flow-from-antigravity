import json,shutil,hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); dataset=root/'src/data/oxford_5000.json'; cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'; m=json.loads((cycle/'final_structural_apply_manifest.json').read_text()); data=json.loads(dataset.read_text()); by={x['word']:x for x in data}; backup=cycle/'canonical_before_final_structural_apply.json'; shutil.copy2(dataset,backup)
for c in m['changes']:
    cur=by[c['word']][c['path']]
    if c['op'].startswith('remove'):
        assert cur[c['index']]==c['before'],(c['word'],c['index'],cur[c['index']],c['before'])
    else:
        assert isinstance(cur,list) and len(cur)==c['before_count'],(c['word'],len(cur),c['before_count'])
for c in m['changes']:
    cur=by[c['word']][c['path']]
    if c['op']=='remove_index': del cur[c['index']]
    elif c['op']=='append': cur.append(c['after'])
    elif c['op']=='append_many': cur.extend(c['after'])
# Renumber meaning IDs only for get, whose duplicate deletion requires stable sequential IDs.
for i,mn in enumerate(by['get']['meanings'],1): mn['id']=i
# Validate all other appended IDs are sequential within each modified record.
for w in ['design','film','talk','catch','will']:
    ids=[x.get('id') for x in by[w]['meanings']]
    assert ids==list(range(1,len(ids)+1)),(w,ids)
dataset.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n'); result={'before_sha256':hashlib.sha256(backup.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(dataset.read_bytes()).hexdigest(),'applied_operations':len(m['changes']),'changed_words':sorted({c['word'] for c in m['changes']}),'backup':str(backup)}; (cycle/'final_structural_apply_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(result,ensure_ascii=False))
