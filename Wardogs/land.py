from route import *
from interiors import *
from motor import *
from landmarks import parking,hospital,planter,ward,hospital_lookout

zones = [
 (-500,'dawn','base'),(270,'day','road'),(1070,'day','church'),(1690,'day','road'),
 (2080,'day','city'),(2920,'day','plain'),(3500,'day','city'),(4180,'fog','trees'),
 (4710,'fog','plain'),(4780,'day','plain'),(5390,'day','town'),(5650,'day','city'),
 (6100,'gold','city'),(6900,'gold','road'),(7220,'end','flowers'),(9040,'end','flowers')]
POOL=2580
RETURN=6290

def rubble(d,x,y,w):
 rng=Random(86)
 for j in range(w):
  a=x+rng.randrange(w)
  h=rng.randrange(2,7)
  b(d,a,y-h,rng.randrange(3,8),h,rng.choice(['#726961','#464452','#a09785']))
  b(d,a,y-h,3,1,'#d0c3a7')

@cache
def building(kind):
 p=hall(kind).convert('RGBA')
 d=pen(p)
 if kind=='pool':
  # A dry, stepped tiled basin and a jagged opening to the street behind it.
  b(d,0,131,640,50,'#8ba9ac')
  for x in range(0,640,9):
   b(d,x,134,1,46,'#6c8996')
  for y in range(134,180,6):
   b(d,0,y,640,1,'#516d81')
  for x in range(41,640,83):
   b(d,x,135,6,45,'#355972')
   b(d,x-7,139,20,4,'#355972')
  for y,col in [(130,'#eae2bc'),(133,'#2b475a'),(155,'#47647b'),(159,'#687683'),(162,'#bac7bf')]:
   b(d,0,y,640,3,col)
  for x in [24,201,378,535]:
   for j in [0,14]:
    b(d,x+j,119,3,37,K)
    b(d,x+j,118,1,37,'#f3f0cd')
   for j in range(5):b(d,x,126+j*6,15,2,'#e1e0d2')
  for offset in (32,354):
   pts=[(0,129),(4,109),(1,92),(12,91),(14,74),(27,75),(30,68),
        (51,68),(52,80),(64,81),(65,94),(74,97),(72,119),(77,129)]
   outline=[(a+offset,y) for a,y in pts]
   d.line(outline,'#202937',8)
   d.line(outline,'#a39682',5)
   d.polygon(outline,(0,0,0,0))
   rubble(d,offset,135,74)
  for x in [176,490]:
   b(d,x+28,86,4,44,'#dcdccb')
   b(d,x+7,84,45,4,'#ffcf65')
 else:
  hospital(p)
  ward(p)
  hospital_lookout(p)
 return p

def park(d,x):
 # Central granite outcrop with sunlit facets, moss, benches and path lamps.
 for a in (x-157,x+130):
  b(d,a,104,31,17,K)
  for j in range(3):b(d,a+1,105+j*5,29,3,'#c37c46')
  for h in [2,26]:b(d,a+h,119,3,13,K)
  b(d,a-7,61,3,71,K)
  b(d,a-10,56,10,10,K)
  b(d,a-9,57,8,7,'#ffe495')
 def facet(pts,c):
  poly(d,[(x+round(a*.24),136-round((136-y)*.75)) for a,y in pts],c)
 facet([(-65,136),(-62,100),(-45,72),(-24,71),(-13,55),(21,57),(45,73),(62,112),(55,137)],'#202633')
 facet([(-61,117),(-59,99),(-43,75),(-21,73),(-11,58),(20,60),(42,75),(58,110),(49,134),(-37,132)],'#636070')
 facet([(-59,99),(-44,75),(-19,74),(-11,58),(20,60),(7,70),(-20,84),(-28,109)],'#bab29f')
 facet([(7,70),(20,60),(41,76),(30,100),(5,89)],'#868493')
 facet([(-20,84),(7,70),(4,89),(-7,101),(-14,117),(-28,109)],'#948c8a')
 facet([(30,100),(41,76),(56,112),(45,131),(4,132)],'#454253')
 for j in range(30):
  a=x-15+(j*23)%28
  b(d,a,124+round(6*sin(j)),8,4,'#414f38')
  b(d,a,124+round(6*sin(j)),5,1,'#aab657')

