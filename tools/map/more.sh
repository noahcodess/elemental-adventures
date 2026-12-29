#!/bin/bash
# the smaller patches of late December 2026: the Harbor's east lot, the lot next to Lunar Dunes and the Celestia Bridge
cd /home/claude/work/map3d
CROP=1 BORDER=680,-376,880,-138 K=6 python3 -W ignore eastlot.py 2418 18 harb2 > harb2.log 2>&1; FULLW=2418 python3 ink.py harb2.exr harb2.png
CROP=1 BORDER=24,292,176,492 K=6 python3 -W ignore lunar.py 3349 18 lun2 > lun2.log 2>&1; FULLW=3349 python3 ink.py lun2.exr lun2.png
KK=6 ./ch.sh 1 300,84,470,250 bridge2 18 2547 1
echo done
