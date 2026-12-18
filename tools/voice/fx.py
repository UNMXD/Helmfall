import numpy as np, subprocess, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=44100
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
def trim(x,th=0.02):
    idx=np.where(np.abs(x)>th)[0]; a=max(0,idx[0]-int(0.01*SR)); b=min(len(x),idx[-1]+int(0.04*SR)); return x[a:b]
def ir(rt=0.75,pre=0.018,lp=2600,seed=1):
    n=int(SR*rt*1.3); t=np.arange(n)/SR; rng=np.random.default_rng(seed)
    noise=rng.standard_normal(n)*np.exp(-6.9*t/rt)
    noise=sosfilt(butter(2,lp,'lp',fs=SR,output='sos'),noise)
    noise=sosfilt(butter(2,180,'hp',fs=SR,output='sos'),noise)
    out=np.concatenate([np.zeros(int(pre*SR)),noise]); return out/np.sqrt(np.sum(out**2))
def process(inp,out,pitch=0.9,wet=0.32,rt=0.75):
    x=trim(load(inp))
    # level the word: quiet syllables come up, the loud attack comes down
    w=int(0.03*SR); env=np.sqrt(np.convolve(x**2,np.ones(w)/w,mode='same'))+1e-6
    env=np.maximum(env,np.max(env)*0.003)
    g=np.clip(0.12/env,0.15,12.0)
    k=int(0.04*SR); g=np.convolve(g,np.ones(k)/k,mode='same')
    gate=(env>np.max(env)*0.01).astype(float); gate=np.convolve(gate,np.ones(k)/k,mode='same')
    x=x*(g*gate+ (1-gate))
    # darker: pitch down via resample (slightly slower too), tame highs, add low body
    n=int(len(x)/pitch); x=np.interp(np.arange(n)*pitch,np.arange(len(x)),x)
    x=sosfilt(butter(2,7000,'lp',fs=SR,output='sos'),x); x=sosfilt(butter(2,70,'hp',fs=SR,output='sos'),x)
    # gentle saturation for grit
    x=np.tanh(x*1.6)/np.tanh(1.6)
    tail=int(SR*rt*0.9); xp=np.concatenate([x,np.zeros(tail)])
    w=fftconvolve(xp,ir(rt))[:len(xp)]
    y=xp*(1-wet*0.5)+w*wet*1.4
    # fade out the tail
    f=int(0.12*SR); y[-f:]*=np.linspace(1,0,f)
    y=y/np.max(np.abs(y))*0.95
    wavfile.write(out+".wav",SR,(y*32767).astype(np.int16))
    subprocess.run(["ffmpeg","-y","-v","error","-i",out+".wav","-ac","1","-b:a","64k",out+".mp3"])
    print(out,round(len(y)/SR,2),"s")
for name,f in [("pinned","/mnt/user-data/uploads/fd1f781c-Pinned.wav"),("petrified","/mnt/user-data/uploads/d5463f8b-Petrified.wav"),("sacrifice","/mnt/user-data/uploads/75c70874-Sacrifice.wav")]:
    process(f,name)
