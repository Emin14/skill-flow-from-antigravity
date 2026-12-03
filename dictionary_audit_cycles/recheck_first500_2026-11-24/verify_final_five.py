import json,re,hashlib
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'; d=json.loads((root/'src/data/oxford_5000.json').read_text()); b=json.loads((cycle/'canonical_before_final_five_apply.json').read_text()); m=json.loads((cycle/'final_five_apply_manifest.json').read_text()); by={x['word']:x for x in d}; bb={x['word']:x for x in b}
def parts(p):
 out=[]
 for x in p.split('.'):
  z=re.fullmatch(r'(\w+)\[(\d+)\]',x); out.append((z.group(1),int(z.group(2))) if z else (x,None))
 return out
def get(o,p):
 c=o
 for k,i in parts(p): c=c[k][i] if i is not None else c[k]
 return c
for c in m['changes']:
 if c.get('op')=='insert_many':
  assert len(bb[c['word']][c['path']])==c['before_count']; assert get(by[c['word']],c['path'])[c['index']:c['index']+2]==c['after']
 else:
  assert get(bb[c['word']],c['path'])==c['before']; assert get(by[c['word']],c['path'])==c['after']
assert [x['id'] for x in by['road']['meanings']]==list(range(1,8))
assert by['make']['meanings'][18]['translation']=='тасовать (карты)' and by['make']['meanings'][18]['examples']==[]
assert [x['partOfSpeech'] for x in by['over']['phrases'][:3]]==['preposition','verb','adverb']
assert by['most']['meanings'][0]['translation']=='превосх. ст. от much 1 и many 1; наибольший' and by['most']['phrases'][0]['partOfSpeech']=='adverb'
res={'records':len(d),'verified_operations':len(m['changes']),'changed_words':sorted({c['word'] for c in m['changes']}),'sha256':hashlib.sha256((root/'src/data/oxford_5000.json').read_bytes()).hexdigest(),'read_back':'passed','remaining_cases':['back','most II homonym']}; (cycle/'final_five_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(res,ensure_ascii=False))
