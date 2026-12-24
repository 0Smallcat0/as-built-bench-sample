"""python check.py <answer folder>: the written wiring list against the real one; exact. A terminal may be written A.1, a.1, A-1 or, where no block name ends in a digit, A1."""
import json, re, sys; from pathlib import Path
T = {tuple(x['ends']) + (x['colour'],) for x in json.loads((Path(__file__).parent / 'truth.json').read_text())['wires']}
plain = not any(re.search(r'\d\.', e) for x in T for e in x[:2])
def name(s):
    s = re.sub(r'\s*[.:_\-\s]\s*', '.', str(s).strip().upper()); return re.sub(r'^([A-Z]+)(\d+)$', r'\1.\2', s) if plain else s
try:
    L = json.loads((Path(sys.argv[1]) / 'answer.json').read_text(encoding='utf-8-sig'))['wires']; A = {tuple(sorted((name(x['from']), name(x['to'])))) + (str(x['colour']).strip().lower(),) for x in L}
    f = [f'missed {a}-{b} {c}' for a, b, c in sorted(T-A)] + [f'invented {a}-{b} {c}' for a, b, c in sorted(A-T)] + (['a wire is listed twice'] if len(A) < len(L) else [])
except Exception as e: f = [f'no readable answer.json: {type(e).__name__}']
print(json.dumps(dict(passed=not f, failed=f), indent=1))
