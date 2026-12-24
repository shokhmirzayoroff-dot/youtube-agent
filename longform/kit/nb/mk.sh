cd /home/claude/nb/src && python3 -c "
b=open('af_body.txt').read().replace('//LIGHTS\n',open('af_lights.txt').read()); open('af_tl.txt','w').write(open('af_head_part.txt').read()+b)"
cd .. && bash mkdata.sh && bash build_w.sh af "q6_pre.txt q6_set.txt q7_set.txt q7_set2.txt af_set0.txt af_set.txt"
