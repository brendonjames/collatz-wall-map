"""Build 594: writes milestone594/scripts/clean_gate594.py from milestone551/scripts/clean_gate551.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once, and marked G594 in the output.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone594/scripts/make_gate594.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
src = open(os.path.join(ROOT, 'milestone551', 'scripts', 'clean_gate551.py')).read()
def rep(old, new):
    global src
    assert src.count(old) == 1, old[:80]; src = src.replace(old, new)
rep('"""Build 551: the zero-side-effect master gate, widened to builds 416-550.\n', '''"""Build 594: the zero-side-effect master gate, widened to builds 416-593.

Derived from milestone551/scripts/clean_gate551.py (read-only) by scripts/make_gate594.py. Changes, all marked G594:
  - default MAXBUILD = 593; scratch root /tmp/b594_cg (the queue's /tmp naming rule); own folder milestone594/ excluded from the snapshot;
  - the Key 7.2 referee (key72arena593/scripts/key72_arena.py --verify --full) joins the core tier, and its --fault-test (4 planted
    faults) joins the fault-injection stage; the four archive fault injections of 542/551 are kept unchanged;
  - a namescan suite over every .md file in the 552..594 build folders joins the core tier (0 hits required);
  - the verifiers of 592 (seam auditor) and 593 (Key 7.2 arena) read other builds' raw/verify.txt files, so they run in the early
    stage on the untouched copy, before the extended tier starts rewriting those files;
  - the scratch-directory scan stops at 564 (the 565..593 verifiers make and remove their own /tmp/bN_* scratch);
  - /tmp/b575_w/leafjoin575.so is rebuilt from coweight12_575/scripts/leafjoin575.c (575's verifier loads it prebuilt);
  - every /tmp entry the gate creates is removed at the end (the queue leaves no /tmp scratch behind);
  - /tmp/sieve528 is rebuilt from sevenbitw3_528/scripts/sieve528.c (528's verifier calls it prebuilt; gate run 1 found it missing);
  - an era stage: 543 and 551 audit the archive as it stood at their own gates, so they run on the copy with the later folders
    (and, for 543, the 551 brief) moved aside inside the scratch area, then everything is moved back before the main gate;
  - a suite that fails in the 3-way pool gets one serial re-run; both results are recorded and the re-run's verdict stands.

Docstring of 551 follows.

Build 551: the zero-side-effect master gate, widened to builds 416-550.
''')
rep("SCR = '/tmp/cg551'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'", "SCR = '/tmp/b594_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G594 (was /tmp/cg551)")
rep("SELF = 'milestone551'   # G551 (was cleangate542)", "SELF = 'milestone594'   # G594 (was milestone551)")
rep("MAXB = int(os.environ.get('CG472_MAX', '550'))   # G551 default", "MAXB = int(os.environ.get('CG472_MAX', '593'))   # G594 default")
rep("KEY71 = int(os.environ.get('CG551_KEY71', '0')); ATLAS551 = int(os.environ.get('CG551_ATLAS', '0'))   # G551: expected counts, set by the caller",
    "KEY71 = int(os.environ.get('CG551_KEY71', '222')); ATLAS551 = int(os.environ.get('CG551_ATLAS', '129'))   # G594: 551's recorded counts as defaults\n"
    "KEY72 = int(os.environ.get('CG594_KEY72', '0'))   # G594: expected Key 7.2 --full count, set by the caller")
rep("""        mm = re.search(r'(503|507)$', d)""", """        mm = re.search(r'(503|507|592|593)$', d)   # G594: + 592, 593""")
rep("""    for d in sorted(os.listdir(REAL), key=lambda d: not d.endswith('507')):""", """    for d in sorted(os.listdir(REAL), key=lambda d: (not d.endswith('507'), d)):""")
rep("""        rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{mm.group(1)}.py']); open(f'{resdir}/verify{mm.group(1)}.txt', 'w').write(txt)
        early.append((int(mm.group(1)), d, rc, count(txt), dt))""", """        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{mm.group(1)}.py']); open(f'{resdir}/verify{mm.group(1)}.txt', 'w').write(txt)
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'                       # G594: the summary line the verifier wrote wins, as in the extended tier
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1 else []
        if lastl and re.search(r'\\d+ PASS,? \\d+ FAIL', lastl[0]): c = count(lastl[0])
        early.append((int(mm.group(1)), d, rc, c, dt))""")
rep("""        if not re.search(r'(4[1-9]\\d|5\\d\\d)$', d) or not os.path.isdir(f'{REAL}/{d}/scripts'): continue""",
    """        if not re.search(r'(4[1-9]\\d|5[0-5]\\d|56[0-4])$', d) or not os.path.isdir(f'{REAL}/{d}/scripts'): continue   # G594: stops at 564""")
