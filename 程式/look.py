# 日本迷片內畫面底層：顏色、底紋、標題、相框、資料卡、彩紙（由 7-11 v7 整理）
# @A@ 深底 @B@ 淺底 @D@ 重色 @H@ 山 ＝ 按章節代入；<!--L--> ＝ 逐層彈出
from lib import *
import config
import math,random
# 每隻主色嘅配色：字色＝同主色撞得舒服嘅另一隻色；細標籤＝主色深啲，白字要睇得清。兩樣唔可以同一隻色
ACS=dict(Y=('#E0452F','#F2664A','#D93A28'),M=('#DD4A74','#EE6C90','#CF3C66'),S=('#E2602B','#F47E45','#D6521F'),P=('#C43A63','#DA587E','#B52F57'),V=('#E0418C','#F0609F','#D4327C'),
 cool=('#E2602B','#F47E45','#D6521F'),sea=('#E2503F','#F3705C','#D54132'),zap=('#2B63C4','#4A82E0','#2254B0'),hot=('#C8322B','#E04B3A','#B82822')) # (數字, 大字上, 大字下)
TAGS=dict(Y='#A86412',M='#25866B',S='#2479A8',P='#C2601F',V='#8F78D8',cool='#2F5299',sea='#157F97',zap='#8F5E00',hot='#21756B')
AC,AC1,AC2=ACS[config.TONE];TC=TAGS[config.TONE]
K='#4A2B20';T['ink']=K;T['hd2']=AC
PALS=dict(Y=('#FFDF70','#FFF4CC','#F0AE1E','#FFCB45'),M=('#A2E6D2','#E2F8F0','#3FB597','#78D4BB'),S=('#9EDBF6','#E2F5FD','#3FA5D6','#74C6EA'),P=('#FFC79E','#FFEEDD','#EF8A48','#FFB17B'),V=('#D2C4F7','#F1ECFE','#8F78D8','#B9A6EF'))
PALS.update(cool=('#8DB4EC','#EAF2FD','#2F5299','#34589F'),sea=('#86DCE9','#EBFBFC','#1C97B3','#35B2CB'),zap=('#FFE052','#FFF8D2','#F09A00','#FFC423'),hot=('#FFC27A','#FFF3DF','#A82A2A','#C23A34'))
INKS=dict(V='#3B2566',cool='#1A2A55',sea='#123F55',zap='#40291C',hot='#4A1620') # 字同字幕底嘅深色，冇寫＝深啡
MAIN=config.TONE  # 一段片一隻主色：Y黃 M薄荷 S天藍 P蜜桃 V淡紫
SEC=[MAIN]*30;PT=lambda sec:sec%3
def paint(s,sec):
    for k,v in zip('ABDH',PALS[SEC[sec]]): s=s.replace(f'@{k}@',v)
    return s.replace('#4A2B20',INKS.get(SEC[sec],'#4A2B20'))
LY='<!--L-->'
g2=lambda i,a,b:f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def defs(T): return '<defs>'+pat(config.PATTERN)+g2('r1',AC1,AC2)+g2('k1',K,K)+g2('y1','#FFF','#FFF')+g2('gold','@D@','@D@')+g2('cd','#FFF','@B@')+g2('h1',K,K)+g2('jsky','@A@','@B@')\
    +'<filter id="dp" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#4A2B20" flood-opacity=".22"/></filter><pattern id="pd1" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="60" height="120" fill="#FFF" opacity=".26"/><rect width="120" height="60" fill="#FFF" opacity=".26"/></pattern><pattern id="pd2" width="110" height="110" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="55" height="110" fill="#FFF" opacity=".3"/></pattern><pattern id="pd0" width="90" height="90" patternUnits="userSpaceOnUse"><circle cx="22" cy="22" r="11" fill="#FFF" opacity=".5"/><circle cx="67" cy="67" r="11" fill="#FFF" opacity=".5"/></pattern><pattern id="chk" width="56" height="56" patternUnits="userSpaceOnUse"><rect width="28" height="56" fill="@A@" opacity=".16"/><rect width="56" height="28" fill="@A@" opacity=".16"/></pattern></defs>'
