from team import *

from departure import *

def takeoff(z,t,x,y,team,scale,f):
 passengers=(4,4,4) if team==4 else (0,6,7)
 little_bird(z,t,x,y,passengers,scale,f,side=team)

def cargo(z,t,x,y,s):
 car(z,t,'ural',0,x,y,s=s)
 d=pen(z)
 for j in range(3):
  for k in range(2 if j!=1 else 3):
   a=x+(-69+j*22)*s
   v=y-(46+k*14)*s
   b(d,a,v,21*s,14*s,K)
   b(d,a+1,v+1,19*s,12*s,['#977240','#5d7051','#a28a5b'][j])
   b(d,a+1,v+1,19*s,2*s,'#dfbc74')
   for m in [3,15]:b(d,a+m*s,v,2*s,14*s,'#343346')
   l(d,a+4*s,v+3*s,a+14*s,v+12*s,'#59503f')

def convoy(z,t,cam):
 if t<9:market(z,t,cam)
 if t<30:
  for j in range(4):
   x=370+124*j+67*max(t-9.7,0)+42*max(t-22,0)-cam
   if -75<x<395:
    cargo(z,t,x,123,.66)
 if t<19.28:flight_line(z,t,cam)
 if t<51:support_suv(z,t,cam)
 if 19.32<t<21.08:airborne_truck(z,t)
 if 36.6<t<51:
  # Only the distant observer and the small outbound helicopter are visible.
  q=window(t,41.08,41.58,42.62,43.08)
  if q:
   pane=layer(23,21)
   stamp(pane,body(4,'scan',int(t*8)%8,False),28-11*q,49-23*q,.72,-1,.5,44/52)
   put(z,pane,POOL-177-round(cam),62)
  little_bird(z,t,-24+60*(t-38.7),34-7*e(t,40,42)+1.7*sin(t*1.7),(4,4),.175,1,-4,4)

def concrete(z,x,y,progress):
 d=pen(z)
 h=round(10+59*progress)
 if progress<1:
  for m in (3,11,21,28):b(d,x+m,y-h-7,2,9,'#474049')
 poly(d,[(x-5,y),(x-5,y-7),(x,y-14),(x,y-h),(x+31,y-h),(x+31,y-14),(x+36,y-7),(x+36,y)],'#57565b',K)
 b(d,x+2,y-h+1,25,h-2,'#89867d')
 b(d,x+2,y-h+1,25,2,'#c0b6a0')
 b(d,x+2,y-h+1,2,h-3,'#aba698')
 for j in range(1,5):
  b(d,x+3+5*j,y-h+3,1,h-5,'#77756f')
 for j in [4,23]:
  b(d,x+j,y-h+6,2,2,'#57565c')
 poly(d,[(x-4,y-7),(x+2,y-14),(x+27,y-14),(x+31,y-7)],'#ada596')
 b(d,x-4,y-7,36,6,'#6c6662')
 b(d,x-4,y-7,36,1,'#c6ba9f')

def tower(z,t,x,y,q,first):
 if x<-48 or x>368 or q<=0:return
 # Wire-mesh blocks are revealed course by course, from the bottom up.
 p=layer(84,100)
 d=pen(p)
 def gabion(a,v,w,h):
  b(d,a,v,w,h,K)
  b(d,a+1,v+1,w-2,h-2,'#887264')
  b(d,a+2,v+1,w-4,2,'#d6bc94')
  b(d,a+w-5,v+3,4,h-4,'#64514c')
  for i in range(3,w-1,4):b(d,a+i,v+3,1,h-5,'#675553')
  for i in range(5,h-1,4):b(d,a+1,v+i,w-3,1,'#a18b72')
 b(d,8,27,66,32,'#28232b')
 if first and q>=1:actor(p,t,7,41,61,'scan',s=.92)
 elif not first and 181.34<=t<184.74:
  # Rise into the lookout window, then fall behind the sill.
  dt=t-184.16
  if dt<0:
   lift=24*(1-e(t,181.34,181.81))
   firing=any(0<=t-a<.09 for a in (181.95,182.59,183.26,183.54))
   actor(p,t,5,41,58+lift,'low',-1,.96,firing,False)
  else:
   fall(p,t,5,41+6*e(dt,0,.32),58+13*e(dt,.12,.52),dt,-1,.96,True)
   spark(p,41,39,dt,12,Y)
 for a in (8,30,52):gabion(a,57,22,42)
 for a in (8,59):gabion(a,26,15,32)
 for a in (5,29,53):gabion(a,15,24,13)
 gabion(26,1,31,15)
 sand(d,25,57,2,2)
 for a in (12,22):
  b(d,a-1,47,3,53,K)
  b(d,a,47,1,52,'#edb553')
 for i in range(50,99,5):b(d,12,i,11,1,'#edb553')
 h=round(100*q)
 if h:put(z,p.crop((0,100-h,84,100)),x-42,y-h)

