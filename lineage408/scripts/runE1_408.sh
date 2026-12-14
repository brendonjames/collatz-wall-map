#!/bin/sh
# E1 runs (Build 408), sequential, each to K = 150 from 374's seeds 27, 71 (w1 = w2 = 250, SREF = 151.5)
S=/mnt/project-files/lineage408/scripts/lineage408.py
cd /tmp/w408
python3 -I -B $S 256 150 250 250 htb256 1 0 100 8 151.5 27 71 > /tmp/w408/log_htb256.txt 2>&1
python3 -I -B $S 96 150 250 250 lin96s16 1 16 100 8 151.5 27 71 > /tmp/w408/log_lin96.txt 2>&1
python3 -I -B $S 160 150 250 250 lin160s8 1 8 80 8 151.5 27 71 > /tmp/w408/log_lin160.txt 2>&1
