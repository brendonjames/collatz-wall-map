"""Merge gram406 range outputs (same k) into one summary: max/min over all ranges, top-8 merged."""
import sys, re
files = sys.argv[1:]; rows = {}; units = 0; k = None
for f in files:
    for line in open(f):
        if line.startswith('k '):
            p = line.split(); k = int(p[1]); units += int(p[-1]); continue
        p = line.split(); key = (p[0], p[1])
        v = dict(maxCS=(float(p[3]), int(p[5])), minCS=(float(p[7]), int(p[9])), maxFL=(float(p[11]), int(p[13])),
                 maxR=(float(p[15]), int(p[17])), minR=float(p[19]), minFL=float(p[21]), top=[(float(x.split(':')[1]), int(x.split(':')[0])) for x in p[23:]])
        if key not in rows: rows[key] = v; continue
        o = rows[key]
        for m in ('maxCS', 'maxFL', 'maxR'): o[m] = max(o[m], v[m])
        o['minCS'] = min(o['minCS'], v['minCS']); o['minR'] = min(o['minR'], v['minR']); o['minFL'] = min(o['minFL'], v['minFL']); o['top'] = sorted(o['top'] + v['top'], reverse=True)[:8]
print(f'k {k} merged units {units}')
for key, o in rows.items():
    print(f"{key[0]} {key[1]} maxCS {o['maxCS'][0]:.10f} a {o['maxCS'][1]} minCS {o['minCS'][0]:.10f} a {o['minCS'][1]} maxFL {o['maxFL'][0]:.10f} a {o['maxFL'][1]} "
          f"maxTr/D {o['maxR'][0]:.6f} a {o['maxR'][1]} minTr/D {o['minR']:.6f} minFL {o['minFL']:.10f} top8 " + ' '.join(f'{a}:{c:.8f}' for c, a in o['top']))