def crosswall(z,x,back,front):
 # Three staggered panels in depth. The narrow, flared end faces the viewer.
 d=pen(z)
 for j in (2,1,0):
  q=back if j else front
  if q<=0:continue
  a=round(x)+j*9
  y=153-10*j
  h=round(9+q*(52-j*3))
  v=y-h
  if q<1:
   for k in (-2,3,8):l(d,a+k,v-7,a+k,v+3,'#44393a',2)
  poly(d,[(a+4,v),(a+14,v-7),(a+14,y-22),(a+19,y-14),
          (a+19,y-10),(a+9,y),(a+3,y-5)],'#66656a',K)
  for k in range(3):
   b(d,a+6+3*k,v-3-2*k,1,max(1,h-16),'#85837e')
  poly(d,[(a-5,v),(a+5,v),(a+5,y-15),(a+10,y-7),(a+10,y),
          (a-10,y),(a-10,y-7),(a-5,y-15)],'#9a9891',K)
  if h>16:
   b(d,a-4,v+2,2,h-16,'#cec4a8')
   b(d,a+2,v+2,2,h-16,'#767575')
   b(d,a,v+7,2,2,'#4c4946')
  poly(d,[(a-5,v),(a+5,v),(a+14,v-7),(a+4,v-7)],'#d5ceb9',K)
  b(d,a-9,y-6,18,6,'#696464')
  b(d,a-9,y-7,18,2,'#c7bda7')
  l(d,a+10,y-7,a+18,y-15,'#b6ae9b',2)

def emplacement(z,x,y,q,f):
 d=pen(z)
 for a in [-10,10]:
  l(d,x+a,y,x,y-16*q,K,4)
  l(d,x+a,y,x,y-16*q,'#998668',2)
 if q>.52:
  b(d,x-9,y-23,18,10,K)
  b(d,x-8,y-22,16,4,'#515463')
  l(d,x,y-20,x+f*31,y-20,K,4)
  l(d,x,y-21,x+f*29,y-21,'#8a8a80')
  b(d,x-5,y-16,8,8,'#636246')
  b(d,x+f*29-2,y-22,6,5,K)
 sand(d,x-18,y,4,1)

def pool(z,t,cam):
 first=t<138
 x=(POOL if first else RETURN)-cam
 d=pen(z)
 tower(z,t,x-74,136,e(t,45.3,50.5),first)
 emplacement(z,x+192,139,e(t,50,55),1 if first else -1)
 if first:
  if t<45.25:actor(z,t,6,x-124+36*(45.25-t),154,'walk',-1,.96)
  elif t>50.5:actor(z,t,6,x-124-38*(t-50.5),154,'run',-1,.96)
 if first or t<198.24:
  crosswall(z,x-19,e(t,46.7,49.2),e(t,48.6,51.2))
 else:
  rubble(d,x-30,153,26)
  rubble(d,x-11,137,29)
  boom(z,x-16,117,t-198.24,1.5)
  if t<200:
   for j in range(26):
    v=t-198.24
    yy=116-(52+j%7*15)*v+121*v*v
    if yy<150:b(d,x-16+94*cos(j)*v,yy,5,5,'#aaa08b')
 # Facade repairs remain intact when the separate gateway is breached.
 for base,start in ((33,49.5),(355,55.3)):
  for j in range(2):
   dx=base+37*j
   a=start+1.1*j
   concrete(z,x+dx,137,e(t,a,a+4.3))
   if first:
    side=1-2*j
    pos=x+dx+(53 if j else -20)
    if base==33 and j==0:continue
    if t<=a-.5:
     actor(z,t,(0,7)[j],pos+34*(a-.5-t),141,'walk',-1,.96)
    elif a-.5<t<a+4.3:
     builder(z,t+j*.28,(0,7)[j],pos,141,side,.96)
    elif a+4.3<=t<a+10:
     actor(z,t,(0,7)[j],pos-side*39*(t-a-4.3),141,'run',-side,.96)
 if first:actor(z,t,7,x+266+9*(t-54),139,'carry',s=.95)
 if not first and 202<t<205.3:
  actor(z,t,5,x+201,141,'low',-1,.95,burst(t,.42),False,target=(88,134))
 fob(z,t,x+494,137)

def gate_worker(z,t,cam):
 # In front of the end slab and the passing group, feet on the near lane.
 if not 43<t<56:return
 x=POOL+9-cam
 if 45.25<=t<=50.5:builder(z,t+.31,6,POOL-124-cam,154,1,.96)
 if t<46.5:actor(z,t,8,x+30*(46.5-t),161,'walk',-1,.97)
 elif t<51.2:builder(z,t,8,x,161,-1,.97)
 else:actor(z,t,8,x-36*(t-51.2),161,'march',-1,.97)

def grenade_events(z,t,cam):
 for hit,end,ground in z.impacts:
  launch=hit-flight
  who=throws[hit]
  if t<hit:
   if who=='park':x,y=3184,139
   elif who=='ward':x,y=min(path(launch)+5,path(88.12)-184+55*(launch-88.12)),146
   elif who=='pool':x,y=path(launch)-26,146
   else:x,y=hero(launch,who)
   arc_sprite(z,u(t,launch,hit),x+13-cam,y-30,end-cam,ground-4)
  else:boom(z,end-cam,ground-6,t-hit,.82)

# Enemy throw cues are tied to the same world positions as the casualty beats.
# The tuple identifies the actor by the time its current appearance ends.
opposing_throws={74.7:(72.85,1),93.3:(92.36,1),217:(215.28,1)}
enemy_recovery={67.8,90,99.5,207.3,216.2}
friendly_recovery={65.97,71,95,101,117.32,209.1,216.5}