def cloud(x,y,s,o=.85): return f'<g transform="translate({x},{y}) scale({s})" fill="#FFF" opacity="{o}"><circle cx="0" cy="0" r="46"/><circle cx="58" cy="-26" r="62"/><circle cx="126" cy="-4" r="50"/><rect x="-46" y="0" width="222" height="46" rx="23"/></g>'
BOW='''<path d="M0,0 C-12,-18 -34,-20 -36,-12 C-39,-4 -39,4 -36,12 C-34,20 -12,18 0,0 C12,18 34,20 36,12 C39,4 39,-4 36,-12 C34,-20 12,-18 0,0Z M-4,4 L-16,30 M4,4 L16,30" fill="#FFF" stroke="#FFF" stroke-width="5" stroke-linecap="round"/>'''
def pat(k):
    if not k: return ''
    if k=='bow': return '<pattern id="pp" width="200" height="180" patternUnits="userSpaceOnUse"><g opacity=".5"><g transform="translate(50,42) rotate(-10)">'+BOW+'</g><g transform="translate(150,130) rotate(10)">'+BOW+'</g><circle cx="150" cy="40" r="7" fill="#FFF"/><circle cx="50" cy="132" r="7" fill="#FFF"/></g></pattern>'
    if k=='cap':
        c=lambda x,y,r,z:f'<g transform="translate({x},{y}) rotate({r}) scale({z})"><circle r="30" fill="none" stroke="#FFF" stroke-width="7"/><path d="M-30,0 A30,30 0 0 0 30,0Z" fill="#FFF"/></g>'
        return '<pattern id="pp" width="280" height="240" patternUnits="userSpaceOnUse"><g opacity=".75">'+c(70,60,-18,.8)+c(210,180,16,.62)+'</g></pattern>'
    if k=='tartan': return '<pattern id="pp" width="180" height="180" patternUnits="userSpaceOnUse"><rect width="72" height="180" fill="#FFF" opacity=".2"/><rect width="180" height="72" fill="#FFF" opacity=".2"/><path d="M126,0 V180 M0,126 H180" stroke="@D@" stroke-width="5" opacity=".28"/><path d="M36,0 V180 M0,36 H180" stroke="#FFF" stroke-width="5" opacity=".6"/></pattern>'
    if k=='sailor': return '<pattern id="pp" width="240" height="92" patternUnits="userSpaceOnUse"><path d="M0,30 q30,-22 60,0 t60,0 t60,0 t60,0" fill="none" stroke="#FFF" stroke-width="13" opacity=".45"/><path d="M-30,76 q30,-22 60,0 t60,0 t60,0 t60,0 t60,0" fill="none" stroke="#FFF" stroke-width="6" opacity=".5"/></pattern>'
    if k=='zig': return '<pattern id="pp" width="120" height="104" patternUnits="userSpaceOnUse"><path d="M0,40 L30,10 L60,40 L90,10 L120,40" fill="none" stroke="#FFF" stroke-width="17" stroke-linejoin="round" opacity=".55"/><circle cx="30" cy="72" r="7" fill="#FFF" opacity=".7"/><circle cx="90" cy="72" r="7" fill="#FFF" opacity=".7"/></pattern>'
    return '<pattern id="pp" width="104" height="180" patternUnits="userSpaceOnUse"><path d="M52,0 V180 M0,30 L104,90 M104,30 L0,90 M0,90 L104,150 M104,90 L0,150 M0,0 L52,30 L104,0 M0,180 L52,150 L104,180 M0,0 V180" stroke="#FFF" stroke-width="5" fill="none" opacity=".4"/></pattern>'
BOW2='<defs><pattern id="pq" width="480" height="420" patternUnits="userSpaceOnUse"><g opacity=".34"><g transform="translate(110,100) rotate(-10) scale(1.15)">'+BOW+'</g><g transform="translate(350,310) rotate(10) scale(1.15)">'+BOW+'</g></g></pattern></defs>'
def back(T,pt=0): # 2026-12-15 用戶定：圖案要疏要淡，冇雲、冇彩紙、冇細星
    sc=''.join(f'<circle cx="{i*120}" cy="946" r="76"/>' for i in range(17))
    p=BOW2+'<rect width="1920" height="1080" fill="url(#pq)"/>' if config.PATTERN=='bow' else '<g transform="scale(1.7)" opacity=".45"><rect width="1130" height="640" fill="url(#%s)"/></g>'%('pp' if config.PATTERN else 'pd%d'%pt)
    return '<rect width="1920" height="1080" fill="url(#jsky)"/>'+p
