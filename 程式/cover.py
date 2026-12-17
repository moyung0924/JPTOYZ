# 日本迷封面：五種格式。改最底嘅 COVERS 就得。去背產品相放 five\\
from look import *
from lib import st
import math
INK='#1C120C'
LG=f'<g transform="translate({1905-1905*1.3:.0f},{14-18*1.3:.0f}) scale(1.3)">{A(0,0)}</g>'
def X(t,x,y,z,fill,w1='#FFF',r=0,anc='middle',sk=-5): # 粗黑外框＋白內框
    q=f'x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" stroke-linejoin="round"'
    return f'<g transform="rotate({r} {x} {y}) translate({x} {y}) skewX({sk}) translate({-x} {-y})"><text {q} fill="{INK}" stroke="{INK}" stroke-width="{z*.32:.0f}" transform="translate(0 {z*.035:.0f})">{t}</text><text {q} fill="{w1}" stroke="{w1}" stroke-width="{z*.17:.0f}">{t}</text><text {q} fill="{fill}">{t}</text></g>'
def bg(a,b,dot): 
    d=''.join(f'<circle cx="{(i+(j%2)*.5)*62:.0f}" cy="{1080-j*54}" r="{max(0,25-j*1.7):.1f}"/>' for j in range(15) for i in range(-1,33))
    return f'<defs><linearGradient id="cb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><linearGradient id="rd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF4B33"/><stop offset="1" stop-color="#D3121B"/></linearGradient><linearGradient id="yw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF04A"/><stop offset="1" stop-color="#FFC400"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#cb)"/><g fill="{dot}">{d}</g>'
def flake(x,y,r,o): return f'<g transform="translate({x},{y}) rotate({x%60})" stroke="#FFF" stroke-width="{r*.13:.1f}" stroke-linecap="round" fill="none" opacity="{o}">'+''.join(f'<path transform="rotate({k*60})" d="M0,0 V{-r} M0,{-r*.55:.0f} l{r*.24:.0f},{-r*.24:.0f} M0,{-r*.55:.0f} l{-r*.24:.0f},{-r*.24:.0f}"/>' for k in range(6))+'</g>'
def snow():
    import random;R=random.Random(5);return ''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(250,1050):.0f}" r="{R.choice((5,8,12))}" fill="#FFF" opacity=".85"/>' for _ in range(46))
