import sys, json, subprocess, numpy as np, re
from sfx import *; import wave
R='/home/user/ai-video-studio/stories/01-hindi-ka-pa-rito-bababa/audio/'
WT=json.load(open(R+'word_timings.json'))
def load(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+f'takes/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
L=[('tl_3a_mia_teka_A',2.75,'mia'),('tl_3b_mia_tay_para_A',6.25,'mia'),('4b_tatay_ulan_A',9.05,'tatay')]
D=15.; n=int(D*SR); o=np.zeros(n); vo=np.zeros(n); out={'mia':[0]*450,'tatay':[0]*450,'caps':[]}
G={0:[4,2],1:[2,2],2:[4]}; KEY={'Para po!','PARA na!','Tay, para!'}
for k,(nm,at,who) in enumerate(L):
    x=load(nm); x=x/np.abs(x).max(); add(vo,x,at,.82)
    env=np.array([np.sqrt((x[int(i/30*SR):int((i+1)/30*SR)]**2).mean()) if int(i/30*SR)<len(x) else 0 for i in range(150)]); env/=env.max()
    W=WT[nm]
    for w,a,b in W:
        vow=re.findall('[aeiou]',w.lower()); f0,f1=int(a*30),int(np.ceil(b*30))
        for f in range(f0,f1):
            v=vow[min(len(vow)-1,int((f-f0)/(f1-f0)*len(vow)))] if vow else 'a'
            if env[f]>.16: out[who][min(449,int(at*30)+f)]={'a':1,'e':2,'i':2,'o':3,'u':3}[v]
    i=0
    for g in G[k]:
        ws=W[i:i+g]; i+=g; txt=' '.join(w[0] for w in ws); nxt=W[i][1] if i<len(W) else ws[-1][2]+.35
        out['caps'].append([txt,at+ws[0][1]-.04,at+nxt-.04,int(txt in KEY)])
json.dump(out,open('src/jeep/voice.json','w'))
t=np.arange(n)/SR
ins=np.interp(t,[0,2.55,2.65,12.95,13.05,15],[1,1,.62,.62,1,1])            # outside louder, muffled inside
r=rain(D,3); rv=rain(D,9)[::-1]; x=np.interp(t,[0,10.4,11.3,15],[0,0,1,1]); add(o,(r*(1-x)+rv*x)*ins*np.interp(t,[0,10.4,10.9,11.6,15],[1,1,.35,.9,.9]),0,.05)
add(o,engine(D,5)*np.interp(t,[0,2.6,2.7,10.6,11.4,13,15],[1,1,.7,.7,.25,.6,.25]),0,.05)
def knock(s): m=int(.16*SR); q=np.arange(m)/SR; return (np.sin(6.283*190*q)*.9+np.sin(6.283*410*q)*.5+band(m,500,3000,s)*.3)*np.exp(-q*34)
for f in range(14,84,9): add(o,knock(f),6.1+(f+3)/30,.34)
add(o,hit(),10.95,.3); add(o,rustle(.45),3.45,.05)
m=o*(1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4800)/4800,'same')*6,0,1))+vo
m*=np.interp(t,[0,.12,14.6,15],[0,1,1,0]); m=np.tanh(m*1.02); m*=.93/np.abs(m).max()
w=wave.open('public/jeep/mix.wav','w'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes()); print(out['caps'])
