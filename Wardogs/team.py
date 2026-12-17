from land import *
from departure import roadside
from effects import *

battles=[(65,76.5),(86.8,106.6),(111,135.7),(160.16,190),(201,226)]
def fighting(t):
 return any(a<t<h for a,h in battles)
wipe={1:130.0,2:133.3,3:135.83}
# Authored casualty beats stay synchronized to the song on every render.
rescues=[(64.65,3,67.96,8),(68.05,2,74.55,9),(72.85,1,78.38,10),
         (99.1,2,102.74,8),
         (122.04,3,125.8,6),
         (161.04,2,164.22,6),(171.12,3,174.1,6),(207.2,3,210.87,8),(215.28,1,218.38,9)]
returns=[(89.97,3,92.15,94.65),(92.36,1,94.63,98.35),(100.55,3,102.88,105.63),(112.25,1,114.1,117.35),(116.5,3,118.6,122.04),(176.45,1,178.35,195.38)]
def disabled(t,i):
 return (t>=FINAL_HIT or wipe[i]<=t<138 or any(i==j and a<=t<h for a,j,h,_ in rescues)
         or any(i==j and a<=t<start for a,j,start,_ in returns)
         or (i==3 and 121.18<=t<122.04))

FINAL_HIT=251.22
def ride(t,cam,z):
 if t>=FINAL_HIT:return
 if 21.25<=t<30:
  roadside(z,t,cam)
  return
 # Board in sequence. The parked vehicle stays at the same road coordinate
 # after everyone steps out.
 for a,b1,c,d,k in rides:
  if a-16<t<d+18:
   x=path(max(a,min(c,t)))-cam
   if x<-90 or x>410:continue
   door=round(5*max(window(t,a-.19,a+.26,b1-.4,b1),window(t,c,c+.34,d-.25,d+.17)))
   full=b1-.35<t<c+.25
   mask=sum((1<<j) for j in (1,2,3) if boarded(t,j)[0])
   car(z,t,k,0,x,151,1,1,b1<t<c,people=mask,door=door)
   if full and not (9.6<t<13.64):
    for j,off in enumerate([5,-18,-40] if k=='kodiak' else [16,-22,-46]):
     if k=='ural' and t>=245:continue
     say(z,x+off,87,str(j+1)+'P',C)
   if b1<t<c:
    if k=='ural':
     for j in (2,3):
      a1=x-28-(j-2)*22
      if t>247: 
       l(pen(z),a1,106,a1+6*sin(9*t+j),92,'#19243b',4);o(pen(z),a1+6*sin(9*t+j),92,2,'#ebae65')
   return
def boarded(t,i):
 for a,h,c,d,k in rides:
  if a-1<t<d+1:
   seat={1:6,2:-17,3:-38}[i]
   if k=='ural':seat=[0,15,-19,-44][i]
   q=(i-1)*.46
   if a+.5+q<t<c+.24+q:return True,0
   if t<=a+.5+q:return False,e(t,a-1+q,a+.5+q)*(seat+38*(i-1))
   return False,(1-e(t,c+.24+q,d+.15))*(seat+38*(i-1))
 return False,0

pool_smoke=((199.61,1,6360),(200.67,3,6440))
charge_times=(196.30,196.70,197.10,197.50)
def hero(t,i):
 if wipe[i]<=t<138:t=wipe[i]
 x=path(t)-38*(i-1)
 # The rear lane opens gradually as the squad leaves the car.
 spread=window(t,54,61.5,135.7,137.9)+window(t,148,154,233,240)
 if i==2:x-=43*spread
 if i==3:x+=44*spread
 y=(0,151,145,156)[i]
 if i==1:
  if 51.5<=t<67.4:x=2652+608*u(t,54.6,67.4)
  x+=34*window(t,190,194,198,200)
 if i==2:y+=5*window(t,60,64,76,80)
 if i==3:
  x+=44*window(t,59.8,64.5,70.6,73.8)
  y+=5*window(t,50.5,51.5,54.7,56)
 if i in (2,3) and 184.4<t<203:
  # Approach the car on foot, hold the same ground until the breach.
  stop=6052 if i==2 else 6077
  if t<187:x=mix(x,stop,u(t,184.4,187))
  elif t<198.42:x=stop
  else:x=min(x,stop+max(0,t-198.42-.24*(i==2))*68)
 return x,y

