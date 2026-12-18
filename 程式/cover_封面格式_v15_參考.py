# 景品公仔封面：藍底（景品公仔固定藍色）
from cover import *
import subprocess,sys
c=lambda i:f'c_{i}.png'
BALLS=''.join(G(x,y,s,r,f'<circle r="60" fill="#FFF"/><path d="M-60,0 A60,60 0 0 0 60,0Z" fill="{q}"/><circle r="60" fill="none" stroke="#FFF" stroke-width="10"/>',1) for x,y,s,r,q in((690,330,.8,-15,'#E8232B'),(1250,300,.7,20,'#FFD23A'),(1850,330,.9,10,'#FF8DB4'),(60,560,.7,-20,'#1E9E57')))
P=[(c('a8'),1390,330,290,0),(c('link'),1150,440,380,0),(c('a17b'),1795,600,360,0),(c('a41'),1610,640,380,0),
(c('goku'),1080,760,360,0),(c('denji'),1440,850,400,0),(c('inu'),1300,900,370,0),(c('luffy'),1150,1000,400,0),(c('miku'),1840,830,300,0),
(c('frieren'),730,860,820,0),(c('mao2'),270,1075,1040,0)]
bd=X('1月 景品公仔',905,995,155,'#E8232B','#FFF',-2)
page('cover_v15o',1920,1080,sv(1920,1080,DF+D2+(defs(T)+bg('#fff','#fff','#fff').split('<rect')[0]+C(('#FF7A1A','#FFDDB0'),'',P,bd,one('77款!',Y,INK,z=165,x=1640),fl='')+LG).replace(AC1,'#FF6A4D').replace(AC2,'#E8392F').replace('@D@','#F0AE1E').replace('@A@','#FFDF70').replace('@B@','#FFF').replace('@H@','#FFCB45')))
subprocess.run([sys.executable,'shoot.py','cover_v15o.html'],check=True)
