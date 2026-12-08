#!/bin/bash
# need.sh uN : compact view of the unit + strings still missing a translation
cd /home/claude/phaseA/support
python3 ../render.py ../step4.json $1 | sed -n '/^==/,$p' | grep -v "^     \(BR\|HINT\|EX\|warn\):" | grep -v "^     warn"
python3 build.py ../step4.json tmp/need.json --units $1 2>&1 >/dev/null | sed 's/ =>  *#.*//' > tmp/miss-$1.txt
echo "---- MISSING $(wc -l < tmp/miss-$1.txt)"; cat tmp/miss-$1.txt
