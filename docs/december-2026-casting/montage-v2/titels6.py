import subprocess,os
HERE=os.getcwd()
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS="""
@font-face{font-family:P8;src:url(poppins-800-latin.woff2)}
@font-face{font-family:P9;src:url(poppins-900-latin.woff2)}
@font-face{font-family:PM;src:url(permanent-marker-400-latin.woff2)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
.abs{position:absolute;text-align:center;box-sizing:border-box}
.esp{background:#3a251b;color:#f7efe7}
.pink{color:#f21b7a;font-family:PM}
"""
def page(name,body,bg=None):
    css=CSS if bg is None else CSS.replace("background:transparent","background:"+bg)
    open(name+".html","w").write("<!doctype html><meta charset=utf-8><style>"+css+"</style><body>"+body)
    subprocess.run([CHROME,"--headless=new","--disable-gpu","--hide-scrollbars","--default-background-color="+("00000000" if bg is None else "ffffffff"),"--window-size=1080,1920","--screenshot="+HERE+"/"+name+".png","file://"+HERE+"/"+name+".html"],capture_output=True)



SH="text-shadow:0 3px 10px rgba(30,15,10,.75)"
# vast label bovenin
page("t_badge",'<div class="abs esp" style="left:60px;top:150px;width:960px;height:62px;border-radius:31px;border:3px solid #f21b7a;display:flex;align-items:center;justify-content:center;padding-top:3px;font-family:P9;font-size:26px;letter-spacing:1.5px">FREE MARKETING SCAN <span class="pink" style="font-size:30px;margin:0 12px">for</span> CURA&Ccedil;AO BUSINESSES</div>')
page("t_loc2",f'<div class="abs" style="left:60px;top:228px;width:700px;text-align:left;font-family:P8;font-size:30px;letter-spacing:5px;color:#f7efe7;{SH}"><span style="color:#f21b7a">&#9679;</span> BREEDESTRAAT, CURA&Ccedil;AO</div>')
page("t_free",f'<div class="abs" style="left:40px;top:205px;width:1000px;font-family:P9;font-size:68px;line-height:1.05;color:#f7efe7;{SH}">FREE MARKETING SCAN</div><div class="abs pink" style="left:40px;top:285px;width:1000px;font-size:54px;{SH}">for Cura&ccedil;ao businesses</div>')
def lab(name,num,txt):
    page(name,f"""<div class="abs esp" style="left:200px;top:228px;width:680px;height:80px;border-radius:40px;border:4px solid #f21b7a;display:flex;align-items:center;justify-content:center;gap:14px;padding-top:4px">
<span style="font-family:P9;font-size:30px;letter-spacing:1px">BUSINESS #{num}</span><span style="font-family:P8;font-size:30px;opacity:.7">&middot;</span><span class="pink" style="font-size:34px">{txt}</span></div>""")
for i,(a,b) in enumerate([("SCANNING...","NO STRATEGY"),("SCANNING...","LAST POST: 2025"),("SCANNING...","MAYBE NEXT YEAR"),("SCANNING...","2027 READY &#10003;")],1):
    lab(f"lb{i}a",i,a);lab(f"lb{i}b",i,b)
page("t_boring2",f'<div class="abs pink" style="left:40px;top:235px;width:1000px;font-size:150px;text-shadow:0 6px 0 #3a251b,0 0 30px rgba(58,37,27,.5)">BORING.</div>')
page("t_replay",f'<div class="abs" style="left:60px;top:228px;width:600px;text-align:left;font-family:P9;font-size:44px;letter-spacing:6px;color:#f7efe7;{SH}"><span class="pink" style="font-size:52px">&#9654;</span> REPLAY</div>')
page("t_cta",'<div class="abs esp" style="left:90px;top:1530px;width:900px;height:92px;border-radius:46px;border:4px solid #f21b7a;display:flex;align-items:center;justify-content:center;padding-top:4px;font-family:P9;font-size:34px;letter-spacing:1px">YOUR TURN: <span class="pink" style="font-size:40px;margin:0 12px">FREE SCAN</span> LINK IN BIO</div>')
# scorebord
page("sb_bg","<img src='deco.svg' style='position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.9'>",bg="#3a251b")
page("sb_title",'<div class="abs" style="left:40px;top:300px;width:1000px;font-family:P8;font-size:34px;letter-spacing:8px;color:#f7efe7">FOR CURA&Ccedil;AO BUSINESSES</div><div class="abs" style="left:40px;top:365px;width:1000px;font-family:P9;font-size:108px;line-height:1.0;color:#f7efe7">MARKETING<br><span class="pink" style="font-size:132px">SCORE</span></div>')
rows=[("GOAT","0",False,640),("IGUANA","0",False,780),("WARAWARA","0",False,920),("JEEP","10 &#10003;",True,1090)]
for i,(n,v,win,y) in enumerate(rows,1):
    col="#f21b7a" if win else "#f7efe7"
    size=96 if win else 72
    page(f"sb_r{i}",f'<div class="abs" style="left:140px;top:{y}px;width:800px;text-align:left;font-family:P9;font-size:{size}px;color:{col};display:flex;justify-content:space-between"><span>{n}</span><span class="pink" style="color:{col};font-size:{size+14}px">{v}</span></div>')