def star(x,y,r,c,rot=0):
    p=' '.join(f'{x+(r if i%2==0 else r*.5)*math.sin(math.radians(i*36+rot)):.1f},{y-(r if i%2==0 else r*.5)*math.cos(math.radians(i*36+rot)):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{c}" stroke="{c}" stroke-width="{r*.35:.1f}" stroke-linejoin="round"/>'
def confetti(): return '' # 彩紙已取消；留住個名，mot.py 仲會叫
def spark(x,y,s): return star(x,y,30*s,'#FFF',12)+star(x,y,19*s,AC,12)
def L(t,x,y,z,f='r1',anc='middle',**k):
    b=f'text-anchor="{anc}" {BK} font-size="{z}" stroke-linejoin="round" style="paint-order:stroke"';w=z*.2;d=max(5,z*.055)
    return f'<text x="{x+d*.5:.1f}" y="{y+d:.1f}" {b} fill="@D@" stroke="@D@" stroke-width="{w+6:.0f}">{t}</text><text x="{x}" y="{y}" {b} fill="url(#{f})" stroke="#FFF" stroke-width="{w:.0f}">{t}</text>'
def V(t,x,y,z,f,st=1.14): # 先畫晒硬影，再畫字，唔會互相遮
    o=[L(c,x,y+i*z*st+z*.88,z,f).split('</text>') for i,c in enumerate(t)]
    return ''.join(a[0]+'</text>' for a in o)+''.join(a[1]+'</text>' for a in o)
def red(t,x,y,z,anc='middle'): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="{AC}">{t}</text>'
def title(t,T): # 白底深字絲帶
    w=sum(1 if ord(c)>255 else .6 for c in t)*54+178
    return f'<path d="M0,46 H{w+8:.0f} l-30,48 l30,48 H0Z" fill="@D@"/><path d="M0,36 H{w:.0f} l-30,48 l30,48 H0Z" fill="#FFF"/>'+star(62,86,25,AC,8)+f'<text x="106" y="104" {BK} font-size="54" fill="{K}">{t}</text>'+A(0,0)
def pan(x,y,w,h,r=30,chk=True): return f'<rect x="{x+6}" y="{y+12}" width="{w}" height="{h}" rx="{r}" fill="@D@"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#FFF"/><rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="{r-8}" fill="none" stroke="@A@" stroke-width="5"/>'
def tag(x,y,t,z=44,f='h1'):
    w=sum(1 if ord(c)>255 else .62 for c in t)*z+46;h=z*1.4 # 細框：主色中間調＋白字
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="16" fill="{TC}" stroke="#FFF" stroke-width="8" style="paint-order:stroke"/><text x="{x+w/2:.0f}" y="{y+h*.5+z*.36:.0f}" text-anchor="middle" {BK} font-size="{z}" fill="#FFF">{t}</text>'
def tagc(cx,y,t,z=44,f='h1'): w=sum(1 if ord(c)>255 else .62 for c in t)*z+46;return tag(cx-w/2,y,t,z,f)
def tape(x,y,r): # 角位膠帶：主色中間調＋淺斜紋＋白邊，一眼見到
    st=''.join(f'<path d="M{-112+i*34},27 l22,-54" stroke="@H@" stroke-width="11"/>' for i in range(8))
    return f'<g transform="translate({x},{y}) rotate({r})" filter="url(#dp)"><rect x="-92" y="-27" width="184" height="54" rx="5" fill="@D@" stroke="#FFF" stroke-width="5"/><svg x="-89" y="-24" width="178" height="48" viewBox="-89 -24 178 48">{st}</svg></g>'
def photo(f,x,y,w,h,T,pos='xMidYMid'):
    cx,cy=x+w/2,y+h/2
    return f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="40" fill="@D@" transform="rotate(3 {cx} {cy})"/><g transform="rotate(-1.5 {cx} {cy})"><rect x="{x-18}" y="{y-18}" width="{w+36}" height="{h+36}" rx="40" fill="#FFF" filter="url(#dp)"/><clipPath id="pc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26"/></clipPath><g clip-path="url(#pc)"><image href="five/{f}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos} slice"/></g>{tape(x+16,y+18,-24)}{tape(x+w-30,y+h-6,-40)}</g>'
def info(x,y,w,h,k,body,T): return LY+pan(x,y,w,h,34)+tag(x+30,y-32,k,42)+body
def badge(x,y,r,a,b,T):
    p=' '.join(f'{x+(r+12 if i%2 else r)*math.cos(i*math.pi/16):.1f},{y+(r+12 if i%2 else r)*math.sin(i*math.pi/16):.1f}' for i in range(32))
    return LY+f'<g filter="url(#dp)"><polygon points="{p}" fill="url(#r1)" stroke="#FFF" stroke-width="18" stroke-linejoin="round" style="paint-order:stroke"/></g><text x="{x}" y="{y-16}" text-anchor="middle" {BK} font-size="38" fill="#FFF">{a}</text><text x="{x}" y="{y+44}" text-anchor="middle" {BK} font-size="{56 if len(b)<6 else 50}" fill="#FFF">{b}</text>'
