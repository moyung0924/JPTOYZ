import subprocess,os,glob
F="font-family=\"'Noto Sans TC','Noto Sans HK','Microsoft JhengHei'\" font-weight=\"900\""
def word(L,layers):
    """L=[(char,x,y,size,rot,skew)], layers=[(stroke,width,fill,dx,dy)]"""
    o=''
    for st,w,fill,dx,dy in layers:
        for i,(c,x,y,z,r,k) in enumerate(L):
            f=fill[i%len(fill)] if isinstance(fill,list) else fill
            o+=f'<g transform="translate({x+dx},{y+dy}) rotate({r}) skewX({k})"><text text-anchor="middle" {F} font-size="{z}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round">{c}</text></g>'
    return o
def grad(i,*st,ang=(0,0,0,1)):
    n=len(st)-1
    return f'<linearGradient id="{i}" x1="{ang[0]}" y1="{ang[1]}" x2="{ang[2]}" y2="{ang[3]}">'+''.join(f'<stop offset="{k/n}" stop-color="{c}"/>' for k,c in enumerate(st))+'</linearGradient>'
DEFS='<defs>'+grad('fire','#FFF36B','#FFC21A','#FF6A1F')+grad('cool','#35E0F5','#5B7BFF','#FF3F9A',ang=(0,0,.3,1))+grad('cool2','#FF9A3D','#FF3F7F','#9A3DFF',ang=(0,0,.3,1))+grad('sun','#FFB02E','#FF4D3D')+grad('sky','#48D9FF','#3E7BFF')+grad('pk','#FF8AC2','#FF3D7F')+'</defs>'
import math
def burst(cx,cy,r1,r2,n,fill,rot=0,extra=''):
    p=[]
    for i in range(2*n):
        a=math.radians(rot+i*180/n);r=r1 if i%2==0 else r2
        p.append(f'{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{fill}" stroke-linejoin="round" {extra}/>'
def sunny(x,y,s,wave=True):
    """原創吉祥物：熱氣太陽仔"""
    o=f'<g transform="translate({x},{y}) scale({s})" stroke="#1B1440" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
    for i,(dx,h) in enumerate(((-38,0),(0,-18),(38,0))):
        o+=f'<path d="M{dx},{-112+h} q-18,-20 0,-40 q18,-20 0,-40" fill="none" stroke="#1B1440" stroke-width="27"/><path d="M{dx},{-112+h} q-18,-20 0,-40 q18,-20 0,-40" fill="none" stroke="#FFF" stroke-width="13"/>'
    if wave: o+='<path d="M86,10 q52,-20 58,-70" fill="none" stroke-width="36"/><path d="M86,10 q52,-20 58,-70" fill="none" stroke="#FF6A3A" stroke-width="20"/>'
    o+='<circle cx="0" cy="0" r="104" fill="url(#sun)"/>'
    o+='<path d="M-72,-50 q18,-32 52,-40" fill="none" stroke="#FFF" stroke-width="13" opacity=".85"/>'
    o+='<g stroke="none"><ellipse cx="-38" cy="-8" rx="14" ry="20" fill="#1B1440"/><ellipse cx="38" cy="-8" rx="14" ry="20" fill="#1B1440"/><circle cx="-33" cy="-16" r="6" fill="#FFF"/><circle cx="43" cy="-16" r="6" fill="#FFF"/><ellipse cx="-68" cy="22" rx="17" ry="11" fill="#FF9FC4"/><ellipse cx="68" cy="22" rx="17" ry="11" fill="#FF9FC4"/></g>'
    o+='<path d="M-27,20 Q0,30 27,20 Q24,62 0,62 Q-24,62 -27,20Z" fill="#8E1238" stroke-width="7"/><path d="M-14,50 Q0,38 14,50 Q8,59 0,59 Q-8,59 -14,50Z" fill="#FF7C9C" stroke="none"/></g>'
    return o
def shiba(x,y,s):
    """原創吉祥物：柴犬記者"""
    k='#2A1B3D'
    o=f'<g transform="translate({x},{y}) scale({s})" stroke="{k}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">'
    for m in (1,-1):
        o+=f'<g transform="scale({m},1)"><path d="M28,-84 L96,-150 Q116,-90 104,-34Z" fill="#FF9B3D"/><path d="M58,-88 L90,-118 Q98,-86 92,-58Z" fill="#FFD9BF" stroke="none"/></g>'
    o+='<path d="M0,-104 C78,-104 122,-52 122,10 C122,72 70,104 0,104 C-70,104 -122,72 -122,10 C-122,-52 -78,-104 0,-104Z" fill="#FF9B3D"/>'
    o+='<path d="M0,-18 C20,-18 34,2 60,4 C94,6 110,20 112,34 C100,80 54,99 0,99 C-54,99 -100,80 -112,34 C-110,20 -94,6 -60,4 C-34,2 -20,-18 0,-18Z" fill="#FFF6E8" stroke="none"/>'
    o+='<path d="M-116,-40 Q0,-92 116,-40 L110,-72 Q0,-126 -110,-72Z" fill="#2F7BFF"/><path d="M-108,-56 Q0,-108 108,-56" fill="none" stroke="#FFF" stroke-width="7" stroke-dasharray="2 17"/>'
    o+=f'<g stroke="none"><ellipse cx="-48" cy="-8" rx="14" ry="18" fill="{k}"/><ellipse cx="48" cy="-8" rx="14" ry="18" fill="{k}"/><circle cx="-43" cy="-15" r="6" fill="#FFF"/><circle cx="53" cy="-15" r="6" fill="#FFF"/><ellipse cx="-80" cy="28" rx="17" ry="11" fill="#FF9FB5"/><ellipse cx="80" cy="28" rx="17" ry="11" fill="#FF9FB5"/><ellipse cx="0" cy="20" rx="17" ry="12" fill="{k}"/></g>'
    o+='<path d="M-32,40 Q-14,54 0,38 Q14,54 32,40 Q28,78 0,78 Q-28,78 -32,40Z" fill="#D92B4B" stroke-width="7"/></g>'
    return o
def tag(x,y,t,fill,col,z=46,rot=-6,sp=5):
    return f'<g transform="translate({x},{y}) rotate({rot}) skewX(-10)"><text text-anchor="middle" {F} font-size="{z}" letter-spacing="{sp}" fill="{fill}" stroke="{col}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">{t}</text></g>'
N='#1B1440'
# 1 動漫標題
L1=[("日",215,400,245,-7,-8),("本",425,372,255,-5,-8),("熱",680,352,330,-4,-8),("話",955,322,275,-4,-8)]
w1='<g transform="translate(690,262) scale(1.45,1)">'+burst(0,0,262,188,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'+word(L1,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF','#FFF','url(#fire)','#FFF'],0,0),('none',0,['url(#sky)','url(#sky)','url(#fire)','url(#sky)'],0,0)])+tag(370,135,'JAPAN BUZZ','#FFF36B',N,58)
# 2 太陽仔
L2=[("日",190,450,270,-5,0),("本",440,450,270,4,0),("熱",700,450,270,-4,0),("話",960,450,270,5,0)]
w2=sunny(820,165,.88)+word(L2,[(N,46,N,0,9),(N,46,N,0,0),('#FFF',18,'#FFF',0,0),('none',0,['url(#cool)','url(#cool)','url(#cool2)','url(#cool2)'],0,0)])+tag(340,165,'JAPAN BUZZ','#FF3F7F','#FFF',60,-4)
# 3 柴犬＋貼紙格
L3=[("日",262,432,186,-6,0),("本",482,422,186,4,0),("熱",702,432,186,-4,0),("話",922,422,186,6,0)]
cols=['#FF4D6D','#3BC9FF','#FFB400','#8B5CFF'];k3='#2A1B3D'
def tile(off,wd,fill):
    return ''.join(f'<rect x="{x-102}" y="{y-172}" width="204" height="214" rx="52" transform="rotate({r},{x},{y-65})" fill="{fill or cols[i]}" stroke="{fill or k3}" stroke-width="{wd}"/>' for i,(c,x,y,z,r,_) in enumerate(L3))
w3=shiba(592,182,1.16)+'<g transform="translate(0,14)">'+tile(0,34,k3)+'</g>'+tile(0,28,'#FFF').replace('stroke-width="28"','stroke-width="28"')+tile(0,9,None)+word(L3,[(k3,0,'#FFF',0,0)])+tag(592,512,'JAPAN BUZZ','#FFE14A',k3,54,0)
def av(body,bg,ring): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="{{s}}" height="{{s}}"><defs><clipPath id="c"><circle cx="250" cy="250" r="236"/></clipPath></defs>{DEFS}<circle cx="250" cy="250" r="246" fill="{ring}"/><g clip-path="url(#c)"><rect width="500" height="500" fill="{bg}"/>{body}</g></svg>'
def two(a,b,x,y,z,fill,dark): return word([(a,x-z*.49,y,z,-4,0),(b,x+z*.49,y,z,4,0)],[(dark,40,dark,0,6),(dark,40,dark,0,0),('#FFF',14,'#FFF',0,0),('none',0,fill,0,0)])
a1=av('<g fill="#FF8AC2">'+''.join(f'<circle cx="{x*34+(y%2)*17}" cy="{y*30}" r="{3+y*.55}"/>' for x in range(16) for y in range(17))+'</g>'+word([("熱",250,355,330,-5,-6)],[('#FFF',66,'#FFF',0,6),(N,46,N,0,10),(N,46,N,0,0),('#FFF',12,'#FFF',0,0),('none',0,'url(#fire)',0,0)]),'#FF4F8B',N)
a2=av(sunny(238,232,1.12)+two("熱","話",250,425,135,['url(#cool2)'],N),'#7DE3FF',N)
a3=av(shiba(250,270,1.5),'#FFD34D','#2A1B3D')

def combo(chars,hot,en):
    a,b,c,d=chars
    big=hot
    pos=[(205,420,245,-7,-8),(415,392,255,-5,-8),(680,372,330,-4,-8),(955,342,275,-4,-8)] if big==2 else [(205,420,245,-7,-8),(415,392,255,-5,-8),(645,368,265,-4,-8),(925,352,345,-3,-8)]
    L=[(ch,)+p for ch,p in zip(chars,pos)]
    f=['url(#sky)']*4;f[big]='url(#fire)'
    w='<g transform="translate(%d,272) scale(1.4,1)">'%(690 if big==2 else 800)+burst(0,0,262,188,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
    dog=shiba(*((418,92,.98) if big==2 else (640,58,.98)))
    tx=tag(*((950,505) if big==2 else (330,520)),en,'#FFF36B',N,56)
    return w+dog+word(L,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*4,0,0),('none',0,f,0,0)])+tx
dots='<g fill="#4A5596">'+''.join(f'<circle cx="{x*34+(y%2)*17}" cy="{y*30}" r="{3+y*.55}"/>' for x in range(16) for y in range(17))+'</g>'
def tav(c): return av(dots+word([(c,250,355,330,-5,-6)],[('#FFF',66,'#FFF',0,6),(N,46,N,0,10),(N,46,N,0,0),('#FFF',12,'#FFF',0,0),('none',0,'url(#fire)',0,0)]),'#343C74',N)
dogav=av(shiba(250,270,1.5),'#FFD34D','#2A1B3D')

def three(x,en,sl):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8),(x,745,382,385,-4,-8)]
    f=['url(#sky)','url(#sky)','url(#fire)']
    w='<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
    return w+shiba(405,92,1.02)+word(L,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*3,0,0),('none',0,f,0,0)])+tag(330,528,en,'#FFF36B',N,50)

def three2(dog=True,star=True,en="NIHON MANIA"):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8),("迷",745,382,385,-4,-8)]
    f=['url(#sky)','url(#sky)','url(#fire)']
    w='<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>' if star else ''
    return w+(shiba(405,92,1.02) if dog else '')+word(L,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*3,0,0),('none',0,f,0,0)])+tag(330,528,en,'#FFF36B',N,50)
def page(name,w,h,body,bg='transparent'):
    open(name+'.html','w',encoding='utf-8').write(f'<meta charset="utf-8"><html><body style="margin:0;background:{bg};width:{w}px;height:{h}px;position:relative;overflow:hidden">{body}')
def svg(inner,vb,w,h,st=''): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" style="display:block;{st}">{DEFS}{inner}</svg>'

