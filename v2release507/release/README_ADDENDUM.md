# Version-2 addendum (builds 475–507) on top of the version-1 supplement

1. Put `carry_seam_v4_474_supplement.zip` (version 1) and `carry_seam_v4_475_507_addendum.zip` in one empty folder.
2. `unzip -q carry_seam_v4_474_supplement.zip && unzip -q -o carry_seam_v4_475_507_addendum.zip`
3. `sudo mount --bind carry_seam_v4_474/archive /mnt/project-files && cd /mnt/project-files`
4. `sh /path/to/carry_seam_v4_474/prepare_gate507.sh` (only needed on a machine with TeX), then
5. `sudo PATH=/tmp/notex507 python3 -I -B v2release507/scripts/clean_gate507.py /tmp/gate_out 506`, which should end in `1947 / 1947 ... PASSED`.

The addendum holds only files that are new since version 1 (987 files; no version-1 file is changed). Full details are in `archive/v2release507/release/README_SUPPLEMENT.md`.
