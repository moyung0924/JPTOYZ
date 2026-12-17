import json,numpy as np,subprocess,config,os,re
from scipy.io import wavfile
SR=48000;S=json.load(open('sched.json'));n=int(S[-1][2]*SR);db=lambda d:10**(d/20)
def load(p,ch):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ar','48000','-ac',str(ch),'_t.wav'],check=True);return wavfile.read('_t.wav')[1].astype(float)/32768
def lufs(x):
    wavfile.write('_l.wav',SR,(np.clip(x,-1,1)*32767).astype(np.int16));t=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','_l.wav','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True,encoding='utf-8').stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1])
st=lambda v:np.stack([v,v],1)
m=load('music.wav',2)[:n];m*=db(config.MUSIC_LUFS-lufs(m)) # 音樂
o=st(load('open.mp3',1));o*=db(-16-lufs(o));e=st(load('end_voice.mp3',1));e*=db(-16-lufs(e));ES=config.END_VOICE # 人聲 -16
V=np.zeros((n,2));V[int(.2*SR):int(.2*SR)+len(o)]+=o;D=[(int((S[-1][1]+w)*SR),e[int(a*SR):int(b*SR)]) for a,b,w in ES]
for p,x in D: V[p:p+len(x)]+=x
g=np.ones(n);g[:int(config.OPEN_VOICE*SR)]=db(-config.DUCK);
for p,x in D: g[p-int(.2*SR):p+len(x)]=db(-config.DUCK) # 有人聲再細 5 dB
k=int(.4*SR);c=np.cumsum(np.r_[np.full(k,g[0]),g]);g=(c[k:]-c[:-k])/k
t=np.arange(int(.12*SR))/SR;pop=np.sin(2*np.pi*(420*t+1900*t**2))*np.exp(-34*t)*np.minimum(1,t/.004)*.035
for _,s,_ in S[1:]: i=int((s+.05)*SR);V[i:i+len(pop)]+=pop[:,None]
X=m*g[:,None]+V;fo=int(.5*SR);X[-fo:]*=np.linspace(1,0,fo)[:,None]
wavfile.write('mix.wav',SR,(np.clip(X,-1,1)*32767).astype(np.int16));print('peak',np.abs(X).max())
O=f'{config.NAME}_日本迷_v{config.VER}.mp4';assert not os.path.exists(O)
subprocess.run(['ffmpeg','-v','error','-i','frames.mp4','-i','mix.wav','-af','alimiter=limit=0.84:level=0','-ar','48000','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',O],check=True);print('DONE',O)
