#!/bin/sh
# Build 368 E2 chain: weight 20, hot then cold, with coverage walks.
cd /home/user
python3 -I /mnt/project-files/floors368/scripts/weight20_368.py TAIL E2_tail_hot
python3 -I /mnt/project-files/floors368/scripts/weight20_368.py TREE E2_tree_hot
python3 -I /mnt/project-files/floors368/scripts/verify368.py /mnt/project-files/floors368/raw/E2_tree_hot.json /mnt/project-files/floors368/raw/E2_tail_hot.json /mnt/project-files/floors368/raw/verify368_hot.txt
COLD=1 python3 -I /mnt/project-files/floors368/scripts/weight20_368.py TAIL E2_tail_cold
COLD=1 python3 -I /mnt/project-files/floors368/scripts/weight20_368.py TREE E2_tree_cold
python3 -I /mnt/project-files/floors368/scripts/verify368.py /mnt/project-files/floors368/raw/E2_tree_cold.json /mnt/project-files/floors368/raw/E2_tail_cold.json /mnt/project-files/floors368/raw/verify368_cold.txt
