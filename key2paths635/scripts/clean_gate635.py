#!/usr/bin/env python3
"""Build 635: the zero-side-effect master gate, widened to builds 416-634, with three approved edits on record.

Derived from approvededit634/scripts/clean_gate634.py (read-only) by scripts/make_gate635.py. Changes, all marked G635:
  - two more entries in the approved-edit ledger: Build 400's e2_tax400.py and naive_key2_check.py, edited on 2026-12-23 with the
    archive owner's approval, the same way as the scoreboard script;
  - the one-extra-byte fault is planted in each of the three ledger files in turn;
  - 634 joins the extended tier; the namescan covers 552..634; the era stage moves 552..635 aside;
  - default MAXBUILD = 634; scratch root /tmp/b635_cg; own folder key2paths635/ excluded from the snapshot.

Docstring of 634 follows.

Build 634: the zero-side-effect master gate, widened to builds 416-633, with one approved edit on record.

Derived from dategate633/scripts/clean_gate633.py (read-only) by scripts/make_gate634.py. Changes, all marked G634:
  - THE APPROVED-EDIT LEDGER (EDITS).  Build 400's scoreboard script was edited on 2026-12-23, with the archive owner's approval, so a
    check run no longer writes into the archive.  507's V25 sees that as a changed file.  The gate counts a changed file as approved
    only if 507's record holds the ledger's old SHA-256 and the file now holds the ledger's new one.  Any other bytes stay a red light.
  - one more planted fault: the edited script with one byte appended must be rejected;
  - 633 joins the extended tier; the namescan covers 552..633; the era stage moves 552..634 aside;
  - default MAXBUILD = 633; scratch root /tmp/b634_cg; own folder approvededit634/ excluded from the snapshot.

Docstring of 633 follows.

Build 633: the zero-side-effect master gate, widened to builds 416-632, with the date-only rule.

Derived from milestone630/scripts/clean_gate630.py (read-only) by scripts/make_gate633.py. Changes, all marked G633:
  - THE DATE-ONLY RULE (daterule).  507's check V25 wants every file of builds 1-506 byte- and timestamp-identical to 507's own
    snapshot.  The project mount stamps a file with its save time and ignores any date set on it, so a restored file can have the
    right bytes and the wrong date.  The gate re-hashes that whole snapshot itself.  507 is accepted as a LOGGED DEVIATION only if
    V25 is its only failing check, no file of the snapshot is missing, every moved file has the recorded SHA-256 and size (so only
    the date differs), and the files V25 names are the ones the gate found.  Each such file is named in the log.
  - 630's OUTDATED EXCUSE (rule630).  630's verifier excused 507's red light only while the rewritten Key 2 timing log was in place.
    The original log is back, so that excuse no longer applies.  630 is accepted as a LOGGED DEVIATION only if its clean-gate-record
    check is its only failing line, its stored record is the one it describes (507's V25 the sole red suite, that log its only
    flag, tree untouched, every fault caught), and the log now has the SHA-256 that both 507's and 600's snapshots recorded.
  - a logged deviation keeps its true count (one check short) in the totals, and the verdict line says how many there were;
  - planted faults for both rules (rule_faults), one of them a live 507 run on a copy with one byte of the log changed;
  - 630 joins the early stage, first of all; its stored verify.txt is put back in the copy afterwards, because Key 7.5 reads it;
  - the Key 7.5 referee (paperclose632/scripts/key75_arena.py --verify --full) and its --fault-test join; 631 and 632 join the
    extended tier; the namescan covers 552..632; the era stage moves 552..633 aside;
  - default MAXBUILD = 632; scratch root /tmp/b633_cg; own folder dategate633/ excluded from the snapshot.

Docstring of 630 follows.

Build 630: the zero-side-effect master gate, widened to builds 416-629.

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

Derived from milestone551/scripts/clean_gate551.py (read-only) by scripts/make_gate594.py. Changes, all marked G594:
  - default MAXBUILD = 593; scratch root /tmp/b594_cg (the queue's /tmp naming rule); own folder milestone594/ excluded from the snapshot;
  - the Key 7.2 referee (key72arena593/scripts/key72_arena.py --verify --full) joins the core tier, and its --fault-test (4 planted
    faults) joins the fault-injection stage; the four archive fault injections of 542/551 are kept unchanged;
  - a namescan suite over every .md file in the 552..594 build folders joins the core tier (0 hits required);
  - the verifiers of 592 (seam auditor) and 593 (Key 7.2 arena) read other builds' raw/verify.txt files, so they run in the early
    stage on the untouched copy, before the extended tier starts rewriting those files;
  - the scratch-directory scan stops at 564 (the 565..593 verifiers make and remove their own /tmp/bN_* scratch);
  - /tmp/b575_w/leafjoin575.so is rebuilt from coweight12_575/scripts/leafjoin575.c (575's verifier loads it prebuilt);
  - every /tmp entry the gate creates is removed at the end (the queue leaves no /tmp scratch behind);
  - /tmp/sieve528 is rebuilt from sevenbitw3_528/scripts/sieve528.c (528's verifier calls it prebuilt; gate run 1 found it missing);
  - an era stage: 543 and 551 audit the archive as it stood at their own gates, so they run on the copy with the later folders
    (and, for 543, the 551 brief) moved aside inside the scratch area, then everything is moved back before the main gate;
  - a suite that fails in the 3-way pool gets one serial re-run; both results are recorded and the re-run's verdict stands.

Docstring of 551 follows.

Build 551: the zero-side-effect master gate, widened to builds 416-550.

Derived from cleangate542/scripts/clean_gate542.py (read-only) by scripts/make_gate551.py. Changes, all marked G551:
  - the Key 7.1 referee (milestone551/scripts/key71_arena.py --verify --full) and the atlas checker
    (milestone551/scripts/atlas_verify551.py) join the core tier;
  - scratch root /tmp/cg551, own folder milestone551/ excluded from the snapshot; default MAXBUILD = 550.

Docstring of 542 follows.

Build 542: the zero-side-effect master gate, widened to builds 416-541.

Derived from cleangate503/scripts/clean_gate503.py (read-only) by scripts/make_gate542.py. Changes, all marked G542:
  - the folder pattern 4dd|50d stops at 509; it is widened to 4dd|5dd, in the prerequisite scan and in the extended tier;
  - the Key 6.1 referee (key61arena513, 153 checks) and the Key 7.0 referee (key7arena521, 197 checks) join the core tier
    with --verify --full;
  - a verifier may also be named atlas_verify540.py (verifyNNN.py is still preferred when both exist);
  - /tmp/tree497 is rebuilt from streambeam497/scripts/tree497.c if missing (497's verifier calls it prebuilt);
  - a fourth fault injection: a doctored 516 certificate log (UNSAT(86, 52) flipped) must turn the Key 7.0 referee red;
  - a suite's count is the summary line it wrote into raw/verify.txt during this run, when there is one (run 1 misread six
    508+ verifiers that print one line per check);
  - the gate-auditing verifiers of 503 and 507 run first, on the untouched copy, before anything else writes into it;
  - scratch root /tmp/cg542, own folder cleangate542/ excluded from the snapshot; default MAXBUILD = 541.

Docstring of 503 follows.

Build 503: the zero-side-effect master gate, extended to builds 416-502.

Derived from readonlygate472/scripts/clean_gate472.py (read-only) by scripts/make_gate503.py. Changes, all marked G503:
  - the folder pattern 4[1-7]d only sees builds 410-479; it is widened to 4dd|50d so 480-502 join the extended tier;
  - a verifier may be named verifyNNN.py or atlas_verifyNNN.py (501);
  - the count of a suite is whichever summary comes last: the old "a / b" or the 475+ "N PASS[,] M FAIL";
  - /tmp/tree468 is rebuilt from diversebeam468/scripts/tree468.c if missing (the 468 verifier calls it prebuilt);
  - an empty /tmp/cg472/ made by the prerequisite scan is removed afterwards, so the 472 V15 stays true outside the gate;
  - the Key 6.0 referee joins the core tier with --verify --full (122 checks);
  - a third fault injection: a doctored 478 certificate file must turn the Key 6.0 referee red;
  - scratch root /tmp/cg503, own folder cleangate503/ excluded from the snapshot.

Original docstring follows.

Build 472: the zero-side-effect master gate.

How it keeps 1-471 untouched (even for suites that write into their own raw/ folders, even through absolute paths):
  A. snapshot (outside): SHA-256, size and mtime_ns of every file under /mnt/project-files, except readonlygate472/.
  B. copy-on-temp: the whole tree is copied with 32 parallel readers (shutil.copy2, timestamps kept) to the local scratch
     root /tmp/cg472/pf, and the copy is hashed and checked byte-identical to the snapshot. (A serial cp -a crawled at
     ~100 KB/s on this network mount; an overlay mount over it gave stale file handles, so both were dropped.)
  C. private mount namespace (unshare -m): inside it ONLY, the scratch copy is bind-mounted over the real project path.
     Every suite runs there with python3 -I -B and PYTHONDONTWRITEBYTECODE=1. Absolute paths, relative paths, chatty
     logs and raw/verify.txt rewrites all land in the copy. Results go to /tmp/cg472/out, outside the bind.
  D. snapshot again (outside) and compare: 0 changed, 0 new, 0 missing files is the pass condition.
     The copy is hashed again too, which names exactly which files the suites rewrite (the "chatty" list).
  E. fault injection (inside the namespace, on the copy only): a doctored verifier and a doctored archived raw file
     must each turn their suite red; and the outside comparer must catch a one-byte change in a synthetic tree.
usage: clean_gate551.py OUTDIR [MAXBUILD]   (run from anywhere; needs unshare + mount, i.e. root in this container;
                                            MAXBUILD = last per-build verifier to include, default 471)
       clean_gate551.py --inner RESDIR  (internal: the gate itself, run inside the namespace)"""
