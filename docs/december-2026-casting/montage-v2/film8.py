import subprocess,os,math,array,random,wave,struct,json
random.seed(5)
M="/Users/daisykuipers/Library/Mobile Documents/com~apple~CloudDocs/Claude Code Projecten/Het Mainframe/docs/december-2026-casting/"
D=M+"drafts/";V=M+"v2/"
B=60/132
# ---------- montagelijst ----------
# naam, bestand, start in clip, beats, groep, extra
S=[
 ("hook",V+"hook-wachtrij-kling.mp4",0.2,3,0,{}),
 ("geit",V+"geit-sprint-kling.mp4",0.35,5,0,{}),
 ("replay",V+"geit-sprint-kling.mp4",1.2,4,0,{"slow":0.6}),
 ("leg",V+"leguaan-kling-final-laser.mp4",0.2,4,1,{}),
 ("b2",D+"finals-720p/B2-santa-horloge-720p.mp4",0.9,2,1,{}),
 ("war",V+"warawara-kling-final-laser.mp4",0.0,7,2,{}),
 ("b3",D+"finals-720p/B3-santa-draait-720p.mp4",1.0,3,3,{}),
 ("jeepA",D+"F-jeep-kerstbal-kling-GOEDGEKEURD.mp4",0.0,4,4,{"jeep":(0.0,1.0)}),
 ("geeuw",V+"geeuw-panter-slinger-kling.mp4",1.4,4,4,{}),
 ("jeepB",D+"F-jeep-kerstbal-kling-GOEDGEKEURD.mp4",1.9,5,4,{"jeep":(1.9,1.0)}),
 ("f2",D+"F2-panter-slinger-kling.mp4",3.3,3,5,{}),
 ("daisy",M+"proefstuk/proefstuk-shot3-1080p.mp4",1.0,7,6,{}),
]
TRS=[("smoothleft",0.2),("smoothleft",0.2),("smoothleft",0.2),("fade",0.25),("fade",0.25),("fade",0.4),("fade",0.25),("fade",0.25)]
SCORE_D=6*B
XF=[d for _,d in TRS]
END_BEATS=11
dur={n:b*B for n,_,_,b,_,_ in S}
END_D=END_BEATS*B+0.25
# starts (naief) en verschuiving door dissolves
t=0.0;naive={}
for n,_,_,b,g,_ in S:
    naive[n]=t;t+=b*B
naive["score"]=t;t+=SCORE_D
naive["end"]=t
grp={n:g for n,_,_,_,g,_ in S};grp["end"]=8;grp["score"]=7
def start(n):
    return naive[n]-sum(XF[:grp[n]])
TOTAL=start("end")+END_D
print("totaal",round(TOTAL,2))
T=lambda n,o=0.0: round(start(n)+o,3)
# ---------- gebeurtenissen (globale tijd) ----------
ev={
 "r1":T("replay",1.15),"r2":T("leg",1.15),"r3":T("war",2.6),"boring":T("geeuw",0.25),"r4":T("jeepB",1.0),
 "laser_g0":T("geit",0.05),"laser_j0":T("jeepB",0.3),"laser_j1":T("jeepB",0.95),
 "score":T("score",0.0),
 "end":start("end"),
}
json.dump(ev,open("timeline.json","w"))
# ---------- AUDIO ----------
SR=44100;N=int(SR*(TOTAL+0.3))
m=array.array('f');m.frombytes(open("mus.f32","rb").read());MN=len(m)//2
LOOPS=32*B;T_J=52*B
L=[0.0]*N;R=[0.0]*N
def musidx(i):
    return i if i/SR<T_J else i-int(LOOPS*SR)
mus0=[0.0]*N;mus1=[0.0]*N
for i in range(N):
    j=musidx(i)
    if 0<=j<MN:mus0[i]=m[2*j];mus1[i]=m[2*j+1]
