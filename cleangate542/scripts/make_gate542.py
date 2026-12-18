"""Build 542: derive scripts/clean_gate542.py from cleangate503/scripts/clean_gate503.py (read-only) by anchored edits.
Every anchor must occur the stated number of times or the script stops. Usage: python3 -I -B make_gate542.py [SRC] [OUT]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/cleangate503/scripts/clean_gate503.py'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'clean_gate542.py')
s = open(SRC).read(); R = []
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'anchor {a[:50]!r}: found {c}, want {n}')
    s = s.replace(a, b); R.append(a[:40])
rep('"""Build 503: the zero-side-effect master gate, extended to builds 416-502.',
    '"""Build 542: the zero-side-effect master gate, widened to builds 416-541.\n\n'
    'Derived from cleangate503/scripts/clean_gate503.py (read-only) by scripts/make_gate542.py. Changes, all marked G542:\n'
    '  - the folder pattern 4dd|50d stops at 509; it is widened to 4dd|5dd, in the prerequisite scan and in the extended tier;\n'
    '  - the Key 6.1 referee (key61arena513, 153 checks) and the Key 7.0 referee (key7arena521, 197 checks) join the core tier\n'
    '    with --verify --full;\n'
    '  - a verifier may also be named atlas_verify540.py (verifyNNN.py is still preferred when both exist);\n'
    '  - /tmp/tree497 is rebuilt from streambeam497/scripts/tree497.c if missing (497\'s verifier calls it prebuilt);\n'
    '  - a fourth fault injection: a doctored 516 certificate log (UNSAT(86, 52) flipped) must turn the Key 7.0 referee red;\n'
    '  - a suite\'s count is the summary line it wrote into raw/verify.txt during this run, when there is one (run 1 misread six\n'
    '    508+ verifiers that print one line per check);\n'
    '  - the gate-auditing verifiers of 503 and 507 run first, on the untouched copy, before anything else writes into it;\n'
    '  - scratch root /tmp/cg542, own folder cleangate542/ excluded from the snapshot; default MAXBUILD = 541.\n\n'
    'Docstring of 503 follows.\n\n'
    'Build 503: the zero-side-effect master gate, extended to builds 416-502.')
rep("SCR = '/tmp/cg503'", "SCR = '/tmp/cg542'")
rep("SELF = 'cleangate503'   # G503", "SELF = 'cleangate542'   # G542")
rep("{SCR}/clean_gate503.py", "{SCR}/clean_gate542.py", 2)
rep("usage: clean_gate503.py OUTDIR", "usage: clean_gate542.py OUTDIR")
rep("       clean_gate503.py --inner", "       clean_gate542.py --inner")
rep("MAXB = int(os.environ.get('CG472_MAX', '502'))   # G503 default", "MAXB = int(os.environ.get('CG472_MAX', '541'))   # G542 default")
rep("if not re.search(r'(4[1-9]\\d|50\\d)$', d)", "if not re.search(r'(4[1-9]\\d|5\\d\\d)$', d)")
rep("m = re.search(r'(4\\d\\d|50\\d)$', d)                                      # G503: was 4[1-7]\\d",
    "m = re.search(r'(4\\d\\d|5\\d\\d)$', d)                                      # G542: was 4dd|50d (G503: was 4[1-7]d)")
rep("('key6milestone500/scripts/key6_arena.py', 122)]   # G503",
    "('key6milestone500/scripts/key6_arena.py', 122),\n"
    "            ('key61arena513/scripts/key61_arena.py', 153), ('key7arena521/scripts/key7_arena.py', 197)]   # G503, G542")
rep("flags = ['--verify', '--full'] if ('key5_arena' in path or 'key6_arena' in path) else ['--verify']",
    "flags = ['--verify', '--full'] if any(k in path for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena')) else ['--verify']")
rep("    say('== CORE TIER ==')", """    if not os.path.exists('/tmp/tree497'):                                  # G542: 497's verifier calls a prebuilt binary
        rc, txt, dt = run(['gcc', '-O3', '-fopenmp', '-o', '/tmp/tree497', 'streambeam497/scripts/tree497.c', '-lm'])
        say(f'   /tmp/tree497 built from streambeam497/scripts/tree497.c: rc {rc}')
    say('== CORE TIER ==')""")
