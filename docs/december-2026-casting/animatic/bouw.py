import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R='../../..'
G='../graphics'
W,H=1080,1920
F=lambda s: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s)
CREAM=(247,239,231); ESP=(58,37,27); PINK=(242,27,122)
def wrap(d,t,font,maxw):
    out=[];line=''
    for w in t.split():
        if d.textlength((line+' '+w).strip(),font=font)<=maxw: line=(line+' '+w).strip()
        else: out.append(line); line=w
    out.append(line); return out
def card(n,title,desc,bron,fn):
    im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
    d.rectangle([60,60,W-60,H-60],outline=ESP,width=6)
    d.text((120,260),f'SHOT {n}',font=F(150),fill=PINK)
    y=480
    for l in wrap(d,title,F(84),W-240): d.text((120,y),l,font=F(84),fill=ESP); y+=100
    y+=40
    for l in wrap(d,desc,F(52),W-240): d.text((120,y),l,font=F(52),fill=ESP); y+=66
    d.text((120,H-420),'PLACEHOLDER: '+bron,font=F(44),fill=PINK)
    im.save(fn)
def still(src,fn,crop=None):
    im=Image.open(src).convert('RGB')
    if crop: im=im.crop(crop)
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1))
    x=(im.width-W)//2; y=(im.height-H)//2
    im.crop((x,y,x+W,y+H)).save(fn)
def overlay(fn,out,label,txt=None):
    im=Image.open(fn).convert('RGB'); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,90],fill=(0,0,0)); d.text((30,22),label,font=F(40),fill=(255,255,255))
    if txt:
        f=F(92); lines=txt.split('\n'); y=1000
        for l in lines:
            w=d.textlength(l,font=f); x=(W-w)/2
            for dx in(-4,0,4):
                for dy in(-4,0,4): d.text((x+dx,y+dy),l,font=f,fill=ESP)
            d.text((x,y),l,font=f,fill=CREAM); y+=110
    im.save(out)
# bronbeelden
still(f'{R}/docs/black-friday-2026/productie/refs/start-jeep.png','b3.png')
still(f'{R}/Marketing Jeep.jpg','b9.png',crop=(300,2100,2000,4032))
still(f'{R}/jeep-street.jpg','b10.png')
card(1,'Close-up geit met gewei-bandje kauwt een rood tuig','Echte of AI-geit, vaste camera.','AI-clip geit',  'b1.png')
card(2,'Santa, droog, schrijft op klembord','Medium close, pen zakt. Reeks van 3 hergebruikt in 4, 5 en 8.','AI-clip Santa','b2.png')
card(4,'Leguaan op muurtje. Santa kijkt op zijn horloge','Leguaan beweegt niet. Hergebruik Santa uit shot 2.','AI-clip leguaan','b4.png')
card(5,'Warawara kijkt, draait weg, vliegt op','Santa: pen blijft hangen.','AI-clip warawara','b5.png')
card(6,'Panter op het Jeepdak geeuwt','Gevlekte panter, rustig, kijkt weg.','AI-clip panter','b6.png')
card(7,'Daisy kijkt op van laptop, zijprofiel','Start vanuit echt beeld van Daisy. Nooit in de lens.','AI-edit op echt beeld','b7.png')
card(8,'Santa draait langzaam zijn hoofd naar de Jeep','Stilte voor de twist.','AI-clip Santa','b8.png')
sh=[ # nr,duur,bestand,label,tekst
(1,1.8,'b1.png','1 geit',None),
(2,2.2,'b2.png','2 Santa klembord',None),
(3,3.0,'b3.png','3 wide Jeep + Daisy + panter (echte Jeep, panter komt via AI)',None),
(4,3.0,'b4.png','4 leguaan + Santa',None),
(5,3.5,'b5.png','5 warawara',None),
(6,2.0,'b6.png','6 panter geeuwt',None),
(7,1.5,'b7.png','7 Daisy kijkt op',None),
(8,2.5,'b8.png','8 Santa draait hoofd',None),
(9,2.5,'b9.png','9 grille met gewei + rode neus (EEN belletje)',None),
(10,3.0,'b10.png','10 Jeep rijdt weg, silhouetten',None),
(11,2.5,'../graphics/klembord.png','11 klembord',None),
(12,1.5,'../graphics/eindkaart.png','12 eindkaart',None),
(13,1.0,'../graphics/laatste.png','13 slotbeeld',None)]
t=0; parts=[]
for n,dur,f,lab,tx in sh:
    text=None
    if n in (1,2): text='AUDITION DAY\nON CURAÇAO'
    fn=f'o{n}.png'
    overlay(f,fn,f'{t:04.1f} s  {lab}',text)
    parts.append((fn,dur)); t+=dur
with open('lijst.txt','w') as L:
    for fn,dur in parts: L.write(f"file '{fn}'\nduration {dur}\n")
    L.write(f"file '{parts[-1][0]}'\n")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','lijst.txt','-vf','fps=24,format=yuv420p','-t','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','animatic-casting.mp4'],check=True)
print('klaar',t)
