from pathlib import Path
import json
from PIL import Image,ImageFont,ImageDraw
rows=[line.strip().split('\t') for line in open('deck.tsv')]
assert len(rows)==len(set(w for w,y,a,b in rows))==2000
assert all(a and y!=b and 2<=len(b)<=6 and 2<=len(y)<=5 for w,y,a,b in rows)
groups=[]
for i in range(0,2000,20):
 part=rows[i:i+20]
 assert len({y for w,y,a,b in part})==20,part
 groups.append(' '.join(':'.join(row) for row in part))
common=Path('src/common')
(common/'words.js').write_text('export default '+json.dumps(groups,ensure_ascii=False,indent=2)+'\n')
folder=common/'ipa'
folder.mkdir(exist_ok=True)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Unicode.ttf',27)
sizes={}
for c in sorted(set('/'+''.join(a for w,y,a,b in rows))):
 size=round(font.getlength(c))+1
 sizes[c]=size
 im=Image.new('RGB',(size,38))
 ImageDraw.Draw(im).text((0,28),c,font=font,anchor='ls',fill='#a7dcd4')
 assert im.getbbox(),c
 im.save(folder/(str(ord(c))+'.png'))
(common/'metrics.js').write_text('export default '+json.dumps(sizes,ensure_ascii=False)+'\n')
print(max((sum(sizes[c] for c in '/'+a+'/'),w) for w,y,a,b in rows))
icon=Image.new('RGBA',(128,128))
d=ImageDraw.Draw(icon)
d.polygon([(10,49),(31,49),(60,24),(60,104),(31,79),(10,79)],fill='#a7dcd4')
for r in (28,48): d.arc((60-r,64-r,60+r,64+r),-48,48,fill='#a7dcd4',width=8)
icon.resize((32,32),Image.Resampling.LANCZOS).save(common/'listen.png')
