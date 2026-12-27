#!/bin/bash
# q.sh modules border out [spp] [plant]
ONLY=$1 PLANT=${5:-0} CROP=1 BORDER=$2 K=${KK:-5} timeout 590 python3 -W ignore earth.py ${FW:-4836} ${4:-7} $3 2>&1 | grep -v "^Fra\|^Saved\|^$\|Saved" | tail -8; FULLW=${FW:-4836} python3 ink.py $3.exr $3.png
