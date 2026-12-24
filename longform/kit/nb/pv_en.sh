# pv.sh OUT shot...  : previews only the given shots on 4 workers, then a sheet
cd /home/claude/nb; O=$1; shift; rm -f enp/*_[01].jpg enp/*_[01].json; for k in 0 1 2 3; do timeout 100 python3 prev_en.py $k 4 "$@" > enp/log$k.txt 2>&1 & done; wait; cat enp/log*.txt | grep -iE "fail|error" | cut -c1-400; python3 ensheet.py '*' enp/$O.jpg 4
