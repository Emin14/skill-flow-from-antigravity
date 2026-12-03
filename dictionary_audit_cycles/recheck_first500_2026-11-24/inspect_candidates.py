import json,re
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
data={x['word']:x for x in json.loads((root/'src/data/oxford_5000.json').read_text())}
agg=json.loads((root/'dictionary_audit_cycles/recheck_first500_2026-11-24/aggregated_findings.json').read_text())
source=(root/'tmp/muller_full_text.txt').read_text(errors='replace')
for f in agg['accepted']:
    print('\n###',f['word'],f['path'])
    print('BEFORE',repr(f['before']),'LIVE?',end=' ')
    cur=data[f['word']]
    for part in re.findall(r'([^.\[\]]+)|\[(\d+)\]',f['path']):
        k,i=part; cur=cur[int(i)] if i else cur[k]
    print(repr(cur))
    print('AFTER',repr(f['after']))
    anchor=f.get('source',{}).get('quote','')[:45]
    print('CHILD SOURCE',anchor)
    # print source around word/anchor terms, normalized to simple snippets
    term=f['word'].split()[0]
    hits=[m.start() for m in re.finditer(r'(?im)^'+re.escape(term)+r'\b',source)]
    for pos in hits[:2]: print(re.sub(r'\s+',' ',source[pos:pos+600])[:600])