@cache
def world(depth):
 origin=zones[0][0]
 z=layer(round((zones[-1][0]-origin)*depth),180)
 d=pen(z)
 for (start,m,k),(end,_,_) in zip(zones,zones[1:]):
  left=round((start-origin)*depth)
  right=round((end-origin)*depth)
  p=middle(m,k) if depth<1 else terrain(m,k)
  for a in range(left,right,640):
   put(z,p.crop((0,0,min(640,right-a),180)),a,0)
 if depth<1:
  # Continue the distant forest behind the ward, with crowns crossing the tile boundary.
  edge=round((4180-origin)*depth)
  left=round((3500-origin)*depth)+121
  z.paste((0,0,0,0),(left,0,edge,180))
  rng=Random(875)
  for k in range(2):
   for x in range(left,edge,8):
    q=e(x,left,edge)
    height=round(48+q*39+rng.randint(-11,16)-k*11)
    pine(d,x,130,height,('#456175','#30495c')[k],('#668190','#476277')[k])
  for off,h in [(-309,71),(-275,84),(-239,77),(-198,74),(-164,92),(-138,83),(-109,106),(-82,94),(-47,115),(-12,102),(9,111)]:
   q=e(off,-200,0)
   colors=[shade(a,b1,q) for a,b1 in zip(('#294052','#365463','#527064','#85a185'),('#182338','#25394b','#3f5757','#80a689'))]
   broad(d,edge+off,134,h,rng,colors,off==-82)
  return z
 for j,val in enumerate(range(3115,3520,25)):
  broad(d,val-origin,129,65+j*19%36,Random(val),['#273e43','#426559','#678452','#97ac59'])
 for val in (3130,3193,3264,3324,3392,3455,3512):
  broad(d,val-origin,138,93+val%19,Random(val),['#172d32','#335042','#82923b','#c5ba52'],val%2)
 park(d,3306-origin)
 for pos in (3404,3480):
  planter(d,pos-origin,139)
 for pos,kind,w in [(POOL,'pool',565),(3560,'ward',610),(RETURN,'pool',565)]:
  left=pos-origin
  put(z,building(kind).crop((0,0,w,180)),left,0)
  for a in ((left,left+w-6) if kind=="pool" else ()):
   b(d,a,0,7,133,K)
   b(d,a+1,0,3,133,'#637988')
   for h in range(62,130,12):b(d,a+1,h,5,5,Y)
 # Let roadside detail overlap the floor at both ends of the cutaway.
 for a in (3529,4166,4206):
  x=a-origin
  if a>4100:
   broad(d,x,137,78 if a==4166 else 98,Random(a),['#1c2836','#293e4b','#455965','#718770'])
  for j in range(24):
   xx=x+j*2-20
   l(d,xx,153+j%14,xx+3,148+j%9,'#566048' if a<4100 else '#374855',2)
 # Break the pavement edge into staggered tiles and leaf litter.
 rng=Random(230)
 for row in range(4):
  start=4170-origin
  y=132+12*row
  w=(18,9,4,0)[row]
  if w:
   b(d,start,y,w,12,'#495964')
   b(d,start,y,w,1,'#293746')
   b(d,start+w-1,y,1,12,'#293746')
  for j in range(35):
   x=start+w+rng.randint(-10,19)
   yy=y+rng.randrange(12)
   b(d,x,yy,rng.randint(1,5),1,rng.choice(['#243348','#364e4e','#5a7162','#728176']))
   if j%5==0:l(d,x,yy,x+rng.randint(-3,3),yy-rng.randint(2,6),'#486554')
 for pos,name in [(99,'SAFE ZONE'),(2090,'Sabatulo')]:
  x=pos-origin
  b(d,x,70,4,61,K)
  b(d,x+1,75,1,55,'#939492')
  w=6*len(name)+14
  b(d,x-w//2,69,w,19,K)
  b(d,x-w//2+1,70,w-2,16,'#d4d9bd')
  b(d,x-w//2+3,72,w-6,12,'#31585a')
  say(z,x,74,name)
 for entrance,length in ((POOL,360),(RETURN,720)):
  parking(z,entrance-origin,length)
 return z

def vista(t,cam):
 if t<138:
  a,h,q=('dawn','day',e(t,0,16)) if t<70 else ('day','fog',e(t,91,110))
 else:
  a,h,q=('day','gold',e(t,156,186)) if t<222 else ('gold','end',e(t,227,247))
 dy=round(126*(1-e(t,142.68,146.26))) if 138<=t<147 else 0
 def horizon(color):
  p=sky(color,round(235-151*e(t,150,245)),round(55+18*e(t,193,245))).copy()
  strip(p,ridge(color,'plain'),cam*.18,dy)
  return p
 z=Image.blend(horizon(a),horizon(h),q)
 for depth in (.67,1):
  x=round((cam-zones[0][0])*depth)
  put(z,world(depth).crop((x,0,x+320,180)),0,dy)
 return z

def detail(z,t,cam):
 d=pen(z)
 if 107<t<137:
  strength=window(t,107,115,136,137)
  d=pen(z,'RGBA')
  for j in range(104):
   x=(j*83-t*49)%328
   y=(j*39+t*(137+35*(j%3)))%192
   l(d,x,y,x-3,y+10,(163,219,249,round(85*strength)))
 if t>245:
  for i in range(17):
   x=(i*53-round(cam*1.33))%420-44
   flower(d,x,186,round((19+i*9%20)*e(t,245,248)),3*sin(t+i))