jp=int(T_J*SR);XFD=int(0.06*SR)
for k in range(XFD):
    a=k/XFD;jo=jp+k
    if jo<MN:
        mus0[jp+k]=m[2*jo]*(1-a)+mus0[jp+k]*a;mus1[jp+k]=m[2*jo+1]*(1-a)+mus1[jp+k]*a
roar_t=T("geeuw",0.2);b3s=T("b3");jeeps=T("jeepA");jstart=jeeps
def gain(t):
    g=0.95
    if t<0.15:g*=t/0.15
    if roar_t<=t<roar_t+1.5:g*=0.18
    elif roar_t+1.5<=t<roar_t+1.8:g*=0.18+0.82*(t-roar_t-1.5)/0.3
    if b3s+0.1<=t<jstart: g*=0.08
    if T("leg",0.1)<=t<T("war",0.0): g*=0.03
    if jstart<=t<jstart+0.3:g*=0.08+0.92*(t-jstart)/0.3
    if t>TOTAL-0.9:g*=max(0,(TOTAL-t)/0.9)
    return g
for i in range(N):
    g=gain(i/SR);L[i]=mus0[i]*g;R[i]=mus1[i]*g
def add(t0,sig,vol=1.0,pan=0.0):
    i0=int(t0*SR)
    for j,s in enumerate(sig):
        i=i0+j
        if i>=N or i<0:break
        L[i]+=s*vol*(1-max(0,pan));R[i]+=s*vol*(1+min(0,pan))
def tone(f,d,dec=8,sq=False,sweep=0):
    n=int(d*SR);o=[];ph=0
    for j in range(n):
        t=j/SR;ff=f+sweep*t/d;ph+=2*math.pi*ff/SR
        s=math.sin(ph)
        if sq:s=1 if s>0 else -1
        o.append(s*math.exp(-dec*t)*min(1,t*400))
    return o
def noise(d,dec=20,lp=0.3):
    n=int(d*SR);o=[];y=0
    for j in range(n):
        y+=lp*(random.uniform(-1,1)-y);o.append(y*math.exp(-dec*j/SR))
    return o
def bells(d=1.2,cnt=14):
    out=[0.0]*int(d*SR+SR)
    for k in range(cnt):
        t0=k*d/cnt;f=random.choice([3520,3951,4186,4699,5274,5919])
        p=tone(f,0.35,9);amp=0.4+0.6*k/cnt
        for j,s in enumerate(p):
            i=int(t0*SR)+j
            if i<len(out):out[i]+=s*amp
    return out
def pop():return tone(300,0.14,14,sweep=700)
def click():return noise(0.012,150,0.9)+tone(2200,0.03,60)
def beep(f=1500,d=0.09):return tone(f,d,4)
def err():return tone(180,0.38,5,sq=True,sweep=-70)
def zap():return tone(2600,0.22,14,sweep=-1800)
def bell(f=880):
    o=tone(f,1.4,3.2)
    for h,v in((1.5,.5),(2.0,.4),(2.76,.25)):
        for j,s in enumerate(tone(f*h,1.4,4)):o[j]+=s*v
    return o
def sigh():
    n=int(0.6*SR);o=[];y=0
    for j in range(n):
        t=j/SR;y+=(0.12-0.1*t/0.6)*(random.uniform(-1,1)-y);o.append(y*(1-t/0.6)*2.0)
    return o
def cym():
    n=int(1.4*SR);o=[];p=0
    for j in range(n):
        x=random.uniform(-1,1);o.append((x-p)*math.exp(-3.2*j/SR));p=x
    return o
def key():return noise(0.02,90,0.6)+tone(1400,0.012,80)
def boing():return tone(420,0.35,6,sweep=380)
def roll(d=1.7):
    out=[0.0]*int((d+0.3)*SR);t=0.0;gap=0.11
    while t<d:
        n=noise(0.05,45,0.7);amp=0.25+0.75*t/d
        for j,x in enumerate(n):
            i=int(t*SR)+j
            if i<len(out):out[i]+=x*amp
        t+=gap;gap=max(0.03,gap*0.88)
    return out