import sys, os, re, subprocess, hashlib, json, time, shutil
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
REAL = '/mnt/project-files'
TARGET = os.path.realpath(REAL)          # the bind target (the symlink's real directory)
SCR = '/tmp/b635_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G635 (was /tmp/b634_cg)
SELF = 'key2paths635'   # G635 (was approvededit634)
MAXB = int(os.environ.get('CG472_MAX', '634'))   # G635 default   # last build whose verifier joins the extended tier (474 runs it with 473)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
KEY71 = int(os.environ.get('CG551_KEY71', '222')); ATLAS551 = int(os.environ.get('CG551_ATLAS', '129'))   # G594: 551's recorded counts as defaults
KEY72 = int(os.environ.get('CG594_KEY72', '288'))   # G600: Key 7.2's recorded --full count as default
KEY73 = int(os.environ.get('CG600_KEY73', '322'))   # G630: Key 7.3's recorded --full count as default
KEY74 = int(os.environ.get('CG630_KEY74', '417'))   # G633: 630's recorded --full counts as defaults (7.3: 322, 7.4: 417)
KEY75 = int(os.environ.get('CG633_KEY75', '415'))   # G633: Key 7.5's recorded --full count

def _hash(p):
    if os.path.islink(p): return ('LINK', os.readlink(p), 0, 0)
    st = os.stat(p); h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 20), b''): h.update(blk)
    st2 = os.stat(p)
    return (h.hexdigest(), st2.st_size, st2.st_mtime_ns, st2.st_ctime_ns)
def snapshot(root, skip=(SELF,)):
    paths = []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root)
        if rel.split(os.sep)[0] in skip: dn[:] = []; continue
        for f in fn:
            if rel == '.' and f in skip: continue
            paths.append(os.path.join(dp, f))
    paths.sort()
    with ThreadPoolExecutor(32) as ex: vals = list(ex.map(_hash, paths))
    return {os.path.relpath(p, root): v for p, v in zip(paths, vals)}
def compare(a, b):
    changed = sorted(k for k in a if k in b and a[k] != b[k]); new = sorted(k for k in b if k not in a); gone = sorted(k for k in a if k not in b)
    return changed, new, gone

def count(txt):
    # G503: whichever summary comes LAST wins: "a / b" (416-474 style) or "N PASS[,] M FAIL" (475+ style)
    best = None
    for mm in re.finditer(r'(\d+)\s*/\s*(\d+)', txt): best = (mm.end(), int(mm.group(1)), int(mm.group(2)))
    for mm in re.finditer(r'(\d+) PASS,? (\d+) FAIL', txt):
        if best is None or mm.end() > best[0]: best = (mm.end(), int(mm.group(1)), int(mm.group(1)) + int(mm.group(2)))
    return (best[1], best[2]) if best else None
def run(cmd, timeout=1500):
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=REAL, timeout=timeout)
        return r.returncode, r.stdout + r.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return -9, 'TIMEOUT', time.time() - t0

