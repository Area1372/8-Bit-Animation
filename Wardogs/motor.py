"""Vehicle artwork for the vocal cut. Vehicle coordinates pivot on the ground."""
from squad import *
@cache
def vehicle(k,i=0,n=0,people=False,door=0):
 p=layer(158,78);d=pen(p);c=teams[i];r=Random(21)
 a,m,h,g=swatches('1d2431 303849 4e5966 8998a4')
 if k=='cover':a,m,h,g=swatches('2c4359 487495 8db4bf e1e4cc')
 if k in ('ural','defender'):a,m,h,g=swatches('222832 3c4238 65694a a3966d')
 if k=='tank':a,m,h,g=swatches('423936 716047 a98b60 e3c68c')
 if k=='tank' and i==5:a,m,h,g=swatches('292e25 485630 808448 bfcc79')
 if k=='apc':a,m,h,g=swatches('343d51 526584 8c9eb5 e1e7df')
 def wheel(x,y,v):
  for j,clr in [(v,K),(v-2,'#343444'),(v-4,K),(v-5,h),(v-6,a),(2,g),(1,K)]:o(d,x,y,j,clr)
  for j in range(8):
   q=j*pi/4+n*pi/16
   for radius,col in [(v-2,'#24222e'),(v-6,g)]:b(d,x+cos(q)*radius,y+sin(q)*radius,2,1,col)
 def pane(x,y,w,v,j):
  b(d,x,y,w,v,K);b(d,x+2,y+2,w-4,v-4,'#253848')
  l(d,x+2,y+v-5,x+w-6,y+2,'#455963',2)
  if people and j and (people is True or people&(1<<j)):
   rider = (0, 6, 7, 0)[j] if people is not True and people&16 else j
   stamp(p,head(rider),x+w*.52,y+v-1,.81)
  b(d,x+1,y+v-1,w-2,1,g)
 def stripe(x,y,w):
  b(d,x,y,w,3,c);b(d,x+w//2-1,y-1,3,5,c)
 if k in ('apc','tank'):
  for y,cl in ((51,K),(53,h),(55,K)):
   poly(d,[(6,y),(124,y),(111,76-(y-51)),(20,76-(y-51))],cl)
  for x in range(21,117,14):wheel(x,65,9)
  for x in range(18+n,112,5):b(d,x,74,3,1,h)
  if k=='tank':
   poly(d,[(4,40),(92,40),(127,49),(123,60),(5,61)],m,K)
   for x in range(6,116,14):
    b(d,x,46,14,15,K);b(d,x+1,47,13,13,m);b(d,x+1,47,12,7,h);b(d,x+2,47,10,1,g);b(d,x+3,50,1,1,K)
   l(d,94,41,123,49,g)
   b(d,32,36,54,6,K)
   b(d,74,26,82,6,K);b(d,76,27,79,3,m);b(d,76,27,73,1,g);b(d,143,25,14,7,a)
   poly(d,[(12,21),(40,20),(46,17),(72,17),(93,27),(81,39),(21,39),(13,34)],m,K)
   poly(d,[(74,19),(91,27),(78,31),(62,34),(43,25)],a)
   l(d,15,22,68,19,g,2);l(d,64,18,90,26,h)
   for x in range(15,47,6):b(d,x,24,5,13,a);b(d,x,24,4,8,h)
   b(d,47,13,17,6,K);b(d,48,13,15,1,g);b(d,51,7,5,7,a);o(d,49,9,4,K);o(d,49,9,2,h)
   l(d,23,21,21,4,K);stripe(50,27,11)
   return p
  poly(d,[(6,25),(98,25),(126,50),(121,61),(8,61),(4,55)],a,K)
  poly(d,[(7,26),(97,26),(119,48),(7,51)],h)
  for j in range(190):
   x=r.randrange(9,110);y=r.randrange(27,49)
   if x<y+65:b(d,x,y,r.randint(2,7),r.randint(1,4),r.choice([g,g,a,m,h]))
  b(d,7,24,89,2,g)
  for x in [11,31,51,71]:b(d,x,28,16,4,a);b(d,x+2,29,11,2,K)
  for x in range(13,108,13):b(d,x,51,11,7,m);b(d,x+1,52,8,1,h)
  for x in (14,82):l(d,x,24,x-3,4,K)
  # Compact rotating radar on the transport roof.
  b(d,52,21,18,4,a)
  b(d,59,12,4,10,K)
  span=(10,7,3,7)[n]
  o(d,61,12,span,K,5)
  o(d,61,12,span-1,'#889cb6',4)
  b(d,61-span,11,2*span,2,C)
  b(d,60,8,2,9,W)
  b(d,95,27,6,8,K);b(d,116,47,6,3,W);stripe(75,39,14)
  if door:b(d,6,34,18,25,K);l(d,6,58,-8,75,g,3)
  return p.crop((0,0,132,78))
 if k in ('ural','defender'):
  b(d,4,52,129,12,K);b(d,5,48,128,6,a)
  if k=='defender':
   poly(d,[(9,38),(9,11),(17,6),(69,6),(76,11),(76,39)],m,K)
   for x in (13,30,47,62):
    pane(x,13,12,9,0);b(d,x,24,1,11,a)
   l(d,13,9,72,9,h,2);b(d,10,29,65,2,h)
  else:
   for y in [30,35]:b(d,6,y,68,4,'#705139');b(d,6,y,68,1,'#b69a69')
   if people:
    for j in range(2):
     if people is not True and not people&(1<<(3-j)):continue
     put(p,head(3-j),19+24*j,18)
     b(d,20+24*j,33,14,7,'#315c97' if j==0 else '#75783a')
  b(d,4,38,72,17,K)
  for y in range(39,54,3):b(d,5,y,70,2,m);b(d,5,y,70,1,h)
  for x in range(5,75,17):b(d,x,30,3,25,a);b(d,x,31,1,22,g)
  poly(d,[(77,57),(77,21),(81,18),(102,18),(106,35),(137,37),(143,46),(142,58)],m,K)
  pane(81,21,21,16,1)
  b(d,77,18,26,2,h);b(d,80,38,23,18,h);b(d,81,39,21,16,m);b(d,83,40,5,2,K)
  b(d,106,36,30,3,h);b(d,109,36,21,1,g)
  stripe(85,46,11);b(d,108,46,32,7,a)
  b(d,108,46,33,2,g);b(d,137,42,6,13,K)
  for x in (137,140):b(d,x,43,1,10,h)
  b(d,133,48,4,5,Y);b(d,137,55,12,5,K);b(d,138,55,10,1,g)
  b(d,76,59,29,5,K);b(d,81,62,18,1,h)
  for x in [22,50,121]:
   o(d,x,62,13,K,10)
   d.arc((x-13,51,x+13,73),196,344,h,width=2)
   wheel(x,63,11)
  return p.crop((0,0,151,75))
 suv=k in ('kodiak','cover')
 if suv:
  poly(d,[(6,59),(6,34),(10,23),(75,23),(94,39),(116,41),(121,48),(121,63),(7,64)],m,K)
  b(d,8,25,67,2,h)
  for x in range(16,67,13):b(d,x,21,4,3,K)
  for x,j in [(11,3),(33,2),(56,1)]:pane(x,27,20,15,j)
  poly(d,[(77,28),(91,40),(77,40)],'#658798',K)
  b(d,8,43,111,15,a);b(d,8,44,108,3,m);b(d,8,42,108,1,g)
  b(d,7,44,3,11,R);b(d,4,53,4,5,R)
  for x in (32,55,78):b(d,x,43,1,17,K);b(d,x+5,46,6,1,g)
  b(d,106,44,14,4,W);b(d,116,48,6,10,K);b(d,106,53,13,2,g)
  b(d,13,60,106,3,K);b(d,113,59,11,2,h)
  stripe(58,51,13)
  xs=(23,98)
 else:
  poly(d,[(4,39),(29,24),(83,24),(90,39),(120,42),(125,60),(5,61)],m,K)
  l(d,6,39,29,25,h,2);b(d,26,23,59,3,h)
  b(d,7,40,115,2,h);b(d,7,58,111,5,K)
  for x,j in [(29,2),(56,1)]:
   pane(x,26,26,15,j)
   b(d,x,41,26,18,K);b(d,x+1,42,24,16,m)
   for t in (1,-1):l(d,x+3,50+6*t,x+22,50-6*t,a,2)
   b(d,x+2,42,22,1,h);b(d,x+4,45,5,1,g)
  if k=='patrol':
   b(d,38,18,36,6,K);b(d,42,11,4,9,h);b(d,57,10,18,12,a)
   b(d,58,11,14,5,m);b(d,70,12,29,3,K);b(d,70,12,22,1,h)
   if people is True or people&8:b(d,40,16,17,7,'#274577');put(p,head(3),40,5)
  elif people:put(p,head(3).resize((12,11),0),15,31)
  b(d,88,21,4,19,K);b(d,88,21,2,16,h);b(d,86,20,7,3,K)
  b(d,111,44,10,6,K);o(d,117,47,2,W);b(d,119,55,9,5,K)
  l(d,85,47,110,47,h,2);b(d,9,45,3,4,R);stripe(11,41,11)
  xs=(23,101)
 for x in xs:
  r0=9 if suv else 10
  o(d,x,62,r0+2,K,r0+1)
  d.arc((x-r0-3,51,x+r0+3,73),190,345,h,2)
  wheel(x,63,r0)
  o(d,x,63,4,'#485462');o(d,x,63,3,'#222c3c');o(d,x,63,1,'#97a8ae')
  for j in range(4):
   ang=n*pi/8+j*pi/2
   b(d,x+3*cos(ang),63+3*sin(ang),1,1,g)
 if door:
  x=57;w=round(23*door/5)
  b(d,x,28,w,31,K);b(d,x+w,27,23-w//2,33,a)
  pane(x+w+1,28,21-w//2,14,0);b(d,x+w+1,42,21-w//2,1,g)
  b(d,x+w+1,43,3,14,h)
 return p.crop((0,0,129,73 if suv else 74))
def car(z,t,k,i,x,y,f=1,s=1,moving=True,rot=0,people=False,door=0):
 if abs(x-160)>170+s*85:return
 p=vehicle(k,i,int(t*18)%4 if moving else 0,people,door)
 d=pen(z)
 if not rot:
  o(d,x,y-1,p.width*.43*s,K,4*s)
  if moving:
   for j in range(9):
    q=(t*1.8+.349*j)%1
    o(d,x-f*(36+q*24)*s,y-(2+(j%4)*3*q)*s,(1-q)*4*s,['#887064','#b79d76','#65565a'][j%3])
 stamp(z,p,x,y-(int(t*8)%2 if moving else 0),s,f,rot=rot)
@cache
def aircraft(k,n):
 p=layer(156,74);d=pen(p)
 a,m,h,g=swatches('202639 374157 5f7187 a6bfce')
 if k in ('su','a10'):
  if k=='su':
   poly(d,[(66,34),(24,4),(34,4),(110,33)],m,K)
   poly(d,[(6,33),(0,22),(12,22),(40,33)],h,K)
   for x in (11,27):
    poly(d,[(x+7,33),(x,10),(x+8,10),(x+26,32)],m,K)
    b(d,x+1,11,7,2,g);b(d,x+8,21,4,3,R)
   poly(d,[(4,33),(64,30),(99,26),(123,28),(155,36),(121,39),(108,39),(83,44),(5,42)],h,K)
   poly(d,[(122,29),(151,36),(125,38)],'#e2e3d8')
   poly(d,[(91,28),(103,21),(115,21),(127,30)],a,K)
   l(d,96,26,106,22,g);b(d,112,22,2,6,h)
   poly(d,[(8,38),(94,36),(80,43),(7,41)],a)
   poly(d,[(54,35),(109,35),(36,67),(25,67),(51,42)],m,K)
   l(d,35,65,100,37,h,2);b(d,6,32,12,9,a);b(d,4,34,4,5,Y)
  else:
   h='#b3c8d2';g='#e6f4eb'
   poly(d,[(78,32),(55,2),(76,2),(101,33)],h,K)
   for x in (6,24):
    poly(d,[(x,38),(x,14),(x+9,14),(x+14,38)],h,K);b(d,x+2,18,7,4,m)
   poly(d,[(4,33),(98,29),(119,24),(139,30),(150,36),(147,41),(80,43),(9,37)],h,K)
   poly(d,[(107,28),(117,19),(127,20),(137,29)],a,K);l(d,113,25,121,21,g)
   l(d,34,36,141,40,'#7a97ae',2)
   for x,y in [(43,13),(34,20)]:
    b(d,x,y,32,16,m);b(d,x+1,y+1,30,11,h);b(d,x+2,y+2,28,2,g)
    o(d,x+32,y+7,7,g,8);o(d,x+33,y+7,5,a,6)
   poly(d,[(79,37),(105,37),(85,69),(59,69)],h,K)
   l(d,83,67,101,39,g,2)
   for j in range(4):b(d,67+4*j,63-j*6,14,2,m)
  return p
 # Narrow articulated tail and disc animated separately from the cabin.
 bird=k=='bird'
 cx=92 if bird else 89
 if bird:
  l(d,9,25,84,28,K,5);l(d,9,25,84,28,m,3)
 else:
  l(d,9,25,85,39,K,7);l(d,9,25,85,38,m,5);l(d,9,23,86,36,h)
 poly(d,[(13,26),(4,5),(10,5),(23,27),(12,43)],m,K)
 b(d,6,6,6,2,g)
 for j in range(4):
  q=n*.61+pi*j/2;l(d,10,24,10+12*cos(q),24+12*sin(q),K,2)
 o(d,10,24,2,h)
 if bird:
  # The pilot sits behind the glass. Riders are layered over the open side.
  l(d,12,24,73,30,K,5)
  l(d,12,23,73,29,h,2)
  o(d,95,37,39,K,21)
  o(d,95,37,37,m,19)
  o(d,121,37,29,K,22)
  o(d,122,36,26,'#396988',20)
  o(d,124,36,22,'#224561',18)
  b(d,118,36,15,17,'#303947')
  b(d,120,37,9,10,'#aa9665')
  put(p,head(6),117,23)
  l(d,125,39,134,43,'#8f987f',3)
  l(d,135,42,144,39,K,4)
  poly(d,[(114,17),(124,17),(140,24),(144,30),(136,26),(124,21)],'#aae7ef')
  l(d,137,23,145,35,'#69bbd9',2)
  l(d,134,27,129,37,'#9bd6e6')
  l(d,114,18,113,52,K,3)
  l(d,114,52,146,45,K,3)
  b(d,65,23,47,30,K)
  b(d,67,25,43,24,a)
  b(d,66,52,47,3,h)
  b(d,80,16,24,5,a)
  for leg in (72,115):l(d,leg,54,leg-5,67,K,4)
  l(d,45,68,135,68,K,3)
  l(d,135,68,146,62,K,3)
  l(d,47,66,136,66,h)
  o(d,141,51,3,K)
  b(d,141,49,2,2,Y)
 elif k=='hawk':
  poly(d,[(45,32),(73,23),(119,23),(143,41),(139,50),(115,55),(70,54)],m,K)
  b(d,72,19,39,9,a);b(d,81,29,24,22,K);b(d,82,29,3,19,h)
  b(d,64,29,11,12,a);b(d,109,28,10,13,K)
  poly(d,[(121,28),(135,40),(121,40)],'#6188a0',K)
  l(d,117,27,136,41,g);b(d,61,42,11,2,C)
  for x in (37,114):l(d,x,34 if x==37 else 52,x,60 if x==114 else 40,K,3);o(d,x,61 if x==114 else 43,4,K)
 else:
  # Angular ochre-green fuselage, long tandem canopy and pronounced wheels.
  a,m,h,g=swatches('222930 424838 787856 b3ad76')
  poly(d,[(15,22),(48,25),(76,34),(73,45),(25,31)],m,K)
  poly(d,[(39,28),(58,19),(99,18),(118,27),(131,36),(152,40),(154,48),(129,55),(73,52),(56,47)],m,K)
  poly(d,[(48,29),(96,35),(149,43),(148,48),(90,44),(67,46)],h)
  poly(d,[(92,18),(103,14),(112,14),(124,25),(133,27),(143,38),(94,35)],K)
  poly(d,[(99,20),(104,16),(111,16),(119,25),(101,25)],'#628698')
  poly(d,[(116,27),(130,28),(138,36),(118,34)],'#779ca7')
  l(d,104,16,111,16,W,2);l(d,119,28,130,29,W)
  b(d,56,21,35,15,a);b(d,58,22,31,8,h);b(d,59,23,25,2,g)
  o(d,88,28,9,K);o(d,88,28,7,h);o(d,89,28,5,a)
  poly(d,[(72,35),(94,35),(73,48),(48,48)],a,K)
  l(d,53,46,88,36,h,2);b(d,53,47,34,6,K);b(d,55,48,30,2,h)
  b(d,95,39,10,3,Y);b(d,142,42,9,4,g)
  b(d,133,52,13,4,a);b(d,142,54,13,3,K)
  for x in (67,120):
   l(d,x,51,x-3,61,K,3);o(d,x-3,61,6,K);o(d,x-3,61,3,h)
  l(d,9,25,2,3,K,4);b(d,7,10,6,4,R)
 l(d,cx,11,cx,23,K,4);b(d,cx-7,10,14,4,a)
 for j in range(2):
  q=n*pi/8+j*pi/2;dx=61*cos(q);dy=5*sin(q)
  l(d,cx-dx,10-dy,cx+dx,10+dy,K,2)
 b(d,8,7,3,2,R if n<3 else W)
 return p
def fly(z,t,k,x,y,s=.4,f=1,rot=0):
 if abs(x-160)>160+90*s:return
 p=aircraft(k,int(t*30)%8)
 if k in ('su','a10'):
  d=pen(z,'RGBA')
  for j in range(3):
   l(d,x-68*f*s,y+j,x-f*(91+19*j)*s,y+j+1,(242,241,216,175-j*42))
 stamp(z,p,x,y,s,f,.5,.5,rot)

# Native sprite coordinates of the side rail, measured from the aircraft centre.
RAIL = (-22, 1, 24)
RAIL_Y = 29
RIDER_SCALE = 1.29

@lru_cache(192)
def occupied_bird(rotor, passengers, side):
 p = aircraft('bird',rotor).copy()
 for offset, passenger in zip(RAIL, passengers):
  if passenger is None:
   continue
  stamp(p,body(passenger,'rest',0,False),78+offset,37+RAIL_Y,RIDER_SCALE,1,.5,44/52)
  b(pen(p),78+offset-7,44,6,3,teams[side])
 if side==4:
  b(pen(p),119,40,9,3,R)
 return p

def little_bird(z,t,x,y,passengers,scale,f=1,bank=0,side=0):
 p=occupied_bird(int(t*30)%8,tuple(passengers),side)
 stamp(z,p,x,y,scale,f,.5,.5,round(bank))

