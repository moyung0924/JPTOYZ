from cover import *
import subprocess,sys
c=lambda i:f'k_{i}.png'
BALLS=''.join(G(x,y,s,r,f'<circle r="60" fill="#FFF"/><path d="M-60,0 A60,60 0 0 0 60,0Z" fill="{q}"/><circle r="60" fill="none" stroke="#FFF" stroke-width="10"/>',1) for x,y,s,r,q in((690,330,.8,-15,'#E8232B'),(1250,300,.7,20,'#1769E0'),(1850,330,.9,10,'#FF8DB4'),(60,560,.7,-20,'#1E9E57')))
P=[(c('y0'),850,520,260,0),(c('y1'),1100,540,260,0),(c('tako'),1440,590,350,0),(c('sakaban'),1740,600,330,0),
(c('luffy2'),300,880,460,0),(c('gundam'),690,830,360,0),(c('tigger'),960,850,320,0),(c('jiba'),1240,850,340,0),(c('r0'),1440,850,250,0),(c('r1'),1580,850,250,0),(c('r2'),1720,850,250,0),(c('r3'),1850,850,250,0)]
bd='<g filter="url(#dp)"><rect x="28" y="30" width="1520" height="206" rx="40" fill="#FFF"/></g>'+f'<text x="80" y="176" {BK} font-size="118" fill="#6B3FC0">12月底到1月</text><text x="1500" y="176" text-anchor="end" {BK} font-size="112" fill="#E0307F">日本扭蛋新品</text>'
page('cover_v3',1920,1080,sv(1920,1080,DF+D2+(defs(T)+bg('#fff','#fff','#fff').split('<rect')[0]+C(('#7A4BCB','#D8C6FA'),BALLS,P,bd,one('104款!',Y,INK,z=270,x=960))+LG).replace(AC1,'#FF6A4D').replace(AC2,'#E8392F').replace('@D@','#F0AE1E').replace('@A@','#FFDF70').replace('@B@','#FFF').replace('@H@','#FFCB45')))
subprocess.run([sys.executable,'shoot.py','cover_v3.html'],check=True)