LOG400 = 'key2audit400/raw/scoreboard_verify.txt'                              # G633: the one file behind both deviations
SCRIPT400 = 'key2audit400/scripts/key2_scoreboard.py'                         # G634
EDITS = {SCRIPT400: ('958c86c2ba3805709fdda32544d6d06551a4eac5caa95f2f04887cddfcb48e86',    # old SHA-256, as 507 recorded it
                     '66f6a32f406a98edf5705fb8d2f2dcccc86b40bd29f659859006baa0654199d3'),   # new SHA-256, the edit approved on 2026-12-23
         'key2audit400/scripts/e2_tax400.py': ('80bef69f9179df6d335b7d4730ea956001254c026deb7bc53853bde9268fe824', '2bf4353d7df077f193a4eaa0e215b42dea7bae5474f76a171c96904c9bb26073'),          # G635
         'key2audit400/scripts/naive_key2_check.py': ('6c0749a5d523b527f5a95726b1730cfcce2d9d7a9b61b3bda35e6e4def6a0bd2', '0788d2232bffd2a365bb555e9df07936dcc6d3122f67823e89914cc29df24107')}   # G635
def rd_(p):
    try: return open(p).read()
    except OSError: return ''
def read_tsv(p):
    """a gate snapshot: {path: (sha256 or LINK, size or target, mtime_ns)}"""
    out = {}
    for line in open(p):
        k, h, s, m = line.rstrip('\n').split('\t'); out[k] = (h, s, m)
    return out
def recheck(rec, root):
    """G633: the gate's own comparison of a recorded snapshot with the tree. Returns (missing, content-changed, date-only, approved edits)."""
    def one(k):
        p = os.path.join(root, k)
        if not os.path.lexists(p): return 'missing'
        v = tuple(str(x) for x in _hash(p)[:3])
        if v[0] == 'LINK' or rec[k][0] == 'LINK': return 'same' if v[0] == rec[k][0] else 'content'
        if k in EDITS and v[0] != rec[k][0]: return 'edited' if (rec[k][0], v[0]) == EDITS[k] else 'content'   # G634
        return 'content' if v[:2] != rec[k][:2] else 'date' if v[2] != rec[k][2] else 'same'
    with ThreadPoolExecutor(32) as ex: res = dict(zip(rec, ex.map(one, rec)))
    return tuple([k for k in rec if res[k] == w] for w in ('missing', 'content', 'date', 'edited'))
def failing(txt): return [l for l in txt.splitlines() if re.match(r'FAIL\b', l)]
def daterule(txt507, c, cmp3):
    """G633: may 507's red light be logged as date-only?  Returns (accepted, reason)."""
    missing, content, date, edited = cmp3; moved = sorted(date + edited); fl = failing(txt507)
    if len(fl) != 1 or not fl[0].startswith('FAIL V25 '): return False, f'V25 is not the only failing check ({len(fl)} failing)'
    if c is None or c[1] - c[0] != 1: return False, f'count {c} is not exactly one short'
    if missing: return False, f'missing: {missing[:5]}'
    if content: return False, f'contents changed: {content[:5]}'
    if not moved: return False, 'no date-only or approved file found, so the red light has another cause'
    mv = re.search(r'moved \[(.*?)\]', fl[0]); named = re.findall(r"'([^']+)'", mv.group(1)) if mv else []
    if sorted(named) != moved[:5]: return False, f'V25 names {named}, the gate found {moved[:5]}'
    return True, f'only the date moved: {date}; approved edits, exact bytes: {edited}; everything else in 507\'s record is unchanged'
def rule630(txt630, c, E2, ig, v507, drift, live_sha, sha600):
    """G633: may 630's clean-gate-record check be logged as an outdated excuse?  Returns (accepted, reason)."""
    fl = failing(txt630)
    if len(fl) != 1 or not fl[0].startswith('FAIL clean gate record: '): return False, f'the gate-record check is not the only failing one ({len(fl)} failing)'
    if c is None or c[1] - c[0] != 1: return False, f'count {c} is not exactly one short'
    cg = [l for l in E2.splitlines() if l.startswith('CLEAN GATE:')]
    if not cg or not all(s in cg[-1] for s in ('UNTOUCHED (0 bytes, 0 timestamps)', 'fault injection 4/4 caught', 'comparer self-test OK', 'Key 7.2 fault test 4/4', 'Key 7.3 fault test 4/4', 'Key 7.4 fault test 4/4')):
        return False, '630\'s stored gate line is not the one it describes'
    red = re.findall(r'^   FAIL  (.*)$', E2 + '\n' + ig, re.M)
    if len(red) != 1 or not red[0].startswith('507 v2release507: 24/25 '): return False, f'630\'s stored record has other red suites: {red}'
    f5 = failing(v507); mv = re.findall(r'moved \[(.*?)\]', v507)
    if len(f5) != 1 or not f5[0].startswith('FAIL V25 ') or mv != [f"'{LOG400}'"]: return False, '630\'s stored 507 run flags something else'
    if drift.get('file') != LOG400 or drift.get('rewritten_before_queue') is not True: return False, 'drift630.json does not describe this file'
    if not (live_sha == drift['snapshot_507']['sha256'] == drift['snapshot_600']['sha256'] == sha600): return False, 'the log does not hold the recorded original'
    return True, f'{LOG400} holds the original again (SHA-256 {live_sha[:12]}..., as 507 and 600 recorded it), so the excuse 630 wrote for the rewritten version no longer applies'
def args630():
    g = f'{REAL}/milestone630/raw/gate630'
    rec = read_tsv(f'{REAL}/milestone600/raw/gate600/P0_before.tsv')
    return [rd_(f'{g}/E2_clean_gate.txt'), rd_(f'{g}/gate/inner_gate.txt'), rd_(f'{g}/gate/verify507.txt'), json.loads(rd_(f'{REAL}/milestone630/raw/drift630.json')), _hash(f'{REAL}/{LOG400}')[0], rec[LOG400][0]]