# Impact time -> player or ally. Both the pantomime and the flight use this cue.
throws={67.8:2,70.4:3,74.7:'park',90:1,93.3:2,96.87:'ward',
        102.2:1,207.3:3,213.9:2,217:'pool',222.9:1,225.4:3}
flight=1.12
def throwing(t,who):
 for hit,owner in throws.items():
  if owner!=who:continue
  v=t-hit+flight
  if -.36<=v<.31:return toss_pose(v)

def toss_pose(v):
 return 'windup' if v<-.07 else 'throw' if v<.08 else 'follow'

def arc_sprite(z,q,x,y,end,ground,mist=False):
 d=pen(z)
 def point(p):
  return mix(x,end,p),mix(y,ground,p)-4*p*(1-p)*(33 if mist else 55)
 for j in range(1,5):
  a=q-.038*j
  if a>0:l(d,*point(a),*point(a+.013),W if j<3 else '#b6a88a',2 if j==1 else 1)
 X,Y1=point(q)
 if mist:
  b(d,X-3,Y1-5,7,10,K)
  b(d,X-2,Y1-4,5,8,'#ccdbdb')
  b(d,X-2,Y1-1,5,3,'#698295')
 else:
  o(d,X,Y1,5,K)
  o(d,X,Y1,4,'#82854c')
  b(d,X-2,Y1-2,3,2,Y)
  l(d,X,Y1,X+5*sin(q*15),Y1-5*cos(q*15),K,2)

def rescue_smoke(z,t,cam):
 # Place the haze behind the two rescue sprites, keeping their silhouettes readable.
 for start,i,finish,_ in rescues:
  if start not in (68.05,89.97,207.2) or not start+1.12<t<finish+.48:continue
  x,y=hero(start,i)
  x+=22-cam
  d=pen(z,'RGBA')
  spread=e(t,start+1.12,start+2.2)
  alpha=1-e(t,finish-.75,finish+.48)
  for j in range(31):
   dx=sin(j*2.4)*(18+j%6*4)*spread
   dy=spread*(24+21*cos(j*1.9)+3*sin(t*2+j))
   r=round((9+j%6)*spread)
   o(d,x+dx,y-dy,r,(*rgb(('#a2afb6','#dedaca','#929ca8')[j%3]),round(96*alpha)))
  b(d,x-3,y-5,7,5,'#677782')
  b(d,x-3,y-4,6,2,'#ceddd9')

def recover(z,t,cam,i,x,y):
 d=pen(z)
 for a,j,h,drag in rescues:
  if j!=i or not a<=t<h+3.5:continue
  px,py=hero(a,i)
  px-=cam
  helper=3 if a==72.85 else 6
  mist=a in (68.05,89.97,207.2)
  if t>=h:
   elapsed=t-h
   # Move at walking/running speed in world coordinates. A camera pan must
   # never multiply the speed with which a casualty rejoins the formation.
   if helper==3 and elapsed<2.15:
    sx,sy=hero(t,3)
    X=px-drag-23
    actor(z,t,3,X+max(-52*elapsed,min(sx-cam-X,52*elapsed)),mix(py+3,sy,e(elapsed,0,1)),'run')
   elif helper!=3:
    actor(z,t,6,px-drag-23-39*elapsed,py+3,'run',-1)
   pace=108 if a in (161.04,171.12) else 54
   if x<=px-drag+pace*elapsed:return False
   actor(z,t,i,px-drag+pace*elapsed,mix(py+3,y,e(elapsed,0,.68)),'run')
   return True
  travel=e(t,a+.98,h-1.78)
  px-=drag*travel
  py+=3*travel
  q=u(t,a,a+.98)
  medic=px-23-36*(1-q)
  if helper==3:
   sx,sy=hero(a,3)
   medic=mix(sx-cam,px-23,q)
  if t<a+.98:
   pose=('mist' if t-a<.3 else toss_pose(t-a-.37)) if mist and t-a<.61 else 'run'
   actor(z,t,helper,medic,mix(sy,py,q) if helper==3 else py,pose,-1 if helper==3 else 1)
   fall(z,t,i,px,py,t-a)
  elif t<h-1.78:
   actor(z,t,i,px,py,'down')
   actor(z,t,helper,medic,py,'carry',phase=-t*10)
   l(d,medic+1,py-14,px-12,py-7,K,5)
   l(d,medic+1,py-14,px-12,py-7,'#a69b80',3)
   b(d,px-14,py-9,4,4,'#e3c996')
  else:
   progress=u(t,h-1.78,h)
   actor(z,t,i,px,py,'down' if progress<.82 else 'sit')
   actor(z,t,helper,medic,py,'aid')
   b(d,medic+4,py-15,11,10,K)
   b(d,medic+5,py-14,9,7,'#32978e')
   b(d,medic+8,py-13,2,5,W)
   b(d,medic+6,py-12,6,2,W)
   l(d,medic+12,py-10,px+4,py-7,K,2)
   for delta in (-7,3):
    b(d,px+delta,py-9,6,4,'#faf5e6')
   if progress<.8:
    b(d,px-15,py-44,30,4,K)
    b(d,px-14,py-43,round(28*progress/.8),2,C)
   else:
    say(z,px,py-52,'+',G,2)
  if mist and a+.37<=t<a+1.12:
   X,Y1=hero(a,i)
   start=X-59+36*u(.37,0,.98)
   arc_sprite(z,u(t,a+.37,a+1.12),start+13-cam,Y1-30,X+22-cam,Y1-4,True)
  return True
 return False

