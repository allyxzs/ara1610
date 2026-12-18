#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACC="#4ade80"; ACC2="#22d3ee"; HERO="optics"; TITLE="ARA 1610 · Optics Bench"; BIG="150"; SUB="Optical rail bench"
def font(sz,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t=0.0):
    W,H=1200,750; img=Image.new("RGB",(W,H),(7,11,20)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H): d.line([(0,y),(W,y)],fill=(7+8*y//H,11+12*y//H,20+18*y//H))
    d.ellipse([-200,-240,420,300],fill=hx(ACC)+(48,)); d.ellipse([840,440,1380,920],fill=hx(ACC2)+(42,))
    d.rounded_rectangle([48,34,640,92],28,fill=(255,255,255,18),outline=(255,255,255,45))
    d.text((72,49),TITLE,font=font(25,True),fill=(238,244,255))
    for i,lab in enumerate(["EN","PT","ES"]):
        x=920+i*74; d.rounded_rectangle([x,34,x+62,92],28,fill=hx(ACC) if i==0 else (255,255,255,20))
        d.text((x+15,50),lab,font=font(20,True),fill=(10,14,24) if i==0 else (220,235,250))
    d.text((52,118),SUB,font=font(29,True),fill=(240,248,255))
    d.rounded_rectangle([48,176,730,692],30,fill=(255,255,255,15),outline=(255,255,255,48),width=2)
    a,b=hx(ACC),hx(ACC2)
    if HERO=="piston":
        x=430+int(90*math.sin(t*6.28))
        d.rounded_rectangle([110,280,560,560],24,outline=a,width=8)
        d.rounded_rectangle([x,255,x+56,585],12,fill=a); d.rectangle([x+56,398,690,442],fill=b)
        for i in range(14): d.ellipse([140+(i*67)%(max(60,x-170)),310+(i*53)%210,162+(i*67)%(max(60,x-170)),332+(i*53)%210],fill=b if i%2 else (255,255,255))
    elif HERO=="cycle":
        d.rounded_rectangle([150,250,640,600],170,outline=a,width=9)
        ang=t*6.28; cx,cy=395+245*math.cos(ang),425+175*math.sin(ang)
        d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=b,outline=(255,255,255),width=4)
        for (x,y,c,lab) in [(395,225,(248,113,113),"Qh"),(395,615,(255,255,255),"Qc"),(660,425,b,"W")]:
            d.ellipse([x-22,y-22,x+22,y+22],fill=c); d.text((x-14,y-13),lab,font=font(20,True),fill=(10,14,24))
    elif HERO=="circuit":
        d.line([(110,300),(360,300),(360,540),(610,540),(610,300),(690,300)],fill=a,width=9,joint="curve")
        d.line([(110,540),(250,540)],fill=b,width=9)
        for i,(x,y) in enumerate([(110,300),(360,540),(610,300),(690,540)]):
            r=18+int(5*math.sin(t*6.28+i)); d.ellipse([x-r,y-r,x+r,y+r],fill=b if i%2 else a,outline=(255,255,255),width=3)
        d.rounded_rectangle([395,272,505,328],10,fill=(11,16,32),outline=a,width=5)
        d.rounded_rectangle([445,512,555,568],10,fill=(11,16,32),outline=b,width=5)
    elif HERO=="field":
        for k in range(3):
            d.arc([110+k*55,240+k*42,680-k*55,620-k*42],90,270,fill=a,width=6)
            d.arc([110+k*55,240+k*42,680-k*55,620-k*42],270,90,fill=b,width=6)
        d.rectangle([95,380,185,480],fill=(248,113,113)); d.rectangle([605,380,695,480],fill=b)
        d.text((125,408),"N",font=font(42,True),fill=(10,14,24)); d.text((635,408),"S",font=font(42,True),fill=(10,14,24))
        ang=-0.7+0.5*math.sin(t*6.28); d.line([(395,430),(395+70*math.cos(ang),430+70*math.sin(ang))],fill=(255,255,255),width=7)
        d.ellipse([382,417,408,443],fill=(255,255,255))
    else: # optics
        d.line([(80,590),(710,590)],fill=(255,255,255,140),width=7)
        d.line([(150,590),(150,320)],fill=b,width=8); d.polygon([(150,300),(128,345),(172,345)],fill=b)
        d.ellipse([370,270,420,570],outline=a,width=8)
        ix=560+int(40*math.sin(t*6.28))
        d.line([(150,320),(395,420),(ix,500)],fill=(255,255,255),width=4)
        d.line([(150,420),(395,420),(ix,420)],fill=(255,255,255,170),width=4)
        d.line([(ix,590),(ix,500)],fill=(248,113,113),width=8); d.polygon([(ix,520),(ix-20,475),(ix+20,475)],fill=(248,113,113))
    d.rounded_rectangle([762,176,1152,692],30,fill=(255,255,255,15),outline=(255,255,255,48),width=2)
    d.text((796,214),"DEMO",font=font(22,True),fill=a)
    d.text((796,258),BIG,font=font(58,True),fill=(255,255,255))
    for i in range(4):
        y=380+i*72; d.rounded_rectangle([796,y,1118,y+52],16,fill=(255,255,255,16))
        d.rounded_rectangle([796,y,796+int((120+i*55)*(0.8+0.2*math.sin(t*6.28+i))),y+52],16,fill=a+(190,) if i%2==0 else b+(190,))
    return img
if __name__=="__main__":
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/12) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=120,loop=0)
    print("assets ok")
