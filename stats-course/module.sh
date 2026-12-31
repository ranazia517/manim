#!/bin/bash
# After ./make.sh: checks a finished module, copies captions and thumbnails, makes its zip and picture sheets: ./module.sh 28
cd "$(dirname "$0")"; m=$1; I=$(ls lessons | grep "^$m\." | cut -d- -f1 | sort -t. -k2 -n)
for i in $I; do echo "$i: $(tail -n 1 /tmp/make-$i.log) | $(grep -h "empty" /tmp/make-$i.log) | $(grep -h "Drive copy" /tmp/make-$i.log) $(grep -hiE "error|to look" /tmp/make-$i.log | head -2)"; done
for i in $I; do s=$(ls lessons | grep "^$i-"); cp lessons/$s/captions.srt /mnt/project-files/stats-course/$s/$s.srt; cp lessons/$s/thumbnail.png /mnt/project-files/stats-course/$s/; done
python3 drive.py videos $I | sed 's/:.home.user.manim.stats-course.lessons./ /'; python3 drive.py zip $m; python3 captions.py $I > /tmp/capm.txt; grep "\[" /tmp/capm.txt
python3 -c "
import json,glob
for i in '''$I'''.split(): print(i, json.load(open(glob.glob(f'lessons/{i}-*/script.json')[0]))['title'])"
python3 -I - $m $I <<'P'
import sys
from PIL import Image
I=sys.argv[2:]
for k in range(0,len(I),3):
  ims=[Image.open(f'/tmp/sheet-{i}.jpg') for i in I[k:k+3]]; w=max(i.width for i in ims); im=Image.new('RGB',(w,sum(i.height+10 for i in ims))); y=0
  for i in ims: im.paste(i,(0,y)); y+=i.height+10
  im.thumbnail((2000,2400)); im.save(f'/tmp/s{sys.argv[1]}_{k//3}.jpg')
P
