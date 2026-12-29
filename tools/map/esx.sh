#!/bin/bash
# the newer ESPN lots: four patches of the same scene, joined onto the map by pins.py
cd /home/claude/work/map3d
PART=main K=5 BORDERS="xl:-690,880,-440,1180;xk:-1032,470,-980,646;xn:-1100,305,-690,510;xs:-1100,1090,-640,1345;xw1:-1320,305,-1100,830;xw2:-1320,820,-1100,1345" python3 -W ignore espn.py 7209 18 xx > xx.log 2>&1
for n in xl xk xn xs xw1 xw2; do FULLW=7209 python3 ink.py $n.exr $n.png; done; echo done >> xx.log
