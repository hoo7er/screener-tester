"""Gate for AUTO-ADOPTED changes (owner 2026-12-23; LEDGER 'Registration 2026-12-23 (b)'). The daily Alpaca review run must get 'OK' from this before it
pushes any edit of the AUTO_CHANGES block in colab_paper_trader.py. Reads the file as text (never runs the trader).
Checks: the trader compiles; AUTO_CHANGES is a literal list of {...} dicts (plain literals only, no dict(...) calls); every entry has id / adopted / sets / set / why; only allowed keys with sane values; every set is a
known rule-set token (seen in trades.csv or selector_chosen.json) and is not a control; at most one NEW entry per ISO week.
Usage: python -I auto_change_check.py <colab_paper_trader.py> <paper_dir with trades.csv and selector_chosen.json>      |   --selftest"""
import sys, os, ast, json, datetime as dt, py_compile, tempfile

RULES = {'cat': lambda v: isinstance(v, (int, float)) and 5 <= v <= 60,
         'stop': lambda v: v in ('vwap', 'none'),
         'vbuf': lambda v: isinstance(v, (int, float)) and 0 <= v <= 2,
         'lock': lambda v: isinstance(v, (int, float)) and 0.05 <= v <= 1.0,
         'hold': lambda v: isinstance(v, bool), 'gapskip': lambda v: isinstance(v, bool),
         'daywin': lambda v: isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v) and 0 <= v[0] < v[1] <= 10,
         'daylimit': lambda v: isinstance(v, (int, float)) and 5 <= v <= 60,
         'max_day': lambda v: isinstance(v, int) and 1 <= v <= 10, 'tries': lambda v: isinstance(v, int) and 1 <= v <= 20,
         'retired': lambda v: v is True}
CONTROLS = {'RC', 'STC'}


def auto_changes(src):
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'AUTO_CHANGES' for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('AUTO_CHANGES block not found')


def known_sets(pd_dir):
    s = set()
    try:
        import csv
        with open(os.path.join(pd_dir, 'trades.csv')) as f:
            for r in csv.DictReader(f): s.add(str(r.get('variant', '')).split(' ')[0])
    except Exception: pass
    try: s |= set(json.load(open(os.path.join(pd_dir, 'selector_chosen.json'))).get('chosen', []))
    except Exception: pass
    return s


def check(path, pd_dir):
    err = []
    try: py_compile.compile(path, doraise=True, cfile=os.path.join(tempfile.mkdtemp(), 'x.pyc'))
    except Exception as e: return [f'does not compile: {e}']
    try: ch = auto_changes(open(path).read())
    except Exception as e: return [f'AUTO_CHANGES unreadable: {e}']
    if not isinstance(ch, list): return ['AUTO_CHANGES is not a list']
    known = known_sets(pd_dir); weeks = {}
    for i, c in enumerate(ch):
        if not isinstance(c, dict): err.append(f'entry {i} not a dict'); continue
        for k in ('id', 'adopted', 'sets', 'set', 'why'):
            if k not in c: err.append(f"entry {i} missing '{k}'")
        try: d = dt.date.fromisoformat(c.get('adopted', '')); weeks.setdefault(d.isocalendar()[:2], []).append(c.get('id'))
        except Exception: err.append(f'entry {i} bad adopted date')
        for s in c.get('sets', []):
            if s in CONTROLS: err.append(f'entry {i}: {s} is a control')
            elif known and s not in known: err.append(f'entry {i}: unknown rule set {s}')
        for k, v in (c.get('set') or {}).items():
            if k not in RULES: err.append(f'entry {i}: key {k} not allowed')
            elif not RULES[k](v): err.append(f'entry {i}: bad value {k}={v!r}')
        if not c.get('sets') or not c.get('set'): err.append(f'entry {i}: empty sets or set')
    for w, ids in weeks.items():
        if len(ids) > 1: err.append(f'more than one change in ISO week {w}: {ids}')
    return err


def selftest():
    d = tempfile.mkdtemp(); p = os.path.join(d, 't.py')
    good = "AUTO_CHANGES = [{'id': 'A1', 'adopted': '2026-12-25', 'sets': ['ST1'], 'set': {'lock': 0.1}, 'why': 'x'}]\n"
    open(p, 'w').write(good); open(os.path.join(d, 'trades.csv'), 'w').write('variant\nST1 = x\nSTC = c\n')
    assert check(p, d) == [], check(p, d)
    open(p, 'w').write(good.replace("'lock': 0.1", "'lock': 5").replace(']\n', ", {'id': 'A2', 'adopted': '2026-12-24', 'sets': ['STC'], 'set': {'x': 1}, 'why': 'y'}]\n"))
    e = check(p, d); assert len(e) >= 4, e
    open(p, 'w').write('AUTO_CHANGES = [\n'); assert check(p, d)
    print('auto_change_check selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    e = check(sys.argv[1], sys.argv[2])
    print('OK' if not e else 'FAIL\n' + '\n'.join(e)); sys.exit(1 if e else 0)
