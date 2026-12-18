# 日本迷 新品總覽：出齊所有畫面（片頭、產品頁、中間大字卡、結尾、訂閱掣、郁動背景）
# 版面：深紫底，左邊大圖，右邊一張白卡。作品名同廠商 logo 同一行，最底「全N款｜價錢」。用戶 2026-12-17 確認
import sys,os,re,html,json,math,subprocess,numpy as np

from look import *
import config as C
from PIL import Image as PI,ImageDraw
R={int(x['id'][1:]):x for x in json.load(open('items.json',encoding='utf-8'))}
A_=sum((g[2] for g in C.GROUPS),[]);assert sorted(A_)==sorted(R),('編號對唔上',set(A_)^set(R))
for k,x in R.items(): assert all(str(x.get(f) or '').strip() for f in('se','nm','raw','price','kinds','mk')),(k,'資料唔齊，要查返官方',x)
P1,P2,BG,DK,SUB,BR=__import__('colors').COLORS[C.COLOR];Y='#FFD91A';FF="font-family=\"'Noto Sans TC'\""
def out(n,b): page(n,1920,1080,sv(1920,1080,DF+D2+paint(defs(T)+b,0)));F.append(n+'.html')
F=[]
def W_(t,z): return sum(z*(1 if ord(c)>255 else .32 if c in " .!・'1il" else .92 if c in 'WMm' else .76 if c.isupper() else .64) for c in t)
def wrap(t,big,one,w): # 一行放得落就一行，否則揀位分兩行
    z=big
    while W_(t,z)>w and z>one: z-=2
    if W_(t,z)<=w: return [t],z
    cuts=[i+1 for i,c in enumerate(t[:-1]) if c in ' ＆的']+[i for i in range(1,len(t)) if (ord(t[i])>255)!=(ord(t[i-1])>255)] or [len(t)//2]
    i=min(cuts,key=lambda i:max(W_(t[:i],1),W_(t[i:],1)));ls=[t[:i].strip(),t[i:].strip()];z=big
    while max(W_(l,z) for l in ls)>w: z-=2
    return ls,z
def t(s,x,y,z,c,w=700,anc='start'): return f'<text x="{x}" y="{y:.0f}" {FF} font-weight="{w}" font-size="{z}" fill="{c}" text-anchor="{anc}" >{html.escape(s)}</text>'
def big(s,x,y,z,c,anc='start'): return f'<text x="{x}" y="{y}" text-anchor="{anc}" {BK} font-size="{z}" fill="{c}">{html.escape(s)}</text>'
def box(x,y,w,h,r,f,flt=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" '+(f' filter="url(#{flt})"' if flt else '')+'/>'
SH='<filter id="s1" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="22" flood-color="#150A33" flood-opacity=".34"/></filter>'
# ---- 產品頁 ----
def asp(p):
    if p.endswith('png'): a,b=PI.open(p).size;return a/b
    v=re.search(r'viewBox="([^"]+)"',open(p,encoding='utf-8').read())[1].split();return float(v[2])/float(v[3])
def logo(mk,x,y,hmax=66,wmax=170): # 右上角，y 係中線，x 係右邊
    p,_,lh=C.LOGOS[mk];w=100*lh/118*asp(p);h=min(hmax,100*wmax/w);w=w*h/100;H=h*lh/118
    return f'<image href="{p}" x="{x-w}" y="{y-H/2}" width="{w}" height="{H}"/>',w
def day(x):
    r=x['raw'];d=re.search(r'(\d+月\d+日)',r)
    if d: return d[1]+'起'
    w=re.search(r'第\d週',r);return re.search(r'\d+月',r.split('年')[-1])[0]+(w[0] if w else '下旬' if '下旬' in r else '中旬' if '中旬' in r else '上旬' if '上旬' in r else '')
def photo(k):
    a,b=PI.open(f'five/p{k:03d}.png').size;s=min(1000/a,880/b);w,h=a*s,b*s;x,y=580-w/2,540-h/2
    return box(x-18,y-18,w+36,h+36,48,'#FFF','s1')+f'<clipPath id="pf"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="32"/></clipPath><image href="five/p{k:03d}.png" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" clip-path="url(#pf)"/>'
def words(k):
    q=R[k];x,r=1236,1806;l,lw=logo(q['mk'],r,308);a,za=wrap(q['se'],76,58,r-x-lw-32);yy=308+za*.36;o=l
    for s in a: o+=t(s,x,yy,za,DK,800);yy+=za*1.16
    b,zb=wrap(q['nm'],42,38,r-x);yy+=zb*1.5-za*1.16+10
    for s in b: o+=t(s,x,yy,zb,SUB,600);yy+=zb*1.28
    o+=t(day(q),x,626,46,DK);g=C.TAGS.get(k)
    if g: w=W_(g,34)+48;o+=box(r-w,578,w,64,32,'#FFE04A')+t(g,r-w/2,622,34,DK,700,'middle')
    o+=t(f"全{q['kinds']}款",x,790,46,DK)
    if getattr(C,'UNIT','日圓')=='每抽': # 一番賞：每抽價錢
        return o+f'<text x="{r}" y="796" {FF} text-anchor="end" fill="{BR}"><tspan font-size="46" font-weight="600">每抽</tspan><tspan dx="8" font-size="118" font-weight="800">{q["price"]}</tspan><tspan dx="10" font-size="46" font-weight="600">日圓</tspan></text>'
    if getattr(C,'UNIT','日圓')=='cm': # 景品冇價錢，改寫高度
        return o+f'<text x="{r}" y="796" {FF} text-anchor="end" fill="{BR}"><tspan font-size="46" font-weight="600">高約</tspan><tspan dx="8" font-size="118" font-weight="800">{q["price"]}</tspan><tspan dx="10" font-size="46" font-weight="600">cm</tspan></text>'
    return o+f'<text x="{r}" y="796" {FF} text-anchor="end" fill="{BR}"><tspan font-size="118" font-weight="800">{q["price"]}</tspan><tspan dx="10" font-size="46" font-weight="600">日圓</tspan></text>'
def moving(i,N=240): # 扭蛋花紋，好淡，慢慢飄
    q=i/N;g=lambda x,y,r,z:f'<g transform="translate({x},{y}) rotate({r:.2f}) scale({z})"><circle r="30" fill="none" stroke="#FFF" stroke-width="5"/><path d="M-30,0 A30,30 0 0 0 30,0Z" fill="#FFF"/></g>'
    return f'<pattern id="mv" width="480" height="420" patternUnits="userSpaceOnUse" patternTransform="translate({-480*q:.3f},{420*q:.3f})"><g opacity=".1">'+g(120,110,-18+360*q,1.4)+g(360,320,16-360*q,1.1)+f'</g></pattern><rect width="1920" height="1080" fill="{BG}"/><rect width="1920" height="1080" fill="url(#mv)"/>'
SKY='url(#jsky)' if C.COLOR=='紫' else '#'+''.join(f'{round(int(P1[i:i+2],16)*.32+255*.68):02X}' for i in(1,3,5))
def light(i,N=240): # 結尾淺色底，跟條片隻色
    q=i/N;c=lambda x,y,r,z:f'<g transform="translate({x},{y}) rotate({r:.2f}) scale({z})"><circle r="30" fill="none" stroke="#FFF" stroke-width="7"/><path d="M-30,0 A30,30 0 0 0 30,0Z" fill="#FFF"/></g>'
    return f'<pattern id="mv" width="280" height="240" patternUnits="userSpaceOnUse" patternTransform="translate({-280*q:.3f},{240*q:.3f})"><g opacity=".8">'+c(70,60,-18+360*q,.86)+c(210,180,16-360*q,.66)+'</g></pattern><rect width="1920" height="1080" fill="'+SKY+'"/><g transform="scale(1.7)" opacity=".5"><rect width="1130" height="640" fill="url(#mv)"/></g>'
# ---- 片頭同中間大字卡 ----
def cap(cx,cy,r,rot,low): return f'<g transform="translate({cx},{cy}) rotate({rot})"><circle r="{r}" fill="#FFF" opacity=".28"/><path d="M{-r},0 A{r},{r} 0 0 0 {r},0Z" fill="{low}"/><path d="M{-r*.86},{r*.34} A{r*.92},{r*.92} 0 0 0 {r*.2},{r*.9}" fill="none" stroke="#FFF" stroke-width="{r*.05}" stroke-linecap="round" opacity=".55"/><rect x="{-r*1.04}" y="{-r*.07}" width="{r*2.08}" height="{r*.14}" rx="{r*.07}" fill="#FFF"/><circle r="{r}" fill="none" stroke="#FFF" stroke-width="{r*.05}"/><path d="M{-r*.74},{-r*.36} A{r*.82},{r*.82} 0 0 1 {-r*.3},{-r*.76}" fill="none" stroke="#FFF" stroke-width="{r*.08}" stroke-linecap="round"/></g>'
def fit(s,z,w):
    while W_(s,z)>w: z-=2
    return z
def cards():
    out('op_w',f'<rect width="1920" height="1080" fill="{P1}"/><circle cx="1800" cy="560" r="640" fill="{P2}"/>');out('cap',cap(1530,560,330,-18,Y))
    for i,(s,y,z,c) in enumerate(zip(C.OPEN,(330,540,850),(112,172,290),('#FFF','#FFF',Y)),1): out(f'op_{i}',big(s,110,y,fit(s,z,1100),c))
    g=[x[1] for x in C.GROUPS if x[1]];assert len(g)<2,'全片最多一張中間大字卡'
    if g: out('jan_t',big(g[0],110,650,fit(g[0],262,1100),Y))
def ending(): # 問題做主角，上下兩行產品相慢慢行過
    q=lambda s,y,z,c:big(s,960,y,fit(s,z,1780),c,'middle')
    out('end_b',f'<rect y="322" width="1920" height="436" fill="{P1}"/>')
    for i,(s,y,z,c) in enumerate(zip(C.END,(428,586,708,500),(84,158,92,122),('#FFF','#FFF',Y,'#FFF')),1): out(f'end_{i}',q(s,y,z,c))
    for r,ks in enumerate(C.STRIPS):
        im=PI.new('RGBA',(9000,290),(0,0,0,0));xx=0
        for k in ks:
            q=PI.open(f'five/p{k:03d}.png').convert('RGBA');q=q.resize((round(q.width*250/q.height),250),PI.LANCZOS);W=q.width+16
            c=PI.new('RGBA',(W*2,532),(0,0,0,0));ImageDraw.Draw(c).rounded_rectangle((0,0,W*2-1,531),44,fill=(255,255,255,255));c=c.resize((W,266),PI.LANCZOS)
            m=PI.new('L',(q.width*2,500),0);ImageDraw.Draw(m).rounded_rectangle((0,0,q.width*2-1,499),32,fill=255);c.paste(q,(8,8),m.resize(q.size,PI.LANCZOS));im.alpha_composite(c,(xx,12));xx+=W+26
        assert xx>2000,'結尾產品相唔夠多';im.crop((0,0,xx,290)).save(f'strip{r}.png')
# ---- 訂閱掣動畫 ----
def subscribe():
    ease=lambda t:1-(1-max(0,min(1,t)))**3
    def back_(t): t=max(0,min(1,t))-1;return 1+2.7*t**3+1.7*t**2
    HAND='M0,0 L0,62 L15,48 L26,73 L38,68 L27,43 L48,42Z';W,H=316,104;cx,cy=40+W/2,994;ck=1.45
    for i in range(132):
        t=i/30;x=-400*(1-back_(t/.45));x+=-400*ease((t-4.0)/.36) if t>4 else 0
        on=t>=ck+.1;pr=1-.08*max(0,1-abs(t-ck-.05)/.13);rot=16*math.sin((t-1.6)*22)*max(0,1-(t-1.6)/1.1) if t>1.6 else 0
        bell=f'<g transform="translate({cx-100},{cy}) rotate({rot:.2f} 0 -34) scale(.72)"><path d="M0,-52 C-34,-52 -40,-20 -40,4 L-52,30 H52 L40,4 C40,-20 34,-52 0,-52Z" fill="#FFF"/><circle cx="0" cy="41" r="14" fill="#FFF"/></g>'
        g=f'<rect x="{cx-W/2}" y="{cy-H/2}" width="{W}" height="{H}" rx="{H/2}" fill="{K if on else AC}" stroke="#FFF" stroke-width="8" style="paint-order:stroke" filter="url(#dp)"/>'+bell+f'<text x="{cx+42}" y="{cy+22}" text-anchor="middle" {BK} font-size="{58 if on else 68}" fill="#FFF">{"已訂閱" if on else "訂閱"}</text>'
        o=f'<g transform="translate({x:.1f},0) translate({cx},{cy}) scale({pr:.3f}) translate({-cx},{-cy})">{g}</g>'
        if ck<t<ck+.5: q=(t-ck)/.5;o+=f'<circle cx="{cx+70}" cy="{cy+12}" r="{14+62*q:.0f}" fill="none" stroke="#FFF" stroke-width="{10*(1-q):.1f}"/>'
        if .75<t<2.5:
            m=ease((t-.75)/.6);op=1-max(0,(t-2.2)/.3);hx,hy=cx+70+150*(1-m),cy+12+110*(1-m)
            o+=f'<g opacity="{op:.2f}" transform="translate({hx:.1f},{hy:.1f}) scale({1.15*(pr if abs(t-ck)<.2 else 1):.3f})"><path d="{HAND}" fill="#FFF" stroke="{K}" stroke-width="7" stroke-linejoin="round" style="paint-order:stroke"/></g>'
        out(f'cta/c{i:03d}',o)
if __name__=='__main__':
    for d in('bg','bg_light','cta'): os.makedirs(d,exist_ok=True)
    cards();ending();subscribe()
    out('chrome',SH+box(1180,216,682,648,48,'#FFF','s1')+box(1236,676,570,2.5,1,'#DCD4EE')+__import__('lib').A(0,0))
    for n,k in enumerate(A_,1): out(f'p_{n:03d}',SH+photo(k));out(f't_{n:03d}',words(k))
    for i in range(240): out(f'bg/b{i:03d}',moving(i));out(f'bg_light/b{i:03d}',light(i))
    for i in range(0,len(F),90): subprocess.run([sys.executable,'shoot.py']+F[i:i+90],check=True)
    # 自動檢查：字有冇出界；同時出總覽圖 check_N.jpg，每張都要睇
    bg=PI.open('bg/b000.png').convert('RGBA');bg.alpha_composite(PI.open('chrome.png').convert('RGBA'));N=len(A_);bad=0
    for s in range(0,N,54):
        S=PI.new('RGB',(2400,226*9))
        for n in range(s+1,min(N,s+54)+1):
            q=PI.open(f't_{n:03d}.png').convert('RGBA');a=np.array(q)[:,:,3]>40;ys=np.where(a[:575].any(1))[0];xs=np.where(a.any(0))[0]
            if ys.max()>545 or xs.min()<1225 or xs.max()>1812: print('要睇：第',n,'款，字出界');bad+=1
            c=bg.copy();c.alpha_composite(PI.open(f'p_{n:03d}.png').convert('RGBA'));c.alpha_composite(q);m=n-1-s;S.paste(c.convert('RGB').resize((398,224),1),(m%6*400,m//6*226))
        S.save(f'check_{s//54+1}.jpg',quality=92)
    print('畫面齊',N,'款，出界',bad)
