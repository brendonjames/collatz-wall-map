"""Build 507: derive clean_gate507.py from the read-only cleangate503/scripts/clean_gate503.py by anchored edits (marked G507).

Why a derived gate at all: run unchanged with MAXBUILD = 506 (run 1, kept in raw/gate507_run1/), the 503 gate goes red on
two suites, and both reds are gate-side, not archive-side:
  - 503's own verifier joins the extended tier once MAXBUILD >= 503, and its V12 asks that /tmp/cg472 not exist. But the
    gate's prerequisite scan creates an empty /tmp/cg472/ (named in the 472/503 gate scripts) and removes it only at the
    very end, after every suite has run. So inside its own gate, 503 can never be green. G507 removes that empty
    directory straight after the scan, as soon as it has been made, which is what 503 intended.
  - 497's verifier calls a prebuilt /tmp/tree497 and does not compile it (the 503 session happened to have one, as with
    /tmp/tree468 before it). G507 compiles it from streambeam497/scripts/tree497.c if missing, exactly as G503 did for 468.
Bookkeeping: the gate's own folder, excluded from the snapshot, becomes v2release507/ (so cleangate503/ is now protected
like every other folder 1-506); the default MAXBUILD is 506; the scratch root is /tmp/cg507.
Usage: python3 -I -B v2release507/scripts/make_gate507.py [CLEAN_GATE503] [OUT]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
SRC = sys.argv[1] if len(sys.argv) > 1 else A('cleangate503', 'scripts', 'clean_gate503.py')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'clean_gate507.py')
g = open(SRC).read(); EDITS = []
def edit(old, new, label, count=1):
    global g
    if g.count(old) != count: raise SystemExit(f'anchor {label!r} found {g.count(old)} times (want {count})')
    g = g.replace(old, new); EDITS.append(label)

edit('"""Build 503: the zero-side-effect master gate, extended to builds 416-502.\n',
     '"""Build 507: the 503 gate with five G507 edits (see v2release507/scripts/make_gate507.py): the empty /tmp/cg472 made by the\n'
     'prerequisite scan is removed straight after the scan (so 503\'s own V12 can hold inside the gate), /tmp/tree497 is built\n'
     'if missing, the gate\'s own folder is v2release507/, scratch root /tmp/cg507, default MAXBUILD 506.\n\n'
     'Build 503: the zero-side-effect master gate, extended to builds 416-502.\n', 'docstring')
edit("SCR = '/tmp/cg503';", "SCR = '/tmp/cg507';", 'scratch root')
edit("SELF = 'cleangate503'   # G503", "SELF = 'v2release507'   # G507 (was cleangate503)", 'own folder')
edit("MAXB = int(os.environ.get('CG472_MAX', '502'))   # G503 default", "MAXB = int(os.environ.get('CG472_MAX', '506'))   # G507 default", 'default MAXBUILD')
edit('''    dirs = set()
    for d in os.listdir(REAL):''', '''    dirs = set(); pre472 = os.path.exists('/tmp/cg472')                     # G507
    for d in os.listdir(REAL):''', 'remember /tmp/cg472')
edit('''    say(f'   scratch dirs ensured: {len(dirs)}')
''', '''    say(f'   scratch dirs ensured: {len(dirs)}')
    if not pre472 and os.path.isdir('/tmp/cg472') and not os.listdir('/tmp/cg472'):   # G507: 503's V12 must hold inside the gate too
        os.rmdir('/tmp/cg472'); say('   the empty /tmp/cg472 made by the scan was removed again (503 V12)')
''', 'remove /tmp/cg472 after the scan')
edit('''    say('== CORE TIER ==')''', '''    if not os.path.exists('/tmp/tree497'):                                  # G507: 497's verifier calls a prebuilt binary
        rc, txt, dt = run(['gcc', '-O3', '-fopenmp', '-o', '/tmp/tree497', 'streambeam497/scripts/tree497.c', '-lm'])
        say(f'   /tmp/tree497 built from streambeam497/scripts/tree497.c: rc {rc}')
    say('== CORE TIER ==')''', 'build /tmp/tree497')
edit("say('A. snapshot of the real tree (SHA-256, size, mtime_ns), cleangate503/ excluded')",
     "say('A. snapshot of the real tree (SHA-256, size, mtime_ns), v2release507/ excluded')", 'log line')
edit("shutil.copy(os.path.abspath(__file__), f'{SCR}/clean_gate503.py')", "shutil.copy(os.path.abspath(__file__), f'{SCR}/clean_gate507.py')", 'self copy')
edit("python3 -I -B {SCR}/clean_gate503.py --inner {RES}", "python3 -I -B {SCR}/clean_gate507.py --inner {RES}", 'inner call')
open(OUT, 'w').write(g)
print(f'wrote {OUT}: {len(EDITS)} anchored edits')
