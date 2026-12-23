"""BUILD 578 COPY of wt54batchA_577/scripts/chain577.py (itself a copy of floors54_c_549/scripts/chain549.py). Changes: work dir /tmp/b578_w/w (env W578), log name E1_chain578_*, and every
finished batch is also appended to OUTDIR/<JSONL> (env JSONL, default wt54_batchA.jsonl) as one JSON line (parents, bounds, verdict,
per-stage survivors) and fsynced; a restart with the same start reads it and skips finished batches.
Original: BUILD 549 COPY of chain482.py: work dir /tmp/x549/w (or env W549), log name E1_chain549_*, OMP threads from env (default 4).
Build 482 E1: the weight-52 chain with CLASS DEDUP at the two fat stages.
The joint bound at stage L depends on a lift only through (c, n mod o_L).  A residue (B, c, n mod Mod) has lifts n + k*Mod that run
through EVERY class mod o_L that is = n mod G, G = gcd(Mod, o_L).  So all residues sharing (c, n mod G) see the same lifts: scan each such
class once (engine input "0 c key" with modulus G), then re-attach residues by gluing the two congruences.  Per-residue minimum =
max(B, class minimum); survivors = class survivors (bound < T) glued to every residue of that class.  Stages 48 and 54 run per residue.
usage: python3 -I -B chain482.py engine sweep50.txt outdir deadline_s batch_size start T [regress]"""
import subprocess, sys, time, os, math, json
binp, sweep, outd, dl, bs, start, T = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
regress = len(sys.argv) > 8
o72 = 70607251260
O = {48: 51840, 54: 53003160, 78: 27032094180, 108: 30769400156463619560}
W = os.environ.get('W578', '/tmp/b578_w/w'); os.makedirs(W, exist_ok=True)
env = dict(os.environ, OMP_NUM_THREADS=os.environ.get('OMP_NUM_THREADS', '4'))
lcm = lambda a, b: a // math.gcd(a, b) * b
def crt(n1, m1, n2, m2):
    g = math.gcd(m1, m2); assert (n2 - n1) % g == 0
    m2g = m2 // g; t = ((n2 - n1) // g) * pow(m1 // g, -1, m2g) % m2g if m2g > 1 else 0
    return (n1 + m1 * t) % (m1 // g * m2)
def engine(L, Mod, fin, fout, fmin=None):
    args = [binp, str(L), str(O[L]), str(Mod), str(T), fin, fout] + ([fmin] if fmin else [])
    r = subprocess.run(args, capture_output=True, text=True, env=env).stdout.strip().splitlines()
    return r
def per_residue(L, Mod, res):
    fin = f'{W}/in{L}.txt'; fo = f'{W}/out{L}.txt'
    open(fin, 'w').write(''.join(f'{b} {c} {n}\n' for b, c, n in res))
    r = engine(L, Mod, fin, fo)
    hist = r[-2].split(':', 1)[1].strip()
    out = [tuple(map(int, l.split())) for l in open(fo)]
    return out, lcm(Mod, O[L]), hist
def dedup(L, Mod, res):
    G = math.gcd(Mod, O[L]); keys = {}
    for b, c, n in res: keys.setdefault((c, n % G), []).append((b, n))
    kl = list(keys); fin = f'{W}/cin{L}.txt'; fo = f'{W}/cout{L}.txt'; fm = f'{W}/cmin{L}.txt'
    open(fin, 'w').write(''.join(f'0 {c} {k}\n' for c, k in kl))
    engine(L, G, fin, fo, fm)
    mins = [int(x) for x in open(fm)]
    cm = {kl[i]: mins[i] for i in range(len(kl))}
    surv = {}
    for l in open(fo):
        j, c, m = map(int, l.split()); surv.setdefault((c, m % G), []).append((j, m))
    NewMod = lcm(Mod, O[L]); out = []; hist = {}
    for key, lst in keys.items():
        for b, n in lst:
            mn = max(b, cm[key]); hist[mn] = hist.get(mn, 0) + 1
            for j, m in surv.get(key, []):
                out.append((max(b, j), key[0], crt(n, Mod, m, O[L])))
    hs = ' '.join(f'{k}:{v}' for k, v in sorted(hist.items()))
    return out, NewMod, hs, len(kl)
cells = [tuple(l.split()) for l in open(sweep)]
cells.sort(key=lambda t: (int(t[0]), int(t[2])))
t0 = time.time(); done = start; cert = 0; proc = 0
JL = os.path.join(outd, os.environ.get('JSONL', 'wt54_batchA.jsonl'))
if os.path.exists(JL):
    for l in open(JL):
        if l.strip(): r = json.loads(l); done = max(done, r['last'] + 1)
log = open(os.path.join(outd, f'E1_chain578_T{T}_from{done}.txt'), 'w')
log.write(f'== Build 578 chain (engine {os.path.basename(binp)}) T={T}, class dedup at L=78 and L=108, parents {start}.. of {len(cells)} (sorted hardest first), batches of {bs}\n')
while done < len(cells) and time.time() - t0 < dl:
    batch = cells[done:done + bs]; res = [(int(b), int(c), int(n)) for b, c, n in batch]; Mod = o72; info = []
    for L in (48, 54):
        res, Mod, h = per_residue(L, Mod, res); info.append(f'L{L}: surv {len(res)} | min-hist {h}')
        if not res: break
    if res:
        for L in (78, 108):
            res, Mod, h, nk = dedup(L, Mod, res); info.append(f'L{L}: surv {len(res)} | min-hist {h} | classes scanned {nk}')
            if not res: break
    ok = not res; proc += len(batch); cert += len(batch) if ok else 0
    bnd = sorted(set(int(c[0]) for c in batch))
    log.write(f'batch {done}..{done + len(batch) - 1} (bounds {bnd}): {"CLEARED" if ok else "SURVIVORS " + str(len(res))} t={time.time() - t0:.0f}s\n   ' + '\n   '.join(info) + '\n'); log.flush()
    with open(JL, 'a') as jf:
        jf.write(json.dumps(dict(first=done, last=done + len(batch) - 1, bounds=bnd, cleared=ok, stages=info, t=round(time.time() - t0, 1))) + '\n'); jf.flush(); os.fsync(jf.fileno())
    if not ok:
        open(os.path.join(outd, f'E1_survivors578_T{T}_b{done}.txt'), 'w').write(''.join(f'{j} {c} {n}\n' for j, c, n in res))
    done += len(batch)
log.write(f'== stopped: parents {start}..{done - 1} processed ({proc}), {cert} certified >= {T}, elapsed {time.time() - t0:.0f}s\n'); log.close()

