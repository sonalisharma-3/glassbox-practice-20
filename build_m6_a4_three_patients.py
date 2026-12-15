_s = open('gen_part2.py').read(); exec(_s[:_s.rindex("json.dump({'tasks'")])
THREE = ['N931650', 'N931652', 'N931701']
for name, crit, fn in TRIALS:
    print('M6', name, {m: fn(PID[m]) for m in THREE})
print('A4', notif([PID[m] for m in THREE]))
import json
el = {m: r for m in THREE if (r := TRIALS[0][2](PID[m]))}
print('SEPSIS', json.dumps(el, default=float))
RES = r'^(Z16|V09)'
mdro = {}
for m in THREE:
    c = cond[(cond.pid == PID[m]) & cond.code.astype(str).str.match(RES)].drop_duplicates('code')
    if len(c): mdro[m] = sorted({(r.code, r.disp) for r in c.itertuples()})
print('MDRO', json.dumps(mdro))