def kick():return tone(55,0.16,16,sweep=-25)
def shaker():return noise(0.045,70,0.8)
def whoosh(d=0.9,peak=0.45):
    n=int(d*SR);o=[];y=0
    for j in range(n):
        t=j/n;lp=0.03+0.35*math.sin(math.pi*t)
        y+=lp*(random.uniform(-1,1)-y);o.append(y*math.sin(math.pi*t)**1.3*2.2)
    return o
def dier(f,ss,dur_,gain_,fade=0.04,af=None):
    cmd=["ffmpeg","-v","error","-ss",str(ss),"-t",str(dur_),"-i",f]+(["-af",af] if af else [])+["-ac","1","-ar",str(SR),"-f","f32le","-"]
    raw=subprocess.run(cmd,capture_output=True).stdout
    a=array.array('f');a.frombytes(raw);a=list(a)
    pk=max(abs(x) for x in a) or 1
    nf=int(fade*SR)
    for i in range(len(a)):
        w=min(1,i/nf if nf else 1,(len(a)-i)/nf if nf else 1)
        a[i]=a[i]/pk*gain_*w
    return a
# hook
add(0.0,bells(1.5,18),0.30);add(0.2,pop(),0.45)
add(T("hook",0.9),click(),0.7);add(T("hook",0.95),beep(1800,0.12),0.5)
# geit: laser, mèèh + wegsprint
for k in range(4):add(T("geit",0.0+0.15*k),noise(0.05,60,0.12),0.9,-0.2)
add(T("geit",0.05),zap(),0.5);add(T("geit",0.12),beep(1500),0.5)
add(T("geit",0.85),dier(M+"sfx/geit-meh.mp3",0.0,0.9,0.8),1.0,-0.1)
add(T("geit",0.9),whoosh(1.1),0.55,-0.3)
for k in range(8):add(T("geit",0.95+0.1*k),noise(0.03,70,0.5),0.45,-0.3)
add(T("geit",1.9),boing(),0.35)
# replay: slow, diepe mèèh, whoosh
add(T("replay",0.0),whoosh(0.8),0.5)
add(T("replay",0.35),dier(M+"sfx/geit-meh.mp3",0.0,0.9,0.7,af="asetrate=44100*0.75,aresample=44100"),1.0,-0.1)
add(ev["r1"],pop(),0.45);add(ev["r1"]+0.02,err(),0.5);add(ev["r1"],kick(),0.9)
# leguaan: stilte, krekel, laser, bliep en foutgeluid
add(T("leg",0.1),dier(M+"sfx/krekel.mp3",5.0,T("war",0.0)-T("leg",0.1),0.5,fade=0.15),0.9)
add(T("leg",0.3),zap(),0.5);add(T("leg",0.37),beep(1500),0.5)
add(ev["r2"],pop(),0.45);add(ev["r2"]+0.03,beep(1100,0.2),0.5);add(ev["r2"]+0.3,err(),0.7)
add(T("b2",0.3),click(),0.5);add(T("b2",0.65),click(),0.5)
# warawara
add(T("war",0.0),zap(),0.5);add(T("war",0.07),beep(1500,0.06),0.5)
add(T("war",1.7),zap(),0.5);add(T("war",1.77),beep(1500,0.05),0.5)
add(ev["r3"],pop(),0.45);add(ev["r3"]+0.02,err(),0.4);add(ev["r3"],kick(),0.9)
add(T("war",2.45),dier(M+"sfx/warawara-roep.mp3",7.6,1.5,0.85),1.0,0.2)
for k in range(9):add(T("war",2.5+0.085*k),noise(0.07,40,0.25),0.7*(1-k/12),0.2)
add(T("war",2.65),bells(0.9,10),0.28,0.3)
add(T("b3",0.1),sigh(),0.45)
# Jeep: Santa's blik loopt, voetstappen en belletjes
add(T("jeepA",0.0),bells(2.0,34),0.35)
for k in range(4):add(T("jeepA",0.15+0.5*k),noise(0.09,28,0.12),0.55,-0.15 if k%2 else 0.15)
# panter geeuwt en brult over de muziek heen
add(T("geeuw",0.2),dier(M+"sfx/panter-brul.mp3",2.35,1.35,1.0),1.1)
add(ev["boring"]+0.05,kick(),0.7)
# drumroll en ta-da voor 2027 READY
add(ev["r4"]-1.7,roll(1.7),0.55)
add(ev["laser_j0"],zap(),0.5)
add(ev["r4"],cym(),0.55);add(ev["r4"],pop(),0.45);add(ev["r4"],kick(),0.9)
for k,f in enumerate((1047,1319,1568)):add(ev["r4"]+0.2*k,beep(f,0.14 if k<2 else 0.28),0.55)
add(ev["r4"]+0.65,bell(1568),0.35)
add(T("f2",0.1),bell(1047),0.35)
t=T("daisy",0.3)
while t<T("daisy",3.0):
    add(t,key(),0.35+0.15*random.random(),0.3);t+=0.09+0.14*random.random()
