import json, shutil, hashlib, re
from pathlib import Path

root = Path('/Users/emin/skill-flow-from-antigravity')
dataset = root / 'src/data/oxford_5000.json'
cycle = root / 'dictionary_audit_cycles/recheck_thesis_mayor_morality_therapy_2026-11-30'
m = json.loads((cycle / 'approved_examples_manifest.json').read_text())
data = json.loads(dataset.read_text())
by = {x['word']: x for x in data}
backup = cycle / 'canonical_before_examples_apply.json'
shutil.copy2(dataset, backup)

def parts(p):
    out = []
    for x in p.split('.'):
        z = re.fullmatch(r'(\w+)\[(\d+)\]', x)
        out.append((z.group(1), int(z.group(2))) if z else (x, None))
    return out

def get(o, p):
    c = o
    for k, i in parts(p):
        c = c[k][i] if i is not None else c[k]
    return c

def setv(o, p, v):
    ps = parts(p)
    c = o
    for k, i in ps[:-1]:
        c = c[k][i] if i is not None else c[k]
    k, i = ps[-1]
    if i is None:
        c[k] = v
    else:
        c[k][i] = v

# Assert every before state (typed identity, not stringified equality).
for c in m['changes']:
    live = get(by[c['word']], c['path'])
    assert isinstance(live, list) and live == c['before'], (c['word'], c['path'], live)

# Apply.
for c in m['changes']:
    setv(by[c['word']], c['path'], c['after'])

dataset.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
result = {
    'before_sha256': hashlib.sha256(backup.read_bytes()).hexdigest(),
    'after_sha256': hashlib.sha256(dataset.read_bytes()).hexdigest(),
    'applied': len(m['changes']),
    'changed_words': sorted({c['word'] for c in m['changes']}),
    'backup': str(backup),
}
(cycle / 'examples_apply_result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(result, ensure_ascii=False))
