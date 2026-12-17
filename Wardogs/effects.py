from motor import *
def boom(z,x,y,v,s=1,water=False):
 if not -.03<=v<1.8 or x<-80 or x>400:return
 v=max(0,v);d=pen(z);r=Random(715)
 if v<.14 and not water:
  o(pen(z,'RGBA'),x,y,68*s, (255,211,96,int(95*(1-v/.14))))
  for i in range(15):
   a=i*.418;h=r.randint(16,49)*s
   poly(d,[(x,y),(x+h*cos(a),y+h*sin(a)),(x+7*s*cos(a+.8),y+7*s*sin(a+.8))],W)
 for j in range(22):
  t=v-r.random()*.29
  a=j*2.4;dist=s*r.uniform(6,29);life=r.uniform(.6,1.44)
  if not 0<t<life:continue
  q=t/life;size=round(s*(11+4*sin(j))*e(t,0,.14)*(1-q*q))
  if size<1:continue
  X=x+dist*cos(a)*e(t,0,.45)+q*8*s
  T=y+dist*.78*sin(a)*e(t,0,.4)-s*(6+34*q)
  if water:
   T+=q*q*70*s
   if T<=y:o(d,X,T,size,'#65dbeb');o(d,X,T-size*.4,size*.7,W)
  else:
   colors=[('#c33627','#ff822b',W),('#7d2e32','#ed4821',Y),('#4b3542','#885049','#ce8246'),('#332b3b','#493a48','#796470'),('#352f42','#5b5361','#6d6775')][min(4,int(t*6))]
   o(d,X,T,size+1,K);o(d,X,T,size,colors[0]);o(d,X+1,T-2,size*.85,colors[1]);o(d,X+size*.22,T-size*.35,size*.62,colors[2])
 if v<.33:o(d,x,y-6*s,s*21*(1-v/.33),W)
 r=Random(47)
 for i in range(29):
  dx=r.uniform(-72,72)*s;dy=r.uniform(39,135)*s
  T=y-dy*v+103*s*v*v
  if T<=y:l(d,x+dx*v,T,x+dx*(v+.04),T+(186*v-dy)*.04,W if water else (K if i%2 else Y),1+i%2)
def fire(z,t,x,y,s=1):
 d=pen(z)
 for j in range(16):
  q=(t*.49+j*.272)%1
  X=x+(sin(2*t+j)*6+q*14)*s;T=y-q*69*s
  o(d,X,T,(6+q*7)*s,['#524453','#352d3b','#71606a'][j%3])
 for j in range(16):
  q=(t*1.95+j*.382)%1
  X=x+10*s*sin(j);T=y-(25+9*sin(j*6))*q*s
  o(d,X,T,9*s*(1-q),['#e73721','#fe7c2a',Y][j%3])
  b(d,X+q*7,T-q*22*s,1,2,Y)
def trails(z,t,count,top=57,bot=140):
 d=pen(z)
 for j in range(count):
  q=(t*(1.34+(j%3)*.3)+j*.367)%1
  if q>.46:continue
  f=1 if j%2 else -1
  x=160+f*(q*920-210)
  y=top+int((bot-top)*abs(sin(j*25+int(t*(1.34+(j%3)*.3)+j*.367)*5)))
  l(d,x-f*22,y,x,y+1,'#ff9441' if j%3 else W);b(d,x,y+1,5,1,W)
def barrage(z,t,points,side=1):
 d=pen(z)
 for j,(time,x,y,s) in enumerate(points):
  v=t-time
  if -.77<v<0:
   X=x-side*140*v;T=y+185*v
   l(d,X,T,X+side*28,T-37,'#e18349',2);l(d,X,T,X+side*10,T-14,W,2)
   for k in range(8):b(d,X+side*(31+k*4),T-40-k*5,1,1,Y)
  boom(z,x,y,v,s)
def spray(z,t,rain=False):
 d=pen(z,'RGBA')
 for j in range(143 if rain else 41):
  if rain:
   x=(j*79-t*58)%330;y=(j*43+t*(152+28*(j%3)))%191
   l(d,x,y,x-3,y+9,(167,218,255,68+j%4*11))
   if y>163:b(d,x,132+j%31,4,1,(180,219,236,157))
  else:
   x=(j*113+t*28+8*cos(j+t*2))%320;y=(j*19-t*(24+8*sin(j)))%180
   b(d,x,y,1+j%2,1,(*rgb([Y,'#ff7137',W][j%3]),184))
def skirmish(z,t,cam,y=126,s=.46,n=10):
 for j in range(n):
  i=(0,4,5)[j%3];f=1 if j%3==0 or j%6==5 else -1
  x=((j*179+f*t*(15+j%4*4)-cam)%380)-30;T=y+j%4*2
  v=(t+j*.78)%6
  if v<4.7:actor(z,t,i,x,T,'run' if v<3 else 'low',f,s,burst(t,.73,j*.14),False,target=(x+f*100,T-12))
  elif v<5.5:fall(z,t,i,x-f*17*(v-4.7),T,v-4.7,f,s,True)
  else:actor(z,t,i,x,T,'dead',f,s,tag=False)