# The runner and the medic leave separately. Use the camera path to check
# the trailing edge of each sprite, including the backpack and rear foot.
@cache
def withdrawal(hit,anchor,medic):
 start=3.1 if medic else 3.6
 origin=anchor+(24 if medic else 0)
 pace=39 if medic else 35
 for frame_no in range(round((hit+start)*30),round((hit+7)*30)+1):
  when=frame_no/30
  if origin+(when-hit-start)*pace-camera(when)>=334:
   return when,None
 # A pursuer catches them before the cut. Stagger the two impacts.
 when=hit+((5.79 if medic else 6.04) if hit in (99.5,216.2) else 6.48)
 return when,origin+(when-hit-start)*pace

def fleeing_pair(z,t,cam,hit,anchor,team,y):
 for medic in (False,True):
  end,ground=withdrawal(hit,anchor,medic)
  v=t-hit
  feet=y-2*medic
  if t>=end and ground is None:continue
  x=anchor+(24+39*(v-3.1) if medic else 35*max(0,v-3.6))-cam
  if ground is not None and end-.16<=t<end:
   q=u(t,end-.16,end)
   a=ground-cam
   l(pen(z),a-105*(1-q)-20,feet-13,a-105*(1-q),feet-16,Y,2)
  if t<end:
   actor(z,t,team,x,feet,'run' if medic or v>=3.6 else 'low',1 if medic or v>=3.6 else -1,.97,False,False)
   if not medic and v<3.55:say(z,x,feet-43,'+',teams[team])
  elif -40<ground-cam<360:
   fall(z,t,team,ground-cam,feet,t-end,1,.97,True)

def npc_rescue(z,t,i,x,y,v,hostile):
 # Side-facing pair. The helper enters from its own side, kneels and leaves.
 face=-1 if hostile else 1
 aide=i if hostile else 6
 size=.97
 d=pen(z)
 if v<3.05:
  if v<.5:fall(z,t,i,x,y,v,face,size)
  else:actor(z,t,i,x,y,'down' if v<2.64 else 'sit',face,size,False,False)
 else:
  actor(z,t,i,x-face*max(0,v-3.6)*35,y,'low' if v<3.6 else 'run',
        face if v<3.6 else -face,size,False,False)
  if v<3.55:say(z,x,y-43,'+',teams[i] if hostile else G)
 gap=24+max(0,1.55-v)*44+max(0,v-3.1)*39
 ax=x-face*gap
 pose='run' if v<1.55 or v>3.1 else 'aid'
 if hostile and .12<v<.78:pose='mist' if v<.41 else toss_pose(v-.48)
 actor(z,t,aide,ax,y-2,pose,face if v<3.1 else -face,size,False,False)
 if 1.55<=v<3.1:
  b(d,ax+face*10-5,y-16,11,9,K)
  b(d,ax+face*10-4,y-15,9,7,'#279181')
  b(d,ax+face*10-1,y-14,3,5,W)
  b(d,ax+face*10-3,y-13,7,3,W)
  l(d,ax+face*12,y-9,x,y-6,K,2)
  b(d,x-4,y-9,9,3,W)

def opposing_effects(z,t,cam):
 for launch,sx,sy,ex,ey,mist in z.opposing:
  age=t-launch
  duration=.88 if mist else 1.16
  if age<duration:
   arc_sprite(z,age/duration,sx-cam,sy,ex-cam,ey,mist)
  elif mist:
   q=age-duration
   d=pen(z,'RGBA')
   k=window(q,0,.58,1.65,2.74)
   for j in range(25):
    a=j*2.39
    o(d,ex-cam+cos(a)*k*(16+j%5*4),ey-(19+sin(a)*14+q*6)*k,
      (8+j%5)*k,(201,199,177,round(86*k)))
  else:boom(z,ex-cam,ey,age-duration,.67)

# These encounter coordinates also keep the fallen sprites present after
# the original battleline has moved off the active timeline.
park_line=[(60,67.8,3354),(61,70.4,3390),(66,74.7,3368),(67,75.36,3329),(69,79,3346),(71,79,3381)]

ward_line=[(83,87,3702),(84,88,3760),(86,90,3840),(88,93.3,3867),
   (88.8,94,3828),(90.7,96.87,3906),(94,98,3965),(96,99.5,4011),(97,102.2,4048),
   (99,103,4074),(100,104.2,4098),(102,106.8,4157)]

pool_line=[(201.8,203,6426),(200,204.7,6481),(202,207.3,6518),
   (203,209,6557),(205,210.3,6581),(209,213.9,6614),(210,216.2,6651),(212,217,6704),
   (215,220,6738),(217,222.9,6772),(220,225.4,6819)]

def enemy_withdrawals(z,t,cam):
 for lines,team in ((park_line,4),(ward_line,4),(pool_line,5)):
  for j,(_,hit,pos) in enumerate(lines):
   if hit not in enemy_recovery or t<hit+3.1:continue
   anchor=max(pos,path(hit)+69+j%3*17)
   y=max(151,141+j%3*7 if hit>80 else 138+j%3*3)
   fleeing_pair(z,t,cam,hit,anchor,team,y)

