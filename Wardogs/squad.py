from pixel import *
# Equipment is hand-pixelled at native size, including the HUD icons.
loadouts=['','DOUBLE','MOSIN','GALIL']
guns=[tile(s,dict(k=K,d='#35394c',g='#687688',w='#bfced1',a='#a35932',b='#f4b758')) for s in ["""
.......kk.......k....
.kkkkkkkkkkkkkkkkkkk.
.kdgggdgwwwgggggkdddk
.kkddkkddddddkkk.kkk.
....kkdk.kgdk........
....kdk...kdkk.......
..........kkkk.......
""","""
........kkkkkkkkkkkkkkkkkkk
....kkkkgwwwwwwwwwwwwwwwwgk
.kkkaabbgkkkkkkkkkkkkkkkkkk
kbbaaabbdggggggggggggggggdk
kaaaakkdkkaabbbbkkkkkkkkkkk
kakkk..kkk.kkkkk...........
kk.........................
""","""
.........kkkkkkk..............
........kdggggdgk.............
.........kkdkkdk.....k.....k..
..kkkkkkkkkkkkkkkkkkkkkkkkkkk.
kkabbbbaagwwgggabbbbaaggggdddk
kbaaaakkkaaddkkkkkkkkkkkkkkkk.
kakkkk...kkkk.................
kk............................
""","""
.........kkk.....k....k...
...kkkkkkkgkkkkkkkkkkkkkk.
.kkgddkkkwwggggbbbaggggddk
kkdkkkkkdddddddaaaakkkkkk.
kk....kkdkkkgdkkkkk.......
......kdk..kgdk...........
......kk...kdgdk..........
............kkk...........
"""]]
@cache
def head(i):
 team=teams[i if i<6 else 0]
 pa=dict(k=K,d='#283347',a='#495874',g='#8595a6',w='#c5d0cc',b=team,r='#9a4633',y='#ff9f2f',s='#ffdc7b',h='#ffebbe',m='#624739')
 if i in (0,1,6,7,8):
  p=tile("""
.....kkkkkk......
...kkgdgggdkk....
..kagaaaaaaadk...
.kdgaaddddaaadk..
.kgdaaaaaaddddk..
kkadddmmmmmmmmmkk
kgdkmmrrrrrrrrrkk
kagkkkwwkkkwwkkk.
kagkkkkkkkkkkkkk.
kadkddggggggggk..
kggkdaggwggagak..
.kkkgaaggggaagk..
...kkgaaaaagak...
....kddggagak....
.....kkkkkkk.....
""",dict(pa,a='#433536' if i==1 else '#af9e7d',d='#27232a' if i==1 else '#786b5b',g='#bcb5a1',r='#e3b596',w='#687886'))
  d=pen(p)
  if i==1:
   b(d,4,2,8,2,'#392c27')
   b(d,2,4,2,5,K)
   b(d,1,7,3,5,'#a99a7b')
   b(d,1,7,1,4,'#e2d7b9')
   b(d,5,6,11,4,K)
   b(d,6,7,9,2,'#335797')
   b(d,7,7,7,1,'#549cef')
   b(d,9,7,2,1,'#94fff9')
  else:
   b(d,3,3,11,2,'#c8bda3')
   b(d,6,2,4,3,'#8e826e')
   b(d,4,5,12,1,'#6d6357')
   if i==0:
    b(d,5,2,6,2,'#b1a58e')
    b(d,2,3,2,3,'#d0c6ac')
    b(d,12,4,3,1,'#e9d8b3')
   if i==0:
    # Sand helmet, wraparound shades and the mottled scarf of NPC 1.
    b(d,2,4,14,2,'#deca9d')
    b(d,3,6,13,4,K)
    for a in (4,11):b(d,a,7,3,1,'#7e96a4')
    b(d,5,10,10,4,'#938978')
    for a in range(8):b(d,5+(a*7)%10,10+a%4,2,1,'#625e53')
   if i==6:
    b(d,1,3,13,2,'#d6c9ad')
    b(d,6,1,4,4,'#907f63')
    b(d,7,2,2,2,'#f5e5c6')
    b(d,1,6,3,5,'#998965')
   if i==7:
    b(d,2,3,12,2,'#7a6b50')
    b(d,3,4,3,2,'#44413c')
    b(d,11,3,3,3,'#b19767')
    b(d,1,7,3,6,'#3f3d3c')
   if i==8:
    o(d,8,7,7,'#555668',7)
    b(d,2,5,14,7,'#999697')
    b(d,5,7,10,2,'#060710')
    b(d,3,4,10,1,'#dbd7cd')
    b(d,4,11,10,2,'#706f75')
  return p
 if i==2:
  return tile("""
......lkk...k.......
...k.kmokkkolgk.....
..kgkolgglgggook....
.kgolmlloolmglggk...
kglmmgolmgomlglgok..
koogmogolmggomoggk..
.klgmolgolgmolmgook.
kgmomgokkokkkkokgok.
kgooggkkkryysyyklgk.
lggkookkkrrryrkkgmok
ogkglgkdkdkkkdklgook
.kmggogkdgdadgkogkgk
.ogkoolmkaakkgkmlgk.
.kmgkoggogokmllgol..
kgokmklmoggokglkmo..
o.kg.lggkmolokl.kg..
..mo..ol...go...o...
""",dict(pa,m='#394628',l='#cad16b',o='#948533',g='#60703a',r='#335797',y='#549cef',s='#94fff9'))
 if i==3:pa.update(a='#75849c',g='#d0d7d5',w='#fff2cb',r='#335797',y='#549cef',s='#94fff9')
 if i==4:pa.update(a='#783a40',g='#b95140',w='#fd8c4d',r='#a22333',y='#fc4439')
 if i==5:pa.update(a='#465434',g='#7b994e',w='#cbe574',r='#586229',y='#bed85a')
 if i==0:pa.update(y='#7eabc1',s='#b6d7e5')
 p=tile("""
.....kkkkkkk.....
...kkggggwwwkk...
..kgaagggaagggk..
.kaggggaagggagk..
.kdaaaaagaagaagk.
.kddddddddddddkkk
.kabbbbbbbbbbbbdk
kkgddkkkkkkkkkkkk
kgagkkrsyyhyyyykk
kagdkkryyysrrrkk.
kddakdkkkkkkkkdk.
.kkkddadgdadadkk.
...kdkdadaddadk..
....kkkddkdkdk...
.......kkkkkk....
""",pa)
 d=pen(p)
 if i==3:
  b(d,7,2,2,4,'#476ec5');b(d,10,2,1,4,'#476ec5')
 return p
