# Build 367: pack the certificates into the standard-library gauntlet.
import json, zlib, base64
d = json.load(open('/mnt/project-files/partypooper367/raw/certs367.json'))
from collections import Counter
d['CERTS'] = {k: sorted([p, e] for p, e in Counter(v).items()) for k, v in d['CERTS'].items() if int(k) >= 10 ** 12}
for x0, land in (('27', 41), ('71', 37)):
    d['G8'][f'3x+1 x0={x0}'] = [t for t in d['G8'][f'3x+1 x0={x0}'] if t <= land]
blob = base64.b64encode(zlib.compress(json.dumps(d, separators=(',', ':')).encode(), 9)).decode()
src = open('/mnt/project-files/partypooper367/scripts/gauntlet_body.py').read()
assert src.count('@@BLOB@@') == 1
open('/mnt/project-files/partypooper367/shtuka_gauntlet.py', 'w').write(src.replace('@@BLOB@@', blob))
print('blob chars', len(blob))