def rule_faults(say, resdir, t507, c507, cmp507, t630, c630, a630):
    """G633: both rules must still turn red when something real is wrong. Runs in the early stage, on the copy."""
    F = []
    rec = read_tsv(f'{REAL}/v2release507/raw/gate507/P0_before.tsv'); p = f'{REAL}/{LOG400}'; keep = open(p, 'rb').read(); st = os.stat(p)
    vt = f'{REAL}/v2release507/raw/verify.txt'; keepv = open(vt, 'rb').read()
    i = keep.index(b'0.'); open(p, 'wb').write(keep[:i] + b'1' + keep[i + 1:])     # one digit of one timing, same size
    rc, txt, _ = run(['python3', '-I', '-B', 'v2release507/scripts/verify507.py']); open(f'{resdir}/verify507_bytefault.txt', 'w').write(txt)
    cx = recheck(rec, REAL); ok, why = daterule(txt, count(rd_(vt)), cx)
    F.append(('live 507 run with one byte of the log changed, size kept', rc != 0 and cx[1] == [LOG400] and not ok and why.startswith('contents changed'), why))
    bad = list(a630); bad[4] = _hash(p)[0]; ok, why = rule630(t630, c630, *bad); F.append(('630: the log holds neither recorded version', not ok, why))
    os.remove(p); ok, why = daterule(t507, c507, recheck(rec, REAL)); F.append(('the log deleted from the copy', not ok and why.startswith('missing'), why))
    open(p, 'wb').write(keep); os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns)); os.chmod(p, st.st_mode & 0o7777); open(vt, 'wb').write(keepv)
    bad_ = []                                                                     # G635: every ledger file in turn
    for e in EDITS:
        q = f'{REAL}/{e}'; keepq = open(q, 'rb').read(); sq = os.stat(q); open(q, 'ab').write(b'\n')
        ok, why = daterule(t507, c507, recheck(rec, REAL)); bad_.append(not ok and why == f"contents changed: ['{e}']")
        open(q, 'wb').write(keepq); os.utime(q, ns=(sq.st_atime_ns, sq.st_mtime_ns))
    F.append(('each approved script with one more byte in it', all(bad_) and len(bad_) == 3, f'{sum(bad_)}/{len(EDITS)} rejected as changed contents'))
    F.append(('the copy is back as it was after these faults', recheck(rec, REAL) == cmp507, 'same comparison as before'))
    ok, why = daterule(t507 + '\nFAIL V11 planted\n', c507, cmp507); F.append(('507: a second failing check', not ok, why))
    ok, why = daterule(t507.replace(LOG400, 'key2audit400/raw/other.txt'), c507, cmp507); F.append(('507: V25 names a file the gate did not find', not ok, why))
    ok, why = rule630(t630 + '\nFAIL lootbox: planted\n', c630, *a630); F.append(('630: a second failing check', not ok, why))
    bad = list(a630); bad[0] += '\n   FAIL  589 cyclesL64_589: 25/26  (9 s, rc 1)\n'; ok, why = rule630(t630, c630, *bad); F.append(('630: a second red suite in its stored record', not ok, why))
    for name, ok, why in F: say(f'   {"caught" if ok else "NOT CAUGHT"}  {name}: {why}')
    n = sum(f[1] for f in F); say(f'   date-only rule fault test: {n}/{len(F)}'); return n == len(F) == 9