def cat(x,y,s,kind,paw=True,uid=''):
    k='#2A1B3D'
    base,inner,muz,eye={'calico':('#FFF8EC','#FFB7C5','#FFF8EC',k),'black':('#3A3357','#FF9FB5','#3A3357','#FFD84A'),'orange':('#FFA63D','#FFD3B8','#FFF3E2',k)}[kind]
    head='M0,-92 C70,-92 124,-50 124,12 C124,74 72,102 0,102 C-72,102 -124,74 -124,12 C-124,-50 -70,-92 0,-92Z'
    cid=f'h{kind}{uid}'
    o=f'<g transform="translate({x},{y}) scale({s})" stroke="{k}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"><defs><clipPath id="{cid}"><path d="{head}"/></clipPath></defs>'
    if paw:
        o+=f'<path d="M112,96 C150,70 152,20 146,-18" fill="none" stroke-width="62"/><path d="M112,96 C150,70 152,20 146,-18" fill="none" stroke="{base}" stroke-width="44"/><circle cx="144" cy="-34" r="33" fill="{base}"/><g stroke="none" fill="#FF9FB5"><ellipse cx="144" cy="-26" rx="11" ry="9"/><circle cx="129" cy="-43" r="5.5"/><circle cx="144" cy="-49" r="5.5"/><circle cx="159" cy="-43" r="5.5"/></g>'
    for m in (1,-1):
        ear={'calico':'#FF9B3D' if m<0 else '#4A3B57'}.get(kind,base)
        o+=f'<g transform="scale({m},1)"><path d="M34,-84 Q74,-140 98,-138 Q116,-100 112,-34Z" fill="{ear}"/><path d="M62,-84 Q80,-110 92,-112 Q100,-86 97,-58Z" fill="{inner}" stroke="none"/></g>'
    o+=f'<path d="{head}" fill="{base}"/><g clip-path="url(#{cid})" stroke="none">'
    if kind=='calico': o+='<path d="M-130,-100 L-18,-100 Q-20,-44 -62,-30 Q-104,-20 -130,0Z" fill="#FF9B3D"/><path d="M30,-100 L130,-100 L130,0 Q96,-24 72,-40 Q36,-52 30,-100Z" fill="#4A3B57"/>'
    if kind=='orange': o+='<ellipse cx="0" cy="62" rx="72" ry="46" fill="#FFF3E2"/><g fill="#E9781C"><path d="M-9,-100 h18 l-5,48 h-8Z"/><path d="M-42,-100 h16 l2,38 h-8Z"/><path d="M26,-100 h16 l-10,38 h-8Z"/><path d="M-130,14 l34,6 v9 l-34,2Z"/><path d="M130,14 l-34,6 v9 l34,2Z"/></g>'
    o+=f'</g><path d="{head}" fill="none"/>'
    if kind=='black':
        o+='<g stroke="none"><ellipse cx="-48" cy="2" rx="23" ry="25" fill="#FFD84A"/><ellipse cx="48" cy="2" rx="23" ry="25" fill="#FFD84A"/><ellipse cx="-46" cy="3" rx="11" ry="19" fill="#1B1230"/><ellipse cx="46" cy="3" rx="11" ry="19" fill="#1B1230"/><circle cx="-41" cy="-7" r="6" fill="#FFF"/><circle cx="51" cy="-7" r="6" fill="#FFF"/></g>'
    else:
        o+=f'<g stroke="none"><ellipse cx="-48" cy="2" rx="15" ry="20" fill="{k}"/><ellipse cx="48" cy="2" rx="15" ry="20" fill="{k}"/><circle cx="-43" cy="-6" r="6.5" fill="#FFF"/><circle cx="53" cy="-6" r="6.5" fill="#FFF"/></g>'
    o+='<g stroke="none"><ellipse cx="-80" cy="38" rx="17" ry="11" fill="#FF8FB0" opacity=".9"/><ellipse cx="80" cy="38" rx="17" ry="11" fill="#FF8FB0" opacity=".9"/></g>'
    lc='#FFF' if kind=='black' else k
    o+=f'<path d="M-9,24 h18 l-9,10Z" fill="#FF7C9C" stroke="{"#FF7C9C" if kind=="black" else k}" stroke-width="5"/><path d="M-20,46 Q0,54 20,46 Q18,78 0,78 Q-18,78 -20,46Z" fill="#D92B4B" stroke="{lc}" stroke-width="6"/><path d="M-30,40 Q-15,54 0,38 Q15,54 30,40" fill="none" stroke="{lc}" stroke-width="7"/>'
    for m in (1,-1): o+=f'<g transform="scale({m},1)" fill="none" stroke="{k}" stroke-width="6"><path d="M108,26 L148,18"/><path d="M108,44 L148,50"/></g>'
    return o+'</g>'
def bell(x,y,s): return f'<g transform="translate({x},{y}) scale({s})" stroke="#2A1B3D" stroke-width="9" stroke-linejoin="round"><path d="M-92,-26 Q0,28 92,-26 L86,6 Q0,58 -86,6Z" fill="#FF3D5A"/><circle cx="0" cy="26" r="27" fill="#FFD84A"/><path d="M-26,22 H26" fill="none" stroke-width="6"/><circle cx="0" cy="34" r="5" fill="#2A1B3D" stroke="none"/></g>'
def three3(kind):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8),("迷",745,382,385,-4,-8)]
    f=['url(#sky)','url(#sky)','url(#fire)']
    w='<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
    return w+cat(355,92,1.02,kind,True,'l')+word(L,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*3,0,0),('none',0,f,0,0)])+tag(330,528,'NIHON FANS','#FFF36B',N,50)

def duo_logo():
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8),("迷",745,382,385,-4,-8)]
    f=['url(#sky)','url(#sky)','url(#fire)']
    w='<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
    c='<g transform="translate(225,130) rotate(-5) scale(-1,1)">'+cat(0,0,.86,'calico',True,'d')+'</g>'
    return w+shiba(438,98,.86)+c+word(L,[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*3,0,0),('none',0,f,0,0)])+tag(330,528,'NIHON FANS','#FFF36B',N,50)
def faces(k=1,uid='f'):
    return f'<g transform="translate(250,250) scale({k}) translate(-250,-250)">'+shiba(338,238,1.06)+'<g transform="translate(168,320) scale(-1,1)">'+cat(0,0,1.06,'calico',False,uid)+'</g></g>'

def txt(y=392,k=.83,fills=None,sz=(138,138,205),inner=9):
    L=[("日",104,y+14,sz[0],-5,-6),("本",214,y+4,sz[1],-5,-6),("迷",358,y,sz[2],-4,-6)]
    f=fills or ['url(#sky)','url(#sky)','url(#fire)']
    return f'<g transform="translate(257,{y-5}) scale({k*.97}) translate(-250,{-y})">'+word(L,[('#FFF',46,'#FFF',0,4),(N,32,N,0,7),(N,32,N,0,0),('#FFF' if inner else N,inner or 24,'#FFF' if inner else N,0,0),('none',0,f,0,0)])+'</g>'
def sak(x,y,z,r=0,c='#FFB3D1',e='#FF6FA5'):
    o=f'<g transform="translate({x},{y}) rotate({r}) scale({z})">'
    for i in range(5): o+=f'<path transform="rotate({i*72})" d="M0,0 C-20,-12 -18,-38 -7,-42 L0,-34 L7,-42 C18,-38 20,-12 0,0Z" fill="{c}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>'
    return o+f'<circle r="7" fill="{e}"/></g>'
def duo2(x,y,k,u):
    return f'<g transform="translate({x},{y}) scale({k})">'+shiba(112,-14,.86)+'<g transform="translate(-112,18) scale(-1,1)">'+cat(0,0,.86,'calico',False,u)+'</g></g>'
def fuji(x,y,k,body,snow):
    return f'<g transform="translate({x},{y}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round"><path d="M-260,190 Q-120,130 -52,0 Q0,-14 52,0 Q120,130 260,190Z" fill="{body}"/><path d="M-52,0 Q0,-14 52,0 Q70,36 92,70 L58,58 L38,88 L10,60 L-16,92 L-40,60 L-92,70 Q-70,36 -52,0Z" fill="{snow}"/></g>'
def torii(x,y,k,c='#F0382E'):
    return f'<g transform="translate({x},{y}) scale({k})" stroke="{N}" stroke-width="9" stroke-linejoin="round"><path d="M-138,0 L-150,330 h44 L-100,0Z" fill="{c}"/><path d="M138,0 L150,330 h-44 L100,0Z" fill="{c}"/><rect x="-178" y="62" width="356" height="32" fill="{c}"/><rect x="-18" y="10" width="36" height="54" fill="{c}"/><path d="M-222,-46 Q0,-6 222,-46 L206,14 Q0,38 -206,14Z" fill="{c}"/><path d="M-232,-70 Q0,-24 232,-70 L224,-42 Q0,0 -224,-42Z" fill="#2B2350"/></g>'
red='<circle cx="250" cy="196" r="168" fill="#F0382E"/>'
import random
random.seed(7)
def paw(x,y,z,r): return f'<g transform="translate({x},{y}) rotate({r}) scale({z})"><ellipse cx="0" cy="16" rx="26" ry="21"/><ellipse cx="-31" cy="-10" rx="10" ry="13"/><ellipse cx="-11" cy="-26" rx="10" ry="14"/><ellipse cx="11" cy="-26" rx="10" ry="14"/><ellipse cx="31" cy="-10" rx="10" ry="13"/></g>'
pat=''.join(paw(x*190+(y%2)*95,y*150+40,1.0,random.choice((-25,-10,12,28))) for x in range(15) for y in range(11))
R1='<circle cx="250" cy="200" r="172" fill="#F0382E"/>'+duo2(250,186,.84,'r1')+sak(48,236,.62,10)+sak(452,236,.62,30)+txt(404)
R2=torii(250,86,.84)+duo2(250,206,.78,'r2')+sak(52,250,.6,10,'#FFF')+sak(448,250,.6,30,'#FFF')+txt(408)
R3='<circle cx="250" cy="128" r="92" fill="#F0382E"/>'+fuji(250,128,1.05,'#5568B8','#FFF')+txt(396,.85,['#FFF','#FFF','url(#fire)'],inner=0)
P=[('r1',R1,'#FFF6E3',N),('r2',R2,'#FFC2DA',N),('r3',R3,'#1F2A5C','#101736')]

LOGO=av(R1,'#FFF6E3',N).replace('id="c"','id="cL"').replace('url(#c)','url(#cL)')
GR='<defs>'+grad("lem","#FFF9C4","#FFD93B")+grad("pink","#FF8AC2","#FF3D7F")+grad("bgb","#5FE0FF","#2FA8FF","#3C6BFF",ang=(0,0,1,1))+'<pattern id="ht" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="11" cy="11" r="5"/></pattern></defs>'
def img(n,x,y,w,h,pos='xMidYMid',extra=''): return f'<image href="img/{n}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos} slice" {extra}/>'
def line(t,x,y,z,fill,rot=-4,sk=-7,step=-.07,w1=44,w2=30,sp=.99,hot=None):
    """斜體大字：hot={index:(放大倍數,顏色)}"""
    L=[];F2=[];cx=x;hot=hot or {}
    for i,c in enumerate(t):
        k,f=hot.get(i,(1,fill));zz=z*k;adv=zz*(.62 if c.isascii() else sp)
        L.append((c,cx+adv/2,y+(cx-x)*step,zz,rot,sk));F2.append(f);cx+=adv
    return word(L,[('#FFF',w1,'#FFF',0,4),(N,w2,N,0,z*.055),(N,w2,N,0,0),('none',0,F2,0,0)])
def chip(x,y,t,c,z=40,rot=-4):
    w=z*len(t)+z*.9
    return f'<g transform="translate({x},{y}) rotate({rot}) skewX(-10)"><rect x="0" y="6" width="{w}" height="{z*1.6}" rx="12" fill="{N}" stroke="{N}" stroke-width="9"/><rect width="{w}" height="{z*1.6}" rx="12" fill="{c}" stroke="{N}" stroke-width="6"/><text x="{w/2}" y="{z*1.16}" text-anchor="middle" {F} font-size="{z}" fill="#FFF">{t}</text></g>'