def builder(z,t,i,x,y,f=1,s=1,swing=None,walking=False):
 actor(z,t,i,x,y,('dash' if 68<t<77 else 'march') if walking else 'rest',f,s,unarmed=True)
 angle=-1.84+1.82*(window((t*1.4)%1,.24,.72,.78,1) if swing is None else swing)
 a=x+6*s*f
 v=y-16*s+(round(sin(t*14)) if walking else 0)
 X=a+18*s*f*cos(angle)
 Y1=v+18*s*sin(angle)
 d=pen(z)
 l(d,x-3*f*s,y-18*s,a,v,K,6*s)
 l(d,x-3*f*s,y-18*s,a,v,'#57637c',4*s)
 l(d,a,v,X,Y1,K,4*s)
 l(d,a,v,X,Y1,'#ad8453',2*s)
 o(d,a,v,2*s,'#e2bd83')
 dx=5*sin(angle)*s*f
 dy=5*cos(angle)*s
 for w,col in [(8,K),(6,'#656876'),(3,'#a0a2a0')]:
  l(d,X-dx,Y1+dy,X+dx,Y1-dy,col,round(w*s))
 phase=(t*1.4)%1
 if swing is None and .72<=phase<.98:spark(z,X,Y1,(phase-.72)*1.2,10)

