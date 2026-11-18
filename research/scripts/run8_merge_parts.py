"""Merge the Drive parts/ pickles (after xz -d) with the restricted unpickler in safeload.py. Usage: python -I run8_merge_parts.py <big_dir> <scripts_dir>"""
import sys, pickle
sys.path.insert(0, sys.argv[2])
from safeload import load, globals_used
B = sys.argv[1]
for f in ['ob0', 'ob1', 'sb0', 'sb1']:
    print(f, sorted(globals_used(f'{B}/{f}.pkl')))
ob = load(f'{B}/ob0.pkl'); ob.update(load(f'{B}/ob1.pkl'))
sb0 = load(f'{B}/sb0.pkl'); sb1 = load(f'{B}/sb1.pkl')
print(type(sb0), list(sb0)[:5] if isinstance(sb0, dict) else '')
if 'adj' in sb0: sb = {'adj': {**sb0['adj'], **sb1['adj']}}
else: sb = {'adj': {**sb0, **sb1}}
print(len(ob), len(sb['adj']), list(sb['adj'])[:50])
k = next(iter(ob)); print(k, ob[k].head(2)); k2 = next(iter(sb['adj'])); print(sb['adj'][k2].head(2), sb['adj'][k2].index.tz)
pickle.dump(ob, open(f'{B}/cell37_option_bars.clean.pkl', 'wb')); pickle.dump(sb, open(f'{B}/stock.clean.pkl', 'wb'))