def inner(resdir):
    """the gate proper; runs inside the namespace where REAL is the scratch copy."""
    os.makedirs(resdir, exist_ok=True); out = []
    def say(s): out.append(s); print(s, flush=True)
    assert os.path.exists(f'{REAL}/.cg472_copy_marker'), 'refusing to run: the project path is not the scratch copy'
    # G542: the gate-auditing verifiers of 503 and 507 check that the archive matches their own gate's snapshot (503: no
    # /tmp/cg472; 507: every file of 1-506 byte- and timestamp-identical).  Inside a later gate that only holds before any other
    # suite has touched the copy, so they run first, before the prerequisites, and join the extended tier's results.
    early = []; devs = {}; keep630 = None; faults633 = None                    # G633
    cmp507 = recheck(read_tsv(f'{REAL}/v2release507/raw/gate507/P0_before.tsv'), REAL)   # G633: before any suite has run
    for d in sorted(os.listdir(REAL), key=lambda d: (not d.endswith('630'), not d.endswith('594'), not d.endswith('600'), not d.endswith('628'), not d.endswith('629'), not d.endswith('507'), d)):   # G630: 594, 600, 628, 629 first   # 507 first: 503's run rewrites cleangate503/raw/verify.txt, which 507 hashes; G600: 594 before everything, because its lootbox check compares 593's stored verify.txt, which 593's own re-run rewrites (gate run 2 caught this)
        mm = re.search(r'(503|507|592|593|594|600|628|629|630)$', d)   # G633: + 630
        if d.endswith('630') and os.path.isdir(f'{REAL}/{d}'): keep630 = rd_(f'{REAL}/{d}/raw/verify.txt')   # G633
          # G594: + 592, 593; G600: + 594; G630: + 600, 628, 629
        if not mm or int(mm.group(1)) > MAXB or not os.path.exists(f'{REAL}/{d}/scripts/verify{mm.group(1)}.py'): continue
        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{mm.group(1)}.py']); open(f'{resdir}/verify{mm.group(1)}.txt', 'w').write(txt)
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'                       # G594: the summary line the verifier wrote wins, as in the extended tier
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1 else []
        if lastl and re.search(r'\d+ PASS,? \d+ FAIL', lastl[0]): c = count(lastl[0])
        early.append((int(mm.group(1)), d, rc, c, dt))
        num = int(mm.group(1))                                                 # G633: the two rules
        if num == 630:
            t630, c630, a630 = txt, c, args630()
            open(f'{REAL}/{d}/raw/verify.txt', 'w').write(keep630)              # Key 7.5 reads the stored record
            if rc != 0:
                ok_, why = rule630(txt, c, *a630); say(f'   G633 630 {"LOGGED DEVIATION (outdated excuse)" if ok_ else "stays red"}: {why}')
                if ok_: devs[630] = why
        if num == 507:
            if rc != 0:
                ok_, why = daterule(txt, c, cmp507); say(f'   G633 507 {"LOGGED DEVIATION (date only + approved edits)" if ok_ else "stays red"}: {why}')
                if ok_: devs[507] = why
            if 507 in devs and 630 in devs: say('== RULE FAULTS (G633, on the copy, then undone) =='); faults633 = rule_faults(say, resdir, txt, c, cmp507, t630, c630, a630)
    say(f'== EARLY (gate-auditing verifiers, run on the untouched copy): {[(e[0], e[3]) for e in early]} ==')
    say('== SCRATCH PREREQUISITES (rebuilt inside the copy; /tmp scratch is wiped between sessions) ==')
    dirs = set()
    for d in os.listdir(REAL):
        if not re.search(r'(4[1-9]\d|5[0-5]\d|56[0-4])$', d) or not os.path.isdir(f'{REAL}/{d}/scripts'): continue   # G594: stops at 564
        for fn in os.listdir(f'{REAL}/{d}/scripts'):
            if fn.endswith(('.py', '.sh')):
                for m in re.findall(r'/tmp/([A-Za-z0-9_]+)/', open(f'{REAL}/{d}/scripts/{fn}', errors='replace').read()): dirs.add(m)
    for m in sorted(dirs):
        if not os.path.exists(f'/tmp/{m}'): os.makedirs(f'/tmp/{m}')   # a name that already exists (often a compiled binary) is left alone
    say(f'   scratch dirs ensured: {len(dirs)}')
    try:
        import gmpy2; say(f'   gmpy2 {gmpy2.version()} available (needed by 441)')
    except ImportError: say('   gmpy2 MISSING (441 will fail): pip install gmpy2')
    rc, txt, dt = run(['sh', 'key3golden415/scripts/run_tree415.sh'], timeout=1800)
    say(f'   key3golden415 count dump (run_tree415.sh, needed by V27-V28 of key3_round4 and by key5_arena): rc {rc}, {dt:.0f} s')
    if not os.path.exists('/tmp/tree468'):                                  # G503: 468's verifier calls a prebuilt binary
        rc, txt, dt = run(['gcc', '-O3', '-fopenmp', '-o', '/tmp/tree468', 'diversebeam468/scripts/tree468.c', '-lm'])
        say(f'   /tmp/tree468 built from diversebeam468/scripts/tree468.c: rc {rc}')
    if not os.path.exists('/tmp/sieve528'):                                 # G594: 528's verifier calls a prebuilt binary (run 1 found it missing)
        rc, txt, dt = run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/sieve528', 'sevenbitw3_528/scripts/sieve528.c', '-lm'])
        say(f'   /tmp/sieve528 built from sevenbitw3_528/scripts/sieve528.c: rc {rc}')
    if not os.path.exists('/tmp/tree497'):                                  # G542: 497's verifier calls a prebuilt binary
        rc, txt, dt = run(['gcc', '-O3', '-fopenmp', '-o', '/tmp/tree497', 'streambeam497/scripts/tree497.c', '-lm'])
        say(f'   /tmp/tree497 built from streambeam497/scripts/tree497.c: rc {rc}')
    os.makedirs('/tmp/b575_w', exist_ok=True)                                 # G594: 575's verifier loads this library prebuilt
    rc, txt, dt = run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/b575_w/leafjoin575.so', 'coweight12_575/scripts/leafjoin575.c'])
    say(f'   /tmp/b575_w/leafjoin575.so built from coweight12_575/scripts/leafjoin575.c: rc {rc}')
    say('== CORE TIER ==')
    rc, txt, dt = run(['bash', 'reposync411/scripts/run_all_verifiers411.sh'])
    open(f'{resdir}/core_vol4.txt', 'w').write(txt)
    g = re.search(r'GATE: (\d+) / (\d+) PASSED, failing suites: (\d+)', txt)
    suites = [('Volume 4 seven suites', int(g.group(1)) if g else 0, 230, bool(rc == 0 and g and g.group(1) == g.group(2) == '230'), dt)]
    keys = [('key3ghost412/scripts/key3_round1.py', 27), ('key3wave413/scripts/key3_round2.py', 30), ('key3lca414/scripts/key3_round3.py', 30),
            ('key3golden415/scripts/key3_round4.py', 29), ('key4synthesis419/scripts/key4_arena.py', 37), ('key5arena450/scripts/key5_arena.py', 58), ('key6milestone500/scripts/key6_arena.py', 122),
            ('key61arena513/scripts/key61_arena.py', 153), ('key7arena521/scripts/key7_arena.py', 197),
            ('milestone551/scripts/key71_arena.py', KEY71), ('milestone551/scripts/atlas_verify551.py', ATLAS551),
            ('key72arena593/scripts/key72_arena.py', KEY72), ('milestone600/scripts/key73_arena.py', KEY73), ('key74arena629/scripts/key74_arena.py', KEY74), ('paperclose632/scripts/key75_arena.py', KEY75)]   # G594, G600, G630, G633   # G503, G542, G551   # 58 = 55 lock checks + harness + two name scans, which need --full
    for path, want in keys:
        flags = ['--verify', '--full'] if any(k in path for k in ('key5_arena', 'key6_arena', 'key61_arena', 'key7_arena', 'key71_arena', 'key72_arena', 'key73_arena', 'key74_arena', 'key75_arena')) else [] if 'atlas_verify' in path else ['--verify']; flag = ' '.join(flags)
        rc, txt, dt = run(['python3', '-I', '-B', path] + flags)
        c = count(txt)
        if 'key4_arena' in path and c and c[0] < want and 'A37' in txt:       # wall-clock check: one warm re-run, as 444
            open(f'{resdir}/{os.path.basename(path)}.coldrun.txt', 'w').write(txt)
            rc, txt, dt = run(['python3', '-I', '-B', path] + flags); c = count(txt)
        open(f'{resdir}/{os.path.basename(path)}.txt', 'w').write(txt)
        fails = [l for l in txt.splitlines() if l.startswith('[FAIL]')]                 # G630: a referee failing ONLY its timing checks passes, logged
        tdev = bool(fails) and all(re.match(r'\[FAIL\] K7\d-TIME ', l) for l in fails) and bool(c) and c[1] == want and c[0] + len(fails) == want
        if tdev: say(f'   G630 timing deviation accepted for {path}: ' + ' | '.join(l[:90] for l in fails))
        suites.append((f'{path} {flag}' + (' [timing deviation only]' if tdev else ''), want if tdev else (c[0] if c else 0), want, (rc == 0 and c == (want, want)) or tdev, dt))
    t0n = time.time(); mds = []                                                # G633: namescan over every .md in the 552..632 folders
    for d in sorted(os.listdir(REAL)):
        mm = re.search(r'(55[2-9]|5[6-9]\d|6[0-2]\d|63[0-4])$', d)   # G635
        if mm and os.path.isdir(f'{REAL}/{d}'): mds += [f'{d}/{f}' for f in sorted(os.listdir(f'{REAL}/{d}')) if f.endswith('.md')]
    nclean = 0; nlog = []
    for f in mds:
        rc, txt, _ = run(['python3', '-I', '-B', 'reposync411/scripts/namescan411.py', f]); okn = 'NAME SCAN CLEAN' in txt; nclean += okn; nlog.append(f'{"CLEAN" if okn else "HITS "} {f}')
    open(f'{resdir}/namescan_552_634.txt', 'w').write('\n'.join(nlog) + '\n')
    suites.append((f'namescan411 over {len(mds)} .md files in 552..634', nclean, len(mds), nclean == len(mds) and len(mds) > 0, time.time() - t0n))
    for name, a, b, ok, dt in suites: say(f'   {"PASS" if ok else "FAIL"}  {name}: {a}/{b}  ({dt:.1f} s)')
    say(f'== EXTENDED TIER: every per-build verifier 416-{MAXB}, live ==')
    vers = []
    for d in sorted(os.listdir(REAL)):
        m = re.search(r'(4\d\d|5\d\d|6[0-2]\d|63[0-4])$', d)                       # G635: + 634; G634: + 633; G633: + 630..632; G630: + the 6NN folders (601..629)   # G542: was 4dd|50d (G503: was 4[1-7]d)
        if not m: continue
        num = int(m.group(1))
        for name in (f'verify{num}.py', f'atlas_verify{num}.py'):              # G503: 501 names its checker atlas_verify501.py
            v = f'{d}/scripts/{name}'
            if 416 <= num <= MAXB and num not in (503, 507, 592, 593, 594, 600, 628, 629, 630, 543, 551) and os.path.exists(f'{REAL}/{v}'): vers.append((num, d, v)); break   # G542: 503, 507 ran early; G594: 592, 593 early, 543, 551 in the era stage
    def one(item):   # (G542: see the summary rule inside)
        num, d, v = item
        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', v])
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'
        # G542: many 508+ verifiers print one line per check and write their summary only to raw/verify.txt, so the last
        # "a/b" in stdout can be a number inside a check label (run 1 read 533 as 1/8).  A summary line the verifier itself
        # wrote into the copy during this run wins.
        fresh = os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if fresh else []
        if lastl and re.search(r'\d+ PASS,? \d+ FAIL|\d+\s*/\s*\d+ PASS', lastl[0]): c = count(lastl[0])
        elif c is None and os.path.exists(vf): c = count(open(vf).read())
        open(f'{resdir}/verify{num}.txt', 'w').write(txt)
        return num, d, rc, c, dt
    with ThreadPoolExecutor(max_workers=3) as ex: res = list(ex.map(one, vers))
    # G594: a suite that fails in the 3-way pool gets ONE serial re-run (live timing tests, such as 585's capped-then-resumed
    # search, can trip under load); both results are recorded, and the re-run's verdict stands.
    retried = []
    for i, (num, d, rc, c, dt) in enumerate(res):
        if not (rc == 0 and c is not None and c[0] == c[1] and c[1] > 0):
            os.rename(f'{resdir}/verify{num}.txt', f'{resdir}/verify{num}.pooled.txt')
            res[i] = one((num, d, f'{d}/scripts/verify{num}.py' if os.path.exists(f'{REAL}/{d}/scripts/verify{num}.py') else f'{d}/scripts/atlas_verify{num}.py'))
            retried.append(f'{num} (pooled {c[0] if c else "?"}/{c[1] if c else "?"} rc {rc}; serial {res[i][3][0] if res[i][3] else "?"}/{res[i][3][1] if res[i][3] else "?"} rc {res[i][2]})')
    say(f'   serial re-runs after the pool: {retried if retried else "none"}')
    era = json.load(open(f'{resdir}/era.json')) if os.path.exists(f'{resdir}/era.json') else []
    res = sorted(res + early + [tuple(e) for e in era])   # G542: + the early suites; G594: + the era-stage suites
    for num, d, rc, c, dt in res:
        ok = rc == 0 and c is not None and c[0] == c[1] and c[1] > 0
        dv = not ok and num in devs; ok = ok or dv                              # G633: accepted, with its true count kept
        suites.append((f'{num} {d}' + (' [logged deviation]' if dv else ''), c[0] if c else 0, c[1] if c else 0, ok, dt))
        say(f'   {"DEV " if dv else "PASS" if ok else "FAIL"}  {num} {d}: {c[0] if c else "?"}/{c[1] if c else "?"}  ({dt:.0f} s, rc {rc})')
    tot = sum(s[1] for s in suites); exp = sum(s[2] for s in suites); allok = all(s[3] for s in suites)
    say(f'MASTER GATE (inside the copy): {tot} / {exp} checks across {len(suites)} suites -> {"PASSED" if allok else "NOT PASSED"}, {len(devs)} logged deviations {sorted(devs)}')
    # E: fault injection, on the copy only
    say('== FAULT INJECTION (scratch copy only) ==')
    v = f'{REAL}/pairtrans470/scripts/verify470.py'; src = open(v).read()
    doctored = src.replace('abs(mB32 - rB32) < 0.001', 'abs(mB32 - rB32) < 0.0', 1)
    open(f'{REAL}/pairtrans470/scripts/verify470_doctored.py', 'w').write(doctored)
    rc, txt, _ = run(['python3', '-I', '-B', 'pairtrans470/scripts/verify470_doctored.py']); c = count(txt)
    f1 = doctored != src and c is not None and c[0] < c[1]
    say(f'   doctored verifier (one tolerance set to 0): {c} -> {"caught (suite red)" if f1 else "NOT CAUGHT"}')
    rawf = f'{REAL}/pairchain432/raw/E_analysis.txt'; keep = open(rawf).read()
    open(rawf, 'w').write(keep.replace('1 + neighbour = 0.9071', '1 + neighbour = 0.9171', 1))
    rc, txt, _ = run(['python3', '-I', '-B', 'pairtrans470/scripts/verify470.py']); c2 = count(txt)
    open(rawf, 'w').write(keep)
    f2 = c2 is not None and c2[0] < c2[1]
    say(f'   doctored archived raw file (432 kernel 0.9071 -> 0.9171) under verify470: {c2} -> {"caught (suite red)" if f2 else "NOT CAUGHT"}')
    cf = f'{REAL}/freecap8_478/raw/E1_certified.json'; keep3 = open(cf).read()           # G503: third injection, on a 475+ raw file
    open(cf, 'w').write(keep3.replace('[82, 51]', '[82, 52]', 1))
    rc, txt, _ = run(['python3', '-I', '-B', 'key6milestone500/scripts/key6_arena.py', '--verify']); c3 = count(txt)
    open(cf, 'w').write(keep3)
    f3 = '[82, 51]' in keep3 and c3 is not None and c3[0] < c3[1]
    say(f'   doctored 478 certificate (tau_82* 51 -> 52) under the Key 6.0 referee: {c3} -> {"caught (suite red)" if f3 else "NOT CAUGHT"}')
    cf4 = f'{REAL}/tau86close_516/raw/E1_cert_m86.txt'; keep4 = open(cf4).read()      # G542: fourth injection, on a 505+ raw file
    open(cf4, 'w').write(keep4.replace('m 86 K 52 want UNSAT found no OK', 'm 86 K 52 want UNSAT found yes OK', 1))
    rc, txt, _ = run(['python3', '-I', '-B', 'key7arena521/scripts/key7_arena.py', '--verify']); c4 = count(txt)
    open(cf4, 'w').write(keep4)
    f4 = 'm 86 K 52 want UNSAT found no OK' in keep4 and c4 is not None and c4[0] < c4[1]
    say(f'   doctored 516 certificate log (UNSAT(86, 52) -> found yes) under the Key 7.0 referee: {c4} -> {"caught (suite red)" if f4 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'key72arena593/scripts/key72_arena.py', '--fault-test'])   # G594: the Key 7.2 planted faults
    f5 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key72_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.2 --fault-test (tau witness digit, moment a_11, closed-form constant, unit term + ledger line): {"4/4 caught" if f5 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'milestone600/scripts/key73_arena.py', '--fault-test'])   # G600: the Key 7.3 planted faults
    f6 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key73_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.3 --fault-test (four planted faults on the 595..600 records): {"4/4 caught" if f6 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'key74arena629/scripts/key74_arena.py', '--fault-test'])   # G630: the Key 7.4 planted faults
    f7 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key74_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.4 --fault-test (four planted faults on the 601..628 records): {"4/4 caught" if f7 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'paperclose632/scripts/key75_arena.py', '--fault-test'])   # G633: the Key 7.5 planted faults
    f8 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key75_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.5 --fault-test (four planted faults on the 631 and 632 records): {"4/4 caught" if f8 else "NOT CAUGHT"}')
    nf = sum(bool(x) for x in (f1, f2, f3, f4))
    say(f'   archive fault injections caught: {nf}/4')
    f2 = f2 and f3 and f4
    json.dump({'suites': suites, 'allok': allok, 'tot': tot, 'exp': exp, 'fault_verifier': f1, 'fault_raw': f2, 'fault_478': f3, 'fault_516': f4, 'fault_key72': f5, 'fault_key73': f6, 'fault_key74': f7, 'fault_key75': f8, 'faults_caught': nf, 'deviations': devs, 'fault_rules': faults633}, open(f'{resdir}/inner.json', 'w'))
    open(f'{resdir}/inner_gate.txt', 'w').write('\n'.join(out) + '\n')