def mochi(x,y,k,c,r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round"><path d="M-100,30 C-110,-60 -50,-92 0,-92 C50,-92 110,-60 100,30 C96,78 -96,78 -100,30Z" fill="{c}"/><path d="M-64,-34 Q-46,-66 -14,-70" fill="none" stroke="#FFF" stroke-width="13" stroke-linecap="round"/><g stroke="none" fill="{N}"><circle cx="-34" cy="2" r="9"/><circle cx="34" cy="2" r="9"/></g><path d="M-14,12 Q0,28 14,12" fill="none" stroke-linecap="round" stroke-width="7"/><g stroke="none" fill="#FF7FA8" opacity=".8"><ellipse cx="-60" cy="20" rx="14" ry="9"/><ellipse cx="60" cy="20" rx="14" ry="9"/></g></g>'
def logo(x,y,z): return f'<svg x="{x}" y="{y}" width="{z}" height="{z}" viewBox="0 0 500 500">{LOGO[LOGO.index(">")+1:]}'
def bub(x,y,w,h,t,z,tail,fill='#FFF',col=N):
    ls=t.split('|');tx,ty=tail
    o=f'<g stroke="{N}" stroke-width="7" stroke-linejoin="round"><path d="M{x+w*.38},{y+h/2} L{tx},{ty} L{x+w*.6},{y+h/2}Z" fill="{fill}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h/2.4,60)}" fill="{fill}"/></g><path d="M{x+w*.39},{y+h/2} L{tx},{ty} L{x+w*.59},{y+h/2}Z" fill="{fill}"/><rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" rx="{min(h/2.4,56)}" fill="{fill}"/>'
    for i,l in enumerate(ls): o+=f'<text x="{x+w/2}" y="{y+h/2+z*.36+(i-(len(ls)-1)/2)*z*1.25}" text-anchor="middle" {F} font-size="{z}" fill="{col}">{l}</text>'
    return o
def catL(x,y,k,u,paw=True): return f'<g transform="translate({x},{y}) scale({-k},{k})">{cat(0,0,1,"calico",paw,u)}</g>'
def sv(w,h,b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{DEFS}{GR}{b}</svg>'

def face(y=0,sp=36,r=10,w=1,mouth='o',col=N):
    o=f'<g transform="translate(0,{y})"><g stroke="none"><ellipse cx="{-sp}" cy="0" rx="{r}" ry="{r*1.25}" fill="{col}"/><ellipse cx="{sp}" cy="0" rx="{r}" ry="{r*1.25}" fill="{col}"/><circle cx="{-sp+3}" cy="-5" r="{r*.38}" fill="#FFF"/><circle cx="{sp+3}" cy="-5" r="{r*.38}" fill="#FFF"/><ellipse cx="{-sp-25}" cy="20" rx="14" ry="9" fill="#FF7FA8" opacity=".85"/><ellipse cx="{sp+25}" cy="20" rx="14" ry="9" fill="#FF7FA8" opacity=".85"/></g>'
    return o+(f'<path d="M-15,13 Q0,20 15,13 Q14,38 0,38 Q-14,38 -15,13Z" fill="#D92B4B" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>' if mouth=='o' else f'<path d="M-14,14 Q0,28 14,14" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')+'</g>'
def G(x,y,k,b): return f'<g transform="translate({x},{y}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">{b}</g>'
def arms(y=40,x=104,c='#FFB7D5'): return f'<path d="M{-x+12},{y} Q{-x-34},{y-8} {-x-30},{y-44}" fill="none" stroke-width="38"/><path d="M{-x+12},{y} Q{-x-34},{y-8} {-x-30},{y-44}" fill="none" stroke="{c}" stroke-width="22"/><path d="M{x-12},{y} Q{x+30},{y+2} {x+28},{y+32}" fill="none" stroke-width="38"/><path d="M{x-12},{y} Q{x+30},{y+2} {x+28},{y+32}" fill="none" stroke="{c}" stroke-width="22"/>'
def momo(x,y,k,hb=True):
    b=arms(44)+'<path d="M-112,44 C-124,-54 -56,-98 0,-98 C56,-98 124,-54 112,44 C106,104 -106,104 -112,44Z" fill="#FFB7D5"/><path d="M-72,-34 Q-52,-68 -18,-74" fill="none" stroke="#FFF" stroke-width="13"/>'
    b+='<path d="M-112,46 C-70,20 -44,62 0,66 C44,62 70,20 112,46 C106,106 -106,106 -112,46Z" fill="#5FBF6B"/><path d="M-70,62 Q-40,84 0,88 M70,62 Q40,84 0,88" fill="none" stroke="#2F8A45" stroke-width="5"/>'
    return G(x,y,k,b+face(0))+sak(x+30*k,y-96*k,.86*k,12,'#FFF','#FF5C9A')

LEAF='<path d="M-101,34 C-64,12 -40,50 0,54 C40,50 64,12 101,34 C93,74 -93,74 -101,34Z" fill="#5FBF6B"/><path d="M-66,36 Q-40,50 -20,56 M66,36 Q40,50 20,56" fill="none" stroke="#2F8A45" stroke-width="4.5"/>'
FC={'smile':None,
'star':''.join(f'<g transform="translate({m*35},0)">{burst(0,0,22,10,5,"#FFE14A",-90,"stroke-width={0}6{0}".format(chr(34)))}</g>' for m in (-1,1))+'<path d="M-18,20 Q0,26 18,20 Q16,46 0,46 Q-16,46 -18,20Z" fill="#D92B4B" stroke-width="6"/>',
'shock':f'<circle cx="-34" cy="-4" r="19" fill="#FFF"/><circle cx="34" cy="-4" r="19" fill="#FFF"/><g stroke="none" fill="{N}"><circle cx="-34" cy="-4" r="6"/><circle cx="34" cy="-4" r="6"/></g><ellipse cx="0" cy="30" rx="10" ry="14" fill="#D92B4B"/>',
'cry':'<path d="M-50,-4 Q-35,10 -20,-4 M50,-4 Q35,10 20,-4" fill="none" stroke-linecap="round"/><path d="M-35,8 V44 M35,8 V44" stroke="#4FC3FF" stroke-width="14" stroke-linecap="round"/><path d="M-12,32 Q0,19 12,32" fill="none" stroke-linecap="round"/>',
'think':f'<g stroke="none" fill="{N}"><circle cx="-30" cy="-4" r="9"/><circle cx="40" cy="-4" r="9"/></g><path d="M-46,-26 L-18,-30 M24,-34 L54,-22" fill="none" stroke-linecap="round"/><path d="M-6,22 H16" fill="none" stroke-linecap="round"/>'}
def mi(x,y,k,kind='smile',flower=True,leaf=True,r=0):
    b=mochi(x,y,k,'#FFB7D5',r)
    if leaf:
        j=b.index('<g stroke="none" fill="#FF7FA8"');b=b[:j]+LEAF+b[j:]
        b=b.replace('cy="20" rx="14"','cy="16" rx="13"')
    if FC[kind]:
        a=b.index(f'<g stroke="none" fill="{N}">');c=b.index('<path d="M-14,12');e=b.index('/>',c)+2;b=b[:a]+FC[kind]+b[e:]
    return b+(sak(x+32*k,y-88*k,.74*k,12,'#FFF','#FF5C9A') if flower else '')

import json
GP=json.load(open('glyph.json'))
def rice(x,y,k,kind='smile',r=8,u=''):
    """米粒：上窄下圓，右上角有胚芽缺口"""
    b=f'<g transform="translate({x},{y}) rotate({r}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">'
    b+='<ellipse cx="50" cy="-92" rx="21" ry="25" transform="rotate(-28,50,-92)" fill="#FFCB5C"/>'
    b+='<path d="M-12,-134 C16,-138 38,-126 42,-104 C30,-96 34,-74 56,-70 C82,-38 88,6 83,46 C77,98 42,126 0,126 C-44,126 -79,96 -83,44 C-87,-30 -58,-128 -12,-134Z" fill="#FFFDF5"/>'
    b+='<path d="M-60,-4 Q-56,-58 -32,-92" fill="none" stroke="#FFE3A0" stroke-width="12"/>'
    f=f'<g stroke="none" fill="{N}"><circle cx="-34" cy="2" r="9.5"/><circle cx="34" cy="2" r="9.5"/></g><path d="M-14,14 Q0,30 14,14" fill="none" stroke-width="7"/>' if kind=='smile' else FC[kind]
    return b+f'<g transform="translate(0,26) rotate({-r*.6})"><g stroke="none" fill="#FF8FB0" opacity=".85"><ellipse cx="-54" cy="23" rx="13" ry="8.5"/><ellipse cx="54" cy="23" rx="13" ry="8.5"/></g><g transform="scale(.92)">{f}</g></g></g>'
def gly(x,y,z,layers,r=-4,sk=-8):
    s=z/1000;o=''
    for parts,st,w,fl,dx,dy in layers:
        o+=f'<g transform="translate({x+dx},{y+dy}) rotate({r}) skewX({sk}) scale({s},{-s}) translate(-500,0)">'+''.join(f'<path d="{GP[p]}" fill="{f}" stroke="{st}" stroke-width="{w/s}" stroke-linejoin="round"/>' for p,f in zip(parts,fl))+'</g>'
    return o
FD='<defs>'+grad("fireG","#FF6A1F","#FFC21A","#FFE14A")+grad("redG","#D81F3A","#FF5A5A")+'</defs>'
def rlogo(mode,star=True):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)]
    w=FD+'<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
    lay=[('#FFFFFF',74,'#FFF',0,8),(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,['#FFF']*3,0,0),('none',0,['url(#sky)','url(#sky)'],0,0)]
    if mode=='split':
        P=('go','mi');g=[(P,'#FFF',74,('#FFF','#FFF'),0,8),(P,N,50,(N,N),0,12),(P,N,50,(N,N),0,0),(P,'none',0,('url(#fireG)','#FFFDF5'),0,0)]
        return w+rice(322,108,1.1)+word(L,lay)+gly(745,382,385,g)+tag(330,528,'NIHON FANS','#FFF36B',N,50)
    P=('go',);g=[(P,'#FFF',74,('#FFF',),0,8),(P,N,50,(N,),0,12),(P,N,50,(N,),0,0),(P,'#FFF',14,('#FFF',),0,0),(P,'none',0,('url(#fireG)',),0,0)]
    return w+word(L,lay)+gly(745,382,385,g)+rice(812,196,1.12,r=10)+tag(330,528,'NIHON FANS','#FFF36B',N,50)
def ser(R,x,y,z,i,bg='#FFF6E3'): return f'<svg x="{x}" y="{y}" width="{z}" height="{z}" viewBox="0 0 500 500">'+av(R,bg,N).replace('id="c"',f'id="c{i}"').replace('url(#c)',f'url(#c{i})').split('>',1)[1]
def stxt(y=414):
    L=[("日",104,y+14,138,-5,-6),("本",214,y+4,138,-5,-6)]
    P=('go','mi');g=[(P,'#FFF',46,('#FFF','#FFF'),0,4),(P,N,34,(N,N),0,7),(P,N,34,(N,N),0,0),(P,'none',0,('url(#fireG)','#FFFDF5'),0,0)]
    return f'<g transform="translate(257,{y-5}) scale(.82) translate(-250,{-y})">'+word(L,[('#FFF',46,'#FFF',0,4),(N,32,N,0,7),(N,32,N,0,0),('#FFF',9,'#FFF',0,0),('none',0,['url(#sky)']*2,0,0)])+gly(358,y,205,g,-4,-6)+'</g>'
def chips(x,y,z=40,gap=176,rot=-5):
    o=f'<g transform="translate({x},{y}) rotate({rot})">'
    for i,(t,c) in enumerate((("偶像","#FF5FA8"),("影視","#F0443A"),("動漫","#FF8A2B"),("潮流","#18B98A"),("怪事","#8A5BFF"))):
        o+=f'<g transform="translate({i*gap},0) skewX(-10)"><rect x="0" y="6" width="{gap-18}" height="{z*1.62}" rx="13" fill="{N}" stroke="{N}" stroke-width="10"/><rect x="0" y="0" width="{gap-18}" height="{z*1.62}" rx="13" fill="{c}" stroke="{N}" stroke-width="7"/><text x="{(gap-18)/2}" y="{z*1.17}" text-anchor="middle" {F} font-size="{z}" fill="#FFF">{t}</text></g>'
    return o+'</g>'
def slogan(x,y):
    a=[("一",0,0,138),("看",138,-12,138),("就",276,-24,138),("入",410,-36,138),("迷",600,-30,250)]
    L=[(c,x+dx+69,y+dy,z,-5,-8) for c,dx,dy,z in a]
    return word(L,[('#FFF',48,'#FFF',0,4),(N,32,N,0,8),(N,28,N,0,0),('none',0,['url(#lem)']*4+['url(#pink)'],0,0)])

FD='<defs>'+grad("fireG","#FF6A1F","#FFC21A","#FFE14A")+grad("pkG","#FF6FA8","#FFB7D5")+'</defs>'
def me(x,y,k,kind='smile',r=0): return mi(x,y,k,kind,False,False,r)
P2=('go','mi')
def wm(w1=74,w2=50,w3=14,d=12):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8),("迷",745,382,385,-4,-8)]
    return word(L,[('#FFF',w1,'#FFF',0,8),(N,w2,N,0,d),(N,w2,N,0,0),('#FFF',w3,'#FFF',0,0),('none',0,['url(#sky)','url(#sky)','url(#fire)'],0,0)])
def flogo(dog=True):
    return FD+'<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'+(me(322,116,1.26) if dog else '')+wm()+tag(330,528,'NIHON FANS','#FFF36B',N,50)

GP.update(json.load(open('glyph2.json')))
EAR='M-30,46 C-52,-20 -40,-120 -4,-168 C26,-128 42,-40 30,46Z'
def bun(x,y,k,c='#FFFFFF',inn='#FFB7D5',eye='#C81E3A',r=0):
    """簡化兔仔：得個頭，企耳＋斜耳，w 嘴"""
    o=f'<g transform="translate({x},{y}) rotate({r}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">'
    for tx,ty,rr in ((-52,-70,-9),(58,-66,24)):
        o+=f'<g transform="translate({tx},{ty}) rotate({rr}) scale(.86)"><path d="{EAR}" fill="{c}"/><path d="M-13,20 C-24,-30 -18,-92 -3,-122 C12,-92 20,-36 13,20Z" fill="{inn}" stroke="none"/></g>'
    o+=f'<path d="M0,-88 C70,-88 116,-44 116,14 C116,72 70,98 0,98 C-70,98 -116,72 -116,14 C-116,-44 -70,-88 0,-88Z" fill="{c}"/>'
    o+=f'<g stroke="none"><ellipse cx="-44" cy="12" rx="13" ry="17" fill="{eye}"/><ellipse cx="44" cy="12" rx="13" ry="17" fill="{eye}"/><circle cx="-40" cy="5" r="5.5" fill="#FFF"/><circle cx="48" cy="5" r="5.5" fill="#FFF"/><ellipse cx="-72" cy="42" rx="17" ry="10" fill="#FF8FB0"/><ellipse cx="72" cy="42" rx="17" ry="10" fill="#FF8FB0"/><path d="M-7,30 h14 l-7,7Z" fill="#FF7C9C" stroke="#FF7C9C" stroke-width="4"/></g><path d="M-22,44 Q-11,56 0,45 Q11,56 22,44" fill="none" stroke-width="7"/>'
    return o+'</g>'
def slb(x,y,k,r=0):
    """粉紅史萊姆加兔耳"""
    o=f'<g transform="translate({x},{y}) scale({k})" stroke="{N}" stroke-width="8" stroke-linejoin="round">'
    for tx,ty,rr in ((-42,-72,-9),(46,-70,24)): o+=f'<g transform="translate({tx},{ty}) rotate({rr}) scale(.74)"><path d="{EAR}" fill="#FFB7D5"/><path d="M-13,20 C-24,-30 -18,-92 -3,-122 C12,-92 20,-36 13,20Z" fill="#FF86B2" stroke="none"/></g>'
    return o+'</g>'+me(x,y,k)
def own(x,y,h,head=False):
    f,r=('bunny_head.png',HW) if head else ('bunny.png',BW)
    return f'<image href="img/{f}" x="{x-h*r/2}" y="{y-h/2}" width="{h*r}" height="{h}"/>'
