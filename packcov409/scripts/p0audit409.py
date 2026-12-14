"""P0.2 (Build 409): audit every invocation of the windowed tube engines (the only engines with the block rebase:
windowtube330 / 346 / 375 and copies) in builds 278..408 for block sizes B <= 15.  The engine's usage is
  windowtube p s a A B TMAX BLK [log_every]
so BLK is the 7th numeric argument after the binary.  Scans .sh/.py/.md/.txt files under 2 MB in folders whose scripts or report
mention a windowed engine, plus every command line written into a raw log."""
import os, re, glob
ROOT = '/mnt/project-files'
eng = re.compile(r'(windowtube\w*|\./wt\b|/wt\b|\bwt\b)\s+((?:-?\d+\s+){6,}\d+)')
hits = []; folders = []
for d in sorted(os.listdir(ROOT)):
    m = re.search(r'(\d{3})$', d)
    if not m or not (278 <= int(m.group(1)) <= 408) or d == 'packcov409': continue
    files = [f for f in glob.glob(f'{ROOT}/{d}/**/*', recursive=True) if os.path.isfile(f) and f.endswith(('.sh', '.py', '.md', '.txt', '.c')) and os.path.getsize(f) < 2_000_000]
    txt = {}
    for f in files:
        try: txt[f] = open(f, errors='replace').read()
        except Exception: pass
    if not any('windowtube' in t for t in txt.values()): continue
    folders.append(d)
    for f, t in txt.items():
        for mm in eng.finditer(t):
            nums = mm.group(2).split()
            if len(nums) >= 7:
                blk = int(nums[6]); hits.append((d, f[len(ROOT) + 1:], mm.group(1), ' '.join(nums[:8]), blk))
out = []
def say(s): print(s); out.append(s)
say(f'folders using a windowed engine: {folders}')
say(f'engine invocations found: {len(hits)}')
small = [h for h in hits if h[4] <= 15]
from collections import Counter
say('block sizes used (count): ' + ', '.join(f'B={b}: {c}' for b, c in sorted(Counter(h[4] for h in hits).items())))
say(f'invocations with B <= 15: {len(small)}')
for h in small: say('   %s | %s | %s %s | B=%d' % h)
open('/mnt/project-files/packcov409/raw/P0_small_block_audit.txt', 'w').write('\n'.join(out) + '\n')