def battleline(z,t,cam,lines,team):
 # Each actor stops in a separate lane beyond the squad. Freeze fallen poses
 # at their final world position so they stay planted as the camera moves.
 for j,(start,hit,pos) in enumerate(lines):
  if t<start or t>hit+(7 if hit in enemy_recovery else 2.45):continue
  lane=j%3
  anchor=max(pos,path(hit)+69+lane*17)
  x=anchor-cam+94*(1-u(t,start,min(start+2.3,hit-.26)))
  y=138+lane*3 if t<80 else 141+lane*7
  if hit in throws and hit-flight<=t<hit+1.8:z.impacts.append((hit,anchor,y))
  if hit in enemy_recovery and t>=hit:

   v=t-hit
   if .48<=v<4.1:
    z.opposing.append((hit+.48,anchor+24+1.07*44-13,y-32,anchor-30,y-4,True))
   if v<3.1:z.assists.append((team,x,max(y,151),v,True))
   continue
  toss=None
  if hit in opposing_throws:
   at,victim=opposing_throws[hit]
   launch=at-1.16
   if launch-.36<=t<launch+.31:toss=toss_pose(t-launch)
   if launch<=t<at+1.8:
    ex,ey=hero(at,victim)
    z.opposing.append((launch,anchor-13,y-30,ex,ey-4,False))
  if x<-55 or x>410:continue
  scale=.93+.03*lane
  if t<hit:
   retreat=team==4 and hit==79 and t>75.7
   if retreat:x+=48*(t-75.7)
   running=t<min(start+1.9,hit-.26) or retreat
   pose='run' if running else 'low' if (t+j)%2<1 else 'idle'
   actor(z,t,team,x,y,toss or pose,1 if retreat else -1,scale,not toss and not retreat and burst(t,.81+.04*j,.31*j),False,target=(64,120+11*sin(t*9+j)))
  elif hit!=79:
   fall(z,t,team,x,y,t-hit,-1,scale,True)

def allied(z,t,cam,casualties):
 for j,(pos,hit) in enumerate(casualties):
  if t>hit+(7 if hit in friendly_recovery else 2.45):continue
  a=min(t,hit)
  offset=(19,-23,-104,-66,5,-35,-97)[j%7]
  world=pos
  if 80<hit<110 and j>=6:
   world=min(pos,path(a)+25, pos-92+52*(a-hit+2.2))
  elif hit>80:
   enter=(82.6 if hit<110 else 102.5)+j*1.38
   world=min(pos,path(a)+offset,path(enter)-184+55*(a-enter))
  x=world-cam
  y=139+(j%3)*7
  i=[0,7,6,0,7,8,6][j%7]
  if t<hit:
   pose='run' if world<pos and speed(t)>2 else 'idle' if j%2 else 'low'
   toss=throwing(t,'park' if t<82 else 'ward') if j==(3 if t<82 else 4) else None
   actor(z,t,i,x,y,toss or pose,1,.96,not toss and burst(t,.93,.19*j),False,target=(285,120+10*sin(19*t)))
  elif hit in friendly_recovery:z.assists.append((i,x,y,t-hit,False))
  else:fall(z,t,i,x,y,t-hit,1,.96,True)

def park_hammer(z,t,cam):
 hit=71.53
 # Stage the encounter in the near lane, clear of the planters.
 y=162
 x=key(t,(68.45,3068),(70.85,3278),(71.38,3300),(71.53,3304),(71.81,3304),(72.65,3321))-cam
 red=key(t,(69.78,3444),(71.32,3329),(hit,3327))-cam
 if t<hit:actor(z,t,4,red,y,'run' if t<71.32 else 'idle',-1,.98)
 else:fall(z,t,4,red+22*e(t,hit,hit+.4),y,t-hit,-1,.98,True)
 if t<72.65:
  swing=window(t,71.23,hit,71.69,72.16)
  builder(z,t,0,x,y,1,1,swing,walking=t<71.38 or t>71.83)
  spark(z,red,y-17,t-hit,14,Y)
  if t>72.47:
   q=e(t,72.47,72.65)
   xx=mix(320,x,q)
   l(pen(z),xx,145,xx+16,142,Y,2)
 else:
  fall(z,t,0,x,y,t-72.65,1,1,True,unarmed=True)
  angle=-1.84+1.7*e(t,72.65,73.1)
  xx=x-9*e(t,72.65,73.1)
  yy=y-2-14*(1-e(t,72.65,73.1))
  end=xx+18*cos(angle);top=yy+18*sin(angle)
  d=pen(z)
  l(d,xx,yy,end,top,K,4);l(d,xx,yy,end,top,'#ad8453',2)
  for w,c in [(7,K),(5,'#858997')]:l(d,end-5*sin(angle),top+5*cos(angle),end+5*sin(angle),top-5*cos(angle),c,w)

def town(z,t,cam):
 if 59<t<88:
  for pos in (3194,3331):planter(pen(z),pos-cam,147)
  allied(z,t,cam,[(3266,65.97),(3295,67.24),(3211,71),(3184,74.96),(3241,76.7),(3160,63.74),(3312,69.34)])
  battleline(z,t,cam,park_line,4)
  if 61.8<t<76:trails(z,t,3,110,149)
 if 83<t<112:
  if t>83:allied(z,t,cam,[(3610,89.4),(3760,95),(3820,98.5),(3927,101),(4027,104.66),(4110,107),(3806,93.82),(3988,101.92)])
  battleline(z,t,cam,ward_line,4)
  if 86<t<107:
   trails(z,t,5,93,146)

