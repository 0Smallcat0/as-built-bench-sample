"""python check.py <answer folder>: which inlets reach each outlet; every outlet must be right."""
import json, sys; from pathlib import Path
T = {k: set(v) for k, v in json.loads((Path(__file__).parent / 'truth.json').read_text())['feed'].items()}
try: A = {k: set(v) for k, v in json.loads((Path(sys.argv[1]) / 'answer.json').read_text(encoding='utf-8-sig'))['feed'].items()}; f = [f'{k}: wrote {sorted(A.get(k, ["nothing"]))}, is {sorted(T[k])}' for k in sorted(T) if A.get(k) != T[k]] + [f'unknown outlet {k}' for k in A if k not in T]
except Exception as e: f = [f'no readable answer.json: {type(e).__name__}']
print(json.dumps(dict(passed=not f, failed=f), indent=1))
