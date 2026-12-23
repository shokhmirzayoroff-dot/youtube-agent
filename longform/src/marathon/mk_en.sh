cd /home/claude/nb/src && python3 -c "
b=(open('en_p1.txt').read()+open('en_p1b.txt').read()+open('en_p2.txt').read()+open('en_p2b.txt').read()+open('en_p3.txt').read()).replace('//LIGHTS\n',open('af_lights.txt').read().replace('sat = 0.98','sat = 0.88')); open('en_tl.txt','w').write(open('af_head_part.txt').read()+b)"
cd .. ; (cat out/sbdata.js; echo; echo -n "window.AFT="; cat en/time.json; echo ";") > out/endata.js
bash build_w.sh en "q6_pre.txt q6_set.txt q7_set.txt q7_set2.txt af_set0.txt af_set.txt en_set.txt"