def era_stage(resdir):
    """G594: runs inside its own namespace on the copy, rolled back to the moment two archive-auditing verifiers describe.
    543 checks that every brief except its own is in the 542 snapshot (true until 551 added MASTER_BRIEF_278_551.md);
    551 checks that nothing new exists outside 544-551 since its own gate (true until 552 started).  The outer gate moves
    the later folders (and, for 543, the 551 brief and the copy marker) aside inside the scratch area, so the copy shows
    the archive exactly as it stood then, runs each verifier, and moves everything back before the main gate starts."""
    assert os.stat(REAL).st_ino == os.stat(COPY).st_ino, 'refusing to run: the project path is not the scratch copy'
    out = []
    for num, d in ((int(sys.argv[3]), sys.argv[4]),):
        t0v = time.time(); rc, txt, dt = run(['python3', '-I', '-B', f'{d}/scripts/verify{num}.py'])
        open(f'{resdir}/verify{num}.txt', 'w').write(txt)
        c = count(txt); vf = f'{REAL}/{d}/raw/verify.txt'
        lastl = [l for l in open(vf).read().splitlines() if l.strip()][-1:] if os.path.exists(vf) and os.path.getmtime(vf) >= t0v - 1 else []
        if lastl and re.search(r'\d+ PASS,? \d+ FAIL', lastl[0]): c = count(lastl[0])
        out.append((num, d, rc, c, dt))
    prev = json.load(open(f'{resdir}/era.json')) if os.path.exists(f'{resdir}/era.json') else []
    json.dump(prev + out, open(f'{resdir}/era.json', 'w'))