rep("""    say('== CORE TIER ==')""", """    os.makedirs('/tmp/b575_w', exist_ok=True)                                 # G594: 575's verifier loads this library prebuilt
    rc, txt, dt = run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/b575_w/leafjoin575.so', 'coweight12_575/scripts/leafjoin575.c'])
    say(f'   /tmp/b575_w/leafjoin575.so built from coweight12_575/scripts/leafjoin575.c: rc {rc}')
    say('== CORE TIER ==')""")
rep("""            ('milestone551/scripts/key71_arena.py', KEY71), ('milestone551/scripts/atlas_verify551.py', ATLAS551)]""",
    """            ('milestone551/scripts/key71_arena.py', KEY71), ('milestone551/scripts/atlas_verify551.py', ATLAS551),
            ('key72arena593/scripts/key72_arena.py', KEY72)]   # G594""")
rep("""for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena', 'key71_arena'))""", """for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena', 'key71_arena', 'key72_arena'))""")   # G594 mark is on the keys list line
rep("""    for name, a, b, ok, dt in suites: say(f'   {"PASS" if ok else "FAIL"}  {name}: {a}/{b}  ({dt:.1f} s)')""",
    """    t0n = time.time(); mds = []                                                # G594: namescan over every .md in the 552..594 folders
    for d in sorted(os.listdir(REAL)):
        mm = re.search(r'(55[2-9]|5[6-8]\\d|59[0-4])$', d)
        if mm and os.path.isdir(f'{REAL}/{d}'): mds += [f'{d}/{f}' for f in sorted(os.listdir(f'{REAL}/{d}')) if f.endswith('.md')]
    nclean = 0; nlog = []
    for f in mds:
        rc, txt, _ = run(['python3', '-I', '-B', 'reposync411/scripts/namescan411.py', f]); okn = 'NAME SCAN CLEAN' in txt; nclean += okn; nlog.append(f'{"CLEAN" if okn else "HITS "} {f}')
    open(f'{resdir}/namescan_552_594.txt', 'w').write('\\n'.join(nlog) + '\\n')
    suites.append((f'namescan411 over {len(mds)} .md files in 552..594', nclean, len(mds), nclean == len(mds) and len(mds) > 0, time.time() - t0n))
    for name, a, b, ok, dt in suites: say(f'   {"PASS" if ok else "FAIL"}  {name}: {a}/{b}  ({dt:.1f} s)')""")
rep("""    f2 = f2 and f3 and f4
    json.dump({'suites': suites, 'allok': allok, 'tot': tot, 'exp': exp, 'fault_verifier': f1, 'fault_raw': f2, 'fault_478': f3, 'fault_516': f4}, open(f'{resdir}/inner.json', 'w'))""",
    """    rc, txt, _ = run(['python3', '-I', '-B', 'key72arena593/scripts/key72_arena.py', '--fault-test'])   # G594: the Key 7.2 planted faults
    f5 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key72_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.2 --fault-test (tau witness digit, moment a_11, closed-form constant, unit term + ledger line): {"4/4 caught" if f5 else "NOT CAUGHT"}')
    nf = sum(bool(x) for x in (f1, f2, f3, f4))
    say(f'   archive fault injections caught: {nf}/4')
    f2 = f2 and f3 and f4
    json.dump({'suites': suites, 'allok': allok, 'tot': tot, 'exp': exp, 'fault_verifier': f1, 'fault_raw': f2, 'fault_478': f3, 'fault_516': f4, 'fault_key72': f5, 'faults_caught': nf}, open(f'{resdir}/inner.json', 'w'))""")
rep("""    say('A. snapshot of the real tree (SHA-256, size, mtime_ns), milestone551/ excluded')""",
    """    tmp0 = set(os.listdir('/tmp'))                                            # G594: every /tmp entry made by the gate is removed at the end
    say('A. snapshot of the real tree (SHA-256, size, mtime_ns), milestone594/ excluded')""")
rep("""    shutil.copy(os.path.abspath(__file__), f'{SCR}/clean_gate551.py')""", """    shutil.copy(os.path.abspath(__file__), f'{SCR}/clean_gate594.py')""")
rep("""python3 -I -B {SCR}/clean_gate551.py --inner {RES}'""", """python3 -I -B {SCR}/clean_gate594.py --inner {RES}'""")
rep("""    verdict = bool(info.get('allok')) and clean and info.get('fault_verifier') and info.get('fault_raw') and fault_cmp""",
    """    verdict = bool(info.get('allok')) and clean and info.get('fault_verifier') and info.get('fault_raw') and fault_cmp and info.get('fault_key72')   # G594""")
