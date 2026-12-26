"""Builds review/voices_v2_pick.mp4: every line, take A then take B, over its scene. Run from the story folder."""
import subprocess, os, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
SR=44100; F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
L=[('tl_1_mia_bayad_po','c1b','MIA','Bayad po. ... Tay? Sampung taon ka nang patay.'),
('2a_tatay_itago_mo','c1b','TATAY',"Itago mo 'yan."),('2b_lola_bayad','c2a','LOLA','Bayad. Para na po.'),
('tl_3a_mia_teka','c3a','MIA','Teka, diyan na ako. Para po!'),('tl_3b_mia_tay_para','c3b','MIA','Tay, para! Para na!'),
('tl_4a_mia_iniwan','c4a','MIA','Iniwan mo na nga kami, tapos ngayon, ayaw mo pa akong pababain?'),
('4b_tatay_ulan','c4b','TATAY',"Tingnan mo 'yung ulan."),('tl_5a_mia_teka_ako','c4c','MIA',"Teka... ako 'yon?"),
('5b_tatay_hindi_ka_pa','c5b','TATAY','Hindi ka pa rito bababa, anak.'),('6_tatay_walang_bayad','c6a','TATAY','Walang bayad ang anak ko.')]
def load(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
    e=np.array([np.sqrt((a[i:i+2205]**2).mean()) for i in range(0,len(a),2205)]); v=e>e.max()*.06
    g=10**(-20/20)/np.sqrt((e[v]**2).mean())
    return np.tanh(a*g*.9)/.9 if abs(a*g).max()>.9 else a*g   # even loudness, for comparing only
os.makedirs('review',exist_ok=True); t=tempfile.mkdtemp(); au=[]; lst=''; T=0
for n,(k,fr,who,txt) in enumerate(L,1):
    base=Image.open(f'frames/final/{fr}.png').convert('RGB').resize((540,960))
    for tk in 'AB':
        a=np.concatenate([np.zeros(int(.35*SR),np.float32),load(f'audio/takes/{k}_{tk}.mp3'),np.zeros(int(.45*SR),np.float32)])
        N=round(len(a)/SR*25); a=np.pad(a,(0,SR))[:N*SR//25]; au.append(a)
        im=base.copy(); d=ImageDraw.Draw(im,'RGBA'); d.rectangle((0,730,540,960),fill=(0,0,0,190))
        d.text((24,745),f'{n}{tk}',font=ImageFont.truetype(F,64),fill=(255,205,60) if tk=='A' else (110,215,255))
        d.text((170,768),who,font=ImageFont.truetype(F,32),fill='white')
        f=ImageFont.truetype(F,24); y=835; line=''
        for w in txt.split()+[None]:
            if w is None or d.textlength(line+' '+w,font=f)>490: d.text((24,y),line,font=f,fill='white'); y+=34; line=w or ''
            else: line=(line+' '+w).strip()
        p=f'{t}/{n}{tk}.png'; im.save(p); lst+=f"file '{p}'\nduration {N/25}\n"; print(f'{n}{tk} {T:.2f}'); T+=N/25
open(f'{t}/l','w').write(lst+f"file '{p}'\n")
np.concatenate(au).astype(np.float32).tofile(f'{t}/a')
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{t}/l','-f','f32le','-ar',str(SR),'-ac','1','-i',f'{t}/a','-r','25','-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-c:a','aac','-b:a','160k','-t',str(T),'-movflags','+faststart','review/voices_v2_pick.mp4'],check=True)
