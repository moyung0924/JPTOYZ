from newsbase import *
import random,math
def gr(i,*s,x2=0,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in s)+'</linearGradient>'
import newsbase as NB
def logoD(cx,cy,r=66):
    """片內深色版logo：深藍圈、深藍外邊、橙黃底，任何底色都跳得出"""
    L_=[("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)];NV_='#0B2468';B_='#0A63F0'
    g='<g transform="translate(-178,190) scale(.545)">'+word(L_,[(NV_,118,NV_,0,0)])+'<g transform="translate(38,0)">'+rlx(NV_,118,70,c1=WW,c2=WW,uid='ldz',jp=False,en=False,inn=EP,ek=EK)+'</g>'+word(L_,[(B_,62,B_,0,0),('none',0,['#FFF']*2,0,0)])+'<g transform="translate(38,0)">'+rlx(B_,0,62,c1=WW,c2=WW,uid='ld',jp=False,en=False,inn=EP,ek=EK)+'</g></g>'
    d=r*2
    return f'<defs>{gr("lgy",(0,"#FFD21A"),(1,"#FF9A00"))}<clipPath id="lcp"><circle cx="250" cy="250" r="250"/></clipPath></defs><g filter="url(#lsh)"><circle cx="{cx}" cy="{cy}" r="{r+11}" fill="{NV_}"/></g><circle cx="{cx}" cy="{cy}" r="{r+5}" fill="#FFF"/><svg x="{cx-r}" y="{cy-r}" width="{d}" height="{d}" viewBox="0 0 500 500"><g clip-path="url(#lcp)"><rect width="500" height="500" fill="url(#lgy)"/>{g}</g></svg>'
LSH='<defs><filter id="lsh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="#0B1A40" flood-opacity=".4"/></filter></defs>'
# 主題色：背景同邊框跟主角變，字嘅做法不變
TH={'pk':dict(a='#FFF27A',b='#FFD21F',c='#FF9E0D',dot='#FF8A00',blob='#FFF9C9',ed='#E8412B',ed2='#A5121F',ink='#3B1408',pat='#FFE98A',hd1='#FF7A3D',hd2='#D91E2E'),
    'ck':dict(a='#FFF6F0',b='#FFE1E8',c='#FFC2D2',dot='#FF9DB8',blob='#FFFFFF',ed='#FF8FAF',ed2='#E85C86',ink='#6B3A2E',pat='#FFEDE6',hd1='#FF9DB8',hd2='#EE6A92')}
import os
RED=((0,'#FF7A6B'),(.46,'#F5303A'),(.54,'#DC1832'),(1,'#A80A2C'));YG=((0,'#FFF6B0'),(.4,'#FFD93B'),(.6,'#FFB800'),(1,'#FFE679'))
LOOKS={'A':dict(a='#E8F8FF',b='#A6E0FB',c='#58B9EE',dot='#2F9FE3',blob='#FFFFFF',ed='#FF8FAF',ed2='#E85C86',ink='#14305E',pat='#E2F3FF',hd1='#FF6B7C',hd2='#DB2647',r1=RED,gold=YG),
 'B':dict(a='#FFF6F0',b='#FFE1E8',c='#FFB9CC',dot='#FF9DB8',blob='#FFFFFF',ed='#FF8FAF',ed2='#E85C86',ink='#14305E',pat='#E6F4FF',hd1='#45B4F2',hd2='#1473C8',r1=RED,gold=YG),
 'C':dict(a='#FFFBD6',b='#FFE873',c='#FFC928',dot='#FFAE00',blob='#FFFFFF',ed='#FF8FAF',ed2='#E85C86',ink='#14305E',pat='#FFF4C4',hd1='#45B4F2',hd2='#1473C8',r1=((0,'#FF8FB3'),(.46,'#F23E7C'),(.54,'#DE2468'),(1,'#AE0F4C')),gold=((0,'#CDEEFF'),(.5,'#6CC6F5'),(1,'#A9E0FF')))}
TH['ck'].update(LOOKS[os.environ.get('LOOK','A')])
def defs(T):
    pk_=T is TH['ck']
    return '<defs>'+gr('w1',(0,'#FFFFFF'),(.5,'#FFFFFF'),(1,'#FFE9B8'))+gr('y1',(0,'#FFFDE0'),(.46,'#FFE23A'),(.54,'#FFC400'),(1,'#FF8A00'))\
    +(gr('r1',*T['r1']) if pk_ else gr('r1',(0,'#FF8A6B'),(.46,'#F5303A'),(.54,'#DA1230'),(1,'#A80A2C')))+(gr('k1',(0,'#2E5590'),(1,'#14305E')) if pk_ else gr('k1',(0,'#4A5170'),(1,'#14162A')))\
    +gr('e1',(0,T['ed']),(1,T['ed2']))+gr('h1',(0,T['hd1']),(.5,T['hd1']),(1,T['hd2']))+gr('cd',(0,'#FFFFFF'),(.6,'#FFFFFF'),(1,T['pat']))\
    +gr('gl',(0,'#FFFFFF'),(1,'#FFFFFF'))+(gr('gold',*T['gold'],x2=.4) if pk_ else gr('gold',(0,'#FFF6B0'),(.4,'#FFD02E'),(.6,'#F09A00'),(1,'#FFE679'),x2=.4))\
    +gr('B0',(0,T['a']),(.5,T['b']),(1,T['c']),x2=.35)+f'<radialGradient id="B1"><stop offset="0" stop-color="{T["blob"]}"/><stop offset=".55" stop-color="{T["blob"]}" stop-opacity=".65"/><stop offset="1" stop-color="{T["blob"]}" stop-opacity="0"/></radialGradient>'\
    +f'<linearGradient id="B2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T["hd2"]}" stop-opacity="0"/><stop offset="1" stop-color="{T["hd2"]}" stop-opacity=".95"/></linearGradient>'\
    +f'<pattern id="stp" width="36" height="36" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="18" height="36" fill="#FFF" opacity=".16"/></pattern><pattern id="chk" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="22" height="44" fill="{T["pat"]}" opacity=".5"/><rect width="44" height="22" fill="{T["pat"]}" opacity=".5"/></pattern>'\
    +'<filter id="dp" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#2A0E00" flood-opacity=".45"/></filter></defs>'
def L(t,x,y,z,f='y1',anc='middle',rim='gold',ink=None,a=.36,b=.25,c=.11):
    """五層字：影 → 深色外邊 → 漸變色邊 → 白邊 → 漸變字"""
    ink=ink or CUR[0]["ink"];q=f'x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" stroke-linejoin="round"'
    return f'<g filter="url(#dp)"><text {q} fill="{ink}" stroke="{ink}" stroke-width="{z*a:.1f}">{t}</text></g><text {q} fill="url(#{rim})" stroke="url(#{rim})" stroke-width="{z*b:.1f}">{t}</text><text {q} fill="#FFF" stroke="#FFF" stroke-width="{z*c:.1f}">{t}</text><text {q} fill="url(#{f})">{t}</text>'
def V(t,x,y,z,f,st=1.12): # 直排，先畫晒外層，免得互相冚住
    r=[L(c,x,y+i*z*st+z*.88,z,f) for i,c in enumerate(t)]
    cut=[s.split('</g>',1) for s in r]
    return ''.join(a+'</g>' for a,_ in cut)+''.join(b for _,b in cut)
CUR=[TH['pk']]
def back(T):
    o='<rect width="1920" height="1080" fill="url(#B0)"/><ellipse cx="870" cy="500" rx="1080" ry="640" fill="url(#B1)"/>'
    # 網點：四角大、中間細，自然有深淺
    for r in range(0,24):
        for c in range(0,42):
            x=c*47+(r%2)*23.5;y=r*47; d=min(1,math.hypot((x-900)/1060,(y-500)/640)); s=max(0,(d-.5)*2)*17
            if s>1.5:o+=f'<circle cx="{x:.0f}" cy="{y}" r="{s:.1f}" fill="{T["dot"]}" opacity=".34"/>'
    # 紙層波浪
    def wave(y,f,op,n=11,w=190): 
        p=f'M-60,1080 V{y} '+''.join(f'q{w/2},-74 {w},0 ' for _ in range(n))+'V1080Z'; return f'<path d="{p}" fill="{f}" opacity="{op}" filter="url(#dp)"/>'
    o+=wave(905,T['pat'],1)+wave(950,T['c'],1,12,176)
    random.seed(7)
    for _ in range(46):
        x,y=random.choice([(random.randint(0,470),random.randint(150,900)),(random.randint(1260,1920),random.randint(150,900))]);k=random.random()
        col=random.choice(['#FFFFFF',T['hd1'],'#FFFFFF',T['dot']])
        o+=f'<rect x="{x}" y="{y}" width="{14+k*14:.0f}" height="{8+k*8:.0f}" rx="3" fill="{col}" opacity=".85" transform="rotate({k*180:.0f} {x} {y})"/>'
    return o
def spark(x,y,s,f='#FFF'): return f'<path transform="translate({x},{y}) scale({s})" d="M0,-50 Q7,-7 50,0 Q7,7 0,50 Q-7,7 -50,0 Q-7,-7 0,-50Z" fill="{f}" stroke="{CUR[0]['hd1']}" stroke-width="3"/>'
def title(t,T):
    w=len(t)*52+110;y0,y1=34,130;m=(y0+y1)/2
    P_=f'M-30,{y0} H{w+44} L{w+4},{m} L{w+44},{y1} H-30Z'
    return f'<defs><filter id="ev" x="-5%" y="-30%" width="110%" height="160%"><feDropShadow dx="0" dy="0" stdDeviation="7" flood-color="#2A0E00" flood-opacity=".4"/></filter><clipPath id="rb_"><path d="{P_}"/></clipPath></defs><path d="{P_}" fill="{T["ink"]}" stroke="{T["ink"]}" stroke-width="12" stroke-linejoin="round" filter="url(#ev)"/><path d="{P_}" fill="url(#h1)"/><path d="{P_}" fill="url(#stp)"/><g clip-path="url(#rb_)"><path d="M-30,{y0+9} H{w+60} M-30,{y1-9} H{w+60}" stroke="#FFF" stroke-width="4" opacity=".7"/></g>'\
      +f'<text x="64" y="{m+20}" {BK} font-size="56" fill="#FFF" stroke="{T["ink"]}" stroke-width="10" stroke-linejoin="round" style="paint-order:stroke">{t}</text>'+LSH+logoD(1822,86)
def photo(f,x,y,w,h,T,pos='xMidYMid'):
    return f'<g transform="rotate(-1.5 {x+w/2} {y+h/2})"><rect x="{x+10}" y="{y+22}" width="{w+14}" height="{h+14}" rx="40" fill="{T["ink"]}" opacity=".35"/><rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+48}" rx="48" fill="{T["ink"]}"/><rect x="{x-19}" y="{y-19}" width="{w+38}" height="{h+38}" rx="44" fill="url(#gold)"/><rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" rx="34" fill="#FFF"/>'\
      +f'<defs><clipPath id="pc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="27"/></clipPath></defs><g clip-path="url(#pc)">{img("X",x,y,w,h,pos).replace("img/X","five/"+f)}<path d="M{x},{y} h{w*.5} l-{w*.28},{h} h-{w*.22}Z" fill="#FFF" opacity=".07"/></g></g>'
def info(x,y,w,h,k,body,T):
    """資料牌：深邊＋金邊＋格仔底＋光澤標籤"""
    return f'<g filter="url(#dp)"><rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="36" fill="{T["ink"]}"/></g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="url(#gold)"/><rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="22" fill="url(#cd)"/><rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="22" fill="url(#chk)"/>'\
      +f'<g filter="url(#dp)"><rect x="{x+30}" y="{y-34}" width="{len(k)*44+56}" height="68" rx="34" fill="{T["ink"]}"/><rect x="{x+35}" y="{y-29}" width="{len(k)*44+46}" height="58" rx="29" fill="url(#h1)"/><rect x="{x+46}" y="{y-25}" width="{len(k)*44+24}" height="20" rx="10" fill="#FFF" opacity=".38"/></g>'+f'<text x="{x+58+len(k)*22}" y="{y+16}" text-anchor="middle" {BK} font-size="44" fill="#FFF" stroke="{T["ink"]}" stroke-width="7" style="paint-order:stroke">{k}</text>'+body
def badge(x,y,r,a,b,T):
    p=' '.join(f'{x+(r if i%2 else r*.88)*math.cos(math.pi*i/18):.1f},{y+(r if i%2 else r*.88)*math.sin(math.pi*i/18):.1f}' for i in range(36))
    return f'<g transform="rotate(10 {x} {y})"><g filter="url(#dp)"><polygon points="{p}" fill="url(#r1)" stroke="#FFF" stroke-width="9" stroke-linejoin="round"/></g><circle cx="{x}" cy="{y}" r="{r*.74}" fill="none" stroke="#FFE679" stroke-width="4" stroke-dasharray="3 11" stroke-linecap="round"/>'+f'<text x="{x}" y="{y-18}" text-anchor="middle" {BK} font-size="40" fill="#FFF">{a}</text>'+L(b,x,y+44,60 if len(b)<4 or b[-1]=='m' else 50,'y1',rim='k1',ink=T['ink'] if T is TH['ck'] else '#5A0010',a=.2,b=.12,c=.0)+'</g>'
def say(x,y,t,T):
    w=len(t)*50+70
    return f'<g transform="rotate(-3 {x+w/2} {y+50})"><g filter="url(#dp)"><path d="M{x+w*.62},{y+6} l46,-52 l22,60Z" fill="{T["ink"]}"/><rect x="{x}" y="{y}" width="{w}" height="104" rx="52" fill="{T["ink"]}"/></g><rect x="{x+7}" y="{y+7}" width="{w-14}" height="90" rx="45" fill="url(#cd)"/><path d="M{x+w*.65},{y+12} l38,-40 l12,42Z" fill="#FFF"/>'+txt(t,x+w/2,y+70,50,'url(#k1)')+f'<rect x="{x+26}" y="{y+84}" width="104" height="44" rx="22" fill="url(#h1)" stroke="{T["ink"]}" stroke-width="5"/>'+txt('小編',x+78,y+118,32,'#FFF')+'</g>'
def subt(t,hot,T):
    a=lambda c1,c2:t.replace(hot,f'<tspan fill="{c2}">{hot}</tspan>') if hot else t
    q=f'x="960" y="1034" text-anchor="middle" {BK} font-size="66" stroke-linejoin="round"'
    return f'<rect y="930" width="1920" height="150" fill="url(#B2)" opacity=".75"/><g filter="url(#dp)"><text {q} fill="{T["ink"]}" stroke="{T["ink"]}" stroke-width="20">{t}</text></g><text {q} fill="#FFF">{a("",YE)}</text>'
def frame(n,T,ti,ve,ph_,cards,bad,sa,su,hot):
    CUR[0]=T
    k=DF+D2+defs(T)+back(T)+ph_+V(ve,215,180,160 if len(ve)<4 else 122,'r1')+cards+bad+sa+spark(430,205,.8)+spark(96,560,.5)+spark(1268,842,.9)+spark(1868,420,.55)+subt(su,hot,T)+title(ti,T)
    page(n,1920,1080,sv(1920,1080,k))
T=TH['pk']
def num(x,y,n,u): return L(n,x,y,132,'r1',rim='k1',ink='#FFF',a=.0,b=.0,c=.0) 
def red(t,x,y,z,anc='middle'): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="#FFF" stroke="#FFF" stroke-width="{z*.16}" stroke-linejoin="round" filter="url(#dp)">{t}</text><text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="url(#r1)">{t}</text>'
def ink_(t,x,y,z,anc='middle'): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="url(#k1)">{t}</text>'
if __name__=='__main__':
    X=1330;W=520
    def three(a,b,c): return info(X,212,W,176,*a,T)+info(X,456,W,190,*b,T)+info(X,714,W,158,*c,T)
    c=three(('再開賣',red('12.14',X+44,356,118,'start')+ink_('起',X+400,352,72,'start')),('每次',red('750',X+52,622,146,'start')+ink_('日圓',X+350,618,66,'start')),('最後賞',ink_('比卡超大公仔',X+W/2,828,70)))
    frame('tv1',T,'寶可夢30週年 紀念抽獎再開賣','比卡超',photo('pk_1725972.webp',510,180,690,690,T),c,badge(1190,262,108,'高約','50cm',T),say(70,752,'錢包危險了',T),'抽走最後一張，就可以帶走這隻比卡超。','比卡超')
    T=TH['ck']
    c=three(('累計票房',red('193',X+44,360,130,'start')+ink_('億日圓',X+306,354,62,'start')),('日本動畫電影',ink_('歷代第',X+40,612,62,'start')+red('8',X+250,624,150,'start')+ink_('位',X+376,612,72,'start')),('新入場禮物',red('12.19',X+60,836,96,'start')+ink_('起',X+376,832,66,'start')))
    frame('tv2',T,'吉伊卡哇電影 收入衝破193億','吉伊卡哇',photo('chii1.jpg',440,230,800,590,T),c,badge(1210,262,108,'新禮物','第12彈',T),say(70,790,'又要再看',T)+n_('©ナガノ / 2026「映画ちいかわ」製作委員会',1215,806,22,'#FFF','end',700,'filter="url(#ts)" transform="rotate(-1.5 840 525)"'),'電影版累計收入，已突破193億日圓。','193億日圓')
