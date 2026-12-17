from tv import *
import sys;tv=sys.modules["tv"]
import math
G='<defs>'+gr('sb1',(0,'#5CC8FF'),(1,'#1E7BFF'))+gr('sy1',(0,'#FFF3A0'),(1,'#FFC93A'))+gr('sw1',(0,'#FFFFFF'),(1,'#EAF6FF'))+'<filter id="sft" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#5A3A7A" flood-opacity=".3"/></filter></defs>'
S_=[("日",652,30,262,-7,-8),("本",905,10,268,-5,-8)]
def wm(u,outer,ow,blue='#2A8BFF',bw=62):
    a=word(S_,[(outer,ow,outer,0,0)])+'<g transform="translate(38,0)">'+rlx(outer,ow,70,c1=WW,c2=WW,uid=u+'z',jp=False,en=False,inn=EP,ek=EK)+'</g>' if ow else ''
    return a+word(S_,[(blue,bw,blue,0,0),('none',0,['#FFF']*2,0,0)])+'<g transform="translate(38,0)">'+rlx(blue,0,bw,c1=WW,c2=WW,uid=u,jp=False,en=False,inn=EP,ek=EK)+'</g>'
def box(cx,cy,w,b): return f'<svg x="{cx-w/2}" y="{cy-w/2}" width="{w}" height="{w}" viewBox="0 0 500 500" overflow="visible">{b}</svg>'
def A(cx,cy): # 無圓底：橫排字貼紙，白色軟邊
    L_=[("日",215,430,255,-7,-8),("本",435,402,265,-5,-8)];w=232;h=w*490/886
    g=word(L_,[('#FFF',112,'#FFF',0,0)])+rlx('#FFF',112,70,c1=WW,c2=WW,uid='Az',jp=False,en=False,inn=EP,ek=EK)+word(L_,[('#2A8BFF',66,'#2A8BFF',0,0),('none',0,['#FFF']*2,0,0)])+rlx('#2A8BFF',0,66,c1=WW,c2=WW,uid='A',jp=False,en=False,inn=EP,ek=EK)
    return G+f'<g filter="url(#sft)"><svg x="{1886-w}" y="22" width="{w}" height="{h:.0f}" viewBox="92 4 886 490" overflow="visible">{g}</svg></g>'
def B(cx,cy): # 奶白圓底，無深色圈
    return G+f'<g filter="url(#sft)"><circle cx="{cx}" cy="{cy}" r="78" fill="#FFF"/></g><circle cx="{cx}" cy="{cy}" r="70" fill="url(#sy1)"/>'+box(cx,cy,140,'<g transform="translate(-246,180) scale(.64)">'+wm('B','#FFF',104)+'</g>')
def C(cx,cy): # 花邊徽章
    p=''.join(f'<circle cx="{cx+64*math.cos(i*math.pi/6):.1f}" cy="{cy+64*math.sin(i*math.pi/6):.1f}" r="22"/>' for i in range(12))
    q=''.join(f'<circle cx="{cx+60*math.cos(i*math.pi/6):.1f}" cy="{cy+60*math.sin(i*math.pi/6):.1f}" r="18"/>' for i in range(12))
    return G+f'<g fill="#FFF" filter="url(#sft)">{p}<circle cx="{cx}" cy="{cy}" r="66"/></g><g fill="url(#sb1u)">{q}<circle cx="{cx}" cy="{cy}" r="62"/></g><defs><linearGradient id="sb1u" gradientUnits="userSpaceOnUse" x1="0" y1="{cy-80}" x2="0" y2="{cy+80}"><stop offset="0" stop-color="#8ADBFF"/><stop offset="1" stop-color="#4AA8FF"/></linearGradient></defs>'+box(cx,cy,140,'<g transform="translate(-246,180) scale(.64)">'+wm('C','',0,'#1F78EE',56)+'</g>')