rep("""    f2 = f2 and f3
""", """    cf4 = f'{REAL}/tau86close_516/raw/E1_cert_m86.txt'; keep4 = open(cf4).read()      # G542: fourth injection, on a 505+ raw file
    open(cf4, 'w').write(keep4.replace('m 86 K 52 want UNSAT found no OK', 'm 86 K 52 want UNSAT found yes OK', 1))
    rc, txt, _ = run(['python3', '-I', '-B', 'key7arena521/scripts/key7_arena.py', '--verify']); c4 = count(txt)
    open(cf4, 'w').write(keep4)
    f4 = 'm 86 K 52 want UNSAT found no OK' in keep4 and c4 is not None and c4[0] < c4[1]
    say(f'   doctored 516 certificate log (UNSAT(86, 52) -> found yes) under the Key 7.0 referee: {c4} -> {"caught (suite red)" if f4 else "NOT CAUGHT"}')
    f2 = f2 and f3 and f4
""")
rep("'fault_478': f3}", "'fault_478': f3, 'fault_516': f4}")
rep("say('A. snapshot of the real tree (SHA-256, size, mtime_ns), cleangate503/ excluded')", "say('A. snapshot of the real tree (SHA-256, size, mtime_ns), cleangate542/ excluded')")
rep('"caught x3"', '"caught x4"')
rep("""        rc, txt, dt = run(['python3', '-I', '-B', v])
        c = count(txt)
        if c is None and os.path.exists(f'{REAL}/{d}/raw/verify.txt'): c = count(open(f'{REAL}/{d}/raw/verify.txt').read())""",
"""        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', v])
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'
        # G542: many 508+ verifiers print one line per check and write their summary only to raw/verify.txt, so the last
        # "a/b" in stdout can be a number inside a check label (run 1 read 533 as 1/8).  A summary line the verifier itself
        # wrote into the copy during this run wins.
        fresh = os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if fresh else []
        if lastl and re.search(r'\\d+ PASS,? \\d+ FAIL|\\d+\\s*/\\s*\\d+ PASS', lastl[0]): c = count(lastl[0])
        elif c is None and os.path.exists(vf): c = count(open(vf).read())""")
rep("""    def one(item):""", """    def one(item):   # (G542: see the summary rule inside)""")
rep("""    say('== SCRATCH PREREQUISITES (rebuilt inside the copy; /tmp scratch is wiped between sessions) ==')""",
"""    # G542: the gate-auditing verifiers of 503 and 507 check that the archive matches their own gate's snapshot (503: no
    # /tmp/cg472; 507: every file of 1-506 byte- and timestamp-identical).  Inside a later gate that only holds before any other
    # suite has touched the copy, so they run first, before the prerequisites, and join the extended tier's results.
    early = []
    for d in sorted(os.listdir(REAL), key=lambda d: not d.endswith('507')):   # 507 first: 503's run rewrites cleangate503/raw/verify.txt, which 507 hashes
        mm = re.search(r'(503|507)$', d)
        if not mm or int(mm.group(1)) > MAXB or not os.path.exists(f'{REAL}/{d}/scripts/verify{mm.group(1)}.py'): continue
        rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{mm.group(1)}.py']); open(f'{resdir}/verify{mm.group(1)}.txt', 'w').write(txt)
        early.append((int(mm.group(1)), d, rc, count(txt), dt))
    say(f'== EARLY (gate-auditing verifiers, run on the untouched copy): {[(e[0], e[3]) for e in early]} ==')
    say('== SCRATCH PREREQUISITES (rebuilt inside the copy; /tmp scratch is wiped between sessions) ==')""")
rep("""            if 416 <= num <= MAXB and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break""",
"""            if 416 <= num <= MAXB and num not in (503, 507) and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break   # G542: 503, 507 ran early""")
rep("""    with ThreadPoolExecutor(max_workers=3) as ex: res = sorted(ex.map(one, vers))""",
"""    with ThreadPoolExecutor(max_workers=3) as ex: res = sorted(list(ex.map(one, vers)) + early)   # G542: + the early suites""")

open(OUT, 'w').write(s)
print(f'wrote {OUT}: {len(R)} anchored edits')
