from action import *
def title(z,t):
 q=window(t,.22,.8,2.55,3.3)
 if not q:return
 p=z.copy();y=3+round((1-q)*9)
 for dy,col in [(4,K),(3,'#622d28'),(1,'#a1482d'),(0,Y)]:say(p,160,y+dy,'WARDOGS',col,4)
 top=txt('WARDOGS',W,4);put(p,top.crop((0,0,top.width,15)),160-top.width/2,y-2)
 d=pen(p);b(d,56,y+37,36,1,Y);b(d,227,y+37,36,1,Y)
 say(p,160,y+34,'TIMES ARE CHANGING',C)
 z.paste(Image.blend(z,p,q))
def radar(z,t):
 d=pen(z,'RGBA')
 o(d,23,157,18,(7,14,27,206))
 d.ellipse((6,140,40,174),outline='#91b1b5')
 d.ellipse((13,147,33,167),outline='#375467')
 l(d,23,141,23,173,'#375467')
 l(d,7,157,39,157,'#375467')
 l(d,23,157,23+16*cos(3*t),157+16*sin(3*t),'#61a899')
 # Use seats or formation positions while a player is inside or respawning.
 players={}
 for i in (1,2,3):
  x,y=hero(t,i)
  if boarded(t,i)[0]:x=path(t)+(5,-18,-40)[i-1]
  players[i]=(x-camera(t),y)
 for i,x,y in z.contacts:
  if i<=3:players[i]=(x,y)
 cx,cy=players[1]
 for i,x,y in z.contacts:
  dx,dy=(x-cx)/10,(y-cy)/4
  if i>3 and dx*dx+dy*dy<225 and 0<=x<320:
   b(d,22+dx,156+dy,3,3,teams[i])
 poly(d,[(20,160),(22,153),(26,159)],C)
 # Keep both pips legible even when all three share the same vehicle.
 for i in (2,3):
  x,y=players[i]
  dx,dy=(x-cx)/7,(y-cy)/4
  dy=min(-7,dy) if i==2 else max(6,dy)
  scale=max(1,sqrt(dx*dx+dy*dy)/14)
  px,py=23+dx/scale,157+dy/scale
  o(d,px,py,2,K)
  b(d,px-1,py-1,3,3,C if i==2 else '#b4d8ff')

def hud(z,t):
 if t<FINAL_HIT:radar(z,t)
 if t<9.7 or 137.82<t<146.9 or 247<t<FINAL_HIT:return
 d=pen(z,'RGBA')
 for i in (1,2,3):
  dead=disabled(t,i)
  x=5+(i-1)*39
  b(d,x,5,37,17,(8,13,25,191));b(d,x,5,1,17,C if not dead else R)
  put(z,head(i).resize((19 if i==1 else 17,15),0),x+1,6);say(z,x+26,7,str(i)+'P',W if not dead else R)
  b(d,x+20,16,13,3,C if not dead else R)
  if dead:say(z,x+9,10,'X',R)
def end(z,t):
 q=e(t,245,246.7)
 if q:
  p=z.copy()
  if t<FINAL_HIT:
   say(p,160,37,'BLUE SQUAD',K,3);say(p,160,35,'BLUE SQUAD',W,3)
   say(p,160,64,'1P   +   2P   +   3P',C)
   q*=1-e(t,250.55,FINAL_HIT)
  else:
   q=e(t,252.55,253.18)
   say(p,160,37,'GAME OVER',K,3);say(p,160,35,'GAME OVER',R,3)
   if t>253.24 and int(2.6*t)%2:say(p,160,68,'-  CONTINUE ?  -',Y)
  z.paste(Image.blend(z,p,q))

