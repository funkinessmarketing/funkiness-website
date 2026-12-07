import sys
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
a=(int(sys.argv[1]),int(sys.argv[2])); b=(int(sys.argv[3]),int(sys.argv[4]))
def layer(w,col,blur):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.line([a,b],fill=col,width=w); r=w*2
    d.ellipse([b[0]-r,b[1]-r,b[0]+r,b[1]+r],fill=col)
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
Image.alpha_composite(Image.alpha_composite(layer(14,(255,40,40,120),9),layer(4,(255,70,60,255),1)),layer(1,(255,230,220,255),0)).save(sys.argv[5])