G=lambda x,y,s,r,c,o=1:f'<g transform="translate({x},{y}) rotate({r}) scale({s})" opacity="{o}">{c}</g>'
SAK=''.join(f'<path transform="rotate({k*72})" d="M0,0 C-34,-22 -30,-66 -9,-72 L0,-60 L9,-72 C30,-66 34,-22 0,0Z" fill="#FFF" stroke="#FF9CC0" stroke-width="4"/>' for k in range(5))+'<circle r="11" fill="#FF6F9F"/>'
PET='<path d="M0,0 C-30,-20 -26,-58 -8,-64 L0,-53 L8,-64 C26,-58 30,-20 0,0Z" fill="#FFF"/>'
UME=''.join(f'<circle cx="{34*math.sin(k*1.2566):.1f}" cy="{-34*math.cos(k*1.2566):.1f}" r="27" fill="#E8303A"/>' for k in range(5))+'<circle r="17" fill="#FFE13A"/>'
HRT='<path d="M0,48 C-70,0 -52,-52 -18,-46 C-6,-44 0,-34 0,-26 C0,-34 6,-44 18,-46 C52,-52 70,0 0,48Z" fill="{}"/>'
_h=[(0,-80),(13,-48),(34,-58),(29,-26),(68,-36),(58,-18),(80,-4),(44,20),(48,34),(8,28),(5,30),(5,72),(-5,72),(-5,30),(-8,28),(-48,34),(-44,20),(-80,-4),(-58,-18),(-68,-36),(-29,-26),(-34,-58),(-13,-48)]
LEAF='<polygon points="'+' '.join(f'{a},{b}' for a,b in _h)+'" fill="{0}" stroke="{0}" stroke-width="7" stroke-linejoin="round"/>'
PUM='<path d="M-6,-46 q0,-30 22,-34" stroke="#3D7A2E" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="-38" rx="38" ry="50" fill="#F07A12"/><ellipse cx="38" rx="38" ry="50" fill="#F07A12"/><ellipse rx="36" ry="54" fill="#FF9A2E"/>'
BAT='<path d="M0,-10 L-10,-30 L-18,-12 C-44,-46 -84,-40 -100,-18 C-78,-18 -70,-4 -66,12 C-50,0 -38,4 -30,20 C-20,10 -8,14 0,34 C8,14 20,10 30,20 C38,4 50,0 66,12 C70,-4 78,-18 100,-18 C84,-40 44,-46 18,-12 L10,-30Z" fill="#2B1247"/>'
BAL='<path d="M0,-300 V-52" stroke="#FFF" stroke-width="5"/><rect x="-13" y="-66" width="26" height="20" rx="5" fill="#FFE13A"/><circle r="50" fill="{}"/><path d="M-48,-8 H48 M-48,12 H48" stroke="#FFF" stroke-width="9"/>'
TREE='<rect x="-12" y="60" width="24" height="40" fill="#8A5A34"/><path d="M0,-110 L46,-40 H24 L64,20 H36 L80,74 H-80 L-36,20 H-64 L-24,-40 H-46Z" fill="#0F8A52" stroke="#FFF" stroke-width="10" stroke-linejoin="round" style="paint-order:stroke"/><circle cy="-114" r="16" fill="#FFE13A"/>'
RING='<circle r="52" fill="none" stroke="#FFF" stroke-width="36"/><circle r="52" fill="none" stroke="#FF5A4E" stroke-width="36" stroke-dasharray="40.8 40.8"/>'
MEL='<path d="M-74,0 A74,74 0 0 0 74,0Z" fill="#1E9E57"/><path d="M-62,0 A62,62 0 0 0 62,0Z" fill="#FFF"/><path d="M-54,0 A54,54 0 0 0 54,0Z" fill="#FF4F5E"/><g fill="#3A1512"><circle cx="-26" cy="14" r="5"/><circle cx="0" cy="18" r="5"/><circle cx="26" cy="14" r="5"/><circle cx="-10" cy="36" r="5"/><circle cx="12" cy="36" r="5"/></g>'
P0=[(1060,380),(1330,330),(1830,330),(600,440),(1560,420),(55,560),(1870,640)]
def deco(*cs,s=.85,o=1): return ''.join(G(x,y,s*(1 if i%2 else .75),(i*47)%70-35,cs[i%len(cs)],o) for i,(x,y) in enumerate(P0))
def floor(c,w=0):
    if w: return f'<path d="M0,900 '+' '.join(f'q60,-70 120,0 t120,0' for _ in range(8))+f' V1080 H0Z" fill="#FFF" opacity=".75"/><path d="M-60,940 '+' '.join('q60,-70 120,0 t120,0' for _ in range(9))+f' V1080 H-60Z" fill="{c}"/>'
    return f'<g fill="{c}">'+''.join(f'<circle cx="{i*240-60}" cy="{950+(i%2)*26}" r="170"/>' for i in range(10))+'<rect y="980" width="1920" height="100"/></g>'
def base(a,b,fl):
    d=''.join(f'<circle cx="{(i+(j%2)*.5)*58:.0f}" cy="{300+j*50}" r="{4+j*.9:.1f}"/>' for j in range(12) for i in range(34))
    return f'<defs><linearGradient id="wb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><radialGradient id="wg"><stop offset="0" stop-color="#FFF" stop-opacity=".7"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></radialGradient><linearGradient id="bu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E8BFF"/><stop offset="1" stop-color="#0A4FC4"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#wb)"/><g fill="#FFF" opacity=".2">{d}</g><ellipse cx="960" cy="640" rx="1000" ry="430" fill="url(#wg)"/>{fl}'
R,Y,B='url(#rd)','url(#yw)','url(#bu)';RD,YL,BL='#E8232B','#FFE13A','#1769E0'
fk=''.join(flake(x,y,60 if i%2 else 44,.95) for i,(x,y) in enumerate(P0))
em=lambda s:sum(1 if ord(c)>255 else .36 if c=='!' else .58 for c in s)
def duo(a,b,hc=R,w1='#FFF',maxw=1800,x0=60):
    zb=min(245,(maxw-60-em(a)*138)/em(b));za=138;wa=em(a)*za;wb=em(b)*zb
    return X(a,x0+wa/2,978,za,'#FFF',INK,0)+X(b,x0+wa+62+wb/2,988,zb,hc,w1,-2)