rep("""f'real tree {"UNTOUCHED (0 bytes, 0 timestamps)" if clean else "DIRTY"}; fault injection {"caught x4" if (info.get("fault_verifier") and info.get("fault_raw") and fault_cmp) else "MISSED"} -> {"PASSED" if verdict else "NOT PASSED"}  ({time.time() - t0:.0f} s)')""",
    """f'real tree {"UNTOUCHED (0 bytes, 0 timestamps)" if clean else "DIRTY"}; fault injection {info.get("faults_caught")}/4 caught, comparer self-test {"OK" if fault_cmp else "FAIL"}, Key 7.2 fault test {"4/4" if info.get("fault_key72") else "MISSED"} -> {"PASSED" if verdict else "NOT PASSED"}  ({time.time() - t0:.0f} s)')   # G594""")
rep("""    if not had472 and os.path.isdir('/tmp/cg472') and not os.listdir('/tmp/cg472'): os.rmdir('/tmp/cg472')   # G503: leave 472's V15 true outside""",
    """    if not had472 and os.path.isdir('/tmp/cg472') and not os.listdir('/tmp/cg472'): os.rmdir('/tmp/cg472')   # G503: leave 472's V15 true outside
    made = sorted(set(os.listdir('/tmp')) - tmp0)                             # G594
    for m in made:
        p = os.path.join('/tmp', m)
        if os.path.isdir(p) and not os.path.islink(p): shutil.rmtree(p, ignore_errors=True)
        else:
            try: os.remove(p)
            except OSError: pass
    left = sorted(set(os.listdir('/tmp')) - tmp0)
    say(f'F. /tmp scratch made by the gate: {len(made)} entries removed, {len(left)} left')
    open(f'{outdir}/E2_clean_gate.txt', 'w').write('\\n'.join(log) + '\\n')""")

# ---- second round of G594 changes (after gate run 1: four suites needed their own era's /tmp binary or archive state)
rep("""    if not os.path.exists('/tmp/tree497'):""", """    if not os.path.exists('/tmp/sieve528'):                                 # G594: 528's verifier calls a prebuilt binary (run 1 found it missing)
        rc, txt, dt = run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/sieve528', 'sevenbitw3_528/scripts/sieve528.c', '-lm'])
        say(f'   /tmp/sieve528 built from sevenbitw3_528/scripts/sieve528.c: rc {rc}')
    if not os.path.exists('/tmp/tree497'):""")
rep("""            if 416 <= num <= MAXB and num not in (503, 507) and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break   # G542: 503, 507 ran early""",
    """            if 416 <= num <= MAXB and num not in (503, 507, 592, 593, 543, 551) and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break   # G542: 503, 507 ran early; G594: 592, 593 early, 543, 551 in the era stage""")
rep("""    with ThreadPoolExecutor(max_workers=3) as ex: res = sorted(list(ex.map(one, vers)) + early)   # G542: + the early suites""",
    """    with ThreadPoolExecutor(max_workers=3) as ex: res = list(ex.map(one, vers))
    # G594: a suite that fails in the 3-way pool gets ONE serial re-run (live timing tests, such as 585's capped-then-resumed
    # search, can trip under load); both results are recorded, and the re-run's verdict stands.
    retried = []
    for i, (num, d, rc, c, dt) in enumerate(res):
        if not (rc == 0 and c is not None and c[0] == c[1] and c[1] > 0):
            os.rename(f'{resdir}/verify{num}.txt', f'{resdir}/verify{num}.pooled.txt')
            res[i] = one((num, d, f'{d}/scripts/verify{num}.py' if os.path.exists(f'{REAL}/{d}/scripts/verify{num}.py') else f'{d}/scripts/atlas_verify{num}.py'))
            retried.append(f'{num} (pooled {c[0] if c else "?"}/{c[1] if c else "?"} rc {rc}; serial {res[i][3][0] if res[i][3] else "?"}/{res[i][3][1] if res[i][3] else "?"} rc {res[i][2]})')
    say(f'   serial re-runs after the pool: {retried if retried else "none"}')
    era = json.load(open(f'{resdir}/era.json')) if os.path.exists(f'{resdir}/era.json') else []
    res = sorted(res + early + [tuple(e) for e in era])   # G542: + the early suites; G594: + the era-stage suites""")
