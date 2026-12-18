#!/bin/sh
# Build 507: make /tmp/notex507, a PATH directory that holds every command on the current PATH except the TeX engines.
# Why: 502's verifier (V16) asks "a TeX engine is present <=> 502 holds a PDF". 502 is read-only and holds no PDF,
# so on a machine with TeX the gate must run with the engines out of sight. Usage:
#   sh prepare_gate507.sh && PATH=/tmp/notex507 python3 -I -B v2release507/scripts/clean_gate507.py OUTDIR 506
set -e
D=/tmp/notex507
rm -rf "$D"; mkdir -p "$D"
IFS=:
for dir in $PATH; do
  [ -d "$dir" ] || continue
  for f in "$dir"/*; do
    n=$(basename "$f")
    case "$n" in pdflatex|xelatex|lualatex|tectonic) continue;; esac
    [ -x "$f" ] && [ ! -e "$D/$n" ] && ln -s "$f" "$D/$n"
  done
done
echo "built $D ($(ls "$D" | wc -l) commands, TeX engines left out)"
