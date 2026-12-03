#!/bin/bash
# crop.sh VOL PAGE COL(L|R|F) Y0 Y1 [DPI]  -- Y in percent of page height; writes /tmp/b09/eye/c-VOL-PAGE-COL-Y0.png
v=$1; p=$2; c=$3; y0=$4; y1=$5; r=${6:-230}
W=$(python3 -c "print(int(5.18*$r))"); H=$(python3 -c "print(int(6.5*$r))")
case $c in L) x=$(python3 -c "print(int(0.15*$W))"); w=$(python3 -c "print(int(0.43*$W))");; R) x=$(python3 -c "print(int(0.47*$W))"); w=$(python3 -c "print(int(0.45*$W))");; F) x=0; w=$W;; esac
y=$(python3 -c "print(int($y0/100*$H))"); h=$(python3 -c "print(int(($y1-$y0)/100*$H))")
out=/tmp/b09/eye/c-$v-$p-$c-$y0
pdftoppm -f $p -l $p -r $r -gray -png -x $x -y $y -W $w -H $h /tmp/b09/b${v#v}.pdf $out >/dev/null 2>&1
ls $out*.png
