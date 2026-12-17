"""Safe Zone departures, air display and the squad's roadside stop."""
from motor import *
from route import *

@cache
def supply_counter():
 # Prop silhouettes reuse the small inventory sprites.
 p=layer(134,79)
 d=pen(p)
 b(d,4,5,126,74,K)
 b(d,8,10,118,60,'#514439')
 for x in range(9,125,7):
  b(d,x,10,1,49,'#3b3130')
 for y in (12,26,40):
  b(d,8,y+10,118,4,'#2a2428')
  b(d,8,y+10,118,1,'#bc8c55')
  for j in [0,1]:
   stamp(p,guns[(y//14+j+1)%4],26+34*j,y+10,1,1 if j==0 else -1)
  for x in (79,95,111):
   b(d,x,y+2,14,8,K)
   b(d,x+1,y+3,12,6,'#737647' if y!=26 else '#9c6438')
   b(d,x+2,y+3,10,1,'#d0b367')
   for a in (3,6,9):b(d,x+a,y+5,1,3,'#ffe397')
 for x in [4,125]:
  b(d,x,3,5,70,'#927453')
  b(d,x,5,1,66,'#d4aa74')
 b(d,0,0,134,10,K)
 b(d,2,1,130,6,'#6d7760')
 for x in range(3,130,12):
  b(d,x,2,6,6,'#444b3d')
 b(d,12,9,32,2,'#ffe6a2')
 b(d,91,9,32,2,'#ffe6a2')
 return p

def market(scene,t,cam):
 left=-40-cam
 if left < -96:return
 z=layer(134,80)
 x=0

 d=pen(z)
 put(scene,supply_counter().resize((96,44),0),left,86)
 actor(scene,t,6,left+49,128,'rest',-1 if t<1.75 else 1,tag=False)
 b(d,x+1,52,132,28,K)
 b(d,x+3,53,128,3,'#efbf7d')
 b(d,x+4,57,126,20,'#684939')
 for j in range(5):
  a=x+5+25*j
  b(d,a,59,23,16,'#986946')
  b(d,a,60,23,2,'#b58b5a')
  l(d,a,73,a+19,61,'#6a4c38',2)
 for a in (x+9,x+100):
  b(d,a,44,21,8,K)
  b(d,a+1,45,19,6,'#696e40')
  b(d,a+8,46,6,3,Y)

 put(scene,z.resize((96,44),0),left,86)

def returning_bird(z,t):
 # Project the rotor and skids around the longitudinal axis during the roll.
 x=370-86*(t-9.65)
 y=47+20*e(t,10.34,11.65)-18*e(t,12.55,14.1)
 angle=pi*(e(t,10.35,11.47)+e(t,12.61,13.72))
 c,s=cos(angle),sin(angle)
 pitch=11*window(t,10,10.48,11.12,11.65)-10*window(t,12.47,13,13.64,14.27)
 p=aircraft('bird',int(t*30)%8)
 if abs(s)>.16:
  p=p.copy()
  p.paste((0,0,0,0),(26,0,156,15))
  p.paste((0,0,0,0),(43,60,156,74))
  h=round(74*(.71+.29*abs(c)))
  hull=p.resize((156,h),0)
  p=layer(156,156)
  d=pen(p)
  def disc():
   cy=78-32*c
   l(d,92,78,92,cy,K,4)
   for j in range(4):
    a=t*35+j*pi/2
    l(d,92,cy,92+62*cos(a),cy+62*s*sin(a),K,3)
   o(d,92,cy,5,'#86938a',3)
  def rails():
   for side in [-1,1]:
    yy=78+31*c+side*16*s
    for xx in [72,115]:l(d,xx,78,xx-5,yy,K,4)
    l(d,45,yy,135,yy,K,4)
    l(d,135,yy,146,yy-6*c,K,3)
    l(d,47,yy-1,135,yy-1,'#83918b')
  if s>0:rails()
  else:disc()
  put(p,hull if c>=0 else ImageOps.flip(hull),0,78-h/2)
  if s>0:disc()
  else:rails()
 elif c<0:p=ImageOps.flip(p)
 stamp(z,p,x,y,.47,-1,.5,.5,round(pitch))

def flight_line(z,t,cam):

 if t<4.5:
  x=19+94*t
  little_bird(z,t,x,58-17*e(t,2.36,3.9),(0,7,None),.40,bank=-5)
 if t<15:
  lift=e(t,1.5,3.92)
  x=-119-camera(min(t,1.5))+24*e(t,1.5,3.65)+68*window(t,3.36,6.41,6.41,10.3)
  x+=key(t,(8.9,0),(10.9,29),(12.26,134),(14.6,370))
  y=113-81*lift+31*e(t,7.7,10.6)-39*e(t,10.78,11.92)+18*e(t,12.12,13.45)
  pitch=-8*window(t,3.27,4.47,5.49,6.7)-13*window(t,8.93,9.9,10.99,11.51)+19*window(t,10.67,11.31,11.78,12.32)
  if lift<1:o(pen(z),-119-cam,131,38*(1-lift),K,3)
  little_bird(z,t,x,y,(None,0,7),.58-.17*e(t,1.65,5.55),bank=pitch)
 if 9.65<t<15.15:
  returning_bird(z,t)
 if 13.74<t<19.2:
  x=-65+86*(t-13.74)
  y=60-19*e(t,14.2,16.8)
  little_bird(z,t,x,y,(6,8,0),.55,bank=-8+16*window(t,14,15,16,17))

def support_suv(z,t,cam):
 # The same three crew members reappear at the city stop.
 # Truck lane in the distance, then a gradual merge into the foreground.
 x=key(t,(8.72,345),(10.1,391),(12,563),(18.5,1366),(21.25,1637),
       (26.5,2154),(30,2230),(34,2296),(35.6,2310))-cam
 depth=window(t,16,20.95,23.7,32)
 ground=136+15*depth
 scale=.86+.14*depth
 if x < -100 or x>420:
  return
 door=round(5*max(window(t,5.93,6.29,8.31,8.72),window(t,35.43,35.76,37.26,37.64)))
 mask=16
 walkers=[]
 for j,i in enumerate((6,7,0)):
  board=7.18+j*.56
  leave=35.85+j*.47
  if board<=t<leave:
   mask|=1<<(j+1)
  elif t<board:
   q=e(t,board-2.68,board)
   walkers.append((i,x+6-(1-q)*(77+31*j),143-7*q,'run',1))
  else:
   q=e(t,leave,leave+.94)
   dx=mix(5,-51+24*j,q)
   pose='run' if q<1 else 'low'
   walkers.append((i,x+dx,136+6*q,pose,-1 if q<1 else 1))
 car(z,t,'kodiak',0,x,ground,s=scale,moving=8.72<t<35.6,people=mask,door=door)
 for i,px,py,pose,f in walkers:
  actor(z,t,i,px,py,pose,f,.94,tag=False)

def airborne_truck(z,t):
 x=mix(-96,416,u(t,19.32,21.08))
 for j in range(6):
  l(pen(z),x-49-j*7,29+7*j,x-88-8*j,29+7*j,W)
 stamp(z,vehicle('defender',0,0),x,71,.73,rot=3)

def roadside(z,t,cam):
 x=path(t)-cam
 d=pen(z)
 roll=e(t,21.25,22.50)
 reset=e(t,27.29,27.91)
 rotation=-180*(roll-reset)
 rotation+=12*sin((t-22.5)*14)*window(t,22.5,22.55,22.56,23.02)
 angle=rotation*pi/180
 clearance=26*abs(cos(angle))+59*abs(sin(angle))
 lift=9*sin(pi*roll)+5*sin(pi*reset)
 axle=151-clearance-lift
 o(d,x,151,54-18*abs(sin(angle)),K,4)
 if 21.25<t<23.19 or 27.29<t<28.39:
  v=t-21.25 if t<24 else t-27.29
  for j in range(16):
   age=v-j*.054
   if 0<age<.86:
    px=x+(1 if j%2 else -1)*(39+38*age)
    o(d,px,149-age*13,6*(1-age/.86),'#88756a' if j%3 else '#bca789')
 mask=0
 outside=[]
 for j,(seat,stand) in enumerate(((5,-24),(-18,7),(-40,39))):
  leave=22.96+j*.37
  return_time=28.74+j*.39
  if t<leave or t>=return_time:
   mask|=1<<(j+1)
   continue
  out=e(t,leave,leave+.63)
  back=e(t,return_time-.69,return_time)
  dx=mix(mix(-seat,stand,out),seat,back)
  pose='run' if out<1 or back>0 else 'rest'
  if j==0 and 24.41<t<27.29:pose='reset'
  face=1 if (j==0 and out==1) or (j>0 and back==0) else -1
  outside.append((j+1,x+dx,151+7*j-7*sin(out*pi),pose,face))
 door=round(5*window(t,27.95,28.26,29.48,29.92))
 sprite=vehicle('kodiak',0,0,mask,door).crop((0,20,129,73))
 stamp(z,sprite,x,axle,1,1,.5,.5,rotation)
 if 21.25<=t<21.63:
  spark(z,x+57,128,t-21.25,27,Y)
  spark(z,x+55,137,t-21.25,15,W)
 if t>=29.78:
  for j in range(3):
   say(z,x+22*(j-1),axle-clearance-13,str(3-j)+'P',C)
 for i,px,py,pose,f in outside:
  actor(z,t,i,px,py,pose,f)
 if 24.32<t<27.31:
  q=u(t,24.41,27.25)
  banner(z,x,61,'RESET',C)
  b(d,x-43,72,86,7,K)
  b(d,x-41,74,82,3,'#4d5965')
  b(d,x-41,74,round(82*q),3,C)
 elif 27.31<=t<28.36:
  spark(z,x,134,t-27.91,23,C)

