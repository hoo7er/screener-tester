import pickle, pickletools, sys, io
ALLOWED_MOD = ('pandas', 'numpy', 'pytz', 'datetime', 'zoneinfo', 'dateutil', 'builtins', 'copyreg', 'collections', '_codecs')
BAD = {('builtins', n) for n in ['eval', 'exec', 'open', 'getattr', '__import__', 'compile', 'input', 'setattr', 'delattr', 'globals', 'vars']}
class R(pickle.Unpickler):
    def find_class(self, m, n):
        if (m, n) == ('pytz', '_p'):
            from zoneinfo import ZoneInfo
            return lambda *a: ZoneInfo(a[0])
        if (m, n) == ('pydantic_core._pydantic_core', 'TzInfo'): return super().find_class(m, n)
        if not m.split('.')[0] in ALLOWED_MOD or (m, n) in BAD or m in ('os', 'subprocess', 'posix', 'sys'):
            raise pickle.UnpicklingError(f'blocked {m}.{n}')
        return super().find_class(m, n)
def globals_used(path):
    s = set()
    data = open(path, 'rb').read()
    ops = list(pickletools.genops(data))
    strs = []
    for op, arg, pos in ops:
        if op.name in ('GLOBAL',):
            s.add(arg)
        if op.name in ('SHORT_BINUNICODE', 'BINUNICODE', 'UNICODE'):
            strs.append(arg)
        if op.name == 'STACK_GLOBAL':
            s.add(' '.join(strs[-2:]))
    return s
def load(p):
    return R(open(p, 'rb')).load()
