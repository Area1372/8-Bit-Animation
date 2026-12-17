"""Location art shared between the approach and the return."""
from motor import *

def apartment(d,x):
 # The open top-floor window is also the matte for the distant observer.
 b(d,x-52,54,105,74,K)
 b(d,x-51,55,103,72,'#62636b')
 b(d,x-35,55,86,72,'#b8a38c')
 for y in (62,96):
  for a in (x-30,x-11,x+19):
   w=23 if a==x-11 else 14
   b(d,a-2,y-2,w+4,25,'#e2ca9f')
   b(d,a-1,y-1,w+2,23,K)
   if a!=x-11 or y!=62:
    b(d,a,y,w,21,'#385061')
    b(d,a,y,w,7,'#7494a0')
    l(d,a+w//2,y,a+w//2,y+21,K)
    l(d,a,y+8,a+w-1,y+8,K)
   b(d,a-3,y+21,w+6,3,'#514749')
   b(d,a-3,y+21,w+6,1,'#f8e0ad')
  for h in range(3):b(d,x-49,y+h*7,11,4,'#353342')
 b(d,x-54,52,109,5,'#373946')
 b(d,x-53,52,107,2,'#eee1be')
 b(d,x-52,89,105,4,'#64575a')
 b(d,x-35,89,87,1,'#fff0cb')
 for a in (-37,39):
  b(d,x+a,56,3,70,'#716158')
  b(d,x+a,56,1,70,'#dbc6a9')

def parking(z,entry,length):
 d=pen(z)
 apartment(d,entry-166)
 b(d,entry-length,129,length,34,'#41414e')
 b(d,entry-length,129,length,3,'#777473')
 b(d,entry-length,132,length,1,K)
 for i in range(length//90):
  x=entry-66-90*i
  l(d,x,133,x-24,161,'#d9cda8',2)
  l(d,x-24,161,x-10,161,'#d9cda8',2)
  b(d,x-63,131,38,4,'#282838')
  b(d,x-62,131,36,2,'#968e80')
  for a in (-58,-35):b(d,x+a,131,6,2,Y)
  if i in (2,5,7):
   o(d,x-41,136,37,K,3)
   stamp(z,vehicle('kodiak' if i==2 else 'humvee',0),x-41,136,.58,-1)
  if length==720 and i==1:
   # Parked at the forward edge of the blue squad's cover.
   o(d,entry-191,140,44,K,4)
   stamp(z,vehicle('cover',0),entry-191,141,.70)
  if i in (1,4,7):
   b(d,x+45,89,4,43,K)
   b(d,x+46,89,1,43,'#bab2a6')
   b(d,x+38,77,18,18,K)
   b(d,x+39,78,16,16,'#cddad5')
   b(d,x+40,79,14,14,'#235780')
   say(z,x+47,82,'P',W)

def planter(d,x,y):
 r=Random(33)
 b(d,x-3,y-6,71,8,'#1d292d')
 b(d,x,y-19,64,19,K)
 b(d,x+1,y-17,62,13,'#99978a')
 b(d,x+1,y-15,62,2,'#6a6561')
 b(d,x+2,y-12,2,8,'#c7c0a6')
 b(d,x+55,y-17,8,14,'#656672')
 for j in range(15):b(d,x+r.randint(3,53),y-r.randint(5,12),2,1,'#7b7d75')
 for a in range(6,61,9):
  leafy_color=['#223638','#426541','#a0a946','#c7c550']
  o(d,x+a,y-20,7,leafy_color[0],6)
  o(d,x+a,y-23,6,leafy_color[1],4)
  for h in range(5):
   xx=x+a+r.randrange(-5,6)
   yy=y-r.randrange(23,30)
   b(d,xx,yy,3,2,r.choice(['#ed8952','#ffe49c','#bdc856','#7f9a41']))
 b(d,x-2,y-20,68,4,K)
 b(d,x-1,y-20,66,3,'#ded0ac')
 b(d,x-1,y-18,66,1,'#aba395')

def hospital(p):
 # Street elevation, with a recessed entrance, roof plant and steel lookout.
 d=pen(p)
 d.rectangle((0,0,639,132),fill=(0,0,0,0))
 for x in (0,220,435):
  b(d,x,63,220,69,K)
  b(d,x+1,64,218,65,'#cec7b3')
  b(d,x+5,65,96,65,'#6c5046')
  b(d,x+108,54,58,77,'#59443d')
  for a in (x+10,x+113):
   b(d,a,69,46,61,'#e1d7bd')
   for y in (73,93,113):
    for j in range(3):
     k=a+3+14*j
     b(d,k,y,12,15,'#282838')
     b(d,k+1,y+2,10,11,'#43606d')
     b(d,k+1,y+3,4,8,'#699199')
     b(d,k,y+5,12,1,'#343948')
     b(d,k,y+14,12,1,'#fff0cc')
  for a in (x+63,x+82,x+173,x+192):
   b(d,a,69,16,59,K)
   for y in range(70,126,14):
    b(d,a+1,y,14,12,'#45515c')
    b(d,a+2,y,4,12,'#6d8e93')
    b(d,a+1,y,14,2,'#9aafad')
  b(d,x,60,220,5,K)
  b(d,x+1,60,218,2,'#e9debd')
  b(d,x+107,51,60,11,'#56483e')
  b(d,x+108,51,58,2,'#e2d7c0')
  for a in (x+17,x+74,x+172):
   b(d,a,52,22,8,'#45434a')
   b(d,a+2,52,18,2,'#a8a89e')
   for j in range(4):b(d,a+3+j*3,55,1,4,'#747677')
  b(d,x+93,105,78,26,K)
  for j in range(5):b(d,x+96+14*j,106,12,24,'#42707c')
  b(d,x+85,98,94,9,'#494449')
  b(d,x+86,99,92,4,'#e2dbc8')
  b(d,x+96,106,4,26,'#d8cbb0')
  b(d,x+158,106,4,26,'#d8cbb0')
  b(d,x+116,72,39,22,'#edead9')
  b(d,x+132,73,7,20,'#27855e')
  b(d,x+125,80,21,6,'#27855e')
 # Sloping glass roof over the link between the wings.
 for x in (212,375):
  poly(d,[(x,60),(x+16,42),(x+76,42),(x+93,60)],'#3c404a',K)
  poly(d,[(x+2,59),(x+17,43),(x+75,43),(x+62,59)],'#779296',K)
  for i in range(7):
   l(d,x+4+9*i,58,x+17+9*i,43,'#354451',2)
   l(d,x+6+9*i,58,x+19+9*i,43,'#b1c3bb')
  l(d,x+9,51,x+68,51,'#38444b',2)
 b(d,0,130,640,4,'#373844')

def ward(p):
 # Three complete bays between two sheltered doorways, at street roof height.
 d=pen(p)
 d.rectangle((198,0,639,179),fill=(0,0,0,0))
 b(d,198,59,384,76,K)
 b(d,199,64,382,65,'#738b89')
 for x in range(198,580,9):b(d,x,65,1,65,'#647979')
 for y in range(67,129,9):b(d,198,y,382,1,'#62787b')
 b(d,198,107,384,21,'#305566')
 b(d,198,107,384,3,'#c1d5b6')
 b(d,198,59,384,6,'#302e3b')
 b(d,198,59,384,2,'#ece3c5')
 b(d,198,130,384,6,'#24293c')
 for j in range(6):
  for i in range(24):
   b(d,198+16*i,134+8*j,16,8,'#303b49')
   b(d,198+16*i,134+8*j,15,7,('#526571','#455867')[(i+j)%2])
 for x in (198,312,426,540):
  b(d,x,64,8,68,'#293645')
  b(d,x+1,66,4,64,'#586d78')
  b(d,x+1,67,1,62,'#879c9c')
 for x in (206,320,434):
  b(d,x+17,68,69,4,'#30404c')
  b(d,x+22,70,58,3,'#fff8ce')
  poly(d,[(x+22,73),(x+80,73),(x+103,126),(x+4,126)],'#869790')
  b(d,x+6,86,35,46,K)
  for a in (x+8,x+24):
   b(d,a,88,15,42,'#466570')
   b(d,a+1,89,13,39,'#577b80')
   b(d,a+3,92,9,13,'#1d3546')
   b(d,a+4,93,7,7,'#80adae')
   b(d,a+8,111,5,2,Y)
  b(d,x+7,80,33,4,'#304354')
  b(d,x+9,81,12,2,C)
  b(d,x+54,81,19,18,'#e3dfc3')
  b(d,x+61,83,5,14,'#c94a40')
  b(d,x+56,88,15,4,'#c94a40')
  for a in (x+78,x+90):
   b(d,a,87,12,44,K)
   b(d,a+1,88,10,40,'#425669')
   b(d,a+3,90,2,34,'#748e92')
  b(d,x+48,117,47,6,'#dad5bb')
  b(d,x+49,113,14,5,W)
  b(d,x+48,123,47,3,'#294458')
  for a in (x+52,x+91):
   b(d,a,126,2,10,'#888f98')
   o(d,a,136,3,K)
 for x in (187,548):
  b(d,x-5,76,47,6,K)
  b(d,x-4,76,45,2,'#c9c0a9')
  for a in (x,x+20):
   b(d,a,82,18,50,'#2f4350')
   b(d,a+2,84,14,41,'#669599')
   l(d,a+3,104,a+14,89,'#9bc4bf',2)
   b(d,a+1,106,16,3,'#354655')
  for j in range(4):b(d,x-3+j*3,131+3*j,42,2,'#a7a89e')
 b(d,579,81,7,53,'#464951')
 for j in range(15):
  b(d,580+j*2,132+j%4*9,5,3,'#76766a')


def hospital_lookout(p):
 d=pen(p)
 x=176
 for a in (0,30):b(d,x+a,20,4,40,'#302e38')
 for y in (23,40):
  l(d,x,y,x+31,y+17,'#413d43',2)
  l(d,x+31,y,x,y+17,'#413d43',2)
  b(d,x-4,y,42,4,K)
  b(d,x-4,y,42,1,'#929692')
 b(d,x-5,9,44,14,'#353540')
 for j in range(5):b(d,x-3+8*j,11,6,7,'#7a9398')
 b(d,x-7,6,48,4,'#252833')
 b(d,x+32,1,2,7,K)
 b(d,x+32,1,2,2,R)