@cache
def wreck(kind):
 team=5 if kind=='tank' else 0
 model=vehicle(kind,team)
 frame=model.crop((0,39 if kind=='tank' else 25,model.width,model.height))
 dark=Image.new('RGB',frame.size,'#291f29')
 hull=Image.blend(frame.convert('RGB'),dark,.64).convert('RGBA')
 hull.putalpha(frame.getchannel('A'))
 d=pen(hull)
 rng=Random(15)
 for i in range(30):
  x=rng.randint(12,97)
  y=rng.randint(5,17)
  b(d,x,y,6,4,rng.choice(['#343037','#161a24','#50413c']))
  if i%4==0:b(d,x,y,3,1,'#ff833d')
 return hull

def apc_cloud(z,t,x):
 # Turbulent, pale smoke rolls back over the left edge of the vehicle.
 age=t-117
 if not 0<=age<9:return
 d=pen(z,'RGBA')
 for j in range(55):
  q=age-.094*j
  if not 0<=q<3.75:continue
  f=e(q,0,1.8)
  dx=sin(2.4*j)
  cx=x-43-12*e(q,0,.46)+f*(25+26*dx)+4*sin(3*q+j)
  cy=113-18*q-9*f*(1+cos(j*4))
  r=round(3+f*(12+6*sin(j*1.1)))
  opacity=round((175-35*f)*(1-e(q,1.65,3.75)))
  color=('#95a4b3','#e3e5da','#b8c5ce','#c9d2d4')[j%4]
  o(d,cx,cy,r,(*rgb(color),opacity))
  o(d,cx+2,cy-r*.35,r*.72,(246,244,220,opacity//3))

def flight_pos(t):
 return 409-201*e(t,122.9,126.6)+27*sin(1.7*t),57+5*sin(3*t)

def rocket_fx(z,t,apc):
 d=pen(z)
 for n,(hit,end,ground) in enumerate(((127.36,apc,110),(128.5,104,158),(131.85,86,145))):
  launch=hit-.78
  if n:boom(z,end,ground,t-hit,.89)
  if not launch<=t<hit:continue
  x,y=flight_pos(launch)
  x-=16;y+=10
  q=u(t,launch,hit)
  for k in range(13,0,-1):
   p=q-k*.032
   if p<0:continue
   o(d,mix(x,end,p),mix(y,ground,p),2+k*.18,'#c9c1a7' if k>2 else Y)
  def point(offset):return mix(x,end,q+offset),mix(y,ground,q+offset)
  l(d,*point(-.07),*point(.035),K,5)
  l(d,*point(-.066),*point(.02),'#afb9ba',3)
  o(d,*point(-.075),2,W)

def helicopter_pass(z,t,cam):
 # Track the same player all the way to the impact and HUD change.
 if not 129.28<=t<130.55:return
 d=pen(z)
 end=hero(130,1)[0]-cam
 for j in range(4):
  hit=129.46+j*.18
  v=t-hit
  sx,sy=flight_pos(hit-.18)
  sx-=37;sy+=9
  tx=end+33-11*j
  ty=150 if j<3 else 132
  if -.18<=v<0:
   q=(v+.18)/.18
   k=max(0,q-.4)
   l(d,mix(sx,tx,k),mix(sy,ty,k),mix(sx,tx,q),mix(sy,ty,q),'#ff8140',3)
   l(d,mix(sx,tx,k),mix(sy,ty,k),mix(sx,tx,q),mix(sy,ty,q),W)
   if q<.55:o(d,sx,sy,3,Y)
  spark(z,tx,ty,v,10 if j<3 else 18,Y)
 if 130<=t<130.14:o(pen(z,'RGBA'),end,133,18,(255,154,49,100))

def forest(z,t,cam):
 d=pen(z)
 apc=path(t)-cam-91-128*(1-e(t,107,113))
 if t<127.51:
  car(z,t,'apc',0,apc,135,s=.85,moving=t<114)
  apc_cloud(z,t,apc)
 else:
  stamp(z,wreck('apc'),apc,135,.85,rot=-6)
  rubble(d,apc-47,138,87)
 if t>127.36:
  fire(z,t,apc,108,.92)
  boom(z,apc,112,t-127.36,1.35)
 tank=437-186*e(t,114,117)
 if t>=114:
  if t<125.19:
   car(z,t,'tank',5,tank,135,-1,.91,t<117)
  else:
   stamp(z,wreck('tank'),tank,135,.91,-1,rot=4)
   rubble(d,tank-38,138,87)
  if t<125.04:
   for a,end in [(117.04,112),(118.17,185),(119.44,69),(121.84,141),(123.67,84)]:
    v=u(t,a,a+.24)
    if 0<v<1:
     l(d,tank-66,91,mix(tank-66,end,v),mix(91,127,v),Y,2)
     spark(z,tank-67,92,t-a,15)
    boom(z,end,128,t-a-.24,.85)
  else:
   fire(z,t,tank+9,104,1)
   fire(z,t,tank+47,125,.73)
   boom(z,tank,111,t-125.04,1.42)
 battleline(z,t,cam,[(108,117.34,4443),(109,118.41,4499),(110,117.41,4417)],4)
 allied(z,t,cam,[(4380,119.7),(4435,117.32),(4503,118.45),(4398,119.72)])
 if t>122.9:
  x,y=flight_pos(t)
  fly(z,t,'viper',x,y,.53,-1)
  if t>125:
   rocket_fx(z,t,apc)
   if t<135.83 and t%1<.62 and not (126.45<t<128.68 or 129.26<t<130.42 or 131<t<131.93):
    for j in range(3):
     q=(t*4+j*.23)%1
     target=60+86*(.5+.5*sin(6*t))
     l(d,mix(x-31,target,q),mix(y+8,150,q),mix(x-31,target,q+.09),mix(y+8,150,q+.09),Y)
   for a,X in [(126.35,29),(130.8,109),(133.3,64),(135.83,113)]:
    spark(z,X,150,t-a,12,Y)
 for j in range(3):
  start=131.35+.56*j
  stop=133.47+.36*j
  if t<start:continue
  x=mix(-23,(86,42,16)[j],u(t,start,stop))
  pose='run' if t<stop else ('low' if j==0 else 'idle')
  actor(z,t,5,x,(137,150,136)[j],pose,1,.96,t<135.83 and burst(t,.64,j*.11),False,target=(160,131))
 if 112<t<135.83 and not (126.5<t<128.7 or 131<t<131.98):trails(z,t,3,103,146)

def foreground_team(z,t):
 d=pen(z)
 tank=251
 for j in range(2):
  launch=(120.25,124.32)[j]
  x=mix(-48,29+j*77,e(t,117.9+j*.4,120+j*.85))
  y=167+j*4
  if t<(126.36,128.5)[j]:
   pose='run' if t<119.65+j*.78 else 'low' if launch-.78<t<launch+.72 else 'idle'
   actor(z,t,8-j,x,y,pose,s=.94)
   if pose=='low':
    l(d,x-10,y-11,x+27,y-21,K,8)
    l(d,x-10,y-12,x+26,y-22,'#949773',5)
    b(d,x-13,y-15,6,9,K)
   q=u(t,launch,launch+.72)
   if 0<q<1:
    for k in range(13):
     p=max(0,q-k*.032)
     o(d,mix(x+27,tank,p),mix(y-21,110,p),2+k*.18,'#c9c1a7' if k>2 else Y)
   if j==0:boom(z,tank-35,114,t-launch-.72,.78)
  else:fall(z,t,8-j,x,y,t-(126.36,128.5)[j],s=.94,dead=True)

releases=[166+1.42*j+.16*sin(j*2)+(.62 if j==12 else 0) for j in range(23)]+[198.07]
drops={0:(147.8,151.55,232),2:(153.55,156.85,178),4:(155.65,159.04,52)}
def flank(t,j):
 target=56-33*j
 if j in drops:
  a,b1,dest=drops[j]
  off=mix(dest-155,target,e(t,b1,160.2))
  if j==2:off=mix(105,target,u(t,157.36,160.2))
 else:
  start=147.04+(j//2)*.81
  off=mix(-194,target,u(t,start,start+max(2,(194+target)/35)))
 return path(t)+off-max(0,t-162)*(6+j*2)-40*max(0,t-170)
def blast_site(j):
 if j in (0,1,2):
  lane=(0,2,1)[j]
  return flank(releases[j]+1.14,lane),143+6*(lane%3)
 if j==12:return 6176,148
 if j==14:return 6166,149
 if j>=16:
  hit=releases[j]+1.14
  x=hero(hit,1)[0]
  return x+(-51,53,-55,50,-52,-57,-53,-59)[j-16],146
 a=releases[j]
 return (path(a+1.14)+(36,-108,65,-57,18,-128)[j%6] if a<198 else path(a)-86),145+5*(j%3)

def reunion(z,t,cam):
 for j in range(7):
  hit={0:releases[0]+1.14,2:releases[1]+1.14,1:releases[2]+1.14,3:165.28}.get(j,999)
  x=flank(min(hit,t),j)-cam
  who=[0,6,7,0,6,8,7][j]
  y=139+6*(j%3)
  if j==2 and t<158.46:continue
  if j in drops:
   start,land,dest=drops[j]
   if t<start:continue
   if t<land:
    q=u(t,start,land)
    chute(z,t,who,dest+32*(1-q)+6*sin(q*2*pi),mix(-6,y,q),.94,1)
    continue
   if t<land+.52:
    q=e(t,land,land+.52)
    for k in range(6):o(pen(z),x-14+5*k-16*q,y-56+55*q,5*(1-q),Y,8*(1-q))
    actor(z,t,who,x,y,'duck',s=.94)
    continue
  if t>=hit:
   if j==3:fall(z,t,who,x,y,t-hit,1,.94,True)
   continue
  if 154.93<t<157.4 and j!=2:
   actor(z,t,who,x,y,'rest',s=.94)
   continue
  a=160.26+j*.09
  if a<t<164.35 and j%2==0:crawl(z,t,who,x,y,x+cam,e(min(t-a,164.35-t),.08,.47))
  else:actor(z,t,who,x,y,'low' if 160.25<t<164.4 or 166<t<168 else 'run' if t<151+j*1.2 or t>160 else 'march',s=.94)
 if 150<t<155.7:
  takeoff(z,t,-56+(t-150)*81,53+sin(t)*3,0,.37,1)

def smoke(z,t,x,y,delay):
 v=t-delay
 if not 0<v<14:return
 d=pen(z,'RGBA')
 for j in range(43):
  age=v-j%9*.14
  if age<=0:continue
  angle=j*2.4
  spread=e(age,0,1.55 if delay<184 else 2.6)
  radius=round((10+8*(j%4)/3)*spread)
  a=x+39*sin(angle)*spread+age*.9
  h=y-(31+28*cos(angle*1.7))*spread-2*age
  alpha=round((65+7*(j%4))*(1-e(v,4,11))*(.74 if delay>198 else 1-.64*e(t,185.62,186.99)))
  color=['#aab8bb','#d1d6ca','#85929f','#e2e0cd'][j%4]
  o(d,a,h,radius,(*rgb(color),alpha))

def relief(t,j):
 # Bring the two rear runners forward as the first wave drops out.
 off=16-42*j
 if j==4:off+=158*e(t,209.6,214.3)
 if j==5:off+=215*e(t,213.1,219.9)
 return min(path(t)+off,path(198)-154-30*j+53*(t-198))

def recapture(z,t,cam):
 d=pen(z)
 if 169<t<204:
  for j in range(3):
   a=182.18+j*1.48
   world=path(min(t,181))+(-132,-88,9)[j]-155*(1-e(t,174,181))
   if j==2:world+=49*u(t,185.56,186.98)
   x=world-cam
   y=139+j*5
   dest=6136+j*49-cam
   v=u(t,a,a+1.13)
   smoke(z,t,dest,147,a+1.13)
   if 0<v<1:arc_sprite(z,v,world-cam+13,y-30,dest,143,True)
   hit=releases[14]+1.14
   if j==2 and t>=hit:
    continue
   pose='run' if t<181 or (j==2 and 185.56<t<186.98) else 'low'
   if a-.36<t<a+.31:pose='mist' if t<a-.07 else toss_pose(t-a)
   actor(z,t,[6,7,0][j],x,y,pose,s=.94)
 if releases[14]+2.24<=t<204:
  fall(z,t,0,6140-cam,140,2,1,.94,True)
 if 196.30<=t<198.24:
  for j,a in enumerate(charge_times):
   if t<a:continue
   q=u(t,a,a+.56)
   wx,wy=hero(a,1)
   x=mix(wx+13,RETURN-34+8*j,q)-cam
   y=mix(wy-30,91+14*j,q)-(33+3*j)*sin(pi*q)
   charge(d,x,y,int(t*10)%2)
 for a,i,dest in pool_smoke:
  if a+1.05<t<a+12.05:smoke(z,t,dest-cam,146,a+1.05)
 if 199<t<235:
  for j in range(6):
   hit={0:209.1,1:216.5,2:212.2,3:222.6,4:214.95,5:220.1}.get(j)
   if hit and t>=hit:
    if hit in friendly_recovery and t<hit+7:
     z.assists.append(([7,8,0,6,7,0][j],relief(hit,j)-cam,140+6*(j%3),t-hit,False))
    elif hit not in friendly_recovery and t<hit+2.5:
     fall(z,t,[7,8,0,6,7,0][j],relief(hit,j)-cam,140+6*(j%3),t-hit,1,.94,True)
    continue
   x=relief(t,j)-cam
   if t>226:x-=32*(t-226)
   toss=throwing(t,'pool') if j==1 else None
   pose='run' if abs(relief(t+.04,j)-relief(t-.04,j))>.2 or t>226 else 'idle'
   actor(z,t,[7,8,0,6,7,0][j],x,140+6*(j%3),toss or pose,s=.94,shot=not toss and t<226 and burst(t,.8,j*.23),target=(294,124))
  battleline(z,t,cam,pool_line,5)
  if 202<t<226:
   trails(z,t,6,91,143)
  if 231<t<234:banner(z,160,31,'CAPTURED',C)

def pressure(z,t,cam):
 d=pen(z)
 for j,a in enumerate((160.16,160.9,162.32,163.65,165.14,166.47,168.32,169.83,170.98,172.5,174.2,176.31,178.8,180.51,182.3,183.6)):
  v=t-a
  if not 0<=v<.48:continue
  hit={1:2,8:3,11:1}.get(j)
  X,y=hero(a+.14,hit or 1)
  X+=0 if hit else (26,-103,10,-43)[j%4]
  if j==4:X,y=flank(a+.14,3),135
  X-=cam
  y-=18 if hit else 12
  if v<.14:
   q=v/.14
   for w,col,r in [(2,'#fb8035',.4),(1,W,.28)]:
    k=max(0,q-r)
    l(d,mix(330,X,k),mix(71,y,k),mix(330,X,q),mix(71,y,q),col,w)
  else:spark(z,X,y,v-.14,13,Y)
 gx=RETURN+6-cam
 for a,i,dest in pool_smoke:
  if a<=t<a+1.05:
   sx,sy=hero(a,i)
   arc_sprite(z,u(t,a,a+1.05),sx+13-cam,sy-30,dest-cam,143,True)
 if 198.53<t<204:
  if t<198.91:actor(z,t,5,gx,144,'follow',-1,1,False,False)
  else:fall(z,t,5,gx,144,t-198.91,-1,1,True)
  if 198.74<=t<198.91:
   q=u(t,198.74,198.91)
   l(d,mix(hero(t,1)[0]+24-cam,gx,max(0,q-.52)),132,mix(hero(t,1)[0]+24-cam,gx,q),132-6*q,W,2)
 for j,a in enumerate(releases):
  v=t-a
  if not 0<=v<2.8:continue
  X,y=blast_site(j)
  X-=cam
  if v<1.14:
   start=RETURN-8-cam if a>=198 else max(RETURN-8-cam,camera(a)+352-cam)
   if a<179:start=camera(a)+370-cam
   arc_sprite(z,v/1.14,start,114,X,y)
  else:boom(z,X,y,v-1.14,.76 if j in (0,1,2,14) else .69+.09*(j%3))
 # Reveal the falls on the near edge of the burst. Stop at the landing pose.
 for j,who in [(0,0),(1,7),(2,6),(14,0)]:
  dt=t-releases[j]-1.14
  if dt<0 or (j==14 and dt>=1.1):continue
  X,y=blast_site(j);X-=cam
  if X<-46:continue
  q=e(dt,0,.47)
  offset=(26 if j in (0,2) else -26)
  y=mix(y-(0 if j==14 else 4),160 if j!=14 else 140,q)-10*sin(q*pi)
  fall(z,t,who,X+offset*q,y,dt,1,.94,True)








def bad_landing(z,t,cam):
 d=pen(z)
 hit=154.86
 ready=157.33
 x=path(hit)+105-cam
 y=161
 if t<hit:
  q=u(t,153.55,hit)
  h=-9+170*q*q
  a=260+15*(1-q)
  for j in range(5):
   dx=18 if j%2 else -18
   v=h-34-(j*13+int(t*145))%46
   l(d,a+dx+j%3,v,a+dx+j%3,v+9*q,W)
  actor(z,t,7,a,h,'jump',s=.96)
  if q>.42:say(z,a+14,h-41,'!',Y,2)
  return
 dt=t-hit
 x3,y3=hero(t,3)
 x3-=cam
 if t<ready:
  q=e(t,hit,hit+.82)
  med=mix(x3,x-22,q)
  if dt<.46:fall(z,t,7,x,y,dt,1,.96,unarmed=True)
  else:actor(z,t,7,x,y,'down' if t<ready-.28 else 'sit',s=.96,unarmed=True)
  if dt<.55:
   f=dt/.55
   for j in range(14):
    o(d,x+cos(j*2.4)*(7+26*f),y-4-13*sin(f*pi)*(1+j%3*.4),4*(1-f),'#dec99a')
   spark(z,x,y-4,dt,14,Y)
  actor(z,t,3,med,mix(y3,y,q),'run' if q<1 else 'aid')
  if q<1:say(z,x,y-31,'+',R,2)
  else:
   v=u(t,hit+.82,ready-.23)
   b(d,x-13,y-37,30,5,K);b(d,x-12,y-36,round(28*v),3,G)
   say(z,x,y-28,'+',G if v==1 else W,2)
   b(d,med+6,y-12,10,9,K);b(d,med+7,y-11,8,7,'#269b91')
   b(d,med+10,y-10,2,5,W);b(d,med+8,y-8,6,2,W)
 else:
  q=u(t,ready,158.46)
  actor(z,t,7,flank(t,2)-cam,mix(y,151,q),'run' if q>.22 else 'duck',s=.94)
  actor(z,t,3,mix(x-22,x3,q),mix(y,y3,q),'run',-1)
  if q<.55:say(z,mix(x,flank(t,2)-cam,q),111-15*q,'+',G,2)

def finale(z,t,cam):
 d=pen(z)
 dt=t-FINAL_HIT
 x=path(FINAL_HIT)-cam
 if dt<0:
  a=path(FINAL_HIT)+46-cam
  o(d,a,151,13,K,3);b(d,a-9,146,19,5,K)
  b(d,a-8,147,17,3,'#756632');b(d,a-6,147,12,1,Y)
  b(d,a-3,144,7,3,K);b(d,a-2,144,5,2,R if int(t*10)%2 else Y)
  if -.92<dt<-.27:say(z,a,125,'!',Y,2)
  return
 # A short upward kick, followed by a dark, empty truck shell.
 q=u(dt,0,.85)
 X=x+21*e(q)
 Y1=151-35*4*q*(1-q)
 o(d,X,151,73,K,5)
 stamp(z,vehicle('ural',0) if dt<.23 else wreck('ural'),X,Y1,.99,rot=round(19*sin(pi*q)-5*q))
 if dt>.18:
  fire(z,t,X+32,Y1-22,.79)
  fire(z,t,X-32,Y1-18,.48)
 for j in range(27):
  v=dt-j%4*.04
  if v<0:continue
  a=x+17+(j%9-4)*22*v
  h=133-(67+j%8*15)*v+115*v*v
  if h<153:b(d,a,h,3+j%4,2+j%3,[K,'#af8756','#64483c'][j%3])
 for i,seat,end,ground in [(1,16,267,158),(2,-22,100,166),(3,-46,39,156)]:
  v=u(dt,0,.97+.11*i)
  a=mix(x+seat,end,v)
  h=mix(116,ground-8,v)-(57+8*i)*4*v*(1-v)
  if v<1:
   stamp(z,body(i,'hit',0,False).crop((22,10,58,45)),a,h,1,1,.5,.5,round(90*v if i==1 else -270*v))
  else:
   actor(z,t,i,end,ground,'dead')
   say(z,end,ground-29,str(i)+'P',R)
   say(z,end,ground-20,'X',R)
 for a,v,s in [(x+45,dt,1.32),(x-12,dt-.14,1.48),(x+13,dt-.29,1.17)]:
  boom(z,a,132,v,s)



