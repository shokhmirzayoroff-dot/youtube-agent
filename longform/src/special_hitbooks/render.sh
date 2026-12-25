cd /home/claude/nb; for k in 0 1 2; do python3 render.py hb.html $((k*587)) $((k==2?1760:(k+1)*587)) hbf > hb/r$k.log 2>&1 & done; wait; echo rendered $(ls hbf | wc -l)
