import json
from pathlib import Path
root=Path('/Users/emin/skill-flow-from-antigravity')
cycle=root/'dictionary_audit_cycles/recheck_first500_2026-11-24'
allf=[]; summary=[]; missing=[]
for i in range(1,26):
    p=cycle/f'batch_{i:02d}'/'findings.json'
    if not p.exists(): missing.append(i); continue
    d=json.loads(p.read_text()); fs=d.get('findings',[]); allf.extend(fs)
    summary.append({'batch':i,'words':len(d.get('words',[])),'findings':len(fs),'accept':sum(f.get('decision')=='accept_candidate' for f in fs),'review':sum(f.get('decision')=='review_required' for f in fs)})
accepted=[f for f in allf if f.get('decision')=='accept_candidate']
reviews=[f for f in allf if f.get('decision')=='review_required']
out={'batches_present':len(summary),'missing_batches':missing,'records_reported':sum(x['words'] for x in summary),'findings':len(allf),'accepted_candidates':len(accepted),'review_required':len(reviews),'summary':summary,'accepted':accepted,'reviews':reviews}
(cycle/'aggregated_findings.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['batches_present','missing_batches','records_reported','findings','accepted_candidates','review_required']},ensure_ascii=False))
print('ACCEPTED')
for f in accepted: print(f.get('word'),f.get('path'),repr(f.get('before')),'=>',repr(f.get('after')))