# scorebord: elke regel met stempelgeluid
SB=T("score",0.0)
for dt in (0.25,0.7,1.15):add(SB+dt,kick(),0.9);add(SB+dt,pop(),0.4)
add(SB+1.65,cym(),0.5);add(SB+1.65,bell(1047),0.4);add(SB+1.65,kick(),0.9)
for k,f in enumerate((1047,1319,1568)):add(SB+1.7+0.15*k,beep(f,0.12),0.5)
# eindkaart
E=ev["end"]
add(E-0.02,cym(),0.5);add(E+0.03,bell(880),0.4)
for dt in (0.0,0.23,0.46,0.68,0.91):add(E+dt,pop(),0.4)
add(TOTAL-1.0,bell(1047),0.45);add(TOTAL-1.0,pop(),0.4)
# ritmelaag (niet in de stilte bij de leguaan)
tt=T("hook")
while tt<T("b3")-0.1:
    if not (T("leg",0.1)<=tt<T("war",0.0)):add(tt+B/2,shaker(),0.10)
    tt+=B
tt=T("jeepA")
while tt<T("score")-0.1:add(tt,kick(),0.22);add(tt+B/2,shaker(),0.12);tt+=B
pk=max(max(abs(x) for x in L),max(abs(x) for x in R));sc=0.9/pk if pk>0.9 else 1
w=wave.open("mix8.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b"".join(struct.pack("<hh",int(max(-1,min(1,L[i]*sc))*32000),int(max(-1,min(1,R[i]*sc))*32000)) for i in range(N)));w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i","mix8.wav","-af","loudnorm=I=-14:TP=-2.6:LRA=7","-ar","44100","mix8-norm.wav"])
print("audio klaar")
# ---------- VIDEO ----------
inputs=[];fc=[];gl={g:[] for g in range(9)}
def seg_filter(i,f,ss,d,extra,n):
    base=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
    if "ramp" in extra:
        rs,sp=extra["ramp"]
        fc.append(f"[{i}:v]split=2[a{i}][b{i}]")
        d1=rs; d2=d-rs
        fc.append(f"[a{i}]trim=start={ss}:duration={d1:.4f},setpts=PTS-STARTPTS,fps=24,{base}[x{i}]")
        fc.append(f"[b{i}]trim=start={ss+rs}:duration={d2*sp+0.1:.4f},setpts=(PTS-STARTPTS)/{sp},fps=24,trim=duration={d2:.4f},setpts=PTS-STARTPTS,{base}[y{i}]")
        fc.append(f"[x{i}][y{i}]concat=n=2:v=1:a=0[s{i}]")
    elif "slow" in extra:
        sp=extra["slow"]
        fc.append(f"[{i}:v]trim=start={ss}:duration={d*sp+0.05:.4f},setpts=(PTS-STARTPTS)/{sp},fps=48,minterpolate=fps=24:mi_mode=blend,trim=duration={d:.4f},setpts=PTS-STARTPTS,{base},eq=saturation=0.75:contrast=1.08,vignette=PI/5[s{i}]")
    elif "jeep" in extra:
        off,_=extra["jeep"]
        z=f"(1+0.16*t/{d:.4f})"
        fc.append(f"[{i}:v]trim=start={ss}:duration={d:.4f},setpts=PTS-STARTPTS,fps=24,crop=800:1422:262:506,scale=1080:1920,scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame,crop=1080:1920:x='(iw-1080)*0.04+7*sin(2*PI*1.7*t)':y='(ih-1920)*0.55+6*sin(2*PI*2.3*t+1)',setsar=1[s{i}]")
    elif "push" in extra:
        z=f"(1+0.28*t/{d:.4f})"
        fc.append(f"[{i}:v]trim=start={ss}:duration={d:.4f},setpts=PTS-STARTPTS,fps=24,{base},scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame,crop=1080:1920:x='(iw-1080)*0.30+9*sin(2*PI*1.7*t)':y='(ih-1920)*0.62+7*sin(2*PI*2.3*t+1)',setsar=1[s{i}]")
    else:
        fc.append(f"[{i}:v]trim=start={ss}:duration={d:.4f},setpts=PTS-STARTPTS,fps=24,{base}[s{i}]")
