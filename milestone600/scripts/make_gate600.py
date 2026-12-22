"""Build 600: writes milestone600/scripts/clean_gate600.py from milestone594/scripts/clean_gate594.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once (or the stated number of times), and marked G600.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone600/scripts/make_gate600.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ROOT, 'milestone594')): ROOT = '/mnt/project-files'
src = open(os.path.join(ROOT, 'milestone594', 'scripts', 'clean_gate594.py')).read()
def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90]); src = src.replace(old, new)

rep('"""Build 594: the zero-side-effect master gate, widened to builds 416-593.\n', '''"""Build 600: the zero-side-effect master gate, widened to builds 416-599.

Derived from milestone594/scripts/clean_gate594.py (read-only) by scripts/make_gate600.py. Changes, all marked G600:
  - default MAXBUILD = 599; scratch root /tmp/b600_cg; own folder milestone600/ excluded from the snapshot;
  - the Key 7.3 referee (milestone600/scripts/key73_arena.py --verify --full) joins the core tier next to Key 7.2, and its
    --fault-test (4 planted faults) joins the fault-injection stage beside the Key 7.2 fault test;
  - the namescan suite now covers every .md file in the 552..600 build folders;
  - 594's verifier runs in the early stage, first of all (it checks that no /tmp/b5NN_ scratch exists, which stops being true once the
    pooled 565+ verifiers start making their own scratch directories, and its lootbox check compares 593's stored verify.txt, which
    593's own re-run rewrites);
  - the era stage moves 552..600 aside (was 552..599 by pattern, which missed nothing then but would miss milestone600 now);
  - the expected Key 7.2 --full count defaults to 288, its recorded value.

Docstring of 594 follows.

Build 594: the zero-side-effect master gate, widened to builds 416-593.
''')
rep("SCR = '/tmp/b594_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G594 (was /tmp/cg551)",
    "SCR = '/tmp/b600_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G600 (was /tmp/b594_cg)")
rep("SELF = 'milestone594'   # G594 (was milestone551)", "SELF = 'milestone600'   # G600 (was milestone594)")
rep("MAXB = int(os.environ.get('CG472_MAX', '593'))   # G594 default", "MAXB = int(os.environ.get('CG472_MAX', '599'))   # G600 default")
rep("KEY72 = int(os.environ.get('CG594_KEY72', '0'))   # G594: expected Key 7.2 --full count, set by the caller",
    "KEY72 = int(os.environ.get('CG594_KEY72', '288'))   # G600: Key 7.2's recorded --full count as default\n"
    "KEY73 = int(os.environ.get('CG600_KEY73', '0'))   # G600: expected Key 7.3 --full count, set by the caller")
rep("for d in sorted(os.listdir(REAL), key=lambda d: (not d.endswith('507'), d)):   # 507 first: 503's run rewrites cleangate503/raw/verify.txt, which 507 hashes",
    "for d in sorted(os.listdir(REAL), key=lambda d: (not d.endswith('594'), not d.endswith('507'), d)):   # 507 first: 503's run rewrites cleangate503/raw/verify.txt, which 507 hashes; G600: 594 before everything, because its lootbox check compares 593's stored verify.txt, which 593's own re-run rewrites (gate run 2 caught this)")
rep("mm = re.search(r'(503|507|592|593)$', d)   # G594: + 592, 593", "mm = re.search(r'(503|507|592|593|594)$', d)   # G594: + 592, 593; G600: + 594")
rep("            ('key72arena593/scripts/key72_arena.py', KEY72)]   # G594",
    "            ('key72arena593/scripts/key72_arena.py', KEY72), ('milestone600/scripts/key73_arena.py', KEY73)]   # G594, G600")
rep("'key71_arena', 'key72_arena')) else", "'key71_arena', 'key72_arena', 'key73_arena')) else")
rep("# G594: namescan over every .md in the 552..594 folders", "# G600: namescan over every .md in the 552..600 folders")
rep("mm = re.search(r'(55[2-9]|5[6-8]\\d|59[0-4])$', d)", "mm = re.search(r'(55[2-9]|5[6-9]\\d|600)$', d)   # G600")
rep("namescan_552_594.txt", "namescan_552_600.txt")
rep("namescan411 over {len(mds)} .md files in 552..594", "namescan411 over {len(mds)} .md files in 552..600")
rep("num not in (503, 507, 592, 593, 543, 551)", "num not in (503, 507, 592, 593, 594, 543, 551)")
rep("""    say(f'   Key 7.2 --fault-test (tau witness digit, moment a_11, closed-form constant, unit term + ledger line): {"4/4 caught" if f5 else "NOT CAUGHT"}')
""", """    say(f'   Key 7.2 --fault-test (tau witness digit, moment a_11, closed-form constant, unit term + ledger line): {"4/4 caught" if f5 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'milestone600/scripts/key73_arena.py', '--fault-test'])   # G600: the Key 7.3 planted faults
    f6 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key73_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.3 --fault-test (four planted faults on the 595..600 records): {"4/4 caught" if f6 else "NOT CAUGHT"}')
""")
rep("'fault_key72': f5, 'faults_caught': nf}", "'fault_key72': f5, 'fault_key73': f6, 'faults_caught': nf}")
rep("later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d)$', d))",
    "later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d|600)$', d))   # G600")
rep("{SCR}/clean_gate594.py", "{SCR}/clean_gate600.py", 3)
rep("milestone594/ excluded')", "milestone600/ excluded')")
rep("and fault_cmp and info.get('fault_key72')   # G594", "and fault_cmp and info.get('fault_key72') and info.get('fault_key73')   # G594, G600")
rep("""Key 7.2 fault test {"4/4" if info.get("fault_key72") else "MISSED"} -> {""",
    """Key 7.2 fault test {"4/4" if info.get("fault_key72") else "MISSED"}, Key 7.3 fault test {"4/4" if info.get("fault_key73") else "MISSED"} -> {""")
out = os.path.join(HERE, 'clean_gate600.py')
open(out, 'w').write(src)
print(f'wrote {out}: {len(src.splitlines())} lines')
