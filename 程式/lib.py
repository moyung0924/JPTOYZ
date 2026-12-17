from lg3 import *
from PIL import Image as PI
T=TH['ck'];CUR[0]=T;tv.logoD=lambda x,y,r=66:A(0,0)
def st(f,cx,by,h,r=0):
    a,b=PI.open('five/'+f).size;w=h*a/b
    return f'<image href="five/{f}" x="{cx-w/2:.0f}" y="{by-h}" width="{w:.0f}" height="{h}" transform="rotate({r} {cx} {by-h/2})" filter="url(#dp)"/>'
def pan(x,y,w,h,r=30,chk=True): return f'<g filter="url(#dp)"><rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="{r+6}" fill="{T["ink"]}"/></g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#gold)"/><rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="{r-8}" fill="url(#cd)"/>'+(f'<rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="{r-8}" fill="url(#chk)"/>' if chk else '')
def tag(x,y,t,z=44,f='h1'): # 左上角定位
    w=sum(1 if ord(c)>255 else .62 for c in t)*z+52;h=z*1.5
    return f'<g filter="url(#dp)"><rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="{T["ink"]}"/><rect x="{x+5}" y="{y+5}" width="{w-10:.0f}" height="{h-10}" rx="{h/2-5}" fill="url(#{f})"/><rect x="{x+18}" y="{y+9}" width="{w-36:.0f}" height="{h*.3:.0f}" rx="{h*.15:.0f}" fill="#FFF" opacity=".35"/></g><text x="{x+w/2:.0f}" y="{y+h*.5+z*.36:.0f}" text-anchor="middle" {BK} font-size="{z}" fill="#FFF" stroke="{T["ink"]}" stroke-width="7" stroke-linejoin="round" style="paint-order:stroke">{t}</text>'
def tagc(cx,y,t,z=44,f='h1'): w=sum(1 if ord(c)>255 else .62 for c in t)*z+52;return tag(cx-w/2,y,t,z,f)
PC=[0]
def pic(f,x,y,w,h,r=26,fr=True):
    PC[0]+=1;i=f'q{PC[0]}'
    return (f'<g filter="url(#dp)"><rect x="{x-18}" y="{y-18}" width="{w+36}" height="{h+36}" rx="{r+18}" fill="{T["ink"]}"/></g><rect x="{x-13}" y="{y-13}" width="{w+26}" height="{h+26}" rx="{r+13}" fill="url(#gold)"/>' if fr else '')+f'<rect x="{x-5}" y="{y-5}" width="{w+10}" height="{h+10}" rx="{r+5}" fill="#FFF"/><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><g clip-path="url(#{i})"><image href="five/{f}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/></g>'
def go(n,ti,b,su,hot): page(n,1920,1080,sv(1920,1080,DF+D2+defs(T)+back(T)+b+(subt(su,hot,T) if su else '')+title(ti,T)))
GB='<linearGradient id="bu1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB84D"/><stop offset="1" stop-color="#E06A00"/></linearGradient>'
T0='寶可夢30週年'
_sub=tv.subt
def subt(s,h,T): return _sub(s,h,T).replace('y="1034"','y="1000"')  # 字幕底邊離畫面底約70px，避開播放進度條
tv.subt=subt
# 底部雲層升高，配合升高咗嘅字幕
import inspect
_s=inspect.getsource(tv.back);assert 'wave(905,' in _s and 'wave(950,' in _s
exec(_s.replace('wave(905,','wave(874,').replace('wave(950,','wave(918,'),vars(tv));back=tv.back
def say(x,y,t,T,z=60,d='u',r=-3): # 觀眾心聲：純白底，深邊外再加白邊；d=尾巴方向 u上 r右 l左
    ls=t.split('/');w=max(map(len,ls))*z+84;h=z*(1.95+1.15*(len(ls)-1));k=T['ink'];rx=min(h/2,z*1.1);cx,cy=x+w/2,y+h/2
    p={'d':f'M{cx+10},{y+h-22} L{cx+50},{y+h+52} L{cx+82},{y+h-22}Z','u':f'M{cx+10},{y+22} L{cx+66},{y-52} L{cx+82},{y+22}Z','r':f'M{x+w-34},{cy-26} L{x+w+58},{cy+10} L{x+w-34},{cy+30}Z','l':f'M{x+34},{cy-26} L{x-58},{cy+10} L{x+34},{cy+30}Z'}[d]
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/><path d="{p}"/>'
    return f'<g transform="rotate({r} {cx} {cy})" stroke-linejoin="round"><g filter="url(#dp)" fill="#FFF" stroke="#FFF" stroke-width="30">{s}</g><g fill="{k}" stroke="{k}" stroke-width="14">{s}</g><g fill="#FFF">{s}</g>'+''.join(txt(q,cx,cy+z*.36+(i-(len(ls)-1)/2)*z*1.15,z,k) for i,q in enumerate(ls))+'</g>'
