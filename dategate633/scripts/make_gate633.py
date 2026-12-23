"""Build 633: writes dategate633/scripts/clean_gate633.py from milestone630/scripts/clean_gate630.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once (or the stated number of times), and marked G633.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B dategate633/scripts/make_gate633.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ROOT, 'milestone630')): ROOT = '/mnt/project-files'
src = open(os.path.join(ROOT, 'milestone630', 'scripts', 'clean_gate630.py')).read()
def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90]); src = src.replace(old, new)

rep('"""Build 630: the zero-side-effect master gate, widened to builds 416-629.\n', '''"""Build 633: the zero-side-effect master gate, widened to builds 416-632, with the date-only rule.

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
''')
rep("SCR = '/tmp/b630_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G630 (was /tmp/b600_cg)", "SCR = '/tmp/b633_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G633 (was /tmp/b630_cg)")
rep("SELF = 'milestone630'   # G630 (was milestone600)", "SELF = 'dategate633'   # G633 (was milestone630)")
rep("MAXB = int(os.environ.get('CG472_MAX', '629'))   # G630 default", "MAXB = int(os.environ.get('CG472_MAX', '632'))   # G633 default")
rep("os.environ.get('CG600_KEY73', '320')", "os.environ.get('CG600_KEY73', '322')")
rep("KEY74 = int(os.environ.get('CG630_KEY74', '0'))   # G630: expected Key 7.4 --full count, set by the caller",
    "KEY74 = int(os.environ.get('CG630_KEY74', '417'))   # G633: 630's recorded --full counts as defaults (7.3: 322, 7.4: 417)\n"
    "KEY75 = int(os.environ.get('CG633_KEY75', '415'))   # G633: Key 7.5's recorded --full count")
# ---- the two rules
rep("def inner(resdir):\n", '''LOG400 = 'key2audit400/raw/scoreboard_verify.txt'                              # G633: the one file behind both deviations
def rd_(p):
    try: return open(p).read()
    except OSError: return ''
def read_tsv(p):
    """a gate snapshot: {path: (sha256 or LINK, size or target, mtime_ns)}"""
    out = {}
    for line in open(p):
        k, h, s, m = line.rstrip('\\n').split('\\t'); out[k] = (h, s, m)
    return out
def recheck(rec, root):
    """G633: the gate's own comparison of a recorded snapshot with the tree. Returns (missing, content-changed, date-only)."""
    def one(k):
        p = os.path.join(root, k)
        if not os.path.lexists(p): return 'missing'
        v = tuple(str(x) for x in _hash(p)[:3])
        if v[0] == 'LINK' or rec[k][0] == 'LINK': return 'same' if v[0] == rec[k][0] else 'content'
        return 'content' if v[:2] != rec[k][:2] else 'date' if v[2] != rec[k][2] else 'same'
    with ThreadPoolExecutor(32) as ex: res = dict(zip(rec, ex.map(one, rec)))
    return tuple([k for k in rec if res[k] == w] for w in ('missing', 'content', 'date'))
def failing(txt): return [l for l in txt.splitlines() if re.match(r'FAIL\\b', l)]
def daterule(txt507, c, cmp3):
    """G633: may 507's red light be logged as date-only?  Returns (accepted, reason)."""
    missing, content, date = cmp3; fl = failing(txt507)
    if len(fl) != 1 or not fl[0].startswith('FAIL V25 '): return False, f'V25 is not the only failing check ({len(fl)} failing)'
    if c is None or c[1] - c[0] != 1: return False, f'count {c} is not exactly one short'
    if missing: return False, f'missing: {missing[:5]}'
    if content: return False, f'contents changed: {content[:5]}'
    if not date: return False, 'no date-only file found, so the red light has another cause'
    mv = re.search(r'moved \\[(.*?)\\]', fl[0]); named = re.findall(r"'([^']+)'", mv.group(1)) if mv else []
    if sorted(named) != sorted(date[:5]): return False, f'V25 names {named}, the gate found {date[:5]}'
    return True, f'contents and sizes match 507\\'s record exactly, only the date moved: {date}'
