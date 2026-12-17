# 背景一路郁；框、標題唔郁；左圖淡出淡入，右邊只係字換
import cv2,json,subprocess,sys,numpy as np
S=json.load(open(__import__('os').environ.get('SCH','sched.json')));FPS=30;A0,A1=map(int,sys.argv[2:4]);T1=1e9;VO=.2;OPT=list(__import__('config').OPEN_AT)
def rd(n):
    q=cv2.imread(n+'.png',-1);q=cv2.cvtColor(q,cv2.COLOR_BGR2BGRA) if q is not None and q.shape[2]==3 else q;assert q is not None and q.shape[2]==4,n
    al=cv2.merge([q[:,:,3]]*3);return cv2.multiply(q[:,:,:3],al,scale=1/255),al
def over(b,L,a=1.0):
    if a<=0: return b
    P,Al=L
    if a<1: P,Al=cv2.convertScaleAbs(P,alpha=a),cv2.convertScaleAbs(Al,alpha=a)
    return cv2.add(cv2.multiply(b,cv2.bitwise_not(Al),scale=1/255),P)
def join(*Ls): # 幾層合埋一層
    P,Al=Ls[0]
    for p,q in Ls[1:]: iv=cv2.bitwise_not(q);P=cv2.add(cv2.multiply(P,iv,scale=1/255),p);Al=cv2.add(cv2.multiply(Al,iv,scale=1/255),q)
    return P,Al
BG=[cv2.imread(f'bg/b{i:03d}.png')[:,:,:3] for i in range(240)];BL=[cv2.imread(f'bg_light/b{i:03d}.png')[:,:,:3] for i in range(240)];CH=rd('chrome')
CT=[rd(f'cta/c{i:03d}') for i in range(132)];C0=round(4.15*FPS)
OL=[rd(f'op_{i}') for i in(1,2,3)];OB=rd('op_w');CP=rd('cap');JT=rd('jan_t') if any(n=='jan' for n,_,_ in S) else None
def capm(q): # 扭蛋：碌入嚟，跟住輕輕搖
    import math
    e=1-(1-min(1,q/.7))**3;x=720*(1-e);an=-200*(1-e)+(5*math.sin((q-.7)*2.2) if q>.7 else 0)
    M=cv2.getRotationMatrix2D((1530,560),an,1);M[0,2]+=x
    return tuple(cv2.warpAffine(z,M,(1920,1080),flags=cv2.INTER_LINEAR) for z in CP)
def card(n,q): # 片頭／1月新品
    Ls=[OB,capm(q)]
    for L,w in (zip(OL,OPT) if n=='op' else [(JT,-1)]):
        a=min(1,max(0,(q-w+.12)/.22))
        if a>0: Ls.append((cv2.convertScaleAbs(L[0],alpha=a),cv2.convertScaleAbs(L[1],alpha=a)) if a<1 else L)
    return join(*Ls)
EB=rd('end_b');E1=[rd(f'end_{i}') for i in(1,2,3,4)];ST=[rd(f'strip{i}') for i in(0,1)];ET=S[-1][1];P0,P1=S[1][1],S[-1][1]
def ecard(q): # 結尾：讀到邊句出邊句；7.4 秒轉訂閱
    P,Al=EB[0].copy(),EB[1].copy()
    for r,(p,a) in enumerate(ST):
        w=p.shape[1];o=round(q*30)*4;o=(o if r==0 else w-600-o)%w;ix=(np.arange(1920)+o)%w;y=20 if r==0 else 772
        P[y:y+290]=p[:,ix];Al[y:y+290]=a[:,ix]
    z=max(0,min(1,(7.65-q)/.2));z2=max(0,min(1,(q-7.55)/.2))
    Ls=[(P,Al)]
    for L,w,k in((E1[0],-1,z),(E1[1],.45+1.2,z),(E1[2],.45+2.72,z),(E1[3],-1,z2)):
        a=min(1,max(0,(q-w+.1)/.2))*k
        if a>0: Ls.append((cv2.convertScaleAbs(L[0],alpha=a),cv2.convertScaleAbs(L[1],alpha=a)) if a<1 else L)
    i=round((q-8.3)*30)
    if i>=0: # 訂閱掣放大，擺正中；撳完一直留喺度
        M=np.float32([[1.5,0,960-1.5*197],[0,1.5,635-1.5*1001]]);Ls.append(tuple(cv2.warpAffine(x,M,(1920,1080)) for x in CT[min(i,105)]))
    return join(*Ls)
def layer(n):
    if n=='end': return ecard(0),None
    if n[0]=='n': k=int(n[1:]);return rd(f'p_{k:03d}'),rd(f't_{k:03d}')
    if n in('op','jan'): return card(n,9),None
    return (rd('end') if n=='end' else join(rd(n+'_w'),rd(n+'_t'))),None
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','15',sys.argv[1]],stdin=subprocess.PIPE)
prev=pn=None;O,I=5,9 # 淡出 5 格，淡入 9 格
it=lambda n:n is not None and n[0]=='n'
if A0: pn=S[A0-1][0];prev=layer(pn)
for n,s,e in S[A0:A1]:
    Y=layer(n);i0,i1=round(s*FPS),round(min(e,T1)*FPS)
    for i in range(i1-i0):
        j=i0+i;f=BG[j%240] if n!='end' else cv2.addWeighted(BL[j%240],min(1,(i+1)/9),BG[j%240],1-min(1,(i+1)/9),0)
        if prev is None: a0,a1=0,1
        else: a0=max(0,1-(i+1)/O);a1=min(1,max(0,(i+1-O+1)/I))
        c=(1 if it(pn) and it(n) else a0 if it(pn) and i<O else a1 if it(n) else 0) # 框：產品之間一直喺度
        f=over(f,CH,c)
        if a0>0: f=over(f,prev[0],a0)
        if n in('op','jan'): Y=(card(n,i/FPS),None)
        if n=='end': Y=(ecard(i/FPS),None)
        f=over(f,Y[0],a1)
        sw=it(pn) and it(n) # 字：產品之間直接換，唔淡
        if prev and prev[1] and a0>0 and not(sw and i>=O-1): f=over(f,prev[1],1 if sw else a0)
        if Y[1] and (not sw or i>=O-1): f=over(f,Y[1],1 if sw else a1)
        z=j-C0;z=z if z<82 else z+36
        if 0<=z<132 and 'SCH' not in __import__('os').environ: f=over(f,CT[z])
        ff.stdin.write(f.tobytes())
    prev,pn=Y,n
ff.stdin.close();assert ff.wait()==0;print('frames ok')