for i,(n,f,ss,b,g,ex) in enumerate(S):
    inputs+=["-i",f]
    seg_filter(i,f,ss,b*B,ex,n)
    gl[g].append(f"[s{i}]")
k=len(S)
inputs+=["-f","lavfi","-i",f"color=c=0xf7efe7:s=1080x1920:r=24:d={END_D+0.2}"]
fc.append(f"[{k}:v]trim=duration={END_D:.4f},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[s{k}]")
gl[8].append(f"[s{k}]")
inputs+=["-f","lavfi","-i",f"color=c=0x3a251b:s=1080x1920:r=24:d={SCORE_D+0.2}"]
fc.append(f"[{k+1}:v]trim=duration={SCORE_D:.4f},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[sc]")
gl[7].append("[sc]")
gd={}
for g in range(9):
    labs=gl[g]
    if len(labs)>1:fc.append("".join(labs)+f"concat=n={len(labs)}:v=1:a=0[C{g}]")
    else:fc.append(f"{labs[0]}null[C{g}]")
    fc.append(f"[C{g}]fps=24,settb=1/24,setsar=1,format=yuv420p[G{g}]")
    gd[g]=sum(b*B for n,_,_,b,gg,_ in S if gg==g) if g<7 else (SCORE_D if g==7 else END_D)
acc="G0";accd=gd[0]
for g in range(1,9):
    d=XF[g-1];off=accd-d
    fc.append(f"[{acc}][G{g}]xfade=transition={TRS[g-1][0]}:duration={d}:offset={off:.4f}[X{g}]")
    acc=f"X{g}";accd=accd+gd[g]-d
