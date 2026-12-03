import json,shutil,hashlib,re
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); dataset=root/'src/data/oxford_5000.json'; cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'; m=json.loads((cycle/'final_five_apply_manifest.json').read_text()); data=json.loads(dataset.read_text()); by={x['word']:x for x in data}; backup=cycle/'canonical_before_final_five_apply.json'; shutil.copy2(dataset,backup)
def parts(p):
 out=[]
 for x in p.split('.'):
  z=re.fullmatch(r'(\w+)\[(\d+)\]',x); out.append((z.group(1),int(z.group(2))) if z else (x,None))
 return out
def get(o,p):
 c=o
 for k,i in parts(p): c=c[k][i] if i is not None else c[k]
 return c
def setv(o,p,v):
 ps=parts(p); c=o
 for k,i in ps[:-1]: c=c[k][i] if i is not None else c[k]
 k,i=ps[-1]
 if i is None: c[k]=v
 else: c[k][i]=v
for c in m['changes']:
 if c.get('op')=='insert_many':
  cur=by[c['word']][c['path']]; assert len(cur)==c['before_count'],(c['word'],len(cur)); assert cur[c['index']]['id']==4 and cur[c['index']+1]['id']==5
 else:
  live=get(by[c['word']],c['path']); assert type(live) is type(c['before']) and live==c['before'],(c['word'],c['path'],live,c['before'])
for c in m['changes']:
 if c.get('op')=='insert_many':
  cur=by[c['word']][c['path']]; cur[c['index']:c['index']]=c['after']
 else: setv(by[c['word']],c['path'],c['after'])
# Road IDs must remain sequential after insertion.
for i,x in enumerate(by['road']['meanings'],1): x['id']=i
assert [x['id'] for x in by['road']['meanings']]==list(range(1,8))
dataset.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n'); result={'before_sha256':hashlib.sha256(backup.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(dataset.read_bytes()).hexdigest(),'operations':len(m['changes']),'changed_words':sorted({c['word'] for c in m['changes']})}; (cycle/'final_five_apply_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(result,ensure_ascii=False))
