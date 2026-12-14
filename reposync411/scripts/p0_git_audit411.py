#!/usr/bin/env python3
"""Build 411 P0: git state + large-file / binary audit of the project tree.

Usage: python3 p0_git_audit411.py <repo_root> <out_txt>
Scans every file under <repo_root> (skipping .git) for:
  - compiled executables (ELF / Mach-O magic bytes), .o/.so/.dylib/.dSYM,
  - __pycache__/ dirs and .pyc files,
  - files > 25 MB (listed), > 45 MB (warning), > 95 MB (hard stop for GitHub).
"""
import os, sys, subprocess

ROOT, OUT = sys.argv[1], sys.argv[2]
MB = 1024 * 1024
MAGICS = {
    b"\x7fELF": "ELF",
    b"\xcf\xfa\xed\xfe": "Mach-O 64",
    b"\xce\xfa\xed\xfe": "Mach-O 32",
    b"\xca\xfe\xba\xbe": "Mach-O fat",
    b"\xfe\xed\xfa\xcf": "Mach-O 64 BE",
}
BIN_EXT = (".o", ".so", ".dylib", ".a", ".out", ".exe")

def git(*a):
    try:
        r = subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True)
        return (r.stdout + r.stderr).strip()
    except FileNotFoundError:
        return "git not installed"

lines = ["# Build 411 P0 audit", f"root: {ROOT}", ""]
lines += ["## git state", "$ git status --short | head", git("status", "--short", "-b")[:2000] or "(clean)",
          "$ git log -n 5 --oneline", git("log", "-n", "5", "--oneline"),
          "$ git remote -v", git("remote", "-v"), ""]

big, binaries, pyc, total, nfiles = [], [], [], 0, 0
for dp, dn, fn in os.walk(ROOT):
    if ".git" in dn:
        dn.remove(".git")
    for d in list(dn):
        if d == "__pycache__" or d.endswith(".dSYM"):
            pyc.append(os.path.relpath(os.path.join(dp, d), ROOT) + "/")
    for f in fn:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, ROOT)
        try:
            sz = os.path.getsize(p)
        except OSError:
            continue
        nfiles += 1; total += sz
        if sz > 25 * MB:
            big.append((sz, rel))
        if f.endswith(".pyc"):
            continue  # covered by __pycache__ listing
        kind = None
        if f.endswith(BIN_EXT):
            kind = "compiled-ext"
        else:
            try:
                with open(p, "rb") as fh:
                    head = fh.read(4)
                kind = MAGICS.get(head)
            except OSError:
                pass
        if kind:
            binaries.append((kind, sz, rel))

lines += [f"## tree: {nfiles} files, {total/MB:.1f} MB", ""]
lines += ["## files > 25 MB"]
for sz, rel in sorted(big, reverse=True):
    flag = "HARD-STOP >95MB" if sz > 95 * MB else ("WARN >45MB" if sz > 45 * MB else "ok <45MB")
    lines.append(f"{sz/MB:8.2f} MB  {flag:16s} {rel}")
lines.append(f"count >25MB: {len(big)}  >45MB: {sum(s>45*MB for s,_ in big)}  >95MB: {sum(s>95*MB for s,_ in big)}")
lines += ["", "## compiled binaries"]
for kind, sz, rel in sorted(binaries, key=lambda t: t[2]):
    lines.append(f"{kind:12s} {sz:>10d}  {rel}")
lines.append(f"count binaries: {len(binaries)}")
lines += ["", "## __pycache__ / .dSYM dirs"] + sorted(pyc) + [f"count: {len(pyc)}"]
open(OUT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines[-40:]))
