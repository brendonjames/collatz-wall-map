"""Build 635: writes key2paths635/scripts/clean_gate635.py from approvededit634/scripts/clean_gate634.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once (or the stated number of times), and marked G635.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B key2paths635/scripts/make_gate635.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ROOT, 'approvededit634')): ROOT = '/mnt/project-files'
src = open(os.path.join(ROOT, 'approvededit634', 'scripts', 'clean_gate634.py')).read()
def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90]); src = src.replace(old, new)
rep('"""Build 634: the zero-side-effect master gate, widened to builds 416-633, with one approved edit on record.\n', '''"""Build 635: the zero-side-effect master gate, widened to builds 416-634, with three approved edits on record.

Derived from approvededit634/scripts/clean_gate634.py (read-only) by scripts/make_gate635.py. Changes, all marked G635:
  - two more entries in the approved-edit ledger: Build 400's e2_tax400.py and naive_key2_check.py, edited on 2026-12-23 with the
    archive owner's approval, the same way as the scoreboard script;
  - the one-extra-byte fault is planted in each of the three ledger files in turn;
  - 634 joins the extended tier; the namescan covers 552..634; the era stage moves 552..635 aside;
  - default MAXBUILD = 634; scratch root /tmp/b635_cg; own folder key2paths635/ excluded from the snapshot.

Docstring of 634 follows.

Build 634: the zero-side-effect master gate, widened to builds 416-633, with one approved edit on record.
''')
rep("SCR = '/tmp/b634_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G634 (was /tmp/b633_cg)", "SCR = '/tmp/b635_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G635 (was /tmp/b634_cg)")
rep("SELF = 'approvededit634'   # G634 (was dategate633)", "SELF = 'key2paths635'   # G635 (was approvededit634)")
rep("os.environ.get('CG472_MAX', '633'))   # G634 default", "os.environ.get('CG472_MAX', '634'))   # G635 default")
rep("')}   # new SHA-256, the edit approved on 2026-12-23\n", """'),   # new SHA-256, the edit approved on 2026-12-23
         'key2audit400/scripts/e2_tax400.py': ('80bef69f9179df6d335b7d4730ea956001254c026deb7bc53853bde9268fe824', '2bf4353d7df077f193a4eaa0e215b42dea7bae5474f76a171c96904c9bb26073'),          # G635
         'key2audit400/scripts/naive_key2_check.py': ('6c0749a5d523b527f5a95726b1730cfcce2d9d7a9b61b3bda35e6e4def6a0bd2', '0788d2232bffd2a365bb555e9df07936dcc6d3122f67823e89914cc29df24107')}   # G635
""")
a = src.index("    q = f'{REAL}/{SCRIPT400}'; keepq"); b = src.index("    F.append(('the copy is back as it was", a)
src = src[:a] + '''    bad_ = []                                                                     # G635: every ledger file in turn
    for e in EDITS:
        q = f'{REAL}/{e}'; keepq = open(q, 'rb').read(); sq = os.stat(q); open(q, 'ab').write(b'\\n')
        ok, why = daterule(t507, c507, recheck(rec, REAL)); bad_.append(not ok and why == f"contents changed: ['{e}']")
        open(q, 'wb').write(keepq); os.utime(q, ns=(sq.st_atime_ns, sq.st_mtime_ns))
    F.append(('each approved script with one more byte in it', all(bad_) and len(bad_) == 3, f'{sum(bad_)}/{len(EDITS)} rejected as changed contents'))
''' + src[b:]
rep("6[0-2]\\d|63[0-3])$', d)   # G634", "6[0-2]\\d|63[0-4])$', d)   # G635")
rep("6[0-2]\\d|63[0-3])$', d)                       # G634: + 633;", "6[0-2]\\d|63[0-4])$', d)                       # G635: + 634; G634: + 633;")
rep("6[0-2]\\d|63[0-4])$', d))   # G634", "6[0-2]\\d|63[0-5])$', d))   # G635")
rep("namescan_552_633.txt", "namescan_552_634.txt"); rep(".md files in 552..633", ".md files in 552..634")
rep("{SCR}/clean_gate634.py", "{SCR}/clean_gate635.py", 3)
rep("approvededit634/ excluded')", "key2paths635/ excluded')")
rep("(date only + approved edit)", "(date only + approved edits)")
out = os.path.join(HERE, 'clean_gate635.py')
open(out, 'w').write(src)
print(f'wrote {out}: {len(src.splitlines())} lines')
