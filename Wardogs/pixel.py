"""Pixel primitives. Coordinates are in the 320 x 180 game world."""
from PIL import Image,ImageDraw,ImageOps,ImageColor,ImageChops
from math import sin,cos,pi,sqrt,floor
from functools import lru_cache
from random import Random
from font import txt
cache=lru_cache(None)
K='#101423';W='#fff6cf';Y='#ffcf5d';C='#81fff5';R='#ff6849';G='#a6ef64'
teams=[C,C,C,C,'#ff7251','#a3ee5b']
def sat(x):return max(0,min(1,x))
def u(t,a,b):return sat((t-a)/(b-a))
def e(t,a=0,b=1):
 f=u(t,a,b);return f*f*(3-2*f)
def mix(a,b,v):return a+(b-a)*v
def key(t,*keys):
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if t<=b:return mix(x,y,u(t,a,b))
 return keys[-1][-1]
def rgb(c):return ImageColor.getrgb(c) if isinstance(c,str) else c
def shade(a,b,v):return tuple(round(mix(x,y,v)) for x,y in zip(rgb(a),rgb(b)))
def layer(w=320,h=180):return Image.new('RGBA',(w,h))
pen=ImageDraw.Draw
def put(z,p,x,y):
 z.paste(p,(round(x),round(y)),p if p.mode=='RGBA' else None)
def stamp(z,p,x,y,s=1,f=1,ax=.5,ay=1,rot=0):
 if s!=1:p=p.resize((max(1,round(p.width*s)),max(1,round(p.height*s))),0)
 if f<0:p=ImageOps.mirror(p)
 if rot:p=p.rotate(rot,expand=True)
 put(z,p,x-p.width*ax,y-p.height*ay)
def b(d,x,y,w,h,c):
 x=round(x);y=round(y)
 if round(w)>0 and round(h)>0:d.rectangle((x,y,x+round(w)-1,y+round(h)-1),c)
def l(d,x,y,X,T,c,w=1):d.line((round(x),round(y),round(X),round(T)),c,max(1,round(w)))
def o(d,x,y,r,c,h=None):
 if h is None:h=r
 x,y,r,h=map(round,(x,y,r,h))
 if r<=0 or h<=0:b(d,x,y,max(1,r*2),1,c)
 else:d.ellipse((x-r,y-h,x+r,y+h),c)
def poly(d,a,c,ed=None):d.polygon([(round(x),round(y)) for x,y in a],c,outline=ed)
def say(z,x,y,s,c=W,m=1,a=.5,edge=True):
 p=txt(s,c,m,edge);put(z,p,x-2-a*(p.width-4),y-2)
def tile(rows,pal):
 rows=rows.strip().split()
 p=layer(max(map(len,rows)),len(rows));d=pen(p)
 for j,row in enumerate(rows):
  for i,k in enumerate(row):
   if k in pal:d.point((i,j),pal[k])
 return p
def banner(z,x,y,s,col=C):
 w=6*len(s)+8
 b(pen(z),x-w//2,y-2,w,11,K);say(z,x,y,s,col)
def tint(z,col,v):
 if v>0:z.paste(Image.blend(z,Image.new('RGB',z.size,col),sat(v)))
def strip(z,p,cam,dy=0):
 x=-round(cam)%p.width
 for a in range(x-p.width,320,p.width):put(z,p,a,dy)
def swatches(s):return ['#'+q for q in s.split()]