def squad(z,t,cam):
 for i in (2,3,1):
  if i==3 and 154.86<=t<158.46:continue
  if i==3 and 72.85<=t<78.38+2.15:continue
  hide,off=boarded(t,i)
  if hide:continue
  world,y=hero(t,i)
  x=world+off-cam
  if wipe[i]<=t<138:
   fall(z,t,i,x,y,t-wipe[i],dead=True)
   continue
  if reinforcement(z,t,cam,i,x,y) or recover(z,t,cam,i,x,y):continue
  if i==1 and 51.5<t<54.6:
   builder(z,t,i,x,y)
   continue
  v=(hero(t+.03,i)[0]-hero(t-.03,i)[0])/.06
  pose='run' if abs(v)>40 else 'walk' if abs(v)>2 or off else 'idle' if fighting(t) else 'rest'
  if pose=='walk' and not fighting(t):pose='march'
  if i==1 and 54.6<t<67.4:pose='run'
  if 40.6+(i-1)*.28<t<44.28:pose='scan'
  if 147<=t<147.32+.16*i:pose='duck'
  if 227<t<233:pose='salute' if t>229.9+i*.3 else 'rest'
  if 175<t<184.4 and abs(v)<2:pose='low'
  if i!=1 and 187<=t<198.42+.24*(i==2):pose='low'
  facing=-1 if 130.4<t<138 and i in (2,3) else 1
  active=fighting(t) and not (i==1 and 55<t<67.4)
  shot=active and burst(t,[0,1.24,1.69,.73][i],.13*i)
  phase=(world+off)*(.29 if pose=='run' else .375)+i*.8 if pose in ('walk','march','run') else None
  if i==2 and 178<t<184.4:
   pose='low'
   shot=183.98<=t<184.08
  toss=throwing(t,i)
  for a,j,_ in pool_smoke:
   if i==j and -.3<t-a<.25:
    toss='mist' if t-a<-.07 else toss_pose(t-a)
  if i==1 and 195.38<=t<195.52:pose="brace"
  if 129.28<=t<130 and i==1:pose,shot="look",False
  if toss:pose,shot=toss,False
  if i==1 and 198.69<=t<199.02:
   pose='idle';shot=198.74<=t<198.84 or 198.92<=t<199
  if i==1:
   for a in charge_times:
    dt=t-a
    if -.22<=dt<.18:
     pose='pack'+str(sum(dt>=mark for mark in (-.13,-.066,-.0001,.055,.12)))
     shot=False
  if 160.16<t<175 and pose!='run':pose='low'
  spans={1:[(90.5,92.3),(160.35,164.23),(166.14,167.95),(170.2,172.1)],
         2:[(113.9,116.3),(175.4,179.8),(211.4,212.38)],
         3:[(94.8,96.9),(160.7,164.1),(166.3,167.98),(175.95,181.7),(215.6,217.8)]}
  if not toss:
   interval=next(((a,h) for a,h in spans[i] if a<=t<h),None)
   if interval:
    a,h=interval
    crawl(z,t,i,x,y,world,e(min(t-a,h-t),.07,.46))
    continue
  target=(x+facing*168,y-22+int(sin(t*12)*13))
  if i==1 and 198.69<=t<199.02:target=(RETURN+6-cam,127)
  if i==2 and 183.98<=t<184.19:
   target=(RETURN-75-cam,75)
   q=u(t,183.98,184.16)
   l(pen(z),mix(x+26,target[0],max(0,q-.38)),mix(y-12,75,max(0,q-.38)),mix(x+26,target[0],q),mix(y-12,75,q),W,2)
  actor(z,t,i,x,y,pose,facing,1,shot,True,phase,target)

def chute(z,t,i,x,y,s,q):
 w=21*s*q;d=pen(z)
 for j in range(-3,4):l(d,x+j*w/3,y-55*s,x+j*3*s,y-21*s,K)
 for j in range(6):
  a=(j-3)/3;X=x+w*(a+1/6);h=y-(54+18*sqrt(max(0,1-(a+1/6)**2)))*s
  col=['#75714a','#ac9342','#ebbc4d','#ffe17a','#d69e37','#856635'][j]
  poly(d,[(X-w/6-1,y-52*s),(X-w/6,h+4*s),(X,h),(X+w/6,h+4*s),(X+w/6,y-52*s),(X,y-56*s)],col,K)
  l(d,X-1,h+3*s,X-2,y-57*s,W)
 actor(z,t,i,x,y,'chute',1,s,tag=False)
 if i in (1,2,3):say(z,x+15*s,y-29*s,str(i)+'P',C)
def airlift(z,t):
 # Each rider begins on the exterior bench. The camera tilts down as the
 # soldiers grow from the scale of the aircraft into the scale of the ground.
 d=pen(z);v=t-138
 X=key(t,(138,-75),(140.6,31),(143.4,216),(146.3,411))
 H=51+sin(v*4)*2-84*e(t,142.55,145.77)
 scale=.68
 riders=[3-j if t<141.14+j*.59 else None for j in range(3)]
 little_bird(z,t,X,H,riders,scale)
 for j in range(3):
  i=3-j;launch=141.14+j*.59;q=t-launch
  seat=RAIL[j]*scale
  if q<0:
   z.contacts.append((i,X+seat,H))
   if X>5:say(z,X+(j-1)*19,max(21,H-30),str(i)+'P',C)
   continue
  x0=mix(31,216,(launch-140.6)/2.8)+seat
  y0=51+RAIL_Y*scale+sin((launch-138)*4)*2
  settle=145.93+.22*j;dt=settle-launch
  x=mix(x0,155-38*(i-1),e(q,0,dt))+(4*sin(q*2.7)+(j-1)*11)*sin(pi*u(q,0,dt))
  yy=151+[0,0,-4,3][i]
  if q<.85:
   y=y0+68*q*q
   actor(z,t,i,x,y,'jump',s=scale*RIDER_SCALE,tag=False);say(z,x+14,y-25,str(i)+'P',C)
  elif t<settle:
   k=e(q,.85,1.3);s=mix(scale*RIDER_SCALE,1,e(q,.85,dt))
   y=mix(y0+49,yy,e(q,1.6,dt))-13*k*(1-e(q,1.55,dt))
   chute(z,t,i,x,y,s,.12+.88*k)
  else:
   f=e(t,settle,settle+.61)
   if f<1:
    for h in range(6):o(d,x-14+5*h-12*f,yy-60+58*f,6*(1-f),Y,9*(1-f))
   actor(z,t,i,x,yy,'duck')