print("videoduur",round(accd,2))
PT=[ev["r1"],ev["r2"],ev["r3"],ev["boring"],ev["r4"]]
z="+".join(f"gte(t,{p:.3f})*exp(-10*(t-{p:.3f}))" for p in PT)
fc.append(f"[{acc}]scale=w='trunc(1080*(1+0.05*({z}))/2)*2':h='trunc(1920*(1+0.05*({z}))/2)*2':eval=frame,crop=1080:1920,eq=saturation=1.04:contrast=1.03,format=rgba[g0]")
cwd=os.getcwd()
ov=[("t_loc",0.1,T("hook",1.3),"pop"),("t_free",0.2,T("hook",1.3),"pop"),
 ("t_badge",T("hook",1.3),T("score",0.0),"pop"),
 ("laser_geit",ev["laser_g0"],ev["laser_g0"]+0.65,"on"),
 ("lb1a",T("geit",0.0),T("replay",0.0),"pop"),("t_replay",T("replay",0.05),ev["r1"],"pop"),("lb1b",ev["r1"],T("leg",0.5),"pop"),
 ("lb2a",T("leg",0.0),ev["r2"]-0.05,"pop"),("lb2b",ev["r2"],T("war",0.0)+0.02,"pop"),
 ("lb3a",T("war",0.0),ev["r3"]-0.05,"pop"),("lb3b",ev["r3"],T("b3",0.0)+0.02,"pop"),
 ("t_loc2",T("jeepA",0.1),T("jeepA",1.7),"pop"),
 ("t_boring2",ev["boring"],T("geeuw",1.7),"pop"),
 ("lb4a",T("jeepB",0.0),ev["r4"]-0.05,"pop"),("laser_jeep",ev["laser_j0"],ev["laser_j1"],"on"),("lb4b",ev["r4"],T("f2",0.2),"pop"),
 ("t_cta",T("f2",0.2),T("daisy",0.9),"pop"),
 ("sb_bg",SB0:=T("score",0.0),T("end",0.0)+0.25,"fade"),("sb_title",SB0+0.05,T("end",0.0)+0.25,"pop"),
 ("sb_r1",SB0+0.25,T("end",0.0)+0.25,"pop"),("sb_r2",SB0+0.7,T("end",0.0)+0.25,"pop"),("sb_r3",SB0+1.15,T("end",0.0)+0.25,"pop"),("sb_r4",SB0+1.65,T("end",0.0)+0.25,"pop"),
 ("e_bg",E,TOTAL,"fade"),("e_head",E+0.0,TOTAL,"pop"),("e_p1",E+0.23,TOTAL,"pop"),("e_p2",E+0.46,TOTAL,"pop"),
 ("e_hs",E+0.68,TOTAL,"pop"),("e_url",E+0.91,TOTAL,"pop"),("t_tag",TOTAL-1.0,TOTAL,"pop")]
start_i=k+2;prev="g0"
for kk,(name,a,b2,st) in enumerate(ov):
    inputs+=["-loop","1","-framerate","24","-t",f"{TOTAL+1:.1f}","-i",f"{cwd}/{name}.png"]
    idx=start_i+kk
    if st=="fade":
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={a:.3f}:d=0.1:alpha=1[p{kk}]")
        fc.append(f"[{prev}][p{kk}]overlay=0:0:enable='between(t,{a:.3f},{b2:.3f})':format=auto[g{kk+1}]")
    else:
        fc.append(f"[{idx}:v]format=rgba[p{kk}]")
        y="0" if st=="on" else f"if(lt(t,{a:.3f}),3000,150*exp(-9*(t-{a:.3f}))*cos(20*(t-{a:.3f})))"
        fc.append(f"[{prev}][p{kk}]overlay=x=0:y='{y}':enable='between(t,{a:.3f},{b2:.3f})':format=auto[g{kk+1}]")
    prev=f"g{kk+1}"
fc.append(f"[{prev}]format=yuv420p[vout]")
open("fc8.txt","w").write(";\n".join(fc))
inputs+=["-i",cwd+"/mix8-norm.wav"]
aidx=start_i+len(ov)
out=M+"film/SANTAS-MARKETING-CHECK-v2.mp4"
cmd=["ffmpeg","-y","-v","error"]+inputs+["-/filter_complex","fc8.txt","-map","[vout]","-map",f"{aidx}:a","-t",f"{TOTAL:.3f}",
 "-c:v","libx264","-preset","medium","-crf","16","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-r","24","-c:a","aac","-b:a","192k","-movflags","+faststart",out]
r=subprocess.run(cmd,capture_output=True,text=True);print(r.returncode,r.stderr[-2500:]);print(out)
