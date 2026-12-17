# 一首歌循環到尾；每款 BEATS 拍，轉圖落喺拍子上；順手印出 YouTube 時間表
import json,subprocess,numpy as np,config as C
from scipy.io import wavfile
SR=48000;T=60/C.BPM;S=[];t=0;n=0;CH=[(0,C.GROUPS[0][0])]
def a(k,b):
    global t
    S.append((k,round(t,5),round(t+b*T,5)));t+=b*T
a('op',12)
for i,(g,card,ks) in enumerate(C.GROUPS):
    if i: CH.append((t,g))
    if card: a('jan',4)
    for _ in ks: n+=1;a(f'n{n}',C.BEATS)
CH.append((t,C.END[1]));a('end',24);json.dump(S,open('sched.json','w'));N=round(t*SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',C.MUSIC,'-ac','2','-ar','48000','_m.wav'],check=True)
w=wavfile.read('_m.wav')[1]/32768;L=round(C.LOOP*SR);h=round(C.HEAD*SR);w=w[h:h+L];assert len(w)==L,'歌短過一轉'
X=np.tile(w,(N//L+1,1))[:N];f=round(2.5*SR);X[-f:]*=np.linspace(1,0,f)[:,None];X/=np.abs(X).max()/.9;wavfile.write('music.wav',SR,(X*32767).astype(np.int16))
print(f'全長 {int(t//60)}:{t%60:04.1f}','' if t>=480 else '⚠ 唔夠 8 分鐘：加產品，或者 BEATS 加大')
for s,g in CH: print(f'{int(s//60)}:{int(s%60):02d} {g}')
