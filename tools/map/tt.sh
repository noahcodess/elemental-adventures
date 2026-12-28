#!/bin/bash
# tt.sh box name [spp] [px] [plants] [modules]: like tw.sh but stops with the real error
cd /home/claude/work/map3d; rm -f $2.exr $2.png /tmp/$2.jpg; FW=${4:-2300}
ONLY=${6:-rock,desert,pirate,copper,abyss,signs} PLANT=${5:-0} CROP=1 BORDER=$1 K=${KK:-3} timeout 1700 python3 -W ignore water3.py $FW ${3:-6} $2 > /tmp/$2.log 2>&1
if [ -f $2.exr ]; then grep -i "clash\|plants\|render " /tmp/$2.log | grep -v "clash 0.0"; FULLW=$FW python3 ink.py $2.exr $2.png; python3 -c "
import cv2; im=cv2.imread('$2.png'); s=min(1,1400/max(im.shape[:2])); print(im.shape); cv2.imwrite('/tmp/$2.jpg',cv2.resize(im,None,fx=s,fy=s,interpolation=3))"; else grep -v "^Fra" /tmp/$2.log | tail -6 | cut -c1-600; fi
