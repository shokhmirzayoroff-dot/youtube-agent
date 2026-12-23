cd /home/claude/nb; b=(0 2160 4320 6480 8623); for i in 0 1 2 3; do nice -n 3 python3 comp.py ${b[$i]} ${b[$((i+1))]} seg/af$i.mp4 > seg/l$i.txt 2>&1 & done; wait; cat seg/l?.txt
