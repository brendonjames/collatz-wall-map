"""Build 450 verifier: runs the Key 5.0 arena (--full) and writes ONLY key5arena450/raw/verify.txt."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = subprocess.run([sys.executable, '-I', '-B', HERE + '/scripts/key5_arena.py', '--verify', '--full'], capture_output=True, text=True)
open(HERE + '/raw/verify.txt', 'w').write(p.stdout + p.stderr); print(p.stdout.splitlines()[-1]); sys.exit(p.returncode)
