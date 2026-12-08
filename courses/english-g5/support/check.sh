#!/bin/bash
# usage: check.sh u1 [u2 ...] -> build those units of english-g5 with the support layer and run check.py (both modes)
cd /home/claude/phaseA/support
U=$(echo "$@" | tr ' ' ',')
N=english-g5-$(echo "$@" | tr ' ' '-')
mkdir -p tmp/$N
python3 build.py ../step4.json tmp/$N/$N.hudhud.json --units $U 2> tmp/$N/missing.txt
grep -c '=>' tmp/$N/missing.txt && head -40 tmp/$N/missing.txt
cd tmp/$N && python3 ${CHECK:-$(ls /home/claude/skillwork/hudhud-curriculum/scripts/check.py /mnt/skills/*/hudhud-curriculum/scripts/check.py 2>/dev/null | head -1)} $N.hudhud.json --prev ../../../step4.json 2>&1 | tail -40
