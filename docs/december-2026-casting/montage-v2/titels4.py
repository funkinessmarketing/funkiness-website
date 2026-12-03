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

page("t_hook2","""
<div class="abs esp" style="left:70px;top:170px;width:940px;padding:26px 0;border-radius:36px;font-family:P9;font-size:78px;line-height:1.05">SANTA IS CHECKING</div>
<div class="abs esp" style="left:70px;top:305px;width:940px;padding:20px 0 24px;border-radius:36px;font-size:84px;line-height:1.05"><span style="font-family:P9">YOUR </span><span class="pink" style="font-size:96px">MARKETING.</span></div>
<div class="abs" style="left:120px;top:468px;width:840px;padding:14px 0 12px;border-radius:30px;background:#f21b7a;color:#f7efe7;font-family:P9;font-size:42px;letter-spacing:2px">FOR CURA&Ccedil;AO BUSINESSES</div>
<div class="abs" style="left:220px;top:552px;width:640px;padding:12px 0 10px;border-radius:30px;background:#f7efe7;color:#3a251b;font-family:P9;font-size:36px;letter-spacing:2px">WHO&rsquo;S READY FOR 2027?</div>""")
page("t_anim",'<div class="abs" style="left:40px;top:1560px;width:1000px;font-family:P8;font-size:30px;letter-spacing:4px;color:#f7efe7;text-shadow:0 2px 8px #000">ANIMATIC: SANTA&rsquo;S SLEE-CLIP VOLGT</div>')