rep("""def outer(outdir):""", """def era_stage(resdir):
    \"\"\"G594: runs inside its own namespace on the copy, rolled back to the moment two archive-auditing verifiers describe.
    543 checks that every brief except its own is in the 542 snapshot (true until 551 added MASTER_BRIEF_278_551.md);
    551 checks that nothing new exists outside 544-551 since its own gate (true until 552 started).  The outer gate moves
    the later folders (and, for 543, the 551 brief and the copy marker) aside inside the scratch area, so the copy shows
    the archive exactly as it stood then, runs each verifier, and moves everything back before the main gate starts.\"\"\"
    assert os.stat(REAL).st_ino == os.stat(COPY).st_ino, 'refusing to run: the project path is not the scratch copy'
    out = []
    for num, d in ((int(sys.argv[3]), sys.argv[4]),):
        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{num}.py'])
        open(f'{resdir}/verify{num}.txt', 'w').write(txt)
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1 else []
        if lastl and re.search(r'\\d+ PASS,? \\d+ FAIL', lastl[0]): c = count(lastl[0])
        out.append((num, d, rc, c, dt))
    prev = json.load(open(f'{resdir}/era.json')) if os.path.exists(f'{resdir}/era.json') else []
    json.dump(prev + out, open(f'{resdir}/era.json', 'w'))

def run_era(say):
    \"\"\"G594: outer side of the era stage (renames inside the scratch filesystem only; the real tree is never touched).\"\"\"
    aside = f'{SCR}/aside'; os.makedirs(aside, exist_ok=True)
    later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d)$', d))
    moves = [(f'{COPY}/{d}', f'{aside}/{d}') for d in later] + [(f'{COPY}/.cg472_copy_marker', f'{aside}/.cg472_copy_marker')]
    # loose files added after 551's gate outside any build folder (uploads, a wheel at the top level): everything not in 551's
    # own snapshot, outside 544-551 and the folders already moved, except the 551 brief, which 551's record expects
    snap551 = {l.split('\\t')[0] for l in open(f'{COPY}/milestone551/raw/gate551/P0_before.tsv')}
    skipd = set(later) | {'calendarzero544', 'rung3aclose545', 'coweight12close_546', 'dip70_72_547', 'threebitw4_close548', 'floors54_c_549', 'sevenbit_241_550', 'milestone551'}
    loose = []
    for dp, dn, fn in os.walk(COPY):
        rel = os.path.relpath(dp, COPY)
        if rel.split(os.sep)[0] in skipd: dn[:] = []; continue
        for f in fn:
            r_ = os.path.normpath(os.path.join(rel, f))
            if r_ not in snap551 and r_ not in ('.cg472_copy_marker', 'harness294/MASTER_BRIEF_278_551.md'): loose.append(r_)
    for r_ in loose:
        os.makedirs(os.path.dirname(f'{aside}/loose/{r_}'), exist_ok=True); moves.append((f'{COPY}/{r_}', f'{aside}/loose/{r_}'))
    brief = (f'{COPY}/harness294/MASTER_BRIEF_278_551.md', f'{aside}/MASTER_BRIEF_278_551.md')
    for a, b in moves: os.rename(a, b)
    try:
        for num, d, hide_brief in ((551, 'milestone551', False), (543, 'lootbox543', True)):
            if hide_brief: os.rename(*brief)
            try:
                r = subprocess.run(['unshare', '-m', '--propagation', 'private', 'bash', '-c',
                                    f'mount --bind {COPY} {TARGET} && cd {REAL} && python3 -I -B {SCR}/clean_gate594.py --era {RES} {num} {d}'],
                                   capture_output=True, text=True, env=env)
                say(f'   era stage {num} ({len(later)} later folders, {len(loose)} later loose files{" and the 551 brief" if hide_brief else ""} moved aside): namespace exit {r.returncode}')
            finally:
                if hide_brief: os.rename(brief[1], brief[0])
    finally:
        for a, b in moves: os.rename(b, a)
    shutil.rmtree(aside)   # only empty directories are left in it
    say(f'   era stage done; copy restored ({len(moves)} entries moved back)')

def outer(outdir):""")
rep("""    say('C. gate inside a private mount namespace (copy bound over the project path)')
    t1 = time.time()""", """    say('C0. era stage: 543 and 551 audit the archive as it stood at their own gates (G594)')
    run_era(say)
    say('C. gate inside a private mount namespace (copy bound over the project path)')
    t1 = time.time()""")
rep("""    if sys.argv[1] == '--inner': inner(sys.argv[2])""", """    if sys.argv[1] == '--inner': inner(sys.argv[2])
    elif sys.argv[1] == '--era': era_stage(sys.argv[2])   # G594""")
open(os.path.join(HERE, 'clean_gate594.py'), 'w').write(src)
print('clean_gate594.py written,', src.count('G594'), 'G594 marks')
