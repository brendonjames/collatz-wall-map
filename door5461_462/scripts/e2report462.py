# Build 462 E2 report: split escape = T_pre + T_post at the seam m* = ceil(log_8 z0); post-seam hazard by age;
# a level-chain rebuild of the deep tail from the measured hazards, against the exact word law and the observed tail.
# Reads raw/E2_seam_1e8.txt, raw/E2_seam_1e9.txt, raw/E2_seam_rand80.txt, raw/E2_seam_neg1e9.txt. Writes raw/E2.txt.
import sys, re, math
sys.dont_write_bytecode = True
R = '/mnt/project-files/door5461_462/raw/'
out = []
def say(s): out.append(s); print(s)
def law(T):
    c = [7, -21, 35, -35, 21, -7, 1]
    return sum(c[i] * ((7 - i) / 8) ** T for i in range(7)) if T > 0 else 1.0
def load(fn):
    t = open(R + fn).read()
    head = re.search(r'seeds (\d+) max_escape (\d+) mean_pre (\S+) mean_post (\S+)', t)
    hist = {int(a): int(b) for a, b in re.findall(r' (\d+):(\d+)', re.search(r'escape_hist(.*)', t).group(1))}
    ms = {int(a): int(b) for a, b in re.findall(r' (\d+):(\d+)', re.search(r'mstar_hist(.*)', t).group(1))}
    seam = {int(a): int(b) for a, b in re.findall(r' (\d+):(\d+)', re.search(r'level_at_seam[^\n]*\)(.*)', t).group(1))}
    lv = {(s, int(e)): (int(v), int(u)) for s, e, v, u in re.findall(r'(pre|post) level (\d) visits (\d+) stepup (\d+)', t)}
    age = {}
    for e, body in re.findall(r'post_hazard_by_age level (\d)[^\n]*?\)(.*)', t):
        for b, v, u, m3 in re.findall(r' (\d+):(\d+)/(\d+)/(\d+)', body): age[(int(e), int(b))] = (int(v), int(u))
    return dict(n=int(head.group(1)), mx=int(head.group(2)), pre=float(head.group(3)), post=float(head.group(4)), hist=hist, ms=ms, seam=seam, lv=lv, age=age)
def tail(h, t):
    n = sum(h.values()); return sum(c for k, c in h.items() if k > t) / n
runs = [('[4, 10^8]', 'E2_seam_1e8.txt'), ('[4, 10^9]', 'E2_seam_1e9.txt'), ('80-bit random integers', 'E2_seam_rand80.txt'), ('[-10^9, -5] (tail of 7s)', 'E2_seam_neg1e9.txt')]
data = {}
for name, fn in runs:
    try: data[name] = load(fn)
    except (OSError, AttributeError): say(f'(missing {fn})')
say('E2.A split T_esc = T_pre + T_post at the seam m* = ceil(log_8 |z0|):')
for name, d in data.items():
    mm = sorted(d['ms'].items(), key=lambda t: -t[1])[0][0]
    say(f'   {name}: {d["n"]} seeds, max escape {d["mx"]}, mean T_pre {d["pre"]:.4f} + mean T_post {d["post"]:.4f} = {d["pre"] + d["post"]:.4f} (law 726/35 = {726 / 35:.4f}); typical m* {mm}; still in the tube at the seam: {1 - d["seam"].get(8, 0) / d["n"]:.4f}')
say('E2.B step-up rate per level, before vs after the seam (law e/8):')
for name in ('[4, 10^9]', '[-10^9, -5] (tail of 7s)'):
    if name not in data: continue
    d = data[name]
    say(f'   {name}: pre ' + ' '.join(f'{d["lv"][("pre", e)][1] / max(1, d["lv"][("pre", e)][0]):.5f}' for e in range(1, 8)) + ' | post ' + ' '.join(f'{d["lv"][("post", e)][1] / d["lv"][("post", e)][0]:.5f}' for e in range(1, 8)))
say('E2.C post-seam hazard by AGE (steps since the seam, bins of 8), level 1 (step-up iff letter -3; law 0.125); z = (rate - law)/sigma:')
for name, d in data.items():
    row = []
    for b in range(0, 16):
        if (1, b) in d['age'] and d['age'][(1, b)][0] >= 300:
            v, u = d['age'][(1, b)]; p = u / v; z = (p - 0.125) / math.sqrt(0.125 * 0.875 / v)
            row.append(f'{8 * b}-{8 * b + 7}: {p:.4f} ({z:+.1f})')
    say(f'   {name}: ' + ', '.join(row))
for e, lawe in ((2, 0.25), (3, 0.375)):
    d = data['[4, 10^9]']
    row = [f'{8 * b}: {d["age"][(e, b)][1] / d["age"][(e, b)][0]:.4f}' for b in range(4, 16) if (e, b) in d['age'] and d['age'][(e, b)][0] >= 300]
    say(f'   [4, 10^9] level {e} (law {lawe}): ' + ', '.join(row))
# level-chain rebuild of the tail for [4, 10^9]: pre-seam exact rates, post-seam rates from the measured (level, age-bin) table
d = data['[4, 10^9]']
def rebuild(d, use_age):
    tot = sum(d['ms'].values()); S = {}
    TM = 160
    surv = [0.0] * (TM + 1)
    for m, w in d['ms'].items():
        p = [0.0] * 9; p[1] = 1.0  # e_0 = 1
        for t in range(TM + 1):
            surv[t] += w / tot * sum(p[1:8])
            q = [0.0] * 9; q[8] = p[8]
            for e in range(1, 8):
                rate = e / 8
                if use_age and t >= m:
                    b = min((t - m) // 8, 15)
                    key = (e, b)
                    if e <= 3 and key in d['age'] and d['age'][key][0] >= 2000: rate = d['age'][key][1] / d['age'][key][0]
                q[e + 1] += p[e] * rate; q[e] += p[e] * (1 - rate)
            p = q
    return surv
s_law = rebuild(d, False); s_age = rebuild(d, True)
say('E2.D deep tail for [4, 10^9]: P(escape > t) observed / exact law, and the level-chain rebuild from the measured post-seam hazards / law:')
for t in (64, 80, 96, 104, 112, 120, 128):
    obs = tail(d['hist'], t)
    say(f'   t={t}: observed/law {obs / law(t):.3f}   rebuilt/law {s_age[t] / s_law[t]:.3f}   (observed {obs:.3e}, law {law(t):.3e}, counts above t {sum(c for k, c in d["hist"].items() if k > t)})')
open(R + 'E2.txt', 'w').write('\n'.join(out) + '\n')
