import json, re, hashlib
from pathlib import Path

root = Path('/Users/emin/skill-flow-from-antigravity')
cycle = root / 'dictionary_audit_cycles/recheck_thesis_mayor_morality_therapy_2026-11-30'
before = json.loads((cycle / 'canonical_before_examples_apply.json').read_text())
after = json.loads((root / 'src/data/oxford_5000.json').read_text())
m = json.loads((cycle / 'approved_examples_manifest.json').read_text())
bb = {x['word']: x for x in before}
aa = {x['word']: x for x in after}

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

for c in m['changes']:
    assert get(bb[c['word']], c['path']) == c['before']
    live = get(aa[c['word']], c['path'])
    assert live == c['after'], (c['word'], c['path'])
    assert all(ex.get('origin') == 'generated' for ex in live), (c['word'], 'origin marker missing')

# No other word/field may differ; the four target words may differ only at declared paths.
def diff(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            yield from diff(x.get(k), y.get(k), f'{p}.{k}' if p else k)
    elif isinstance(x, list) and isinstance(y, list):
        for i in range(min(len(x), len(y))):
            yield from diff(x[i], y[i], f'{p}[{i}]')
        for i in range(min(len(x), len(y)), max(len(x), len(y))):
            yield f'{p}[{i}]'
    elif x != y:
        yield p

targets = {c['word'] for c in m['changes']}
allowed = {}
for c in m['changes']:
    allowed.setdefault(c['word'], []).append(c['path'])
for w in bb:
    if w not in targets:
        assert bb[w] == aa[w], f'unintended change: {w}'
for w in targets:
    actual = list(diff(bb[w], aa[w]))
    assert all(any(p == a or p.startswith(a + '[') for a in allowed[w]) for p in actual), (w, actual)

res = {
    'records_before': len(before),
    'records_after': len(after),
    'verified_example_additions': len(m['changes']),
    'changed_words': sorted(targets),
    'documented_no_candidates': [x['word'] + ':' + x['path'] for x in m['documented_no_candidates']],
    'sha256_after': hashlib.sha256((root / 'src/data/oxford_5000.json').read_bytes()).hexdigest(),
    'read_back': 'passed',
}
(cycle / 'examples_verification.json').write_text(json.dumps(res, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(res, ensure_ascii=False))