def charge(d,x,y,lit=True):
 b(d,x-5,y-8,11,17,K)
 for dx in (-4,1):
  b(d,x+dx,y-7,4,15,'#594939')
  b(d,x+dx,y-7,1,14,'#c9ab80')
 for dy in (-5,3):b(d,x-5,y+dy,11,2,K)
 b(d,x-2,y-2,5,4,K);b(d,x-1,y-1,3,2,R if lit else W)

@cache
def body(i,pose,step,fire):
 p=layer(80,52);d=pen(p)
 palette=['243859 3669ab 639bcb 32b9ff','172d59 235ac0 5498f9 48dcff','343720 606d32 9b994b 48dcff','1e335b 275aca 618be7 48dcff','552838 a53836 f05b42 ff4936','2d422d 497d43 86b948 9fee69']
 palette[1]='303849 495670 8893a2 376aff'
 palette[0]='343a4a 475368 8893a2 376aff'
 palette.extend([palette[0],palette[0],'4e4539 93815e d7c399 355cff'])
 sh,mid,hi,band=swatches(palette[i])
 vest,lt,gl=swatches('493841 8f6345 d69b58' if i in (1,3,4) else '33333b 666144 b09d63')
 if i==1:vest,lt,gl=swatches('293041 4d5a69 979fa5')
 if i in (0,6,7,8):vest,lt,gl=swatches('574933 998360 dac49b')
 # 8-frame articulated run. Feet pivot about the ground at (40,44).
 x=40;y=44
 stride=[(-4,-1,-9,-5,4,-3,8,0),(-3,0,-6,-2,4,-3,5,0),(0,0,-6,-4,3,-1,1,0),(3,-3,-4,-7,1,-1,-3,0),(5,-3,7,0,-4,-1,-9,-5),(4,-3,5,0,-3,0,-6,-2),(3,-1,1,0,0,0,-6,-4),(1,-1,-3,0,3,-3,-4,-7)]
 legs=(-4,0,-5,0,4,0,5,0);off=0;lean=0
 if pose in ('run','walk','rush','march','carry','dash'):
  legs=stride[step]
  if pose in ('walk','march','carry'):legs=tuple(round(q*.68) for q in legs)
  off=[-1,0,1,0,-1,0,1,0][step];lean=1 if pose=='walk' else (0 if pose in ('march','carry') else 2)
 elif pose in ('sit','aid','duck','low','reset','brace'):
  off=5;legs=(-4,3,-8,0,6,-3,7,0);lean=2 if pose in ('aid','duck','brace') else 0
 elif pose in ('jump','chute'):
  legs=(-3,0,-5,-3,5,-4,5,-2)
 elif pose=='hit':lean=-4;legs=(-3,0,-5,0,4,-2,7,-2)
 elif pose=='idle':off=int(step>4)
 elif pose=='climb':legs=(-4,1,-3,0,5,-4,6,-5) if step<4 else (-4,-4,-3,-5,5,1,6,0)
 py=y-10+off
 def fronds(X,T,span,depth,seed):
  # Strands attach to the moving limbs so the lower fringe follows the stride.
  rng=Random(seed)
  for j in range(span):
   xx=X+j;yy=T+rng.randint(-1,1)
   dx=rng.choice([-2,-1,0,1])+int(sin(step*pi/4+seed)*1.2)
   length=rng.randint(max(1,depth-3),depth)
   c=rng.choice(['#666f32','#a89843','#45502a','#888e36'])
   l(d,xx,yy,xx+dx,yy+length,'#26311f',2)
   l(d,xx,yy,xx+dx,yy+length-1,c)
   if j%3==0:b(d,xx,yy,1,2,'#c9cf60')
 for j in (0,4):
  k,m,a,t=legs[j:j+4];ax=x+a;ay=y+t-2
  if i in (0,1,6,7,8):mid='#747a86'
  for c,w in [(K,7),(sh if j==0 else mid,5)]:
   l(d,x-2+j,py-1,x+k,y-6+m,c,w);l(d,x+k,y-6+m,ax,ay,c,w-1)
  b(d,x+k-2,y-8+m,5,4,K);b(d,x+k-1,y-8+m,3,3,lt if j else vest);b(d,x+k,y-8+m,2,1,gl)
  b(d,ax-2,ay-1,6,4,K);b(d,ax-1,ay,4,1,'#5f5260')
  if i==2:
   fronds(x+k-2,y-9+m,6,5,j+4)
   fronds(ax-2,ay-4,5,5,j+13)
 mid=swatches(palette[i])[1]
 x+=lean-int(fire)
 # Rucksack and webbing
 b(d,x-10,py-9,7,11,K);b(d,x-9,py-8,4,8,vest);b(d,x-9,py-8,3,1,lt)
 b(d,x-11,py-5,4,5,K);b(d,x-10,py-4,2,3,lt)
 if i in (2,3):l(d,x-9,py-9,x-11,py-17,K)
 b(d,x-6,py-11,13,14,K);b(d,x-5,py-10,11,11,mid);b(d,x-1,py-10,7,10,lt)
 for j in (-5,-1,3):
  b(d,x+j,py-2,4,4,K);b(d,x+j+1,py-1,2,2,vest);b(d,x+j+1,py-1,2,1,gl)
 if i==2:
  fronds(x-10,py-11,17,9,44)
  fronds(x-9,py-5,16,9,32)
  fronds(x-12,py-13,6,14,96)
 if i in (0,6,7,8):
  b(d,x-3,py-10,10,9,lt)
  for j in range(3):
   b(d,x-2+3*j,py-7,2,5,vest)
   b(d,x-2+3*j,py-7,1,3,gl)
  if i==7:
   l(d,x-4,py-10,x+6,py-2,K,2)
   l(d,x-9,py-5,x-12,py-22,K)
   b(d,x-12,py-11,6,13,K)
   b(d,x-11,py-10,4,9,'#71684b')
   b(d,x-11,py-10,4,2,'#c7b28b')
  if i==0:
   b(d,x-9,py-9,5,8,'#c5b18a')
   b(d,x-9,py-4,4,3,'#887553')
  if i==6:
   b(d,x-10,py-8,5,7,'#695b48')
   b(d,x-8,py-7,1,5,W)
   b(d,x-10,py-5,5,1,W)
  if i==6:b(d,x-3,py-10,7,2,'#dfd4a6')
 hy=py-23-2*(i==2)+(2 if pose in ('aid','duck','brace') else 0)
 if pose=='look':
  stamp(p,head(i),x+1,hy+7,rot=22,ay=.5)
 else:put(p,head(i),x-7-2*(i==2),hy)
 def arm(a,h,A,H):
  for col,w in ((K,6),(mid,4)):
   l(d,x-3,py-7,x+a,py+h,col,w);l(d,x+a,py+h,x+A,py+H,col,w-1)
  b(d,x-5,py-8,5,2,hi);b(d,x-5,py-6,5,2,band)
  if i==2:
   fronds(x-6,py-5,6,7,26)
   fronds(x+a-2,py+h-2,5,4,12)
   b(d,x-4,py-7,4,2,'#49aeef')
  b(d,x+A-2,py+H-2,5,5,K);b(d,x+A-1,py+H-1,3,3,lt);b(d,x+A,py+H-1,2,1,gl)
 if pose.startswith('pack'):
  dx,dy=[(-11,-18),(-6,-23),(6,-23),(13,-20),(16,-11),(5,-6)][int(pose[-1])]
  arm(-8 if dx<0 else 5,-12,dx,dy)
  if pose in ('pack0','pack1','pack2'):charge(d,x+dx,py+dy-1)
 elif pose=='mist':
  arm(-7,-12,-10,-21)
  b(d,x-13,py-28,7,10,K);b(d,x-12,py-27,5,8,'#ccdbdb');b(d,x-12,py-24,5,3,'#698295')
 elif pose in ('windup','throw','follow'):
  dx,dy={'windup':(-10,-21),'throw':(13,-20),'follow':(15,-7)}[pose]
  arm(-7 if dx<0 else 6,-12,dx,dy)
  if pose=='windup':
   o(d,x+dx,py+dy-2,4,K)
   o(d,x+dx,py+dy-2,3,'#838454')
   b(d,x+dx-1,py+dy-5,3,2,W)
 elif pose in ('brace','dash','scan','aid','reset','salute','climb','chute','rest','look','hit','march','carry'):
  if pose=='reset':
   reach=13+step%3
   arm(2,-2,reach,-6)
   b(d,x+reach,py-7,6,4,K)
   b(d,x+reach+1,py-7,4,2,C)
   b(d,x+reach+1,py-4,3,1,'#527894')
  if pose=='aid':
   b(d,x+7,py+1,9,6,K);b(d,x+8,py+2,7,4,'#eef5dc');b(d,x+10,py+2,2,4,R);b(d,x+9,py+3,4,2,R)
   arm(3,-2,10,2-step%2)
  if pose=='scan':
   v=-15+(1 if step>4 else 0)
   arm(3,-6,12,v+3)
   b(d,x+7,py+v-1,15,5,K);b(d,x+11,py+v,10,2,'#829288')
   b(d,x+18,py+v-2,6,7,K);b(d,x+21,py+v-1,2,4,C)
   b(d,x+15,py+v,2,3,'#4c5458')
  if pose=='salute':arm(-6,-13,5,-16)
  if pose=='carry':arm(-6,-5,4,-8)
  if pose=='brace':arm(-2,-2,6,-1)
  if pose=='dash':arm(-5,-2,4,-5)
  if pose=='march':arm(-5,-2,-3+int(4*sin(step*.78)),2)
  if pose in ('look','rest'):arm(-5,-3,-4,2)
  if pose=='hit':arm(-6,-4,-10,-8)
  if pose=='chute':arm(-9,-9,-11,-16);b(d,x+8,py-16,4,4,lt)
  if pose=='climb':arm(-6,-10,2,-18 if step<4 else -11)
 else:
  item=guns[i if i<4 else (3 if i==4 else 0)]
  gx=x-(2 if i==1 else 0);gy=py-10+int(pose in ('run','duck','walk'))
  put(p,item,gx,gy)
  if i!=1:b(d,gx+item.width//2+2,gy+4,4,3,K);b(d,gx+item.width//2+3,gy+4,2,2,lt)
  arm(-3,-3,5,-5)
 return p
def spark(z,x,y,t,r=8,c=Y):
 if not 0<=t<.37:return
 d=pen(z);q=t/.37
 for i in range(9):
  a=i*2.4;v=(1+(i%3)*.35)*r
  X=x+cos(a)*v*q;T=y+sin(a)*v*q+r*q*q*.6
  l(d,X,T,X+cos(a)*4*(1-q),T+sin(a)*4*(1-q),c if i%2 else W)
def actor(z,t,i,x,y,pose='idle',f=1,s=1,shot=False,tag=True,phase=None,target=None,unarmed=False):
 if hasattr(z,'contacts') and (i in (1,2,3) or
     (i in (4,5) and s>=.65 and pose not in ('hit','fall','dead','down'))):
  z.contacts.append((i,x,y))
 if x<-80*s or x>320+80*s:return
 d=pen(z)
 if phase is None:phase=t*(8 if pose=='walk' else 14)+i*1.7
 step=int(phase)%8;down=pose in ('down','dead')
 low=pose in ('brace','sit','duck','aid','low','reset')
 if pose not in ('jump','chute','climb'):o(d,x,y,round((15 if down else 11)*s),'#1a1c2b',max(1,2*s))
 if down:
  p=body(i,'rest',0,False).crop((24,10,56,45)).rotate(90,expand=True)
  stamp(z,p,x,y+7*s,s,f)
  if not unarmed:stamp(z,guns[i if i<4 else 0],x+f*12*s,y+2*s,s,f)
 elif pose=='fall':
  h=sat(phase);p=body(i,'hit',0,False).crop((22,10,58,45))
  stamp(z,p,x,y-s*(16-10*h+sin(pi*h)*5),s,f,.5,.5,85*h*f)
 else:
  p=body(i,pose,step,shot)
  stamp(z,p,x,y,s,f,.5,44/52)
  if shot:
   X=x+f*s*([19,24,29,25,25,19,19,19,19][i]+(1 if pose in ('run','rush') else 0))
   A=y-s*(17-5*low)
   if target is not None:
    a=.08+(int(t*30)%3)*.17
    l(d,mix(X,target[0],a),mix(A,target[1],a),mix(X,target[0],a+.42),mix(A,target[1],a+.42),W if i<4 else '#ffaa50',1)
   a=(8+int(t*30)%4)*s
   poly(d,[(X,A),(X+f*3*s,A-4*s),(X+f*4*s,A-s),(X+f*a,A),(X+f*4*s,A+2*s),(X+f*2*s,A+4*s)],'#ff8d32')
   o(d,X+f*3*s,A,2*s,W)
 if tag and i in (1,2,3) and pose!='dead':
  a=round(y-(13 if down else (29 if low else 34))*s)-13
  col=(R if int(5*t)%2 else W) if down else (C if i==1 else '#b4d8ff')
  say(z,x,a,('+' if down else '')+str(i)+'P',col)
  poly(d,[(x-3,a+8),(x+3,a+8),(x,a+12)],K);l(d,x-1,a+9,x+1,a+9,col);b(d,x,a+10,1,1,col)
def burst(t,period=.8,off=0):
 return int(((t+off)%period)*30) in (0,1,4,7)
def fall(z,t,i,x,y,v,f=1,s=1,dead=False,unarmed=False):
 if v<.13:spark(z,x,y-18*s,v,16,R)
 actor(z,t,i,x,y,'hit' if v<.11 else 'fall' if v<.46 else 'dead' if dead else 'down',f,s,phase=u(v,.11,.46),unarmed=unarmed)