@cache
def prone_sprite(i,step):
 # Ground line 24. Both elbows stay under the shoulder during the pull.
 z=layer(56,27);d=pen(z)
 cloth,light,pack,trim=swatches({
  1:'485975 8496a8 343e51 8d9da8',
  2:'686b32 aba341 464d26 b8b254',
  3:'2458b9 578cff 724b35 eab76b',
 }.get(i,'505c75 7f91ac 68533a c9aa78'))
 def tab(q):
  return [(0,0),(2,1),(6,2),(10,1),(12,0),(9,0),(6,0),(3,0)][q%8]
 def segment(a,b1,c,w):
  l(d,*a,*b1,K,w+2);l(d,*a,*b1,c,w)
  o(d,*a,w//2,c)
 h=[16,15,15,16][step%4]
 def leg(k,far):
  reach,lift=tab(k)
  knee=11+reach//2
  x=5+round(reach*.73)
  c=pack if far else cloth
  segment((21,18),(knee,20-lift),c,6)
  segment((knee,20-lift),(x,22-lift),c,4)
  b(d,x-3,17-lift,5,8,K);b(d,x-2,18-lift,2,5,'#302d37' if far else '#886650')
  if not far:b(d,x+2,19-lift,4,2,light)
  b(d,knee-2,18-lift,5,6,K);b(d,knee-1,19-lift,3,3,trim)
  b(d,knee-1,19-lift,3,1,light)
 def elbow(k,far):
  reach,lift=tab(k)
  c=pack if far else cloth
  el=23+round(reach*.58)
  hand=31+reach
  segment((25,h+1),(el,22),c,5)
  segment((el,22),(hand,22-lift),c,4)
  b(d,el-2,20,5,5,K);b(d,el-1,21,3,3,pack)
  b(d,hand-2,19-lift,6,6,K);b(d,hand-1,20-lift,4,4,'#aa8055')
  b(d,hand,20-lift,3,2,'#ffdc85' if not far else '#cfaa76')
  if not far:
   b(d,23,h,5,2,'#448eff');b(d,24,h,3,1,'#87caff')
 leg(step,True);elbow(step+4,True)
 b(d,14,h-4,18,12,K);b(d,15,h-3,16,9,cloth)
 b(d,14,h-7,14,8,K);b(d,15,h-6,11,5,pack)
 b(d,16,h-6,8,1,trim);b(d,19,h-6,2,6,K)
 b(d,14,h,3,6,trim)
 leg(step+4,False)
 if i==2:
  for j in range(16):
   b(d,9+j,h-5+(j*7)%6,2,4+j%5,['#9a993b','#3b4a1e','#676f28'][j%3])
 # Keep the visor facing forward, chin barely off the ground.
 face=head(i)
 put(z,face,26-(i==2),h+6-face.height)
 elbow(step,False)
 return z

def crawl(z,t,i,x,y,world=None,settle=1):
 travel=x if world is None else world
 # Register the stroke to travel. In cover, hold the pose and breathe.
 step=floor(travel/3+i*1.7)%8
 dx=[0,-1,-1,0][step%4]
 dy=0 if world is None or abs(speed(t))>1 else round(.55*sin(4*t+i))
 d=pen(z)
 o(d,x,y,22,'#15192a',2)
 if settle<.02:
  actor(z,t,i,x,y,'brace')
  return
 if settle<.99:
  # The front foot stays planted as the hips come under the shoulders.
  q=1-settle
  cloth=['#495971','#495971','#757729','#2959af'][i if i<4 else 0]
  hip=(x-7+6*q,y-6+q)
  shoulder=(x+2,y-8-5*q)
  chin=(x+10-7*q,y-2-10*q)
  def link(a,c,w,color):
   l(d,*a,*c,K,w+2);l(d,*a,*c,color,w)
   o(d,*a,w//2,color)
  for sign in (-1,1):
   foot=(x+mix(-17 if sign<0 else -11,7*sign,q),y-2)
   knee=(x+mix(-10,sign*5,q),y-3-(4*q if sign>0 else 0))
   link(hip,knee,5,cloth);link(knee,foot,4,cloth)
   b(d,foot[0]-3,y-4,7,5,K);b(d,foot[0]-2,y-3,4,2,'#695551')
  link(hip,shoulder,10,cloth)
  b(d,hip[0]-4,shoulder[1]-6,12-5*q,9,K)
  b(d,hip[0]-3,shoulder[1]-5,10-5*q,6,'#70634c' if i!=1 else '#435065')
  face=head(i)
  put(z,face,chin[0]-face.width//2,chin[1]-face.height)
  el=(x+3-5*q,y-3-4*q)
  hand=(x+16-9*q,y-3-7*e(q,.46,1))
  link(shoulder,el,4,cloth);link(el,hand,3,cloth)
  b(d,x-1,shoulder[1],4,2,'#4790ff')
  b(d,hand[0]-2,hand[1]-2,5,5,K);b(d,hand[0]-1,hand[1]-1,3,3,'#deac72')
 else:put(z,prone_sprite(i,step),x-24+dx,y-24+dy)
 if i in (1,2,3):
  a=x+6*settle;h=y-42+10*settle
  say(z,a,h,str(i)+'P',C)
  poly(d,[(a-3,h+8),(a+3,h+8),(a,h+11)],K)
  b(d,a-1,h+8,3,1,C)
  z.contacts.append((i,x,y))

def reinforcement(z,t,cam,i,x,y):
 for hit,who,launch,land in returns:
  if i!=who or not hit<=t<land:continue
  if t<launch:
   wx,wy=hero(hit,i)
   if t<launch-.4:
    q=e(t,launch-1.02,launch-.4)
    before=z.copy() if q else None
    fall(z,t,i,wx-cam,wy,t-hit,dead=True)
    if before is not None:z.paste(Image.blend(z,before,q))
   return True
  q=u(t,launch,land)
  if hit<110:
   X=mix(-26,x,q)
   actor(z,t,i,X,y,'run',phase=(X+cam)*.24)
   return True
  if hit==176.45:
   # One uninterrupted crawl, then push up on the same ground.
   X=mix(-24,155,u(t,launch,188.85)) if t<188.85 else x
   Y1=y+9*(1-e(t,188.85,194.7))
   crawl(z,t,i,X,Y1,X+cam,settle=e(land-t,.08,.56))
   if t<184.16:
    a=((t-launch)*2.4)%1
    l(pen(z),300-340*a,128,322-340*a,126,Y)
   return True
  X=x+(1-q)*(-33+8*sin(4*q*pi))
  if who==3:
   a=u(t,launch,121.18)
   if t<121.18:
    chute(z,t,i,X,mix(-8,110,1-(1-a)**1.45),1,1)
    if t>120.99:
     v=u(t,120.99,121.18)
     l(pen(z),mix(200,X,v),mix(117,84,v),mix(215,X+9,v),mix(119,86,v),Y,2)
   else:
    a=u(t,121.18,land)
    d=pen(z)
    for j in range(6):
     o(d,X-20+6*j-35*a,43+42*a*a+6*sin(j+a*5),max(1,6*(1-a)),Y,10*(1-a))
    spark(z,X,83,t-121.18,13,Y)
    actor(z,t,i,X,110+(y-110)*a*a,'jump',phase=2)
  elif q<.9:
   chute(z,t,i,X,mix(-12,y,q/.9),1,1)
  else:
   v=u(q,.9,1)
   for j in range(6):o(pen(z),X-18+j*6-9*v,y-63+60*v,6*(1-v),Y,9*(1-v))
   actor(z,t,i,X,y,'duck')
  return True
 return False




