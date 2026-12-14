"""Build 337: replay the standing 324 controls into r4ghost337/raw (R = 2 true n = 8 anchor tree, R = 3 regression with the (193, 257)
relay kill, the P0.1 relay lemma), without touching axes324/raw."""
import sys
sys.path.insert(0, '/mnt/project-files/axes324/scripts')
import axes324 as A
A.RAW = '/mnt/project-files/r4ghost337/raw'
mode = sys.argv[1]
if mode == 'P01':
    sys.argv = ['axes324.py', 'P01']; A.mode_P01()
else:
    R, tag = mode.split(':')
    sys.argv = ['axes324.py', 'RTREE', R, '12', '24', tag]; A.mode_RTREE()