from PIL import Image as _I
_a=_I.open('img/bunny.png').size;_b=_I.open('img/bunny_head.png').size;BW=_a[0]/_a[1];HW=_b[0]/_b[1]
def elogo(m):
    """「迷」字入面嘅米：上面兩點變兔耳"""
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)];q=('rest',)
    E=((424,700,-30),(850,700,30))
    def ears(w,f,dx,dy,inner=False):
        s=.385;o=f'<g transform="translate({745+dx},{382+dy}) rotate(-4) skewX(-8) scale({s},{s}) translate(-500,0)">'
        for ex,ey,rr in E:
            o+=f'<g transform="translate({ex},{-ey+84}) rotate({rr}) scale(1.75,1.55)"><path d="{EAR}" fill="{f}" stroke="{N if f==N else "#FFF"}" stroke-width="{w/s/1.65}" stroke-linejoin="round"/>'+('<path d="M-13,20 C-24,-30 -18,-92 -3,-122 C12,-92 20,-36 13,20Z" fill="#FF86B2"/>' if inner else '')+'</g>'
        return o+'</g>'
    o=FD+'<g transform="translate(745,262) scale(1.15,1)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'+m
    o+=ears(74,'#FFF',0,8)+word(L,[('#FFF',74,'#FFF',0,8)])+gly(745,382,385,[(q,'#FFF',74,('#FFF',),0,8)])
    o+=ears(50,N,0,12)+ears(50,N,0,0)+word(L,[(N,50,N,0,12),(N,50,N,0,0),('#FFF',14,'#FFF',0,0),('none',0,['url(#sky)']*2,0,0)])
    o+=gly(745,382,385,[(q,N,50,(N,),0,12),(q,N,50,(N,),0,0),(q,'#FFF',14,('#FFF',),0,0),(q,'none',0,('url(#fireG)',),0,0)])+ears(0,'#FFFDF8',0,0,True)
    return o+tag(330,528,'NIHON FANS','#FFF36B',N,50)

GP.update(json.load(open('glyph3.json')))
K='#1B1440'
BB=_I.open('img/bunny_n.png').size
def hop(x,y,h): return f'<image href="img/bunny_n.png" x="{x-h*BB[0]/BB[1]/2}" y="{y}" width="{h*BB[0]/BB[1]}" height="{h}"/>'
def rl(c1,c2,tagc='#FFF',outer='#FFFFFF',uid='a',jp=True,en=True,ek=1.0,inn='#CBD3EE'):
    """c1=日本，c2=辶，米同兔耳=白"""
    df=f'<defs>{grad("q1"+uid,*c1)}{grad("q2"+uid,*c2[::-1])}</defs>'
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)] if jp else [];A=('go','mi2')
    E=((412+40*(1-ek),700-10*(1-ek),-30),(864-40*(1-ek),700-10*(1-ek),30));s=.385
    def ears(w,f,dx,dy,inner=False):
        o=f'<g transform="translate({745+dx},{382+dy}) rotate(-4) skewX(-8) scale({s},{s}) translate(-500,0)">'
        for ex,ey,rr in E: o+=f'<g transform="translate({ex},{-ey+84}) rotate({rr}) scale({1.95*ek},{2.25*ek})"><path d="{EAR}" fill="{f}" stroke="{f}" stroke-width="{w/s/(2.1*ek)}" stroke-linejoin="round"/>'+(f'<path d="M-12,14 C-22,-30 -17,-92 -3,-122 C11,-92 18,-36 12,14Z" fill="{inn}"/>' if inner else '')+'</g>'
        return o+'</g>'
    W=lambda p: word(L,p) if L else ''
    o=df+ears(80,outer,0,8)+W([(outer,80,outer,0,8)])+gly(745,382,385,[(A,outer,80,(outer,)*2,0,8)])
    o+=ears(54,K,0,13)+ears(54,K,0,0)+W([(K,54,K,0,13),(K,54,K,0,0),('none',0,[f'url(#q1{uid})']*2,0,0)])
    o+=gly(745,382,385,[(A,K,54,(K,K),0,13),(A,K,54,(K,K),0,0),(A,'none',0,(f'url(#q2{uid})','#FFFFFF'),0,0)])+ears(0,'#FFFFFF',0,0,True)
    return o+(f'<g transform="translate(345,536) rotate(-6) skewX(-10)"><text text-anchor="middle" {F} font-size="52" letter-spacing="5" fill="{tagc}" stroke="{K}" stroke-width="18" stroke-linejoin="round" paint-order="stroke">NIHON FANS</text></g>' if en else '')
Y=("#FFF07A","#FFC21A");R=("#FF6A5A","#E8203A");B=("#4FC3FF","#3D7BFF");O=("#FFE14A","#FF7A1F")
BU='<g transform="translate(745,262) scale(1.2,1.04)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'

BU='<g transform="translate(745,250) scale(1.25,1.12)">'+burst(0,0,268,192,11,'#FFE14A',8,'stroke="#1B1440" stroke-width="12"')+'</g>'
SC=[('1 藍橙字',dict(c1=B,c2=O,tagc='#FFF36B'),BU),('2 紅字',dict(c1=R,c2=R,tagc='#FFF36B'),BU),('3 黃字',dict(c1=Y,c2=Y),BU.replace('#FFE14A','#FF5A6A'))]
SK='<defs><linearGradient id="skb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6BE6FF"/><stop offset="1" stop-color="#2E9BFF"/></linearGradient></defs>'

PK='#FF9DBB'
BR=BU.replace('#FFE14A','#FF6F86')
def jpw(L,c,u,w=1.0):
    d=f'<defs>{grad("j"+u,*c)}</defs>';g=[f'url(#j{u})']*2
    return d+word(L,[('#FFF',78*w,'#FFF',0,8),(N,52*w,N,0,12),(N,52*w,N,0,0),('none',0,g,0,0)])
def mk(c2,u,ek=1.0): return rl(ek=ek,c1=c2,c2=c2,uid=u,jp=False,en=False,inn=PK)
def bst(f,x,y,k,n=13): return f'<g transform="translate({x},{y}) scale({k})">{burst(0,0,268,200,n,f,6,"stroke=%s#1B1440%s stroke-width=%s10%s"%((chr(34),)*4))}</g>'
BG='<rect width="500" height="500" fill="url(#skb)"/>'
def bgd(f): return SK+(BG if f=='sky' else f'<rect width="500" height="500" fill="{f}"/>')
def rB(c1,c2,f,u): return bgd(f)+'<g transform="translate(-208,194) scale(.585)">'+jpw([("日",648,16,262,-7,-8),("本",905,-4,268,-5,-8)],c1,u)+mk(c2,u)+'</g>'
def rC(c1,c2,f,u): return bgd(f)+'<g transform="translate(-326,80) scale(.76)">'+mk(c2,u)+'</g>'
def rnd(f,x,y,z,u): return f'<svg x="{x}" y="{y}" width="{z}" height="{z}" viewBox="0 0 500 500"><defs><clipPath id="cc{u}"><circle cx="250" cy="250" r="250"/></clipPath></defs><g clip-path="url(#cc{u})">{f}</g></svg>'

EK=.6
def LG(u,b=False): return rl(c1=B,c2=O,tagc="#FFF36B",inn=PK,ek=EK,uid=u)
def AVT(u,f='#FFE14A'): return bgd(f)+dt(500,500,34,3,12.5,'#FFC21A',.75)+'<g transform="translate(-340,72) scale(.79)">'+mk(O,u,EK)+'</g>'
def dt(w,h,p,r0,r1,c,op,x0=0,y0=0):
    n=int(h/(p*.87))+2
    return f'<g fill="{c}" opacity="{op}">'+''.join(f'<circle cx="{x0+x*p+(y%2)*p/2:.1f}" cy="{y0+y*p*.87:.1f}" r="{r0+(r1-r0)*y/n:.1f}"/>' for y in range(n) for x in range(int(w/p)+2))+'</g>'

P=("#FF9CC2","#FF4F8B");W_=("#FFFFFF","#DDF1FF")
def RR(c1,c2,u): return bgd('sky')+dt(500,500,34,3,12.5,'#FFF',.22)+'<g transform="translate(-198,190) scale(.57)">'+jpw([("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)],c1,u)+mk(c2,u,EK)+'</g>'
def paw(x,y,z,r): return f'<g transform="translate({x},{y}) rotate({r}) scale({z})"><ellipse cx="0" cy="16" rx="26" ry="21"/><ellipse cx="-31" cy="-10" rx="10" ry="13"/><ellipse cx="-11" cy="-26" rx="10" ry="14"/><ellipse cx="11" cy="-26" rx="10" ry="14"/><ellipse cx="31" cy="-10" rx="10" ry="13"/></g>'
def pw(w,h,p,z,op,x0=0,y0=0): return f'<g fill="#FFF" opacity="{op}">'+''.join(paw(x0+x*p+(y%2)*p/2,y0+y*p*.79+p*.2,z,(-25,-10,12,28)[(x*3+y*5)%4]) for x in range(int(w/p)+2) for y in range(int(h/(p*.79))+2))+'</g>'
C1,C2=("#FFF58A","#FFD21F"),("#FF8FBE","#FF3D86")
def LG(u,b=False): return rl(c1=C1,c2=C2,tagc="#FFF",inn=PK,ek=EK,uid=u)
def AVT(u): return bgd('sky')+pw(500,500,118,.62,.24,-10,-6)+'<g transform="translate(-198,190) scale(.57)">'+jpw([("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)],C1,u)+mk(C2,u,EK)+'</g>'
def slogan(x,y):
    a=[("一",0,0,138),("看",138,-12,138),("就",276,-24,138),("入",410,-36,138)]
    L=[(c,x+dx+69,y+dy,z,-5,-8) for c,dx,dy,z in a];k=.65
    return word(L,[('#FFF',48,'#FFF',0,4),(N,32,N,0,8),(N,28,N,0,0),('none',0,['url(#lem)']*4,0,0)])+f'<g transform="translate({x+669-745*k},{y-30-382*k}) scale({k})">{mk(C2,"sl",EK)}</g>'

Q=chr(34)
def lgo(x,y,w,u): return f'<svg x="{x}" y="{y}" width="{w}" height="{w*568/912:.0f}" viewBox="78 8 912 568">{LG(u)}</svg>'
def mi1(x,y,z,u): k=z/385; return f'<g transform="translate({x-745*k},{y-382*k}) scale({k})">{mk(C2,u,EK)}</g>'
def shade(w,h,a=.9,o=.25): return f'<defs><linearGradient id="shd" x1="0" y1="0" x2="0" y2="1"><stop offset="{o}" stop-color="{N}" stop-opacity="0"/><stop offset="1" stop-color="{N}" stop-opacity="{a}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#shd)"/>'
import random as _r
def cinema(w=1280,h=720):
    _r.seed(4);k=w/1280
    o='<defs><linearGradient id="cs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF3B0"/><stop offset=".5" stop-color="#FFB3D1"/><stop offset="1" stop-color="#8FD8FF"/></linearGradient><radialGradient id="cg" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#6A4BD8"/><stop offset="1" stop-color="#1A1038"/></radialGradient></defs>'
    o+=f'<g transform="scale({k})"><rect width="1280" height="720" fill="url(#cg)"/><path d="M170,60 H1110 L1060,400 H220Z" fill="url(#cs)"/><path d="M220,400 H1060 L1280,720 H0Z" fill="#FFD6EC" opacity=".18"/>'
    for r in range(4):
        y=430+r*80;z=34+r*13
        for i in range(int(1280/(z*2.3))+2):
            x=i*z*2.35+(r%2)*z+_r.randint(-5,5);c=['#3B2A78','#32246A','#2A1D5A','#20154A'][r]
            o+=f'<circle cx="{x}" cy="{y}" r="{z*.62}" fill="{c}"/><rect x="{x-z}" y="{y+z*.45}" width="{z*2}" height="{z*3}" rx="{z*.7}" fill="{c}"/>'
    return o+'</g>'
def dune(w=1280,h=720):
    return '<defs><linearGradient id="dn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A63D8"/><stop offset=".5" stop-color="#FF9E6B"/><stop offset="1" stop-color="#FFD27A"/></linearGradient></defs><rect width="1280" height="720" fill="url(#dn)"/><circle cx="840" cy="250" r="86" fill="#FFF1C2"/><path d="M0,400 C220,300 420,420 640,350 C880,270 1060,400 1280,330 V720 H0Z" fill="#E07B3C"/><path d="M0,500 C260,400 520,560 800,450 C1000,380 1140,470 1280,430 V720 H0Z" fill="#B9552B"/><g fill="#2A1430"><path d="M930,392 l14,-58 l14,58Z"/><circle cx="944" cy="326" r="11"/><path d="M990,386 l12,-50 l12,50Z"/><circle cx="1002" cy="329" r="9"/></g>'
def cover(n,bg,c,col,a,b,za,zb,hot,ya=462,yb=668):
    x=bg+shade(1280,720)+line(a,50,ya,za,'#FFF')+line(b,44,yb,zb,'url(#lem)',hot=hot,step=-.055)+chip(40,36,c,col,58)+lgo(962,18,300,n)
    page(n,1280,720,sv(1280,720,x+f'<rect x="7" y="7" width="1266" height="706" fill="none" stroke="{col}" stroke-width="14"/>'))
PKH='url(#pink)'

import sys
def setp(a,b):
    global C2,GR
    C2=(a,b)
    import re
    GR=re.sub(r'(<linearGradient id="pink".*?</linearGradient>)',lambda m:re.sub(r'#FF8AC2',a,re.sub(r'#FF3D7F',b,m.group(1))),GR0,flags=re.S)
GR0=GR
def line2(t,x,y,z,fill,hot,step,white):
    o=line(t,x,y,z,fill,hot=hot,step=step)
    if not white: return o
    L=[];F2=[];W2=[];cx=x
    for i,c in enumerate(t):
        k,f=hot.get(i,(1,fill));zz=z*k;adv=zz*(.62 if c.isascii() else .99);L.append((c,cx+adv/2,y+(cx-x)*step,zz,-4,-7));F2.append(f);cx+=adv
    return word(L,[('#FFF',56,'#FFF',0,4),(N,42,N,0,z*.055),(N,42,N,0,0),('#FFF',13,'#FFF',0,0),('none',0,F2,0,0)])
def cv(n,bg,c,col,a,b,za,zb,hot,white=False,ya=462,yb=668):
    x=bg+shade(1280,720)+line(a,50,ya,za,'#FFF')+line2(b,48,yb,zb,'url(#lem)',hot,-.055,white)+chip(40,36,c,col,58)+lgo(962,18,300,n)
    page(n,1280,720,sv(1280,720,x+f'<rect x="7" y="7" width="1266" height="706" fill="none" stroke="{col}" stroke-width="14"/>'))

YL='url(#ylw)'
GR0=GR0+'<defs>'+grad("ylw","#FFF45C","#FFC400")+'</defs>'
def line2(t,x,y,z,fill,hot,step,mode):
    if not mode: return line(t,x,y,z,fill,hot=hot,step=step)
    A=[];B_=[];cx=x
    for i,c in enumerate(t):
        k=hot.get(i,(1,0))[0];zz=z*k;adv=zz*(.62 if c.isascii() else .99)+(6 if i in hot else 0);(B_ if i in hot else A).append((c,cx+adv/2,y+(cx-x)*step,zz,-4,-7));cx+=adv
    d=z*.055
    o=word(A+B_,[('#FFF',60 if mode==1 else 66,'#FFF',0,4),(N,46 if mode==1 else 52,N,0,d),(N,46 if mode==1 else 52,N,0,0)])+word(A,[('none',0,YL,0,0)])
    if mode==1: return o+word(B_,[('#FFF',20,'#FFF',0,0),('none',0,PKH,0,0)])
    return o+word(B_,[('#FF0A6E',34,'#FF0A6E',0,0),('none',0,'#FFF',0,0)])
def rlx(KK,OW,KW,c1,c2,tagc='#FFF',outer='#FFFFFF',uid='a',jp=True,en=True,ek=1.0,inn='#CBD3EE'):
    """c1=日本，c2=辶，米同兔耳=白"""
    df=f'<defs>{grad("q1"+uid,*c1)}{grad("q2"+uid,*c2[::-1])}</defs>'
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)] if jp else [];A=('go','mi2')
    E=((412+40*(1-ek),700-10*(1-ek),-30),(864-40*(1-ek),700-10*(1-ek),30));s=.385
    def ears(w,f,dx,dy,inner=False):
        o=f'<g transform="translate({745+dx},{382+dy}) rotate(-4) skewX(-8) scale({s},{s}) translate(-500,0)">'
        for ex,ey,rr in E: o+=f'<g transform="translate({ex},{-ey+84}) rotate({rr}) scale({1.95*ek},{2.25*ek})"><path d="{EAR}" fill="{f}" stroke="{f}" stroke-width="{w/s/(2.1*ek)}" stroke-linejoin="round"/>'+(f'<path d="M-12,14 C-22,-30 -17,-92 -3,-122 C11,-92 18,-36 12,14Z" fill="{inn}"/>' if inner else '')+'</g>'
        return o+'</g>'
    W=lambda p: word(L,p) if L else ''
    o=df+ears(OW,outer,0,8)+W([(outer,OW,outer,0,8)])+gly(745,382,385,[(A,outer,OW,(outer,)*2,0,8)])
    o+=ears(KW,KK,0,13)+ears(KW,KK,0,0)+W([(KK,KW,KK,0,13),(KK,KW,KK,0,0),('none',0,[f'url(#q1{uid})']*2,0,0)])
    o+=gly(745,382,385,[(A,KK,KW,(KK,KK),0,13),(A,KK,KW,(KK,KK),0,0),(A,'none',0,(f'url(#q2{uid})','#FFFFFF'),0,0)])+ears(0,'#FFFFFF',0,0,True)
    return o+(f'<g transform="translate(345,536) rotate(-6) skewX(-10)"><text text-anchor="middle" {F} font-size="52" letter-spacing="5" fill="{tagc}" stroke="{KK}" stroke-width="18" stroke-linejoin="round" paint-order="stroke">NIHON FANS</text></g>' if en else '')
HP='#FF2090'
PB=("#FF6FBE","#FF1F8F")
def jl(KW,OW,d=10):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)]
    return '<defs>'+grad("jy","#FFF36A","#FFD51F")+'</defs>'+word(L,[('#FFF',OW,'#FFF',0,6),(N,KW,N,0,d),(N,KW,N,0,0),('none',0,['url(#jy)']*2,0,0)])
def tr(mode,u):
    vb='viewBox="92 4 886 490"'
    if mode==1: # 迷：白字桃紅框
        g=jl(54,82)+rlx(HP,86,60,c1=("#FFFFFF","#FFFFFF"),c2=("#FFFFFF","#FFFFFF"),uid=u,jp=False,en=False,inn='#FF7DBB',ek=EK)
        return f'<svg x="946" y="22" width="316" height="175" {vb}>{g}</svg>'
    if mode==2: # 白色貼紙
        L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)]
        g='<defs>'+grad("jy2","#FFE23A","#FFC400")+'</defs>'+word(L,[('#FFF',104,'#FFF',0,4)])+rlx(N,104,30,c1=PB,c2=PB,uid=u+'o',jp=False,en=False,inn=PK,ek=EK)
        g+=word(L,[(N,30,N,0,0),('none',0,['url(#jy2)']*2,0,0)])+rlx(N,0,30,c1=PB,c2=PB,uid=u,jp=False,en=False,inn='#FF9CC9',ek=EK)
        return f'<svg x="946" y="22" width="316" height="175" {vb}>{g}</svg>'
    g=jl(44,70)+rlx(N,70,44,c1=PB,c2=PB,uid=u,jp=False,en=False,inn='#FF9CC9',ek=EK) # 天藍角
    return f'<defs><linearGradient id="cb{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5FE6FF"/><stop offset="1" stop-color="#1FA8FF"/></linearGradient></defs><path d="M900,-10 H1290 V196 H944 Q918,196 914,170Z" fill="url(#cb{u})" stroke="#FFF" stroke-width="10"/><svg x="944" y="20" width="304" height="168" {vb}>{g}</svg>'
