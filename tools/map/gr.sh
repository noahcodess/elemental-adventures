cd /home/claude/work/map3d
B=""; r=0; for y in "-250 21" "5 281" "265 541" "525 800"; do set -- $y; c=0; for x in "-42 528" "512 1082"; do set -- $1 $2 $x; B="$B;g$r$c:$3,$1,$4,$2"; c=$((c+1)); set -- $1 $2; done; r=$((r+1)); done
GPART=main K=4.4 BORDERS="${B#;}" python3 -W ignore golf.py 7267 18 gz > gm.log 2>&1
GPART=road K=5 python3 -W ignore golf.py 841 18 groad > gr.log 2>&1
GPART=sw K=5 python3 -W ignore golf.py 802 18 gsw > gs.log 2>&1
for n in g00 g01 g10 g11 g20 g21 g30 g31 groad gsw; do FULLW=7209 python3 ink.py $n.exr $n.png; done; echo done >> gs.log