def run_era(say):
    """G594: outer side of the era stage (renames inside the scratch filesystem only; the real tree is never touched)."""
    aside = f'{SCR}/aside'; os.makedirs(aside, exist_ok=True)
    later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\d|6[0-2]\d|63[0-5])$', d))   # G635
    moves = [(f'{COPY}/{d}', f'{aside}/{d}') for d in later] + [(f'{COPY}/.cg472_copy_marker', f'{aside}/.cg472_copy_marker')]
    # loose files added after 551's gate outside any build folder (uploads, a wheel at the top level): everything not in 551's
    # own snapshot, outside 544-551 and the folders already moved, except the 551 brief, which 551's record expects
    snap551 = {l.split('\t')[0] for l in open(f'{COPY}/milestone551/raw/gate551/P0_before.tsv')}
    skipd = set(later) | {'calendarzero544', 'rung3aclose545', 'coweight12close_546', 'dip70_72_547', 'threebitw4_close548', 'floors54_c_549', 'sevenbit_241_550', 'milestone551'}
    loose = []
    for dp, dn, fn in os.walk(COPY):
        rel = os.path.relpath(dp, COPY)
        if rel.split(os.sep)[0] in skipd: dn[:] = []; continue
        for f in fn:
            r_ = os.path.normpath(os.path.join(rel, f))
            if r_ not in snap551 and r_ not in ('.cg472_copy_marker', 'harness294/MASTER_BRIEF_278_551.md'): loose.append(r_)
    for r_ in loose:
        os.makedirs(os.path.dirname(f'{aside}/loose/{r_}'), exist_ok=True); moves.append((f'{COPY}/{r_}', f'{aside}/loose/{r_}'))
    brief = (f'{COPY}/harness294/MASTER_BRIEF_278_551.md', f'{aside}/MASTER_BRIEF_278_551.md')
    for a, b in moves: os.rename(a, b)
    try:
        for num, d, hide_brief in ((551, 'milestone551', False), (543, 'lootbox543', True)):
            if hide_brief: os.rename(*brief)
            try:
                r = subprocess.run(['unshare', '-m', '--propagation', 'private', 'bash', '-c',
                                    f'mount --bind {COPY} {TARGET} && cd {REAL} && python3 -I -B {SCR}/clean_gate635.py --era {RES} {num} {d}'],
                                   capture_output=True, text=True, env=env)
                say(f'   era stage {num} ({len(later)} later folders, {len(loose)} later loose files{" and the 551 brief" if hide_brief else ""} moved aside): namespace exit {r.returncode}')
            finally:
                if hide_brief: os.rename(brief[1], brief[0])
    finally:
        for a, b in moves: os.rename(b, a)
    shutil.rmtree(aside)   # only empty directories are left in it
    say(f'   era stage done; copy restored ({len(moves)} entries moved back)')

