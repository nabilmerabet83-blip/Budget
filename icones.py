from PIL import Image, ImageDraw
import os
def icon(sz,round_=False):
    S=sz*4;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
    if round_: d.ellipse([0,0,S-1,S-1],fill=(31,111,92,255))
    else: d.rounded_rectangle([0,0,S-1,S-1],radius=S*0.22,fill=(31,111,92,255))
    w0,h0=S*0.24,S*0.32;w1,h1=S*0.76,S*0.70
    d.rounded_rectangle([w0,h0,w1,h1],radius=S*0.06,fill=(255,255,255,255))
    d.rounded_rectangle([S*0.56,S*0.44,S*0.80,S*0.58],radius=S*0.04,fill=(223,241,234,255),outline=(31,111,92,255),width=max(1,int(S*0.015)))
    d.ellipse([S*0.61,S*0.48,S*0.67,S*0.54],fill=(31,111,92,255))
    d.rectangle([w0+S*0.04,h0-S*0.06,w1-S*0.10,h0+S*0.02],fill=(246,245,241,255))
    return im.resize((sz,sz),Image.LANCZOS)
dens={'mdpi':(48,24),'hdpi':(72,36),'xhdpi':(96,48),'xxhdpi':(144,72),'xxxhdpi':(192,96)}
for k,(v,n) in dens.items():
    p=f'icons/mipmap-{k}';os.makedirs(p,exist_ok=True)
    icon(v).save(p+'/ic_launcher.png');icon(v,True).save(p+'/ic_launcher_round.png')
    S=n*4;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([S*0.12,S*0.25,S*0.88,S*0.82],radius=S*0.08,fill=(255,255,255,255))
    d.rounded_rectangle([S*0.55,S*0.42,S*0.92,S*0.64],radius=S*0.05,fill=(0,0,0,0))
    d.ellipse([S*0.64,S*0.48,S*0.74,S*0.58],fill=(255,255,255,255))
    q=f'icons/drawable-{k}';os.makedirs(q,exist_ok=True)
    im.resize((n,n),Image.LANCZOS).save(q+'/ic_stat_budget.png')
