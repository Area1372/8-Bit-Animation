from pixel import *
# Sky, sunlight, ridge, tree line, shadow, soil, highlights
pal={
 'day':'346494 80c3d0 fff1bf fffde1 8199a4 4d747c 2d4b56 24383c 617b47 d9cb62',
 'dawn':'493953 b66b64 ffcd83 fff6b3 a56769 72485f 49384f 27273c 785145 ec9b56',
 'fog':'23334b 506780 93b4b5 cbe2ca 657d90 3f5a70 25394b 182338 3f5757 80a689',
 'gold':'604670 e97861 ffd487 fffff1 a4535e 74405b 493047 292238 914b3e f6a646',
 'night':'0d1429 28446e 6491a0 fffbcb 344f6d 243652 17253f 121a31 234050 63a4a0',
 'end':'5e7492 c7bfa6 ffe3ae fff9d5 a99385 72687a 454455 25283a 897447 f5c460'
}
pal={k:swatches(v) for k,v in pal.items()}
@lru_cache(96)
def sky(m,X=235,T=53):
 a,h,y,w,*_=pal[m];z=Image.new('RGB',(320,180),h);d=pen(z)
 for j in range(0,180,3):b(d,0,j,320,3,shade(a,h,j/53) if j<54 else shade(h,y,u(j,54,108)))
 r=Random(73)
 if m=='night':
  for i in range(90):b(d,r.randrange(320),r.randrange(84),1,1,r.choice([w,h]))
 a=pen(z,'RGBA')
 for j in range(9,2,-1):o(a,X,T,j*6,(*rgb(w),17 if m=='fog' else 26))
 if m!='fog':o(d,X,T,16 if m!='end' else 19,w)
 for j in range(34):
  x=r.randrange(346)-18;t=r.randrange(8,98);s=r.randrange(8,65)
  v=shade(h,w,.18+.5*t/100)
  for i in range(4):
   b(a,x+r.randrange(-7,9),t+i*2,s*r.uniform(.5,1.1),2,(*v,80 if i<3 else 150))
  if j%2:b(a,x-6,t+7,s//2,1,(*rgb(w),136))
 return z
def pine(d,x,y,v,c,light=None):
 l(d,x,y,x,y-v,c,max(1,v//27))
 for j in range(2,v*4//5+1,max(2,v//13)):
  a=j*.24
  poly(d,[(x,y-v+j-v//7+2),(x-a,y-v+j+2),(x,y-v+j),(x+a,y-v+j+3)],c)
  if light:l(d,x+a,y-v+j+2,x+1,y-v+j-v//9,light,max(1,v//34))
def pylon(d,x,y,h,c):
 v=h*.13
 for k in (-1,1):
  l(d,x+k*v,y,x,y-h,c,2)
  for a in [.21,.39,.56]:
   w=h*a*.47+2
   l(d,x-w,y-h+a*h,x+w,y-h+a*h,c)
   l(d,x+w*k,y-h+a*h,x,y-h+(a+.08)*h,c)
   b(d,x+w*k,y-h+a*h,1,4,c)
 for j in range(8):
  l(d,x+j*v/8*(-1)**j,y-h+j*h/8,x+(j+1)*v/8*(-1)**(j+1),y-h+(j+1)*h/8,c)
@cache
def ridge(m,k):
 z=layer(640);d=pen(z);r=Random(2)
 a,h,y,w,M,F,S,A,E,H=pal[m]
 for n,col in enumerate([M,F]):
  for i in range(0,640,2):
   j=91+14*n+int(8*sin(i*pi/80)+6*cos(i*pi/64+n)+6*sin(i*pi/20)*.45)
   b(d,i,j,2,140-j,col)
   if k in ('plain','trees','flowers','church','grave') or i%130<35:
    v=r.randrange(2,11)
    l(d,i,j,i,j-v,col);b(d,i-1,j-v//2,3,v//2,col)
   if n==0 and j<84 and i%5==0:l(d,i,j,i-4,j+4,shade(M,y,.45))
 if k in ('city','base','road','town'):
  for x in range(0,640,16):
   j=r.randrange(56 if k=='city' else 74,112)
   c=r.choice([F,shade(M,F,.4),shade(F,S,.4)])
   b(d,x,j,19,130-j,c);b(d,x+3,j-3,8,3,c)
   if r.random()<.3:l(d,x+5,j-10,x+5,j,F)
   for xx in range(x+2,x+16,5):
    for yy in range(j+3,112,7):
     b(d,xx,yy,3,3,r.choice([F,M,c,H if m in ('gold','night') else M]))
   if x%96==0:
    b(d,x,j-18,4,65,F);b(d,x,j-17,4,2,H)
 else:
  for x in range(0,640,4):pine(d,x,125,r.randint(12,27),F)
 for x in range(2,640,6):
  o(d,x,r.randrange(113,120),r.randrange(4,9),S)
  b(d,x,120,7,12,S)
 return z
def view(t,cam,m,k):
 z=sky(m).copy();strip(z,ridge(m,k),cam*.19)
 d=pen(z)
 for i in range(7):
  x=(90+t*9-i*9-cam*.12)%380-30;y=48+abs(i-3)*3+3*sin(i+t*1.4)
  a=round(2*sin(i+t*6))
  l(d,x-2,y-a,x,y,pal[m][6]);l(d,x,y,x+2,y-a,pal[m][6])
 return z
def leafy(d,r,x,y,w,h,p):
 a,b1,c,l1=p
 o(d,x,y,w,a,h)
 for i in range(max(8,int(w*h/11))):
  v=r.random()*pi*2;dist=sqrt(r.random());dx=cos(v)*dist*w;dy=sin(v)*dist*h
  rad=r.randint(2,6)
  co=(a,b1,c)[min(2,max(0,int(1.3-dy/h+dx/w*.5+r.uniform(-.5,.5))))]
  o(d,x+dx,y+dy,rad,co,rad*.84)
  if co!=a:
   b(d,x+dx+1,y+dy-rad+1,rad-1,1,l1 if co==c else c)
   b(d,x+dx+rad-1,y+dy-rad+2,1,2,c)
def broad(d,x,y,h,r,p,birch=False):
 a,m,c,g=p
 bark='#beaf91' if birch else m
 for j in range(6):
  dx=r.randrange(-18,20);ty=y-h+r.randrange(12,40)
  l(d,x,y-h//3,x+dx,ty,a,3);l(d,x+1,y-h//3,x+dx,ty,bark)
  leafy(d,r,x+dx,ty-6,14,16,p)
 b(d,x-3,y-h+15,6,h-15,a);b(d,x,y-h+15,3,h-17,bark)
 for j in range(20):
  b(d,x+r.randrange(-2,3),y-r.randint(4,h-17),r.randint(1,4),r.randint(1,5),a if j%3 else c)
 leafy(d,r,x,y-h+8,17,14,p)
def house(d,x,y,v,r,m):
 a,h,Y1,w,M,F,S,A,E,H=pal[m]
 wall=r.choice(['#b68b71','#cdab84','#c5bba2','#978986'])
 wall=shade(wall,F,.32)
 b(d,x,y-v,85,v,S);b(d,x+22,y-v,62,v,wall)
 b(d,x+22,y-v,62,6,M);b(d,x+22,y-6,62,6,F)
 for j in range(0,v,18):
  b(d,x+1,y-j-2,83,2,S)
  for i in range(4):
   X=x+6+20*i;T=y-j-16
   b(d,X-1,T-1,11,13,M);b(d,X,T,9,11,A);b(d,X+1,T+1,7,6, r.choice([F,F,S,H]))
   b(d,X+4,T,1,11,M);b(d,X,T+6,8,1,M);b(d,X-2,T+10,13,2,wall)
 b(d,x+27,y-17,12,17,S);b(d,x+28,y-13,9,13,A);b(d,x+26,y-18,16,2,M)
 b(d,x+54,y-v-14,7,16,S)
 poly(d,[(x-5,y-v),(x+12,y-v-13),(x+74,y-v-13),(x+90,y-v)],'#763c3a',A)
 for j in range(5):b(d,x+14-j*3,y-v-11+2*j,60+6*j,1,'#ad5c3c')
 b(d,x-3,y-v,91,2,A)
def sand(d,x,y,w,n):
 for j in range(n):
  for i in range(w):
   a=x+16*i+3*(j%2);t=y-6*j
   poly(d,[(a,t),(a+1,t-5),(a+4,t-7),(a+15,t-6),(a+16,t-2),(a+14,t)],'#836249',K)
   b(d,a+3,t-5,10,2,'#c39a60');b(d,a+3,t-5,4,1,'#f1c677');b(d,a+12,t-3,2,2,'#54403d')
def container(z,x,y,col):
 d=pen(z)
 b(d,x,y-42,96,42,K);b(d,x+1,y-40,94,38,col)
 for j in range(4,95,6):
  b(d,x+j,y-38,3,34,shade(col,K,.4));b(d,x+j+3,y-38,1,34,shade(col,W,.27))
 b(d,x+1,y-41,94,2,shade(col,W,.35))
 b(d,x+70,y-37,17,9,'#ddd2a5');b(d,x+71,y-36,15,2,K)
 for j in (4,87):b(d,x+j,y-8,5,5,K)
 for a in (12,16):b(d,x+a,y-36,2,26,'#272832')
def flower(d,x,y,v,s):
 l(d,x,y,x+s,y-v,'#364538',2)
 for j in range(2):
  a=(-1)**j;t=y-v//2+j*5
  poly(d,[(x,t),(x+7*a,t-4),(x+6*a,t),(x,t+2)],'#657537')
  l(d,x,t,x+6*a,t-3,'#9fa13a')
 r=v/5
 for i in range(9):o(d,x+s+r*cos(i*.7),y-v+r*sin(i*.7),max(1,r*.44),Y if i>4 else '#e68922')
 o(d,x+s,y-v,r,'#4c3129');o(d,x+s+1,y-v-1,r*.56,'#8a4d20')
 b(d,x+s+1,y-v-2,1,1,Y)
@cache
def middle(m,k):
 z=layer(640);d=pen(z);r=Random(44)
 a,h,y,w,M,F,S,A,E,H=pal[m];p=[A,S,E,H]
 if k=='trees':
  for x in range(0,640,7):pine(d,x,128,r.randint(50,112),S,F)
  for x in range(0,640,31):broad(d,x,135,r.randint(78,128),r,p,x%3==0)
 if k=='town':
  for x in range(0,640,128):
   house(d,x+8,126,r.choice([36,54]),r,m)
   broad(d,x+103,131,r.randint(51,79),r,[S,'#855039','#c67b32','#ffcc4a'])
 if k in ('base','road','plain','city'):
  for x in (82,402):pylon(d,x,125,78,S)
  for j in range(3):
   for x in range(640):
    f=((x-82)%320)/320
    b(d,x,65+13*j+sin(f*pi)*14,1,1,S)
  if k=='base':
   for x in range(0,640,96):
    container(z,x,129,r.choice(['#904539','#3a546b','#494654']))
    if x%3==0:sand(d,x+1,88,5,2)
  if k=='city':
   for x in range(0,640,128):house(d,x,125,r.choice([54,72]),r,m)
  if k=='road':
   for x in range(0,640,14):pine(d,x,126,r.randint(22,57),S,F)
   for x in range(0,640,80):
    b(d,x,61,3,69,A);b(d,x-6,66,15,2,A)
    for j in range(80):b(d,x+j,63+sin(j*pi/80)*9,1,1,A)
   b(d,0,119,640,10,S);b(d,0,120,640,2,M)
   for x in range(0,640,24):b(d,x,122,4,8,A);b(d,x,120,6,2,H)
 if k=='church':
  for x in (60,370):
   b(d,x,91,149,41,'#ac7247');b(d,x,95,149,5,'#815145')
   poly(d,[(x-7,91),(x+12,71),(x+135,71),(x+156,91)],'#444d46',S)
   for i in range(0,140,19):b(d,x+i,99,5,23,S)
   for X,T in [(x+15,62),(x+95,46)]:
    b(d,X,T,29,56,'#9b6541');b(d,X+7,T+1,22,54,'#d89b54')
    for j in (4,14,23):o(d,X+j,T+9,3,S,5);b(d,X+j-3,T+9,7,11,S)
    poly(d,[(X-4,T),(X+14,T-18),(X+34,T)],'#30504e',S);l(d,X+14,T-16,X+31,T-1,'#659080')
    b(d,X+14,T-24,1,8,S);b(d,X+12,T-22,5,1,S)
  for x in range(0,640,40):
   b(d,x,101,40,30,'#997759');b(d,x,103,38,27,'#b8996f');b(d,x,101,39,2,'#dfc494');b(d,x,124,40,7,'#75625a')
   for i in range(13):b(d,x+r.randint(1,37),r.randint(104,124),2,1,'#856c5b')
 if k in ('plain','flowers','grave'):
  for x in range(0,640,38):
   pine(d,x,119,r.randint(23,57),S,F)
   if k!='plain':leafy(d,r,x,116,18,9,[S,F,E,H])
  b(d,0,117,640,23,E)
  for j in range(610):b(d,r.randrange(640),r.randint(116,138),r.randint(1,8),1,r.choice([S,H,E]))
  if k=='flowers':
   for j in range(160):flower(d,r.randrange(640),r.randint(131,140),r.randint(11,26),r.randrange(-4,5))
 if k in ('plain','town','trees','grave','city'):
  for x in range(0,640,19):leafy(d,r,x,130,13,r.randint(3,10),p)
 return z
@cache
def terrain(m,k):
 z=layer(640);d=pen(z);r=Random(231);a,h,y,w,M,F,S,A,E,H=pal[m]
 if k in ('plain','trees','flowers','grave'):
  b(d,0,133,640,47,E);b(d,0,148,640,33,A)
  for i in range(750):
   x=r.randrange(640);v=r.randint(133,165)
   b(d,x,v,r.randint(1,12),r.choice([1,2,3]),r.choice([A,E,S,H if v<150 else S]))
  for i in range(725):
   x=r.randrange(640);v=r.choice([134,135,136,154,160,167,169,175,180])
   l(d,x,v,x+r.randrange(-3,4),v-r.randrange(2,9),r.choice([A,S,E,H if v<160 else S]))
 else:
  col=shade(S,'#493c4a',.6)
  b(d,0,130,640,50,col)
  b(d,0,127,640,4,F);b(d,0,131,640,2,A);b(d,0,127,640,1,M)
  for x in range(0,640,40):b(d,x,127,2,4,S);b(d,x,144,24,2,shade(H,M,.4))
  b(d,0,159,640,2,M);b(d,0,164,640,16,A)
  for j in range(440):
   x=r.randrange(640);v=r.randrange(132,180)
   b(d,x,v,r.randrange(1,10),1,r.choice([S,A,F if v<164 else S]))
  for x in range(0,640,32):
   b(d,x,164,30,6,S);b(d,x,164,29,1,F)
   for j in range(3):b(d,x+r.randrange(32),r.randrange(167,179),4,2,F)
 return z
def outside(t,cam,m,k):
 z=view(t,cam,m,k);strip(z,middle(m,k),cam*.65);strip(z,terrain(m,k),cam);return z
def front(z,t,cam,m,k):
 d=pen(z);a,h,y,w,M,F,S,A,E,H=pal[m]
 for j in range(130):
  x=(j*43-round(cam*1.3))%340-10;v=177+int(6*sin(j*4))
  l(d,x,v+5,x+2*sin(j+t*4),v-j%7,A if j%3 else S,2)
  if k=='flowers' and j%9==1:flower(d,x,187,j%15+13,3*sin(j+t))
  if k=='grave' and j%3==1:o(d,x,v-j%7,2,W,1);b(d,x,v-j%7,1,1,Y)
 if k=='trees':
  for j in range(4):
   x=(j*203-round(1.3*cam))%820-15
   b(d,x,-1,13,181,K);b(d,x+11,0,3,180,S)
   l(d,x,72,x+47,6,K,6);l(d,x,36,x-31,18,K,4)