def rule630(txt630, c, E2, ig, v507, drift, live_sha, sha600):
    """G633: may 630's clean-gate-record check be logged as an outdated excuse?  Returns (accepted, reason)."""
    fl = failing(txt630)
    if len(fl) != 1 or not fl[0].startswith('FAIL clean gate record: '): return False, f'the gate-record check is not the only failing one ({len(fl)} failing)'
    if c is None or c[1] - c[0] != 1: return False, f'count {c} is not exactly one short'
    cg = [l for l in E2.splitlines() if l.startswith('CLEAN GATE:')]
    if not cg or not all(s in cg[-1] for s in ('UNTOUCHED (0 bytes, 0 timestamps)', 'fault injection 4/4 caught', 'comparer self-test OK', 'Key 7.2 fault test 4/4', 'Key 7.3 fault test 4/4', 'Key 7.4 fault test 4/4')):
        return False, '630\\'s stored gate line is not the one it describes'
    red = re.findall(r'^   FAIL  (.*)$', E2 + '\\n' + ig, re.M)
    if len(red) != 1 or not red[0].startswith('507 v2release507: 24/25 '): return False, f'630\\'s stored record has other red suites: {red}'
    f5 = failing(v507); mv = re.findall(r'moved \\[(.*?)\\]', v507)
    if len(f5) != 1 or not f5[0].startswith('FAIL V25 ') or mv != [f"'{LOG400}'"]: return False, '630\\'s stored 507 run flags something else'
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
    F.append(('the copy is back as it was after these faults', recheck(rec, REAL) == cmp507, 'same comparison as before'))
    ok, why = daterule(t507 + '\\nFAIL V11 planted\\n', c507, cmp507); F.append(('507: a second failing check', not ok, why))
    ok, why = daterule(t507.replace(LOG400, 'key2audit400/raw/other.txt'), c507, cmp507); F.append(('507: V25 names a file the gate did not find', not ok, why))
    ok, why = rule630(t630 + '\\nFAIL lootbox: planted\\n', c630, *a630); F.append(('630: a second failing check', not ok, why))
    bad = list(a630); bad[0] += '\\n   FAIL  589 cyclesL64_589: 25/26  (9 s, rc 1)\\n'; ok, why = rule630(t630, c630, *bad); F.append(('630: a second red suite in its stored record', not ok, why))
    for name, ok, why in F: say(f'   {"caught" if ok else "NOT CAUGHT"}  {name}: {why}')
    n = sum(f[1] for f in F); say(f'   date-only rule fault test: {n}/{len(F)}'); return n == len(F) == 8

def inner(resdir):
''')
# ---- the early stage
rep("    early = []\n", "    early = []; devs = {}; keep630 = None; faults633 = None                    # G633\n    cmp507 = recheck(read_tsv(f'{REAL}/v2release507/raw/gate507/P0_before.tsv'), REAL)   # G633: before any suite has run\n")
rep("key=lambda d: (not d.endswith('594'), not d.endswith('600'),", "key=lambda d: (not d.endswith('630'), not d.endswith('594'), not d.endswith('600'),")
rep("mm = re.search(r'(503|507|592|593|594|600|628|629)$', d)", "mm = re.search(r'(503|507|592|593|594|600|628|629|630)$', d)   # G633: + 630\n        if d.endswith('630') and os.path.isdir(f'{REAL}/{d}'): keep630 = rd_(f'{REAL}/{d}/raw/verify.txt')   # G633\n       ")
rep("        early.append((int(mm.group(1)), d, rc, c, dt))\n", '''        early.append((int(mm.group(1)), d, rc, c, dt))
        num = int(mm.group(1))                                                 # G633: the two rules
        if num == 630:
            t630, c630, a630 = txt, c, args630()
            open(f'{REAL}/{d}/raw/verify.txt', 'w').write(keep630)              # Key 7.5 reads the stored record
            if rc != 0:
                ok_, why = rule630(txt, c, *a630); say(f'   G633 630 {"LOGGED DEVIATION (outdated excuse)" if ok_ else "stays red"}: {why}')
                if ok_: devs[630] = why
        if num == 507:
            if rc != 0:
                ok_, why = daterule(txt, c, cmp507); say(f'   G633 507 {"LOGGED DEVIATION (date only)" if ok_ else "stays red"}: {why}')
                if ok_: devs[507] = why
            if 507 in devs and 630 in devs: say('== RULE FAULTS (G633, on the copy, then undone) =='); faults633 = rule_faults(say, resdir, txt, c, cmp507, t630, c630, a630)
