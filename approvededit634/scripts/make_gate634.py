"""Build 634: writes approvededit634/scripts/clean_gate634.py from dategate633/scripts/clean_gate633.py (read-only).
Every change is a literal text replacement, asserted to hit exactly once (or the stated number of times), and marked G634.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B approvededit634/scripts/make_gate634.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ROOT, 'dategate633')): ROOT = '/mnt/project-files'
src = open(os.path.join(ROOT, 'dategate633', 'scripts', 'clean_gate633.py')).read()
def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90]); src = src.replace(old, new)
rep('"""Build 633: the zero-side-effect master gate, widened to builds 416-632, with the date-only rule.\n', '''"""Build 634: the zero-side-effect master gate, widened to builds 416-633, with one approved edit on record.

Derived from dategate633/scripts/clean_gate633.py (read-only) by scripts/make_gate634.py. Changes, all marked G634:
  - THE APPROVED-EDIT LEDGER (EDITS).  Build 400's scoreboard script was edited on 2026-12-23, with the archive owner's approval, so a
    check run no longer writes into the archive.  507's V25 sees that as a changed file.  The gate counts a changed file as approved
    only if 507's record holds the ledger's old SHA-256 and the file now holds the ledger's new one.  Any other bytes stay a red light.
  - one more planted fault: the edited script with one byte appended must be rejected;
  - 633 joins the extended tier; the namescan covers 552..633; the era stage moves 552..634 aside;
  - default MAXBUILD = 633; scratch root /tmp/b634_cg; own folder approvededit634/ excluded from the snapshot.

Docstring of 633 follows.

Build 633: the zero-side-effect master gate, widened to builds 416-632, with the date-only rule.
''')
rep("SCR = '/tmp/b633_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G633 (was /tmp/b630_cg)", "SCR = '/tmp/b634_cg'; COPY = f'{SCR}/pf'; RES = f'{SCR}/out'   # G634 (was /tmp/b633_cg)")
rep("SELF = 'dategate633'   # G633 (was milestone630)", "SELF = 'approvededit634'   # G634 (was dategate633)")
rep("os.environ.get('CG472_MAX', '632'))   # G633 default", "os.environ.get('CG472_MAX', '633'))   # G634 default")
rep("def rd_(p):\n", '''SCRIPT400 = 'key2audit400/scripts/key2_scoreboard.py'                         # G634
EDITS = {SCRIPT400: ('958c86c2ba3805709fdda32544d6d06551a4eac5caa95f2f04887cddfcb48e86',    # old SHA-256, as 507 recorded it
                     '66f6a32f406a98edf5705fb8d2f2dcccc86b40bd29f659859006baa0654199d3')}   # new SHA-256, the edit approved on 2026-12-23
def rd_(p):
''')
rep('Returns (missing, content-changed, date-only)."""', 'Returns (missing, content-changed, date-only, approved edits)."""')
rep("        return 'content' if v[:2] != rec[k][:2] else", "        if k in EDITS and v[0] != rec[k][0]: return 'edited' if (rec[k][0], v[0]) == EDITS[k] else 'content'   # G634\n        return 'content' if v[:2] != rec[k][:2] else")
rep("for w in ('missing', 'content', 'date'))", "for w in ('missing', 'content', 'date', 'edited'))")
rep("    missing, content, date = cmp3; fl", "    missing, content, date, edited = cmp3; moved = sorted(date + edited); fl")
rep("    if not date: return False, 'no date-only file found, so the red light has another cause'", "    if not moved: return False, 'no date-only or approved file found, so the red light has another cause'")
rep("    if sorted(named) != sorted(date[:5]): return False, f'V25 names {named}, the gate found {date[:5]}'", "    if sorted(named) != moved[:5]: return False, f'V25 names {named}, the gate found {moved[:5]}'")
rep("    return True, f'contents and sizes match 507\\'s record exactly, only the date moved: {date}'", "    return True, f'only the date moved: {date}; approved edits, exact bytes: {edited}; everything else in 507\\'s record is unchanged'")
rep("LOGGED DEVIATION (date only)", "LOGGED DEVIATION (date only + approved edit)")
rep("    F.append(('the copy is back as it was", '''    q = f'{REAL}/{SCRIPT400}'; keepq = open(q, 'rb').read(); sq = os.stat(q); open(q, 'ab').write(b'\\n')   # G634
    ok, why = daterule(t507, c507, recheck(rec, REAL)); F.append(('the approved script with one more byte in it', not ok and why == f"contents changed: ['{SCRIPT400}']", why))
    open(q, 'wb').write(keepq); os.utime(q, ns=(sq.st_atime_ns, sq.st_mtime_ns))
    F.append(('the copy is back as it was''')
rep("return n == len(F) == 8", "return n == len(F) == 9")
rep('{"8/8" if info.get("fault_rules")', '{"9/9" if info.get("fault_rules")')
rep("6[0-2]\\d|63[0-2])$', d)   # G633", "6[0-2]\\d|63[0-3])$', d)   # G634")
rep("6[0-2]\\d|63[0-2])$', d)                       # G633: + 630..632;", "6[0-2]\\d|63[0-3])$', d)                       # G634: + 633; G633: + 630..632;")
rep("6[0-2]\\d|63[0-3])$', d))   # G633", "6[0-2]\\d|63[0-4])$', d))   # G634")
rep("namescan_552_632.txt", "namescan_552_633.txt"); rep(".md files in 552..632", ".md files in 552..633")
rep("{SCR}/clean_gate633.py", "{SCR}/clean_gate634.py", 3)
rep("dategate633/ excluded')", "approvededit634/ excluded')")
out = os.path.join(HERE, 'clean_gate634.py')
open(out, 'w').write(src)
print(f'wrote {out}: {len(src.splitlines())} lines')
