from scenery import *
@cache
def hall(k):
 z=Image.new('RGB',(640,180),'#272c41');d=pen(z)
 r=Random(90)
 if k=='apc':
  for x in range(0,640,80):
   b(d,x,30,78,102,'#3a424c')
   b(d,x+3,36,72,80,'#505963')
   b(d,x+6,37,66,2,'#7c878a')
   for y in (40,90):
    for i in range(6):o(d,x+9+12*i,y,1,K)
   b(d,x,51,80,4,'#283139');b(d,x,51,80,1,'#829397')
   b(d,x+25,67,32,5,K)
   b(d,x+27,68,26,3,'#ffcc87')
   b(d,x+58,66,7,28,'#2b363b');b(d,x+60,66,3,25,'#8a433c')
   b(d,x,100,80,27,'#573f40');b(d,x,98,80,4,'#996251')
   b(d,x,119,79,13,K);b(d,x+1,119,78,6,'#775752')
   b(d,x,22,14,95,K);b(d,x+2,31,9,85,'#424856')
   l(d,x,33,x+70,66,'#191e2b',2)
   for j in range(6):b(d,x+12*j,135,7,42,'#43464e')
   b(d,x,154,80,3,K)
   b(d,x+20,20,41,4,'#f6a252')
  return z
 pool=k=='pool'
 b(d,0,20,640,113,'#50717c' if pool else '#7c9491')
 b(d,0,86,640,46,'#24516a')
 b(d,0,91,640,3,'#96c1b6')
 for x in range(0,640,10):
  l(d,x,29,x,131,'#436479' if pool else '#6b807e')
 for y in range(30,133,10):
  l(d,0,y,640,y,'#406074' if pool else '#687d80')
 for x in range(0,640,128):
  b(d,x+12,35,97,2,'#435769');b(d,x+22,37,68,3,'#feffca')
  if pool:
   b(d,x+3,41,119,42,K)
   for i in range(6):
    a=x+5+i*19
    b(d,a,43,17,38,'#81c9d2')
    b(d,a,70,17,10,'#638eaa')
    l(d,a,55,a+13,43,'#b0ebe6',2);b(d,a,61,17,2,'#364757')
   for i in range(120):
    b(d,x+i,104+8*sin(i*pi/30),1,8,'#58c5c6');b(d,x+i,101+8*sin(i*pi/30),1,2,W)
   # Spare lane ropes coiled beside the glazed wall.
   if x in (128,384):
    b(d,x+9,121,34,5,K)
    for a in (x+14,x+36):b(d,a,105,3,19,'#a4b6ac')
    o(d,x+26,110,13,K)
    for rr,cc in [(11,'#d56b39'),(9,'#fff4d6'),(7,'#d56b39'),(5,'#ffefc6'),(3,'#354f64')]:
     o(d,x+26,110,rr,cc)
    for a in (x+14,x+37):o(d,a,126,3,K)
  else:
   b(d,x+11,65,42,68,K)
   for i in (x+13,x+33):
    b(d,i,67,19,64,'#395269');b(d,i,68,18,58,'#496879')
    b(d,i+4,72,11,20,'#182936');b(d,i+6,74,8,12,'#527983')
    b(d,i+6,99,7,2,Y)
   b(d,x+13,57,37,4,'#27494f');b(d,x+15,58,12,2,C)
   b(d,x+72,56,26,26,'#dbdcc1');b(d,x+81,60,8,18,'#c54336');b(d,x+76,65,18,8,'#c54336')
   b(d,x+91,103,8,19,K);b(d,x+92,105,6,16,'#bc463c');b(d,x+92,109,6,4,W)
  b(d,x+116,25,12,107,'#283b50');b(d,x+119,25,6,107,'#496574')
  b(d,x+117,25,2,107,'#668693')
  poly(pen(z,'RGBA'),[(x+23,40),(x+89,40),(x+115,129),(x,129)],(252,255,204,21))
  if k=='ward':
   for i in range(3):
    b(d,x+61+17*i,83,15,49,K);b(d,x+62+17*i,85,13,43,'#324956');b(d,x+63+17*i,86,2,41,'#658885')
   b(d,x+60,81,51,2,W)
   for a in [x+65,x+106]:o(d,a,133,3,K)
 b(d,0,126,640,7,'#162537')
 for j in range(6):
  for i in range(34):
   b(d,i*20,133+8*j,19,7,['#536772','#435464'][(i+j)%2])
 for i in range(135):
  x=r.randrange(640);y=r.randrange(134,168)
  b(d,x,y,4,1,r.choice(['#818f88','#21354b']))
 return z
def room(cam,k):
 z=Image.new('RGB',(320,180));strip(z,hall(k),cam);return z
def desk(z,x):
 d=pen(z)
 b(d,x,135,108,24,K);b(d,x+1,139,106,17,'#935545')
 for j in range(5):
  b(d,x+3+j*21,139,18,15,'#bc7253');b(d,x+4+j*21,140,16,13,'#844d40')
 b(d,x-2,133,112,5,K);b(d,x-1,134,110,2,'#e5bc82')
 b(d,x+29,117,24,14,K);b(d,x+30,118,22,10,'#273745')
 b(d,x+38,130,6,4,K)
 say(z,x+53,143,'+ TRIAGE +',W)