def chip2(x,y,t,c,z=60):
    w=z*len(t)+z*.9
    return f'<g transform="translate({x},{y}) rotate(-4) skewX(-10)"><rect width="{w}" height="{z*1.55}" rx="16" fill="{c}" stroke="#FFF" stroke-width="18"/><rect width="{w}" height="{z*1.55}" rx="16" fill="{c}"/><text x="{w/2}" y="{z*1.13}" text-anchor="middle" {F} font-size="{z}" fill="#FFF">{t}</text></g>'
def line3(t,x,y,z,hot,step):
    A=[];B_=[];cx=x
    for i,c in enumerate(t):
        k=hot.get(i,1);zz=z*k;adv=zz*(.62 if c.isascii() else .99)+(6 if i in hot else 0);(B_ if i in hot else A).append((c,cx+adv/2,y+(cx-x)*step,zz,-4,-7));cx+=adv
    d=z*.045
    return word(A,[('#FFF',56,'#FFF',0,4),(N,40,N,0,d),(N,40,N,0,0),('none',0,'url(#lem)',0,0)])+word(B_,[('#FFF',66,'#FFF',0,5),('#C40062',48,'#C40062',0,d),(HP,48,HP,0,0),('none',0,'#FFF',0,0)])
def cv3(n,bg,c,col,a,b,za,zb,hot,mode,ya=462,yb=664):
    x=bg+shade(1280,720,.72,.45)+f'<rect x="11" y="11" width="1258" height="698" fill="none" stroke="{col}" stroke-width="22"/><rect x="24" y="24" width="1232" height="672" fill="none" stroke="#FFF" stroke-width="5"/>'
    x+=line(a,56,ya,za,'#FFF')+line3(b,56,yb,zb,hot,-.055)+chip2(46,40,c,col)+tr(mode,n)
    page(n,1280,720,sv(1280,720,x))

LP=("#FFA6D3","#FF62B0");WW=("#FFFFFF","#F3F6FF")
def LM(mode,u,en=False):
    """1 淺粉＋白米  2 全白＋粉紅耳  3 淺粉＋白米＋幼白線"""
    KW,OW=(50,74)
    c=LP if mode in (1,3) else WW
    g=jl(KW,OW)+rlx(N,OW,KW,c1=c,c2=c,uid=u,jp=False,en=False,inn='#FF8CC6' if mode!=2 else '#FF5FAE',ek=EK)
    if mode==3:
        q=('go',);g+=gly(745,382,385,[(q,'#FFF',12,('#FFF',),0,0),(q,'none',0,(f'url(#q2{u})',),0,0)])
        g+=gly(745,382,385,[(('mi2',),'none',0,('#FFF',),0,0)])
    if en: g+=f'<g transform="translate(345,536) rotate(-6) skewX(-10)"><text text-anchor="middle" {F} font-size="52" letter-spacing="5" fill="#FFF" stroke="{N}" stroke-width="18" stroke-linejoin="round" paint-order="stroke">NIHON FANS</text></g>'
    return g