def outer(outdir):
    os.makedirs(outdir, exist_ok=True); log = []
    def say(s): log.append(s); print(s, flush=True)
    t0 = time.time()
    tmp0 = set(os.listdir('/tmp'))                                            # G594: every /tmp entry made by the gate is removed at the end
    say('A. snapshot of the real tree (SHA-256, size, mtime_ns), key2paths635/ excluded')
    before = snapshot(REAL); say(f'   {len(before)} files hashed ({time.time() - t0:.0f} s)')
    with open(f'{outdir}/P0_before.tsv', 'w') as fh:
        for k in sorted(before): fh.write(f'{k}\t{before[k][0]}\t{before[k][1]}\t{before[k][2]}\n')
    say('B. copy-on-temp (32 parallel readers)')
    if os.path.exists(SCR): shutil.rmtree(SCR)
    had472 = os.path.exists('/tmp/cg472')                                     # G503: the prerequisite scan makes /tmp/cg472/
    os.makedirs(RES)
    t1 = time.time(); files = []
    for dp, dn, fn in os.walk(TARGET):
        rel = os.path.relpath(dp, TARGET); os.makedirs(os.path.join(COPY, rel), exist_ok=True)
        for f in fn: files.append(os.path.join(rel, f))
    def cp(rel):
        src = os.path.join(TARGET, rel); dst = os.path.join(COPY, rel)
        if os.path.islink(src): os.symlink(os.readlink(src), dst)
        else: shutil.copy2(src, dst)
    with ThreadPoolExecutor(32) as ex: list(ex.map(cp, files))
    open(f'{COPY}/.cg472_copy_marker', 'w').write('scratch copy\n')
    copy_before = snapshot(COPY, skip=(SELF, '.cg472_copy_marker'))
    same = {k: v[0] for k, v in copy_before.items()} == {k: v[0] for k, v in before.items()}
    say(f'   copied {len(files)} files in {time.time() - t1:.0f} s; content byte-identical to the snapshot: {same}')
    shutil.copy(os.path.abspath(__file__), f'{SCR}/clean_gate635.py')
    say('C0. era stage: 543 and 551 audit the archive as it stood at their own gates (G594)')
    run_era(say)
    say('C. gate inside a private mount namespace (copy bound over the project path)')
    t1 = time.time()
    r = subprocess.run(['unshare', '-m', '--propagation', 'private', 'bash', '-c',
                        f'mount --bind {COPY} {TARGET} && cd {REAL} && python3 -I -B {SCR}/clean_gate635.py --inner {RES}'],
                       capture_output=True, text=True, env=env)
    open(f'{outdir}/E1_inner_stdout.txt', 'w').write(r.stdout + r.stderr)
    say(f'   namespace exit {r.returncode}, {time.time() - t1:.0f} s')
    info = json.load(open(f'{RES}/inner.json')) if os.path.exists(f'{RES}/inner.json') else {}
    os.makedirs(f'{outdir}/gate', exist_ok=True)
    for f in os.listdir(RES): shutil.copy(f'{RES}/{f}', f'{outdir}/gate/{f}')
    say('D. snapshot of the real tree again')
    after = snapshot(REAL)
    ch, nw, gn = compare(before, after)
    say(f'   real tree: {len(after)} files; changed {len(ch)}, new {len(nw)}, missing {len(gn)}')
    for k in (ch + nw + gn)[:30]: say(f'      DIRTY {k}')
    copy_after = snapshot(COPY, skip=(SELF, '.cg472_copy_marker'))
    cch, cnw, cgn = compare(copy_before, copy_after)
    say(f'   the scratch copy, for the record: the suites rewrote {len(cch)} files, created {len(cnw)}, removed {len(cgn)} (all only in the copy)')
    for k in cch: say(f'      rewritten in copy: {k}')
    for k in cnw: say(f'      created in copy:   {k}')
    pyc = [k for k in after if k.endswith('.pyc') or '__pycache__' in k]
    pyc_new = [k for k in pyc if k not in before]
    say(f'   bytecode in the real tree: {len(pyc)} pre-existing .pyc entries, {len(pyc_new)} new')
    # comparer self-test on a synthetic tree
    syn = f'{SCR}/syn'; os.makedirs(syn, exist_ok=True)
    for i in range(5): open(f'{syn}/f{i}', 'w').write(f'file {i}\n')
    s1 = snapshot(syn); open(f'{syn}/f3', 'w').write('file 3!\n'); s2 = snapshot(syn)
    c3 = compare(s1, s2); os.utime(f'{syn}/f1', ns=(1, 1)); s3 = snapshot(syn); c4 = compare(s2, s3)
    fault_cmp = c3[0] == ['f3'] and c4[0] == ['f1']
    say(f'E. comparer self-test: one-byte edit caught {c3[0]}, timestamp-only touch caught {c4[0]} -> {"OK" if fault_cmp else "FAIL"}')
    clean = not (ch or nw or gn)
    verdict = bool(info.get('allok')) and clean and info.get('fault_verifier') and info.get('fault_raw') and fault_cmp and info.get('fault_key72') and info.get('fault_key73') and info.get('fault_key74') and info.get('fault_key75') and (not info.get('deviations') or info.get('fault_rules'))   # G594, G600, G630, G633
    say(f'CLEAN GATE: {info.get("tot")} / {info.get("exp")} live checks, {("all suites pass" if not info.get("deviations") else f"no unexplained red, {len(info['deviations'])} logged deviations ({', '.join(info['deviations'])})") if info.get("allok") else "SUITE FAILURES"}; '
        f'real tree {"UNTOUCHED (0 bytes, 0 timestamps)" if clean else "DIRTY"}; fault injection {info.get("faults_caught")}/4 caught, comparer self-test {"OK" if fault_cmp else "FAIL"}, Key 7.2 fault test {"4/4" if info.get("fault_key72") else "MISSED"}, Key 7.3 fault test {"4/4" if info.get("fault_key73") else "MISSED"}, Key 7.4 fault test {"4/4" if info.get("fault_key74") else "MISSED"}, Key 7.5 fault test {"4/4" if info.get("fault_key75") else "MISSED"}, date-only rule faults {"9/9" if info.get("fault_rules") else "not run" if info.get("fault_rules") is None else "MISSED"} -> {"PASSED" if verdict else "NOT PASSED"}  ({time.time() - t0:.0f} s)')   # G594
    open(f'{outdir}/E2_clean_gate.txt', 'w').write('\n'.join(log) + '\n')
    shutil.rmtree(SCR, ignore_errors=True)
    if not had472 and os.path.isdir('/tmp/cg472') and not os.listdir('/tmp/cg472'): os.rmdir('/tmp/cg472')   # G503: leave 472's V15 true outside
    made = sorted(set(os.listdir('/tmp')) - tmp0)                             # G594
    for m in made:
        p = os.path.join('/tmp', m)
        if os.path.isdir(p) and not os.path.islink(p): shutil.rmtree(p, ignore_errors=True)
        else:
            try: os.remove(p)
            except OSError: pass
    left = sorted(set(os.listdir('/tmp')) - tmp0)
    say(f'F. /tmp scratch made by the gate: {len(made)} entries removed, {len(left)} left')
    open(f'{outdir}/E2_clean_gate.txt', 'w').write('\n'.join(log) + '\n')
    return verdict

if __name__ == '__main__':
    if sys.argv[1] == '--inner': inner(sys.argv[2])
    elif sys.argv[1] == '--era': era_stage(sys.argv[2])   # G594
    else:
        if len(sys.argv) > 2: MAXB = int(sys.argv[2]); env['CG472_MAX'] = str(MAXB)
        sys.exit(0 if outer(sys.argv[1]) else 1)
