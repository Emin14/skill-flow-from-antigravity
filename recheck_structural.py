import json
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity'); cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
a=json.loads((cycle/'aggregated_findings.json').read_text())
reviews=a['reviews']
for i in range(0,len(reviews),20):
    (cycle/f'structural_queue_{i//20+1:02d}.json').write_text(json.dumps(reviews[i:i+20],ensure_ascii=False,indent=2)+'\n')
print({'reviews':len(reviews),'queues':(len(reviews)+19)//20})