def arrow(x,y,t='這隻'): return f'<g transform="translate({x} {y}) rotate(-5)" filter="url(#dp)"><path d="M-170,-62 H60 V-118 L210,0 L60,118 V62 H-170Z" fill="#FFE13A" stroke="{INK}" stroke-width="16" stroke-linejoin="round" style="paint-order:stroke"/><text x="-35" y="34" text-anchor="middle" {BK} font-size="96" fill="{INK}">{t}</text></g>' # 箭嘴
def winter(): return fk+snow() # 冬天：雪花＋圓雪波，唔加樹
def board(segs,tagt,tc,tt): # 白招牌（字, 色, 大細）＋斜紅牌
    wd=lambda s:sum(1 if ord(c)>255 else .6 for c in s);u=sum(wd(s)*k for s,_,k in segs);z=min(176,1400/u);x=66+(1444-u*z)/2;n=''
    for s,c,k in segs: n+=f'<text x="{x+wd(s)*z*k/2:.0f}" y="{133+z*.37:.0f}" text-anchor="middle" {BK} font-size="{z*k:.0f}" fill="{c}">{s}</text>';x+=wd(s)*z*k
    w=wd(tagt)*96+80
    return f'<g filter="url(#dp)"><rect x="28" y="30" width="1520" height="206" rx="40" fill="#FFF"/></g>{n}<g transform="translate(0 -22) rotate(-2 40 290)"><rect x="40" y="290" width="{w:.0f}" height="136" rx="30" fill="{tc}" stroke="#FFF" stroke-width="16" style="paint-order:stroke" filter="url(#dp)"/><text x="80" y="392" {BK} font-size="96" fill="{tt}">{tagt}</text></g>'
def collab(a,ca,b,cb): return [(a,ca,1),(' × ',INK,.8),(b,cb,1)]   # 聯名：A×B，各用品牌色
def theme(a,b,ca='#F0386B',cb='#D9121B'): return [(a,ca,1),(' ',INK,.8),(b,cb,1)] # 冇聯名：角色＋主題
def one(t,hc=R,w1='#FFF',z=None,x=900): z=z or min(245,1500/em(t));return X(t,x,976,z,hc,w1,-2)
Wf=floor('#FFF');RED=(RD,'#FFF');YEL=(YL,INK);BLU=(BL,'#FFF')   # 牌色
COLD_B,COLD_G=('#1F8FE0','#8FE0FA'),('#12A89D','#A5F0DC')       # 冷底 → 紅牌紅字
PINK,GOLD,PURP=('#E8336D','#FFB3C9'),('#FFB800','#FFE98A'),('#5B2BA8','#C79BF2') # 粉紅、紫 → 黃牌黃字；黃底 → 藍牌紅字
HW=HRT.format('#FFF');HP=HRT.format('#FFD3E0')
def C(col,dc,ps,bd,hook,fl=Wf): return base(*col,fl)+dc+''.join(st(*p) for p in ps)+bd+hook # ps＝(檔名, 中心x, 底y, 高, 斜)
def vs(l,r,bd,hook,ca=('#FF6FA5','#FFC3D8'),cb=('#5B2BA8','#B98AF0')):
    return base(*ca,'')+f'<defs><linearGradient id="pr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{cb[0]}"/><stop offset="1" stop-color="{cb[1]}"/></linearGradient></defs><path d="M1010,0 H1920 V1080 H850Z" fill="url(#pr)"/><path d="M1010,0 L850,1080" stroke="#FFF" stroke-width="16"/>'+st(*l)+st(*r)+bd+f'<circle cx="935" cy="560" r="104" fill="#FFE13A" stroke="{INK}" stroke-width="16"/><text x="935" y="597" text-anchor="middle" {BK} font-size="106" fill="#D9121B">VS</text>'+hook
MC=collab('三麗鷗','#F0386B','麥當勞','#D9121B');NW=theme('三麗鷗','12月新品')