''')
# ---- core tier
rep("('key74arena629/scripts/key74_arena.py', KEY74)]   # G594, G600, G630", "('key74arena629/scripts/key74_arena.py', KEY74), ('paperclose632/scripts/key75_arena.py', KEY75)]   # G594, G600, G630, G633")
rep("'key73_arena', 'key74_arena')) else", "'key73_arena', 'key74_arena', 'key75_arena')) else")
rep("# G630: namescan over every .md in the 552..630 folders", "# G633: namescan over every .md in the 552..632 folders")
rep("mm = re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|630)$', d)   # G630", "mm = re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|63[0-2])$', d)   # G633")
rep("namescan_552_630.txt", "namescan_552_632.txt"); rep(".md files in 552..630", ".md files in 552..632")
# ---- extended tier
rep("        m = re.search(r'(4\\d\\d|5\\d\\d|6[0-2]\\d)$', d)                              # G630:", "        m = re.search(r'(4\\d\\d|5\\d\\d|6[0-2]\\d|63[0-2])$', d)                       # G633: + 630..632; G630:")
rep("num not in (503, 507, 592, 593, 594, 600, 628, 629, 543, 551)", "num not in (503, 507, 592, 593, 594, 600, 628, 629, 630, 543, 551)")
rep('''        ok = rc == 0 and c is not None and c[0] == c[1] and c[1] > 0
        suites.append((f'{num} {d}', c[0] if c else 0, c[1] if c else 0, ok, dt))
        say(f'   {"PASS" if ok else "FAIL"}  {num}''', '''        ok = rc == 0 and c is not None and c[0] == c[1] and c[1] > 0
        dv = not ok and num in devs; ok = ok or dv                              # G633: accepted, with its true count kept
        suites.append((f'{num} {d}' + (' [logged deviation]' if dv else ''), c[0] if c else 0, c[1] if c else 0, ok, dt))
        say(f'   {"DEV " if dv else "PASS" if ok else "FAIL"}  {num}''')
rep('''-> {"PASSED" if allok else "NOT PASSED"}')
    # E:''', '''-> {"PASSED" if allok else "NOT PASSED"}, {len(devs)} logged deviations {sorted(devs)}')
    # E:''')
# ---- fault stage and verdict
rep('''(four planted faults on the 601..628 records): {"4/4 caught" if f7 else "NOT CAUGHT"}')
''', '''(four planted faults on the 601..628 records): {"4/4 caught" if f7 else "NOT CAUGHT"}')
    rc, txt, _ = run(['python3', '-I', '-B', 'paperclose632/scripts/key75_arena.py', '--fault-test'])   # G633: the Key 7.5 planted faults
    f8 = rc == 0 and 'FAULT TEST: 4/4 planted faults caught' in txt
    open(f'{resdir}/key75_fault_test.txt', 'w').write(txt)
    say(f'   Key 7.5 --fault-test (four planted faults on the 631 and 632 records): {"4/4 caught" if f8 else "NOT CAUGHT"}')
''')
rep("'fault_key74': f7, 'faults_caught': nf}", "'fault_key74': f7, 'fault_key75': f8, 'faults_caught': nf, 'deviations': devs, 'fault_rules': faults633}")
rep("later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|630)$', d))   # G630", "later = sorted(d for d in os.listdir(COPY) if re.search(r'(55[2-9]|5[6-9]\\d|6[0-2]\\d|63[0-3])$', d))   # G633")
rep("{SCR}/clean_gate630.py", "{SCR}/clean_gate633.py", 3)
rep("milestone630/ excluded')", "dategate633/ excluded')")
rep("and info.get('fault_key74')   # G594, G600, G630", "and info.get('fault_key74') and info.get('fault_key75') and (not info.get('deviations') or info.get('fault_rules'))   # G594, G600, G630, G633")
rep('''{"all suites pass" if info.get("allok") else "SUITE FAILURES"}; \'''', '''{("all suites pass" if not info.get("deviations") else f"no unexplained red, {len(info['deviations'])} logged deviations ({', '.join(info['deviations'])})") if info.get("allok") else "SUITE FAILURES"}; \'''')
rep('''Key 7.4 fault test {"4/4" if info.get("fault_key74") else "MISSED"} -> {''', '''Key 7.4 fault test {"4/4" if info.get("fault_key74") else "MISSED"}, Key 7.5 fault test {"4/4" if info.get("fault_key75") else "MISSED"}, date-only rule faults {"8/8" if info.get("fault_rules") else "not run" if info.get("fault_rules") is None else "MISSED"} -> {''')
out = os.path.join(HERE, 'clean_gate633.py')
open(out, 'w').write(src)
print(f'wrote {out}: {len(src.splitlines())} lines')
