"""Build 551: derive scripts/clean_gate551.py from cleangate542/scripts/clean_gate542.py (read-only) by anchored edits.
Every anchor must occur the stated number of times or the script stops. Usage: python3 -I -B make_gate551.py [SRC] [OUT]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/cleangate542/scripts/clean_gate542.py'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'clean_gate551.py')
s = open(SRC).read(); R = []
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'anchor {a[:50]!r}: found {c}, want {n}')
    s = s.replace(a, b); R.append(a[:40])
rep('"""Build 542: the zero-side-effect master gate, widened to builds 416-541.',
    '"""Build 551: the zero-side-effect master gate, widened to builds 416-550.\n\n'
    'Derived from cleangate542/scripts/clean_gate542.py (read-only) by scripts/make_gate551.py. Changes, all marked G551:\n'
    '  - the Key 7.1 referee (milestone551/scripts/key71_arena.py --verify --full) and the atlas checker\n'
    '    (milestone551/scripts/atlas_verify551.py) join the core tier;\n'
    '  - scratch root /tmp/cg551, own folder milestone551/ excluded from the snapshot; default MAXBUILD = 550.\n\n'
    'Docstring of 542 follows.\n\n'
    'Build 542: the zero-side-effect master gate, widened to builds 416-541.')
rep("SCR = '/tmp/cg542'", "SCR = '/tmp/cg551'")
rep("SELF = 'cleangate542'   # G542", "SELF = 'milestone551'   # G551 (was cleangate542)")
rep("{SCR}/clean_gate542.py", "{SCR}/clean_gate551.py", 2)
rep("usage: clean_gate542.py OUTDIR", "usage: clean_gate551.py OUTDIR")
rep("       clean_gate542.py --inner", "       clean_gate551.py --inner")
rep("MAXB = int(os.environ.get('CG472_MAX', '541'))   # G542 default", "MAXB = int(os.environ.get('CG472_MAX', '550'))   # G551 default")
rep("('key61arena513/scripts/key61_arena.py', 153), ('key7arena521/scripts/key7_arena.py', 197)]   # G503, G542",
    "('key61arena513/scripts/key61_arena.py', 153), ('key7arena521/scripts/key7_arena.py', 197),\n"
    "            ('milestone551/scripts/key71_arena.py', KEY71), ('milestone551/scripts/atlas_verify551.py', ATLAS551)]   # G503, G542, G551")
rep("flags = ['--verify', '--full'] if any(k in path for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena')) else ['--verify']",
    "flags = ['--verify', '--full'] if any(k in path for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena', 'key71_arena')) else [] if 'atlas_verify' in path else ['--verify']")   # G551: the atlas checker takes no flags
rep("say('A. snapshot of the real tree (SHA-256, size, mtime_ns), cleangate542/ excluded')", "say('A. snapshot of the real tree (SHA-256, size, mtime_ns), milestone551/ excluded')")
rep("env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')",
    "env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')\n"
    "KEY71 = int(os.environ.get('CG551_KEY71', '0')); ATLAS551 = int(os.environ.get('CG551_ATLAS', '0'))   # G551: expected counts, set by the caller")
open(OUT, 'w').write(s)
print(f'wrote {OUT}: {len(R)} anchored edits')
