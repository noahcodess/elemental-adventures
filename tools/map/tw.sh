#!/bin/bash
# tw.sh modules x0,y0,x1,y1 name [spp] [px width of the whole view] [plants]
cd /home/claude/work/map3d; rm -f $3.exr $3.png /tmp/$3.jpg; FW=${5:-3000}
ONLY=$1 PLANT=${6:-0} CROP=1 BORDER=$2 K=${KK:-5} timeout 590 python3 -W ignore water3.py $FW ${4:-8} $3 2>&1 | grep -v "^Fra\|Saved\|^$\|^objects\|faces" | tail -${TL:-14}; FULLW=$FW python3 ink.py $3.exr $3.png; python3 -c "
import cv2; im=cv2.imread('$3.png'); s=min(1,1400/max(im.shape[:2])); print(im.shape); cv2.imwrite('/tmp/$3.jpg',cv2.resize(im,None,fx=s,fy=s,interpolation=3))"
