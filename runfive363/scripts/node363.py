# Build 363 E1: time / evaluate single base-3 R = 5 nodes with 324's engine (COLD=3 stages 48 -> 144 -> 432)
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('COLD', '3')
import tree363 as T
eng = T._coeng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
for b in sys.argv[1].split(','):
    bits = tuple(int(ch) for ch in b); t = time.time()
    res = T.run_node(eng, bits, 5, q=3, c=int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    print(b, 'ALIVE' if res['alive'] else 'DEAD', {k: v for k, v in res.items() if k in ('base', 'killed', 'classes')}, f'{time.time() - t:.1f}s', flush=True)