def water(z,t,cam):
 d=pen(z)
 b(d,0,150,320,30,'#187c99');b(d,0,149,320,2,'#c1ffff')
 for j in range(95):
  b(d,(j*37+6*sin(t*4+j)-cam)%350-12,153+(j*17)%27,4+5*sin(j+t),1,[C,'#359fb2','#32537d'][j%3])
 for j in range(17):
  x=j*22-round(cam)%22;y=169+2*sin(t*4+j*.9)
  l(d,x,y,x+23,y+sin(t*4+j),K)
  for i in range(3):b(d,x+i*6,y-2,5,4,R if i else W)
def ladder(z,x):
 d=pen(z)
 for i in (x,x+13):
  d.arc((i,143,i+8,152),180,360,W,width=2);b(d,i+7,147,2,15,W);b(d,i,146,2,5,W)
def stair(z,x,y,n,rail=False):
 d=pen(z)
 for j in range(n):
  a=x+j*8;v=y-j*4
  if not rail:
   b(d,a,v,9,6,K);b(d,a,v,9,2,'#9ba5a2');b(d,a,v+3,7,2,'#40516a')
   if j%4==0:l(d,a,v+5,a+24,v+20,'#333447',3)
  elif j%4==0:
   b(d,a,v-15,2,16,'#f4a835');b(d,a,v-12,2,6,K)
 if rail:
  l(d,x,y-17,x+n*8,y-17-n*4,K,3);l(d,x,y-18,x+n*8,y-18-n*4,Y)
 else:l(d,x,y+25,x+n*8,y+25-n*4,K,4)
def wall(z,x,y,n=4):
 d=pen(z)
 for j in range(n):
  v=y-8*j
  for i in range(3):
   a=x+i*17-4*(j%2)
   b(d,a,v-8,17,8,'#483c49');b(d,a+1,v-7,16,7,'#8e7770');b(d,a+1,v-7,15,1,'#ccb198')
   b(d,a+2+j*2,v-3,3,2,'#756163')
def flag(z,t,x,y,c,h=55):
 d=pen(z);l(d,x,y,x,y-h,K,3);l(d,x+1,y,x+1,y-h,'#beb492')
 for i in range(25):
  a=y-h+2+sin(i*.29-t*6)*2
  b(d,x+2+i,a,1,14,shade(c,K,.16+.14*sin(i*.3-t*6)))
  if i==11 or i==12:b(d,x+2+i,a+3,1,8,W)
  if 8<=i<=15:b(d,x+2+i,a+6,1,2,W)

def fob(z,t,x,y):
 if x < -85 or x>390:return
 d=pen(z)
 x=round(x)
 # Tall lattice mast, asymmetric antenna and stacked equipment cases.
 for dx in (-4,4):
  b(d,x+dx-1,y-106,3,93,K)
  b(d,x+dx,y-106,1,93,'#e3be81')
 for j in range(10):
  h=y-106+9*j
  l(d,x-3,h,x+3,h+8,'#785c48',2)
  l(d,x+3,h,x-3,h+8,'#c6a576')
  l(d,x-4,h,x+4,h,'#584749')
 l(d,x,y-104,x-13,y-117,K,3)
 l(d,x-13,y-117,x+5,y-110,K,2)
 l(d,x-11,y-114,x-1,y-108,'#d7c499')
 poly(d,[(x+2,y-111),(x+10,y-121),(x+10,y-110),(x+4,y-104)],'#364052',K)
 b(d,x-6,y-107,13,4,K)
 b(d,x-6,y-107,5,2,'#ffe478')
 o(d,x,y,48,K,5)
 b(d,x-42,y-5,87,6,'#413c43')
 for a,v,w,h,col in [(-28,33,38,28,'#424b56'),(-41,21,18,16,'#94714d'),(9,26,25,21,'#504b3c'),(-14,19,27,15,'#919b9b'),(18,16,24,12,'#596677')]:
  xx=x+a
  yy=y-v
  b(d,xx,yy,w,h,K)
  b(d,xx+1,yy+1,w-2,h-2,col)
  b(d,xx+2,yy+1,w-4,2,shade(col,W,.45))
  for k in (3,w-6):
   b(d,xx+k,yy+2,2,h-3,'#292935')
   b(d,xx+k,yy+5,2,2,'#cba978')
  b(d,xx+w//2-2,yy+5,5,3,'#ded4b9')
 b(d,x-19,y-30,17,8,K)
 for j in range(3):b(d,x-17+j*4,y-27,2,2,G if j else Y)
 # The cloth descends into the cases and changes hands below the lip.
 blue=t<138 or t>=228.95
 rise=1 if t<138 else 1-e(t,227,228.95) if not blue else e(t,228.95,231.4)
 col='#298bfe' if blue else '#70c445'
 top=y-32-round(61*rise)
 for j in range(32):
  v=top+round(sin(j*.26-t*5)*min(2,j/5)+j*.065)
  h=min(21,y-32-v)
  if h<1:continue
  b(d,x+5+j,v,1,h,shade(col,K,.19+.18*sin(j*.27-t*5)))
  b(d,x+5+j,v,1,1,shade(col,W,.62))
  if 9<=j<=22 and h>=16:
   b(d,x+5+j,v+(4 if 14<=j<=17 else 9),1,12 if 14<=j<=17 else 3,W)