def tr(mode,u): return f'<svg x="968" y="30" width="282" height="156" viewBox="92 4 886 490">{LM(mode,u)}</svg>'
def rnd2(mode,x,y,z,u):
    a=bgd('sky')+pw(500,500,118,.62,.24,-10,-6)+'<g transform="translate(-198,190) scale(.57)">'+jpw([("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)],("#FFF36A","#FFD51F"),u)
    c=LP if mode in (1,3) else WW
    a+=rlx(N,80,54,c1=c,c2=c,uid=u+'m',jp=False,en=False,inn='#FF8CC6' if mode!=2 else '#FF5FAE',ek=EK)
    if mode==3: a+=gly(745,382,385,[(('go',),'#FFF',12,('#FFF',),0,0),(('go',),'none',0,(f'url(#q2{u}m)',),0,0),(('mi2',),'none',0,('#FFF',),0,0)])
    return rnd(a+'</g>',x,y,z,u)

EP='#FF5FAE'
def LG(u,b=False): return LM(2,u,True)
def mk(c2,u,ek=1.0): return rlx(N,80,54,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)
def AV2(u): return bgd('sky')+pw(500,500,118,.62,.24,-10,-6)+'<g transform="translate(-198,190) scale(.57)">'+jpw([("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)],("#FFF36A","#FFD51F"),u)+mk(None,u+'m')+'</g>'
AVT=AV2
def slogan(x,y):
    a=[("一",0,0,138),("看",138,-12,138),("就",276,-24,138),("入",410,-36,138)]
    L=[(c,x+dx+69,y+dy,z,-5,-8) for c,dx,dy,z in a];k=.65
    return word(L,[('#FFF',48,'#FFF',0,4),(N,32,N,0,8),(N,28,N,0,0),('none',0,['url(#lem)']*4,0,0)])+f'<g transform="translate({x+669-745*k},{y-30-382*k}) scale({k})">{mk(None,"sl")}</g>'
page('g_logo',2240,1454,f'<svg width="2240" height="1454" viewBox="-20 -80 1120 727">{LG("a")}</svg>')
page('g_text',2240,1454,f'<svg width="2240" height="1454" viewBox="-20 -80 1120 727">{LM(2,"a")}</svg>')
page('g_av',800,800,f'<svg width="800" height="800" viewBox="0 0 500 500">{AV2("a")}</svg>')
page('g_round',800,800,sv(800,800,rnd(AV2("a"),0,0,800,'a')))
page('g_banner',2560,1440,sv(2560,1440,f'<rect width="2560" height="1440" fill="url(#bgb)"/>{pw(2560,1440,190,1,.16)}<g transform="translate(478,522) scale(.69)">{LG("b")}</g><g transform="translate(1235,762) scale(.87)">{slogan(0,0)}</g>'+chips(1250,828,38,147)))
page('g_logobg',1920,1246,f'<svg width="1920" height="1246" viewBox="-27 -73 1120 727">{SK}<rect x="-40" y="-90" width="1160" height="760" fill="url(#skb)"/>{pw(1180,780,150,.8,.22,-40,-90)}{LG("d")}</svg>')
SAT='style="filter:saturate(1.35) brightness(1.12)"'
def stage():
    _r.seed(5);o='<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A2BFF"/><stop offset="1" stop-color="#FF5FB8"/></linearGradient></defs><rect width="1280" height="720" fill="url(#sg)"/>'
    for x0,a,c in ((160,200,'#FFF6A8'),(420,60,'#9AF2FF'),(860,-60,'#FFB3F0'),(1120,-220,'#FFF6A8')): o+=f'<path d="M{x0-10},-10 h20 L{x0+a+130},520 H{x0+a-130}Z" fill="{c}" opacity=".38"/>'
    for q in range(46): o+=f'<rect x="{_r.randint(0,1270)}" y="{_r.randint(330,640)}" width="9" height="64" rx="5" fill="{_r.choice(["#FFE14A","#7DF4FF","#FF9ADB","#FFF"])}" transform="rotate({_r.randint(-25,25)},{640},{600})"/>'
    return o
def city():
    _r.seed(9);o='<defs><linearGradient id="ct" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1C86"/><stop offset="1" stop-color="#B04BFF"/></linearGradient></defs><rect width="1280" height="720" fill="url(#ct)"/><circle cx="820" cy="180" r="80" fill="#FFF3B8"/>';x=0
    while x<1280:
        w=_r.randint(80,150);h=_r.randint(250,520);o+=f'<rect x="{x}" y="{720-h}" width="{w}" height="{h}" fill="#1B1152"/>'
        for a in range(14,w-20,30):
            for b in range(20,h-20,38):
                if _r.random()<.5: o+=f'<rect x="{x+a}" y="{720-h+b}" width="16" height="20" fill="#FFD95A"/>'
        x+=w+6
    return o
cin=cinema().replace('#1A1038','#3A1FA8').replace('#6A4BD8','#9A6BFF')

K0='#08060F'
def g3(i,a,b,c): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset=".12" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset=".95" stop-color="{c}"/></linearGradient>'
GD='<defs>'+g3('Y1','#FFF76B','#FFE600','#FFB800')+g3('R1','#FF5A4A','#FF1226','#E00018')+g3('W1','#FFFFFF','#FFFFFF','#E9EEFF')+g3('P1','#FF62B4','#FF1584','#EE0068')+g3('C1x','#9CFBFF','#22E3FF','#00B8F5')+'</defs>'
def put(t,x,y,z,cols,grow,step,W,K,sh,hot=()):
    """由左到右逐個字放大，似迎面衝過來"""
    L=[];C=[];cx=x;HL=[];HC=[];NL=[];NC=[]
    for i,c in enumerate(t):
        zz=z*(1+grow*i/max(1,len(t)-1));a=zz*(.6 if c.isascii() else .95)+(7 if i in hot else 0)
        L.append((c,cx+a/2,y+(cx-x)*step,zz,-5,-9));C.append(cols[i]);(HL if i in hot else NL).append(L[-1]);(HC if i in hot else NC).append(cols[i]);cx+=a
    return word(L,[('#FFF',W,'#FFF',0,sh*.6),('#FFF',W,'#FFF',0,0),(K0,K,K0,0,sh),(K0,K,K0,0,0)])+(word(NL,[('none',0,NC,0,0)]) if NL else '')+(word(HL,[('#FFF',17,'#FFF',0,0),('none',0,HC,0,0)]) if HL else '')
def hit(n,bg,c,col,a,b,hot,m,za,zb,ga=.0,gb=.16):
    A={1:'url(#W1)',2:'url(#W1)',3:'url(#Y1)'}[m];B={1:'url(#Y1)',2:'url(#Y1)',3:'url(#W1)'}[m];H={1:'url(#R1)',2:'url(#P1)',3:'url(#R1)'}[m]
    x=GD+bg+shade(1280,720,.6,.45)
    x+=put(a,54,636-zb,za,[A]*len(a),.06,-.075,50,36,8)+put(b,50,658,zb,[H if i in hot else B for i in range(len(b))],gb,-.075,64,46,12,hot)
    x+=f'<rect x="11" y="11" width="1258" height="698" fill="none" stroke="{col}" stroke-width="22"/><rect x="24" y="24" width="1232" height="672" fill="none" stroke="#FFF" stroke-width="4" opacity="0"/>'
    page(n,1280,720,sv(1280,720,x+chip2(48,42,c,col)+tr(2,n)))

MODE=1
def tr(_m,u):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)]
    d='<defs>'+g3('bl'+u,'#4FD0FF','#1499FF','#0070F5')+'</defs>';b=[f'url(#bl{u})']*2
    if MODE==1:   # 藍字白邊黑框，迷全白
        g=word(L,[('#FFF',88,'#FFF',0,4),(K0,64,K0,0,10),(K0,64,K0,0,0),('#FFF',24,'#FFF',0,0),('none',0,b,0,0)])+rlx(K0,88,64,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)
    elif MODE==2: # 白底貼紙，藍字
        W=("#1E9BFF","#0066F0")
        g=word(L,[(K0,104,K0,0,6),('#FFF',78,'#FFF',0,0)])+rlx('#FFFFFF',104,78,c1=W,c2=W,uid=u,jp=False,en=False,outer=K0,inn=EP,ek=EK).replace("'#FFFFFF'","x").replace('fill="#FFFFFF" stroke="#FFFFFF" stroke-width="0','fill="#1499FF" stroke="#1499FF" stroke-width="0')
        g+=gly(745,382,385,[(('mi2',),'none',0,('#1087FF',),0,0)])+word(L,[('none',0,b,0,0)])
    else:         # 白字，鮮藍粗框
        B='#0A84FF'
        g=word(L,[('#FFF',96,'#FFF',0,4),(B,70,B,0,0),('none',0,['#FFF']*2,0,0)])+rlx(B,96,70,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)
    g=d+g
    return f'<svg x="912" y="32" width="336" height="186" overflow="visible" viewBox="92 4 886 490">{g}</svg>'

def RL(bg,u,B='#0A84FF'):
    a=f'<defs><linearGradient id="rb{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient></defs><rect x="-10" y="-10" width="520" height="520" fill="url(#rb{u})"/><g opacity="{bg[2]}">'+pw(500,500,118,.62,.24*2.4,-10,-6)+'</g>'
    L=[("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)]
    a+='<g transform="translate(-165,194) scale(.525)">'+word(L,[('#FFF',96,'#FFF',0,0)])+'<g transform="translate(38,0)">'+rlx('#FFFFFF',96,70,c1=WW,c2=WW,uid=u+'z',jp=False,en=False,inn=EP,ek=EK)+'</g>'+word(L,[(B,66,B,0,0),('none',0,['#FFF']*2,0,0)])+'<g transform="translate(38,0)">'+rlx(B,0,66,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)+'</g>'
    return a+'</g>'

N=K0;MODE=3;B0='#0A84FF';YG=("#FFE94A","#FFCB05",.6)
def ML(u): return rlx(B0,96,70,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)
def LG(u,b=False,en=True):
    L=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)]
    g=word(L,[('#FFF',96,'#FFF',0,4),(B0,70,B0,0,0),('none',0,['#FFF']*2,0,0)])+ML(u)
    if en: g+=f'<g transform="translate(345,548) rotate(-6) skewX(-10)"><text text-anchor="middle" {F} font-size="52" letter-spacing="5" fill="none" stroke="#FFF" stroke-width="40" stroke-linejoin="round">NIHON FANS</text><text text-anchor="middle" {F} font-size="52" letter-spacing="5" fill="#FFF" stroke="{B0}" stroke-width="24" stroke-linejoin="round" paint-order="stroke">NIHON FANS</text></g>'
    return g
def lgo(x,y,w,u): return f'<svg x="{x}" y="{y}" width="{w}" height="{w*490/886:.0f}" viewBox="92 4 886 490" overflow="visible">{LG(u,en=False)}</svg>'
def slo(u):
    a=[("一",0,0,138),("看",138,-12,138),("就",276,-24,138),("入",410,-36,138)];k=.62
    L=[(c,dx+69,dy,z,-5,-8) for c,dx,dy,z in a]
    return word(L,[('#FFF',60,'#FFF',0,3),(B0,42,B0,0,0),('none',0,['#FFF']*4,0,0)])+f'<g transform="translate({669-745*k},{-30-382*k}) scale({k})">{ML(u)}</g>'
# ---- 片內 1920x1080
W,H_=1920,1080
def bar(p,col='#FF7A00'):
    o=''
    cuts=[0,.16,.38,.6,.82,1]
    for a,b in zip(cuts,cuts[1:]):
        x=a*W+4;w=(b-a)*W-8;o+=f'<rect x="{x}" y="1062" width="{w}" height="12" rx="6" fill="#FFF" opacity=".45"/>'
        if p>a: o+=f'<rect x="{x}" y="1062" width="{min(w,(p-a)*W-4)}" height="12" rx="6" fill="{col}"/>'
    x=p*W
    return o+f'<g transform="translate({x},1066) scale(.26)" stroke="{N}" stroke-width="16" stroke-linejoin="round"><g transform="rotate(-20)"><path d="{EAR}" fill="#FFF"/></g><g transform="rotate(20)"><path d="{EAR}" fill="#FFF"/></g><circle r="46" cy="10" fill="#FFF"/></g>'
def top(u,c='動漫',col='#FF7A00'): return chip2(50,44,c,col,54)+lgo(1640,28,250,u)
def sb(t,hot=''):
    a=t.replace(hot,f'<tspan fill="#FFE14A">{hot}</tspan>') if hot else t
    return f'<text x="960" y="990" text-anchor="middle" {F} font-size="76" fill="#FFF" stroke="{N}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">{a}</text>'
BL=f'<rect width="1920" height="1080" fill="url(#bgb)"/>'+pw(1920,1080,190,1,.16)
def lab(t,w): return f'<g transform="translate(52,166) rotate(-3)"><rect y="7" width="{w}" height="80" rx="14" fill="{N}"/><rect width="{w}" height="80" rx="14" fill="#FFF" stroke="{N}" stroke-width="6"/><text x="{w/2}" y="57" text-anchor="middle" {F} font-size="48" fill="{N}">{t}</text></g>'

YB=f'<defs><linearGradient id="ybg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFEC55"/><stop offset="1" stop-color="#FFC800"/></linearGradient></defs><rect width="2560" height="1440" fill="url(#ybg)"/><g opacity=".55">'+pw(2560,1440,190,1,.5)+'</g>'
w3=lambda t,h,c='url(#Y1)': [('url(#R1)' if i in h else c) for i in range(len(t))]
def big(t,x,y,z,h=(),c='url(#Y1)',g=.12,st=-.05): return put(t,x,y,z,w3(t,h,c),g,st,70,50,12,h)
CN=cin.replace('viewBox','viewBox')
C19=cinema(1920).replace('#1A1038','#3A1FA8').replace('#6A4BD8','#9A6BFF')

SKYB='#8FE3FF';PNK='#FF9CCB';CRM='#FFE98F';TX='#F3F8FF';PAN='#24346F';DEEP='#121938';MNT='#9CF0CF'
FRD="font-family=\"'jf-openhuninn-2.1'\""
def r_(t,x,y,z,f=TX,anc='start',fat=None,st=None,sw=0,ex=''):
    fat=z*.035 if fat is None else fat
    o=''
    if st: o+=f'<text x="{x}" y="{y}" text-anchor="{anc}" {FRD} font-size="{z}" fill="{st}" stroke="{st}" stroke-width="{sw+fat}" stroke-linejoin="round" {ex}>{t}</text>'
    return o+f'<text x="{x}" y="{y}" text-anchor="{anc}" {FRD} font-size="{z}" fill="{f}" stroke="{f}" stroke-width="{fat}" stroke-linejoin="round" {ex}>{t}</text>'
def star(x,y,k,f=CRM,o=.8): return f'<path transform="translate({x},{y}) scale({k})" d="M0,-10 C1.5,-2 2,-1.5 10,0 C2,1.5 1.5,2 0,10 C-1.5,2 -2,1.5 -10,0 C-2,-1.5 -1.5,-2 0,-10Z" fill="{f}" opacity="{o}"/>'
_r.seed(21)
ST=''.join(star(_r.randint(20,1900),_r.randint(20,1050),_r.uniform(.6,1.7),_r.choice([SKYB,CRM,PNK,'#FFF']),_r.uniform(.25,.6)) for _ in range(34))
BGD=f'<defs><radialGradient id="ng" cx=".5" cy=".3" r=".95"><stop offset="0" stop-color="#2A3B80"/><stop offset="1" stop-color="{DEEP}"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#ng)"/><g opacity=".5">{pw(1920,1080,240,1,.12)}</g>'+ST
def ear2(x,y,k,f='#FFF',b=SKYB,gap=62):
    """一對由框邊探出嘅兔耳"""
    o=''
    for sx,rr in ((-1,-13),(1,15)): o+=f'<g transform="translate({x+sx*gap*k},{y}) rotate({rr}) scale({k})"><path d="{EAR}" fill="{f}" stroke="{b}" stroke-width="13" stroke-linejoin="round"/><path d="M-12,14 C-22,-30 -17,-92 -3,-122 C11,-92 18,-36 12,14Z" fill="{PNK}"/></g>'
    return o
def panel(x,y,w,h,f=PAN,b=SKYB,r=44,sw=9): return f'<rect x="{x}" y="{y+12}" width="{w}" height="{h}" rx="{r}" fill="#0B1029" opacity=".55"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{b}" stroke-width="{sw}"/>'
def tagc(t='動漫',c='#FF9A4D'): return f'<rect x="56" y="44" width="150" height="70" rx="35" fill="{c}" stroke="#FFF" stroke-width="5"/>'+r_(t,131,94,42,'#FFF','middle')
def lgc(w=210): return lgo(1920-w-48,36,w,'q')
def subc(t,hot=''):
    a=t.replace(hot,f'<tspan fill="{CRM}" stroke="{CRM}">{hot}</tspan>') if hot else t
    b=f'<text x="960" y="1008" text-anchor="middle" {FRD} font-size="66" fill="{DEEP}" stroke="{DEEP}" stroke-width="20" stroke-linejoin="round">{t}</text>'
    return b+f'<text x="960" y="1008" text-anchor="middle" {FRD} font-size="66" fill="{TX}" stroke="{TX}" stroke-width="2.6" stroke-linejoin="round">{a}</text>'
def head(t,hot=''):
    a=t.replace(hot,f'<tspan fill="{CRM}" stroke="{CRM}">{hot}</tspan>') if hot else t
    return r_(a,960,168,88,TX,'middle')
def man(x,y,k,f): return f'<g transform="translate({x},{y}) scale({k})" fill="{f}"><circle cx="0" cy="-64" r="26"/><path d="M-36,30 C-40,-30 -22,-34 0,-34 C22,-34 40,-30 36,30 Q36,40 26,40 H-26 Q-36,40 -36,30Z"/></g>'
def popcorn(x,y,k):
    o=f'<g transform="translate({x},{y}) scale({k})">'
    for a,b,r in ((-62,-92,40),(-18,-122,46),(34,-118,44),(72,-86,38),(6,-84,44),(-36,-70,36),(44,-70,36)): o+=f'<circle cx="{a}" cy="{b}" r="{r}" fill="#FFF3C4" stroke="#F2CF74" stroke-width="5"/>'
    o+='<path d="M-104,-62 H104 L78,120 Q76,132 64,132 H-64 Q-76,132 -78,120Z" fill="#FFF"/>'
    for q in (-2,0,2): o+=f'<path d="M{q*42-20},-62 H{q*42+20} L{q*32+15},132 H{q*32-15}Z" fill="{PNK}"/>'
    return o+'<path d="M-112,-76 H112 V-52 H-112Z" fill="#FFF" stroke="#E9F5FF" stroke-width="2"/></g>'
def phone(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><rect x="-48" y="-84" width="96" height="168" rx="20" fill="#FFF"/><rect x="-37" y="-66" width="74" height="124" rx="8" fill="#7CCBF8"/><g fill="#FFF"><rect x="-27" y="-56" width="25" height="46" rx="5"/><rect x="3" y="-56" width="25" height="46" rx="5"/><rect x="-27" y="-2" width="25" height="46" rx="5"/><rect x="3" y="-2" width="25" height="46" rx="5"/></g><circle cy="71" r="6" fill="#7CCBF8"/></g>'
def tv(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><path d="M-30,-104 L0,-66 L34,-108" fill="none" stroke="#FFF" stroke-width="10" stroke-linecap="round"/><rect x="-92" y="-68" width="184" height="134" rx="30" fill="#FFF"/><rect x="-74" y="-50" width="120" height="98" rx="18" fill="{MNT}"/><path d="M-30,-22 L10,0 L-30,22Z" fill="#FFF"/><circle cx="69" cy="-26" r="10" fill="{PNK}"/><circle cx="69" cy="6" r="10" fill="{CRM}"/><path d="M-50,66 L-60,86 M50,66 L60,86" stroke="#FFF" stroke-width="12" stroke-linecap="round"/></g>'
def clap(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><rect x="-88" y="-34" width="176" height="116" rx="18" fill="#FFF"/><rect x="-72" y="-8" width="144" height="74" rx="10" fill="{PNK}"/><path d="M0,8 l6,13 14,1 -11,9 4,14 -13,-8 -13,8 4,-14 -11,-9 14,-1Z" fill="#FFF"/><g transform="rotate(-13,-88,-40)"><rect x="-88" y="-72" width="176" height="36" rx="9" fill="#FFF"/><path d="M-66,-72 h26 l-16,36 h-26Z M-14,-72 h26 l-16,36 h-26Z M38,-72 h26 l-16,36 h-26Z" fill="#7CCBF8"/></g></g>'
def bag(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><path d="M-34,-38 C-34,-92 34,-92 34,-38" fill="none" stroke="#FFF" stroke-width="12"/><path d="M-72,-44 H72 L82,70 Q83,84 69,84 H-69 Q-83,84 -82,70Z" fill="#FFF"/><path d="M0,46 C-46,18 -34,-18 -12,-12 C-4,-10 0,-2 0,2 C0,-2 4,-10 12,-12 C34,-18 46,18 0,46Z" fill="{PNK}"/></g>'
def book(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><rect x="-78" y="-84" width="156" height="168" rx="16" fill="#FFF"/><g fill="#7CCBF8"><rect x="-62" y="-68" width="58" height="64" rx="8"/><rect x="6" y="6" width="56" height="62" rx="8"/></g><rect x="6" y="-68" width="56" height="64" rx="8" fill="{CRM}"/><rect x="-62" y="6" width="58" height="62" rx="8" fill="{PNK}"/></g>'
def case(x,y,k): return f'<g transform="translate({x},{y}) scale({k})"><path d="M-34,-50 V-72 Q-34,-84 -22,-84 H22 Q34,-84 34,-72 V-50" fill="none" stroke="#FFF" stroke-width="12"/><rect x="-96" y="-52" width="192" height="134" rx="24" fill="#FFF"/><path d="M-96,4 Q0,44 96,4" fill="none" stroke="{CRM}" stroke-width="12"/><rect x="-17" y="10" width="34" height="32" rx="9" fill="#FF9A4D"/></g>'

def mkbg(a,b): return f'<defs><linearGradient id="mb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#mb)"/><g opacity=".8">{pw(1920,1080,240,1,.13)}</g>'
DEEP='#1B2654'
def head(t,hot=''):
    a=t.replace(hot,f'<tspan fill="#FFE36B" stroke="#FFE36B">{hot}</tspan>') if hot else t
    return f'<text x="960" y="168" text-anchor="middle" {FRD} font-size="88" fill="{DEEP}" stroke="{DEEP}" stroke-width="24" stroke-linejoin="round">{t}</text>'+r_(a,960,168,88,'#FFF','middle')
def tagc(t='動漫',c='#FF8A3D'): return f'<rect x="56" y="44" width="150" height="70" rx="35" fill="{c}" stroke="#FFF" stroke-width="6"/>'+r_(t,131,94,42,'#FFF','middle')
def lgc(w=210): return f'<svg x="1716" y="22" width="172" height="172" viewBox="0 0 500 500"><defs><clipPath id="cq"><circle cx="250" cy="250" r="250"/></clipPath></defs><g clip-path="url(#cq)">{RL(YG,"q")}</g><circle cx="250" cy="250" r="241" fill="none" stroke="#FFF" stroke-width="18"/></svg>'
def panel(x,y,w,h,f='#EAF4FB',b='#FFF',r=44,sw=9): return f'<rect x="{x}" y="{y+12}" width="{w}" height="{h}" rx="{r}" fill="#1B2654" opacity=".22"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{b}" stroke-width="{sw}"/>'
def ear2(x,y,k,f='#FFF',b='#5C8FC4',gap=62):
    o=''
    for sx,rr in ((-1,-13),(1,15)): o+=f'<g transform="translate({x+sx*gap*k},{y}) rotate({rr}) scale({k})"><path d="{EAR}" fill="{f}" stroke="{b}" stroke-width="13" stroke-linejoin="round"/><path d="M-12,14 C-22,-30 -17,-92 -3,-122 C11,-92 18,-36 12,14Z" fill="{PNK}"/></g>'
    return o

CH='#17181D';T2='#272932';DT='#1B1D26';SK_='#BFE4FF';PK_='#FFC1DA';CR_='#FFE8A3';GY='#9A9EAD'
BGD=f'<rect width="1920" height="1080" fill="{CH}"/>'
NS="font-family=\"'Noto Sans TC'\""
def n_(t,x,y,z,f='#FFF',anc='start',w=700,ex=''): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {NS} font-weight="{w}" font-size="{z}" fill="{f}" {ex}>{t}</text>'
def ear3(x,y,k,f,gap=46):
    """細兔耳：同卡同色，似張卡自己生出嚟"""
    o=''
    for sx,rr in ((-1,-12),(1,14)): o+=f'<g transform="translate({x+sx*gap*k},{y+6}) rotate({rr}) scale({k})"><path d="{EAR}" fill="{f}"/><path d="M-10,10 C-18,-30 -14,-84 -3,-112 C9,-84 15,-34 10,10Z" fill="#FF8DB8" opacity=".75"/></g>'
    return o
def tile(x,y,w,h,f,r=40): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def av(z=104,x=1756,y=44): return f'<svg x="{x}" y="{y}" width="{z}" height="{z}" viewBox="0 0 500 500"><defs><clipPath id="cq"><circle cx="250" cy="250" r="250"/></clipPath></defs><g clip-path="url(#cq)">{RL(YG,"q")}</g></svg>'
def cat_(t='動漫',c='#FF9A5A'): return f'<circle cx="112" cy="94" r="11" fill="{c}"/>'+n_(t,138,108,40)
def cap(t,hot='',sh=False):
    a=t.replace(hot,f'<tspan fill="#8FD6FF">{hot}</tspan>') if hot else t
    return n_(a,960,996,62,'#FFF','middle',700,'style="paint-order:stroke;filter:drop-shadow(0 2px 8px rgba(0,0,0,.75))"' if sh else '')
def hd(t): return r_(t,100,262,92,'#FFF')
def dk(i): return i.replace('"#FFF"',f'"{DT}"').replace('#FFF3C4','#FFF3C4')

def lg(i,a,b,x2=0,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def rg(i,c,o): return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
DF='<defs>'+lg('base','#20222F','#0F1016')+rg('gb','#4D8DFF',.42)+rg('gp','#FF5FA6',.34)+rg('gy','#FFC83D',.2)\
 +lg('tS','#D9F0FF','#8CC8FF',1,1)+lg('tP','#FFE0EC','#FF97C0',1,1)+lg('tC','#FFF4CF','#FFCF5E',1,1)+lg('tG','#3A3E50','#262935',1,1)\
 +lg('bG','#4A4F64','#6A718C',1,0)+lg('bP','#FF7DB2','#FFC4DC',1,0)+lg('bar','#FFD93B','#FF7DB2')+lg('tx','#FFFFFF','#C9DBFF')+lg('tn','#23263A','#3B2A55',1,0)+lg('ln','#8CC8FF','#FF97C0',1,0)\
 +'<filter id="sh" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="22" stdDeviation="26" flood-color="#000" flood-opacity=".5"/></filter>'\
 +''.join(f'<filter id="{i}" x="-40%" y="-60%" width="180%" height="240%"><feDropShadow dx="0" dy="16" stdDeviation="38" flood-color="{c}" flood-opacity=".5"/></filter>' for i,c in (('fS','#4D9DFF'),('fP','#FF5FA6'),('fC','#FFB82E')))\
 +'<filter id="ts" x="-10%" y="-40%" width="120%" height="200%"><feDropShadow dx="0" dy="3" stdDeviation="7" flood-color="#000" flood-opacity=".85"/></filter></defs>'
def bgx(a=(260,900),b=(1700,180),c=None):
    o=DF+'<rect width="1920" height="1080" fill="url(#base)"/>'+f'<circle cx="{a[0]}" cy="{a[1]}" r="860" fill="url(#gb)"/><circle cx="{b[0]}" cy="{b[1]}" r="780" fill="url(#gp)"/>'
    return o+(f'<circle cx="{c[0]}" cy="{c[1]}" r="620" fill="url(#gy)"/>' if c else '')
def top(ch='',t='吉伊卡哇電影　狂收195億'):
    o=f'<g filter="url(#ts)"><rect x="96" y="56" width="10" height="{104 if ch else 60}" rx="5" fill="url(#bar)"/>'+n_(t,130,106,54,'#FFF','start',900)
    return o+(n_(ch,131,158,38,'#C5CBDD','start',500) if ch else '')+'</g>'+f'<g filter="url(#ts)">{av(118,1706,48)}</g>'
def tl(x,y,w,h,f,fl,r=34): return f'<g filter="url(#{fl})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#{f})"/></g><rect x="{x+1.5}" y="{y+1.5}" width="{w-3}" height="{h-3}" rx="{r-1}" fill="none" stroke="#FFF" stroke-opacity="{.5 if f!="tG" else .12}" stroke-width="3"/>'
def hh(t,y=318): return r_(t,96,y,66,'#F4F7FF',fat=3)
def cp(t,hot=''):
    a=t.replace(hot,f'<tspan fill="#FFDF6B">{hot}</tspan>') if hot else t
    return '<g filter="url(#ts)">'+n_(a,960,994,60,'#FFF','middle',700)+'</g>'

YE='#FFD400';TT='抱玩偶小猴　紅遍全球'
BK="font-family=\"'Noto Sans TC'\" font-weight=\"900\""
D2='<defs><filter id="bl" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="40"/><feColorMatrix type="saturate" values="1.5"/></filter><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1020" stop-opacity=".66"/><stop offset=".5" stop-color="#0E1020" stop-opacity=".38"/><stop offset="1" stop-color="#0E1020" stop-opacity=".74"/></linearGradient><linearGradient id="lf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0E1020" stop-opacity=".9"/><stop offset=".62" stop-color="#0E1020" stop-opacity=".1"/><stop offset="1" stop-color="#0E1020" stop-opacity="0"/></linearGradient></defs>'
def bk(n): return DF+D2+f'<g filter="url(#bl)">{img(n,-60,-60,2040,1200)}</g><rect width="1920" height="1080" fill="url(#dk)"/>'
def tp(t=TT): return f'<g filter="url(#ts)"><rect x="90" y="46" width="12" height="62" rx="6" fill="{YE}"/>'+n_(t,124,97,56,'#FFF','start',900)+f'</g><g filter="url(#ts)">{av(112,1718,24)}</g>'
PN=[0]
def ph(n,x,y,w,h,cr='',pos='xMidYMid'):
    PN[0]+=1;i=f'p{PN[0]}'
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26"/></clipPath></defs><g filter="url(#sh)"><rect x="{x-7}" y="{y-7}" width="{w+14}" height="{h+14}" rx="33" fill="#FFF"/></g><g clip-path="url(#{i})">{img(n,x,y,w,h,pos)}</g>'+(n_(cr,x+w-20,y+h-18,26,'#FFF','end',500,'filter="url(#ts)"') if cr else '')
def big(t,x,y,z,f='#FFF',anc='start'): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="{f}" stroke="#14162A" stroke-width="{z*.13:.0f}" stroke-linejoin="round" style="paint-order:stroke">{t}</text>'
def ver(t,x,y,z,f='#FFF',st=1.06): return ''.join(big(c,x,y+i*z*st+z*.88,z,f,'middle') for i,c in enumerate(t))
def sub(t,hot=''):
    a=t.replace(hot,f'<tspan fill="{YE}">{hot}</tspan>') if hot else t
    return f'<text x="960" y="1030" text-anchor="middle" {NS} font-weight="900" font-size="62" fill="#FFF" stroke="#14162A" stroke-width="11" stroke-linejoin="round" style="paint-order:stroke">{a}</text>'

IK='#14162A'
def st_(n,x,y,w,r=0):
    W,H={'2':(858,820),'14':(1002,551),'9':(1278,805),'3':(834,960)}[n];h=w*H/W
    return f'<g filter="url(#sh)"><image href="img/st{n}.png" x="{x}" y="{y}" width="{w}" height="{h:.0f}" transform="rotate({r} {x+w/2} {y+h/2})"/></g>'
def bubble(x,y,w,h,lines,z,tx,ty,bx=.5):
    """漫畫對白框：心聲"""
    cx=x+w*bx
    t=f'<g filter="url(#sh)"><path d="M{cx-34},{y+h*.42} L{tx},{ty} L{cx+50},{y+h-20}Z" fill="#FFF" stroke="{IK}" stroke-width="9" stroke-linejoin="round"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h/2,80)}" fill="#FFF" stroke="{IK}" stroke-width="9"/><path d="M{cx-34},{y+h*.42} L{tx},{ty} L{cx+50},{y+h-20}Z" fill="#FFF" transform="translate({(cx-tx)*.12},{(y+h*.7-ty)*.12}) translate({tx},{ty}) scale(.86) translate({-tx},{-ty})"/></g>'
    n=len(lines);y0=y+h/2-(n-1)*z*.6+z*.36
    return t+''.join(f'<text x="{x+w/2}" y="{y0+i*z*1.2}" text-anchor="middle" {FRD} font-size="{z}" fill="{IK}" stroke="{IK}" stroke-width="{z*.04}">{l}</text>' for i,l in enumerate(lines))
def rot(b,r,x,y): return f'<g transform="rotate({r} {x} {y})">{b}</g>'
def nm(t,x,y,f=YE,z=48,r=-4):
    w=len(t)*z+48
    return rot(f'<rect x="{x}" y="{y}" width="{w}" height="{z*1.55}" rx="14" fill="{f}" stroke="{IK}" stroke-width="6"/><text x="{x+w/2}" y="{y+z*1.13}" text-anchor="middle" {BK} font-size="{z}" fill="{IK}">{t}</text>',r,x,y)
def flat(a,b): return DF+D2+f'<defs><radialGradient id="fl" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#fl)"/>'
def swe(x,y,k): return f'<path transform="translate({x},{y}) scale({k})" d="M0,-40 C20,-8 28,8 28,24 A28,28 0 0 1 -28,24 C-28,8 -20,-8 0,-40Z" fill="#8FD6FF" stroke="{IK}" stroke-width="7"/>'

def sc(n,b=0):
    """場景背景＋上下壓暗，標題字幕先睇得清"""
    f=f'<defs><filter id="sb{b}" x="-3%" y="-3%" width="106%" height="106%"><feGaussianBlur stdDeviation="{b}"/></filter></defs>' if b else ''
    g='<defs><linearGradient id="tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1230" stop-opacity=".72"/><stop offset=".17" stop-color="#0E1230" stop-opacity="0"/><stop offset=".76" stop-color="#0E1230" stop-opacity="0"/><stop offset="1" stop-color="#0E1230" stop-opacity=".8"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#tb)"/>'
    return DF+D2+f+f'<g {f"filter=%surl(#sb{b})%s"%(chr(34),chr(34)) if b else ""}>{img(n,-16,-9,1952,1098)}</g>'+g
def shd(x,y,w,h=34): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#1A1430" opacity=".42" filter="url(#sb3)"/>'
S3='<defs><filter id="sb3" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="14"/></filter></defs>'

U='https://realsound.jp/wp-content/uploads/2026/03/20260302-milk-99.jpeg'
def base():
    """固定背景：品牌藍，有光、有層次，淡腳印；任何題材都啱"""
    o=DF+D2+'<defs><linearGradient id="b0" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1C49B8"/><stop offset=".5" stop-color="#2F7DE6"/><stop offset="1" stop-color="#173A9C"/></linearGradient><radialGradient id="b1"><stop offset="0" stop-color="#9BE0FF" stop-opacity=".75"/><stop offset="1" stop-color="#9BE0FF" stop-opacity="0"/></radialGradient><linearGradient id="b2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1B52" stop-opacity=".55"/><stop offset=".2" stop-color="#0E1B52" stop-opacity="0"/><stop offset=".78" stop-color="#0E1B52" stop-opacity="0"/><stop offset="1" stop-color="#0E1B52" stop-opacity=".75"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#b0)"/>'
    o+='<circle cx="960" cy="520" r="900" fill="url(#b1)"/>'
    o+='<path d="M-100,820 C300,640 620,1000 1060,820 S1700,640 2020,800 V1080 H-100Z" fill="#123080" opacity=".35"/><path d="M-100,910 C340,760 700,1040 1120,900 S1720,780 2020,900 V1080 H-100Z" fill="#0E2668" opacity=".45"/>'
    return o+pw(1920,1080,190,.8,.10,-10,20)+'<rect width="1920" height="1080" fill="url(#b2)"/>'
def phu(u,x,y,w,h,cr): return ph('X',x,y,w,h,cr).replace('img/X',u)

import random
def P(f,x,y,w,h,cr,pos='xMidYMid'): return ph('X',x,y,w,h,cr,pos).replace('img/X','five/'+f)
def G3(i,a,b,c): return f'<linearGradient id="{i}" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
R='<rect width="1920" height="1080" fill="url(#{})"/>'
SH='<defs><linearGradient id="shd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B0E24" stop-opacity=".62"/><stop offset=".17" stop-color="#0B0E24" stop-opacity="0"/><stop offset=".8" stop-color="#0B0E24" stop-opacity="0"/><stop offset="1" stop-color="#0B0E24" stop-opacity=".72"/></linearGradient><filter id="sf"><feGaussianBlur stdDeviation="16"/></filter><filter id="s4"><feGaussianBlur stdDeviation="5"/></filter></defs>'+R.format('shd')
def bg(g,x): return DF+D2+'<defs>'+g+'<filter id="sf0"><feGaussianBlur stdDeviation="16"/></filter><filter id="s40"><feGaussianBlur stdDeviation="5"/></filter></defs>'+R.format('g0')+x+SH
def txt(t,x,y,z,f,a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" {BK} font-size="{z}" fill="{f}">{t}</text>'
def edit(x,y,t,z=46):
    """小編吐槽：一定標明係小編講"""
    w=len(t)*z+60
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{z*1.9}" rx="{z*.95}" fill="#FFF" stroke="{IK}" stroke-width="7"/></g>'+txt(t,x+w/2,y+z*1.3,z,IK)+nm('小編',x+18,y-46,YE,32,-5)
random.seed(4)
# 1 偶像：舞台燈＋應援燈海
beam=''.join(f'<polygon points="{x},-40 {x+60},-40 {x2+260},1080 {x2-160},1080" fill="{c}" opacity=".26" filter="url(#sf0)"/>' for x,x2,c in ((180,620,'#FF7AD0'),(620,80,'#8C7BFF'),(1240,1800,'#62D3FF'),(1680,1240,'#FF7AD0')))
pen=''.join(f'<g transform="translate({random.randint(0,1920)},{random.randint(930,1080)}) rotate({random.randint(-22,22)})"><rect x="-6" y="-44" width="12" height="58" rx="6" fill="{random.choice(["#FF6FC4","#6FE0FF","#FFE45C","#B48CFF","#FFF"])}" opacity=".75" filter="url(#s40)"/></g>' for _ in range(90))
def rk(x,y,n,t,f): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="500" height="92" rx="20" fill="#FFF"/><rect x="{x}" y="{y}" width="112" height="92" rx="20" fill="{f}"/></g>'+txt(n,x+56,y+64,54,IK)+txt(t,x+306,y+60,42,IK)
a1=bg(G3('g0','#E0418F','#8A2A8E','#16204F'),beam+pen)+tp('M!LK 憑甚麼爆紅？')+P('milk.jpg',400,150,1120,690,'','xMidYMax')+n_('圖片：Real Sound',1500,192,26,'#FFF','end',500,'filter="url(#ts)"')+ver('年度歌曲',222,190,150,'#FFF')+ver('冠亞全包',1698,190,150,YE)+rk(440,800,'冠','好きすぎて滅！','#FFD84A')+rk(980,800,'亞','爆裂愛してる','#CFD8EA')+sub('日本 YouTube 年度歌曲，頭兩位都是他們。','頭兩位')
# 2 影視：戲院
seat=''.join(f'<path d="M{x},1080 v-70 q0,-44 48,-44 h54 q48,0 48,44 v70Z" fill="#12060A" opacity=".75"/>' for x in range(-40,1920,168))
curt=''.join(f'<rect x="{x}" y="0" width="34" height="1080" fill="#000" opacity="{.05+.16*((i%3)/2)}"/>' for i,x in enumerate(range(0,1920,48)))
def bar(x,h,v,t,f): return f'<rect x="{x}" y="{780-h}" width="170" height="{h}" rx="14" fill="{f}" filter="url(#sh)"/>'+big(v,x+85,780-h-22,64,f,'middle')+txt(t,x+85,842,42,'#FFF')
a2=bg(G3('g0','#5A0E1C','#8E1A2B','#2A060E'),curt+'<ellipse cx="960" cy="420" rx="820" ry="430" fill="#FFB36B" opacity=".24" filter="url(#sf0)"/>'+seat)+tp('VIVANT 有多瘋狂？')+P('v1.jpg',90,170,1090,700,'©2026 VIVANT 25 F.P.')+big('首三日票房',1550,252,84,'#FFF','middle')+bar(1330,400,'58億','VIVANT',YE)+bar(1600,381,'55.2億','鬼滅之刃','#E9EDF6')+txt('單位：日圓',1550,905,34,'#FFE3C9')+sub('上映三日收58億日圓，打破鬼滅之刃的紀錄。','打破')
# 3 動漫：藍天草地
cl=lambda x,y,k,o=.95: f'<g transform="translate({x},{y}) scale({k})" fill="#FFF" opacity="{o}"><circle r="60"/><circle cx="70" cy="-26" r="78"/><circle cx="156" cy="0" r="62"/><rect x="-60" y="0" width="278" height="62" rx="31"/></g>'
hill='<path d="M-40,860 C360,690 720,900 1100,800 S1760,700 1960,800 V1080 H-40Z" fill="#8EDB72"/><path d="M-40,960 C400,820 820,1000 1220,900 S1800,860 1960,920 V1080 H-40Z" fill="#5FBE5B"/>'
a3=bg(G3('g0','#3FA9F5','#8FD8FF','#D9F5FF'),cl(60,330,1.1)+cl(1570,250,1.2)+cl(1480,640,.8,.7)+cl(40,660,.7,.7)+hill)+tp('吉伊卡哇 為何全日本着迷？')+P('chii1.jpg',330,160,1260,690,'©ナガノ / 2026「映画ちいかわ」製作委員會'.replace('會','会'))+ver('可愛到',176,240,150,'#FFF')+ver('犯規了',1744,240,150,YE)+edit(1090,180,'錢包先投降了')+sub('電影版累計收入，已突破193億日圓。','193億日圓')
# 4 潮流：雜誌風
dot=''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#FFF" opacity=".34"/>' for x in range(20,1920,64) for y in range(20,1080,64))
blob='<circle cx="250" cy="880" r="360" fill="#FFE27A" opacity=".75"/><circle cx="1720" cy="250" r="380" fill="#FF9EC4" opacity=".7"/><circle cx="1500" cy="960" r="260" fill="#9BE8DA" opacity=".8"/>'
price=f'<g transform="rotate(7 1600 620)" filter="url(#sh)"><path d="M1370,620 L1450,520 H1830 q22,0 22,22 V698 q0,22 -22,22 H1450Z" fill="#FFF" stroke="{IK}" stroke-width="7"/><circle cx="1446" cy="620" r="16" fill="{IK}"/></g><g transform="rotate(7 1600 620)">'+txt('一粒',1540,600,48,IK)+txt('700日圓',1650,684,76,'#E5264B')+'</g>'
a4=bg(G3('g0','#39C5B4','#7BDCCB','#35B5B0'),blob+dot)+tp('日本少女今年吃甚麼？')+P('mochi2.webp',470,155,860,710,'圖片：とろり天使のわらびもち')+ver('杜拜',236,210,170,'#FFF')+ver('麻糬',236,560,170,YE)+f'<g filter="url(#sh)"><circle cx="1570" cy="330" r="140" fill="{YE}" stroke="{IK}" stroke-width="8"/></g>'+txt('美食榜',1570,300,56,IK)+txt('第1位',1570,386,82,'#E5264B')+price+sub('外層巧克力，裏面是開心果，這家店賣700日圓。','700日圓')
# 5 怪事：神秘綜藝感
q=''.join(f'<text x="{x}" y="{y}" {BK} font-size="{z}" fill="#FFF" opacity=".13" transform="rotate({r} {x} {y})">？</text>' for x,y,z,r in ((20,420,260,-16),(60,900,300,12),(1560,360,280,14),(1600,930,320,-12),(860,1000,240,8),(1000,190,200,-9)))
wav=''.join(f'<path d="M-40,{y} q120,-70 240,0 t240,0 t240,0 t240,0 t240,0 t240,0 t240,0 t240,0 t240,0" fill="none" stroke="#B6FF5C" stroke-width="26" opacity=".13"/>' for y in range(60,1120,120))
a5=bg(G3('g0','#3B1C8C','#6B2FC9','#241063'),wav+q)+tp('這間房，你敢住嗎？')+rot(P('room.jpg',330,165,1060,690,'圖片：J-CASTニュース'.replace('J-CASTニュース','Jタウンネット')),-1.5,860,510)+ver('全是土偶',1640,180,160,YE)+edit(110,700,'燈還是別關了')+nm('枕頭正上方',560,200,'#FFF',50,-4)+sub('牆和天花畫滿土偶，住一晚每人一萬八千日圓。','畫滿土偶')

def card(x,y,w,h,a,b,f='#E5264B'): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#FFF" stroke="{IK}" stroke-width="7"/><path d="M{x},{y+70} V{y+26} q0,-26 26,-26 H{x+w-26} q26,0 26,26 V{y+70}Z" fill="{YE}" stroke="{IK}" stroke-width="7"/></g>'+txt(a,x+w/2,y+51,42,IK)+txt(b,x+w/2,y+70+(h-70)/2+26,72,f)
k=bg(G3('g0','#3FA9F5','#8FD8FF','#D9F5FF'),cl(60,330,1.1)+cl(1570,250,1.2)+cl(40,660,.7,.7)+hill)+tp('寶可夢30週年 紀念抽獎再開賣')+P('pk_1725972.webp',500,152,740,740,'')+ver('比卡超',200,170,150,YE)+card(1330,190,480,190,'再開賣','12月14日起',IK)+card(1330,425,480,190,'每次','750日圓')+card(1330,660,480,190,'最後賞','比卡超公仔',IK)+edit(96,740,'錢包危險了')+sub('抽走最後一張，就可以帶走這隻比卡超。','比卡超')
page('n1',1920,1080,sv(1920,1080,k))
