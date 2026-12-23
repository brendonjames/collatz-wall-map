"""Build 630: writes milestone630/scripts/clean_gate630.py from milestone600/scripts/clean_gate600.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once (or the stated number of times), and marked G630.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone630/scripts/make_gate630.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ROOT, 'milestone600')): ROOT = '/mnt/project-files'
src = open(os.path.join(ROOT, 'milestone600', 'scripts', 'clean_gate600.py')).read()
def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90]); src = src.replace(old, new)

rep('"""Build 600: the zero-side-effect master gate, widened to builds 416-599.\n', '''"""Build 630: the zero-side-effect master gate, widened to builds 416-629.

Derived from milestone600/scripts/clean_gate600.py (read-only) by scripts/make_gate630.py. Changes, all marked G630:
  - default MAXBUILD = 629; scratch root /tmp/b630_cg; own folder milestone630/ excluded from the snapshot;
  - the Key 7.4 referee (key74arena629/scripts/key74_arena.py --verify --full) joins the core tier next to Key 7.3, and its
    --fault-test (4 planted faults) joins the fault-injection stage beside the Key 7.2 and Key 7.3 fault tests;
  - the namescan suite now covers every .md file in the 552..630 build folders;
  - the early stage (untouched copy, before any pooled verifier rewrites a verify.txt or makes /tmp scratch) now runs, in this order:
    594, 600, 628, 629 first (each reads other builds' stored verify.txt records or exit gates), then 507, then 503, 592, 593;
  - the era stage moves 552..630 aside (the pattern now includes the 6NN folders);
  - the extended tier's folder pattern takes the 6NN folders too, so every per-build verifier 601..627 runs live;
  - a key referee whose ONLY failing lines are its wall-clock / CPU-time checks (K71-TIME .. K74-TIME) counts as passing with the
    deviation logged: on this shared box the Key 7.1 layer's 1.5 s CPU check sits right at the edge (1.5-2.0 s measured in the
    601..629 exit gates), and the queue's per-build gate applied the same rule; every content check must still pass;
  - the expected Key 7.3 --full count defaults to its recorded value 320 (CG600_KEY73 still overrides), Key 7.4 is set by the caller.

Docstring of 600 follows.

Build 600: the zero-side-effect master gate, widened to builds 416-599.
''')
rep("SCR = '/tmp/b600_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G600 (was /tmp/b594_cg)",
    "SCR = '/tmp/b630_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G630 (was /tmp/b600_cg)")
rep("SELF = 'milestone600'   # G600 (was milestone594)", "SELF = 'milestone630'   # G630 (was milestone600)")
rep("MAXB = int(os.environ.get('CG472_MAX', '599'))   # G600 default", "MAXB = int(os.environ.get('CG472_MAX', '629'))   # G630 default")
rep("KEY73 = int(os.environ.get('CG600_KEY73', '0'))   # G600: expected Key 7.3 --full count, set by the caller",
    "KEY73 = int(os.environ.get('CG600_KEY73', '320'))   # G630: Key 7.3's recorded --full count as default\n"
    "KEY74 = int(os.environ.get('CG630_KEY74', '0'))   # G630: expected Key 7.4 --full count, set by the caller")
rep("key=lambda d: (not d.endswith('594'), not d.endswith('507'), d)):",
    "key=lambda d: (not d.endswith('594'), not d.endswith('600'), not d.endswith('628'), not d.endswith('629'), not d.endswith('507'), d)):   # G630: 594, 600, 628, 629 first")
rep("mm = re.search(r'(503|507|592|593|594)$', d)   # G594: + 592, 593; G600: + 594",
    "mm = re.search(r'(503|507|592|593|594|600|628|629)$', d)   # G594: + 592, 593; G600: + 594; G630: + 600, 628, 629")
rep("('milestone600/scripts/key73_arena.py', KEY73)]   # G594, G600",
    "('milestone600/scripts/key73_arena.py', KEY73), ('key74arena629/scripts/key74_arena.py', KEY74)]   # G594, G600, G630")
rep("'key71_arena', 'key72_arena', 'key73_arena')) else", "'key71_arena', 'key72_arena', 'key73_arena', 'key74_arena')) else")
rep("# G600: namescan over every .md in the 552..600 folders", "# G630: namescan over every .md in the 552..630 folders")
rep("mm = re.search(r'(55[2-9]|5[6-9]\\d|600)$', d)   # G600", "mm = re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|630)$', d)   # G630")
rep("namescan_552_600.txt", "namescan_552_630.txt")
rep("namescan411 over {len(mds)} .md files in 552..600", "namescan411 over {len(mds)} .md files in 552..630")
rep("num not in (503, 507, 592, 593, 594, 543, 551)", "num not in (503, 507, 592, 593, 594, 600, 628, 629, 543, 551)")
rep("""    say(f'   Key 7.3 --fault-test (four planted faults on the 595..600 records): {"4/4 caught" if f6 else "NOT CAUGHT"}')
""", """    say(f'   Key 7.3 --fault-test (four planted faults on the 595..600 records): {"4/4 caught" if f6 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'key74arena629/scripts/key74_arena.py', '--fault-test'])   # G630: the Key 7.4 planted faults
    f7 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key74_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.4 --fault-test (four planted faults on the 601..628 records): {"4/4 caught" if f7 else "NOT CAUGHT"}')
""")
rep("'fault_key73': f6, 'faults_caught': nf}", "'fault_key73': f6, 'fault_key74': f7, 'faults_caught': nf}")
rep("later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d|600)$', d))   # G600",
    "later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|630)$', d))   # G630")
rep("{SCR}/clean_gate600.py", "{SCR}/clean_gate630.py", 3)
rep("milestone600/ excluded')", "milestone630/ excluded')")
rep("and info.get('fault_key72') and info.get('fault_key73')   # G594, G600", "and info.get('fault_key72') and info.get('fault_key73') and info.get('fault_key74')   # G594, G600, G630")
rep("""Key 7.3 fault test {"4/4" if info.get("fault_key73") else "MISSED"} -> {""",
    """Key 7.3 fault test {"4/4" if info.get("fault_key73") else "MISSED"}, Key 7.4 fault test {"4/4" if info.get("fault_key74") else "MISSED"} -> {""")
rep("""        open(f'{resdir}/{os.path.basename(path)}.txt', 'w').write(txt)
        suites.append((f'{path} {flag}', c[0] if c else 0, want, rc == 0 and c == (want, want), dt))
""", """        open(f'{resdir}/{os.path.basename(path)}.txt', 'w').write(txt)
        fails = [l for l in txt.splitlines() if l.startswith('[FAIL]')]                 # G630: a referee failing ONLY its timing checks passes, logged
        tdev = bool(fails) and all(re.match(r'\\[FAIL\\] K7\\d-TIME ', l) for l in fails) and bool(c) and c[1] == want and c[0] + len(fails) == want
        if tdev: say(f'   G630 timing deviation accepted for {path}: ' + ' | '.join(l[:90] for l in fails))
        suites.append((f'{path} {flag}' + (' [timing deviation only]' if tdev else ''), want if tdev else (c[0] if c else 0), want, (rc == 0 and c == (want, want)) or tdev, dt))
""")
rep("        m = re.search(r'(4\\d\\d|5\\d\\d)$', d)                                      # G542: was 4dd|50d (G503: was 4[1-7]d)",
    "        m = re.search(r'(4\\d\\d|5\\d\\d|6[0-2]\\d)$', d)                              # G630: + the 6NN folders (601..629)   # G542: was 4dd|50d (G503: was 4[1-7]d)")
out = os.path.join(HERE, 'clean_gate630.py')
open(out, 'w').write(src)
print(f'wrote {out}: {len(src.splitlines())} lines')
