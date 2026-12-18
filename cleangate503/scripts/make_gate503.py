"""Build 503: derive scripts/clean_gate503.py from readonlygate472/scripts/clean_gate472.py (read-only) by anchored edits.
Every anchor must occur the stated number of times or the script stops. Usage: python3 -I -B make_gate503.py [SRC] [OUT]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/readonlygate472/scripts/clean_gate472.py'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'clean_gate503.py')
s = open(SRC).read(); R = []
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'anchor {a[:50]!r}: found {c}, want {n}')
    s = s.replace(a, b); R.append(a[:40])
rep('"""Build 472: the zero-side-effect master gate.', '"""Build 503: the zero-side-effect master gate, extended to builds 416-502.\n\nDerived from readonlygate472/scripts/clean_gate472.py (read-only) by scripts/make_gate503.py. Changes, all marked G503:\n  - the folder pattern 4[1-7]d only sees builds 410-479; it is widened to 4dd|50d so 480-502 join the extended tier;\n  - a verifier may be named verifyNNN.py or atlas_verifyNNN.py (501);\n  - the count of a suite is whichever summary comes last: the old "a / b" or the 475+ "N PASS[,] M FAIL";\n  - /tmp/tree468 is rebuilt from diversebeam468/scripts/tree468.c if missing (the 468 verifier calls it prebuilt);\n  - an empty /tmp/cg472/ made by the prerequisite scan is removed afterwards, so the 472 V15 stays true outside the gate;\n  - the Key 6.0 referee joins the core tier with --verify --full (122 checks);\n  - a third fault injection: a doctored 478 certificate file must turn the Key 6.0 referee red;\n  - scratch root /tmp/cg503, own folder cleangate503/ excluded from the snapshot.\n\nOriginal docstring follows.\n\nBuild 472: the zero-side-effect master gate.')
rep("SCR = '/tmp/cg472'", "SCR = '/tmp/cg503'")
rep("SELF = 'readonlygate472'", "SELF = 'cleangate503'   # G503")
rep("{SCR}/clean_gate472.py", "{SCR}/clean_gate503.py", 2)
rep("usage: clean_gate472.py OUTDIR", "usage: clean_gate503.py OUTDIR")
rep("       clean_gate472.py --inner", "       clean_gate503.py --inner")
rep("""def count(txt):
    m = re.findall(r'(\\d+)\\s*/\\s*(\\d+)', txt)
    return (int(m[-1][0]), int(m[-1][1])) if m else None""", """def count(txt):
    # G503: whichever summary comes LAST wins: "a / b" (416-474 style) or "N PASS[,] M FAIL" (475+ style)
    best = None
    for mm in re.finditer(r'(\\d+)\\s*/\\s*(\\d+)', txt): best = (mm.end(), int(mm.group(1)), int(mm.group(2)))
    for mm in re.finditer(r'(\\d+) PASS,? (\\d+) FAIL', txt):
        if best is None or mm.end() > best[0]: best = (mm.end(), int(mm.group(1)), int(mm.group(1)) + int(mm.group(2)))
    return (best[1], best[2]) if best else None""")
rep("if not re.search(r'4[1-7]\\d$', d)", "if not re.search(r'(4[1-9]\\d|50\\d)$', d)")
rep("('key5arena450/scripts/key5_arena.py', 58)]", "('key5arena450/scripts/key5_arena.py', 58), ('key6milestone500/scripts/key6_arena.py', 122)]   # G503")
rep("flags = ['--verify', '--full'] if 'key5_arena' in path else ['--verify']", "flags = ['--verify', '--full'] if ('key5_arena' in path or 'key6_arena' in path) else ['--verify']")
rep("""        m = re.search(r'(4[1-7]\\d)$', d)
        if not m: continue
        num = int(m.group(1)); v = f'{d}/scripts/verify{num}.py'
        if 416 <= num <= MAXB and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v))""",
"""        m = re.search(r'(4\\d\\d|50\\d)$', d)                                      # G503: was 4[1-7]\\d
        if not m: continue
        num = int(m.group(1))
        for name in (f'verify{num}.py', f'atlas_verify{num}.py'):              # G503: 501 names its checker atlas_verify501.py
            v = f'{d}/scripts/{name}'
            if 416 <= num <= MAXB and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break""")
rep("""    json.dump({'suites': suites, 'allok': allok, 'tot': tot, 'exp': exp, 'fault_verifier': f1, 'fault_raw': f2}, open(f'{resdir}/inner.json', 'w'))""",
"""    cf = f'{REAL}/freecap8_478/raw/E1_certified.json'; keep3 = open(cf).read()           # G503: third injection, on a 475+ raw file
    open(cf, 'w').write(keep3.replace('[82, 51]', '[82, 52]', 1))
    rc, txt, _ = run(['python3', '-I', '-B', 'key6milestone500/scripts/key6_arena.py', '--verify']); c3 = count(txt)
    open(cf, 'w').write(keep3)
    f3 = '[82, 51]' in keep3 and c3 is not None and c3[0] < c3[1]
    say(f'   doctored 478 certificate (tau_82* 51 -> 52) under the Key 6.0 referee: {c3} -> {"caught (suite red)" if f3 else "NOT CAUGHT"}')
    f2 = f2 and f3
    json.dump({'suites': suites, 'allok': allok, 'tot': tot, 'exp': exp, 'fault_verifier': f1, 'fault_raw': f2, 'fault_478': f3}, open(f'{resdir}/inner.json', 'w'))""")
rep("    say('== CORE TIER ==')", """    if not os.path.exists('/tmp/tree468'):                                  # G503: 468's verifier calls a prebuilt binary
        rc, txt, dt = run(['gcc', '-O3', '-fopenmp', '-o', '/tmp/tree468', 'diversebeam468/scripts/tree468.c', '-lm'])
        say(f'   /tmp/tree468 built from diversebeam468/scripts/tree468.c: rc {rc}')
    say('== CORE TIER ==')""")
rep("    if os.path.exists(SCR): shutil.rmtree(SCR)", """    if os.path.exists(SCR): shutil.rmtree(SCR)
    had472 = os.path.exists('/tmp/cg472')                                     # G503: the prerequisite scan makes /tmp/cg472/""")
rep("    shutil.rmtree(SCR, ignore_errors=True)\n    return verdict", """    shutil.rmtree(SCR, ignore_errors=True)
    if not had472 and os.path.isdir('/tmp/cg472') and not os.listdir('/tmp/cg472'): os.rmdir('/tmp/cg472')   # G503: leave 472's V15 true outside
    return verdict""")
rep("MAXB = int(os.environ.get('CG472_MAX', '471'))", "MAXB = int(os.environ.get('CG472_MAX', '502'))   # G503 default")
rep("say('A. snapshot of the real tree (SHA-256, size, mtime_ns), readonlygate472/ excluded')", "say('A. snapshot of the real tree (SHA-256, size, mtime_ns), cleangate503/ excluded')")
open(OUT, 'w').write(s)
print(f'wrote {OUT}: {len(R)} anchored edits')
