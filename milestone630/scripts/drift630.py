"""Build 630: trace the one file that 507's old-snapshot check (V25) flags inside the clean gate.

key2audit400/raw/scoreboard_verify.txt is the log that key2audit400/scripts/key2_scoreboard.py rewrites (with fresh per-check timings)
every time reposync411/scripts/run_all_verifiers411.sh runs; that script writes to the absolute archive path. This script records, for
that file: its entry in 507's and 600's gate snapshots, its entry in the 601..630 queue's start snapshot (taken before Build 601 wrote
anything), its current state, and the queue's start time. It writes raw/drift630.json and changes nothing.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone630/scripts/drift630.py [QUEUE_SNAP_META QUEUE_SNAP_SHA QUEUE_LOG]"""
import os, sys, json, hashlib, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); ROOT = os.path.abspath(os.path.join(B, '..'))
F = 'key2audit400/raw/scoreboard_verify.txt'
meta, shaf, qlog = (sys.argv[1:4] if len(sys.argv) > 3 else ('/home/user/qtools/snap_meta.tsv', '/home/user/qtools/snap_sha.txt', '/tmp/queue_601_630.log'))
def tsv(p):
    for l in open(p):
        k, h, s, m = l.rstrip('\n').split('\t')
        if k == F: return {'sha256': h, 'size': int(s), 'mtime_ns': int(m)}
qm = [l.rstrip('\n').split('\t') for l in open(meta) if l.startswith('./' + F + '\t')][0]
qs = [l.split()[0] for l in open(shaf) if l.rstrip().endswith('./' + F)][0]
qstart = re.search(r'^(\S+) queue start', open(qlog).read(), re.M).group(1)
p = os.path.join(ROOT, F); st = os.stat(p)
rec = {'file': F,
       'snapshot_507': tsv(os.path.join(ROOT, 'v2release507', 'raw', 'gate507', 'P0_before.tsv')),
       'snapshot_600': tsv(os.path.join(ROOT, 'milestone600', 'raw', 'gate600', 'P0_before.tsv')),
       'queue_start_snapshot': {'sha256': qs, 'size': int(qm[1]), 'mtime_s': qm[2]},
       'now': {'sha256': hashlib.sha256(open(p, 'rb').read()).hexdigest(), 'size': st.st_size, 'mtime_ns': st.st_mtime_ns},
       'queue_start_utc': qstart,
       'mtime_utc': datetime.datetime.fromtimestamp(st.st_mtime_ns / 1e9, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
rec['rewritten_before_queue'] = rec['mtime_utc'] < qstart and rec['now']['sha256'] == qs and rec['now']['size'] == int(qm[1])
rec['differs_from_507_and_600'] = rec['now']['sha256'] != rec['snapshot_507']['sha256'] and rec['snapshot_507'] == rec['snapshot_600']
json.dump(rec, open(os.path.join(B, 'raw', 'drift630.json'), 'w'), indent=1)
print(json.dumps(rec, indent=1))
