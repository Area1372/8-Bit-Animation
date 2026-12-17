import numpy as np,random,math
from math import sin,cos,pi,sqrt
from PIL import Image, ImageDraw, ImageOps, ImageColor, ImageChops,ImageFilter
from font import *
from lyrics import *
from functools import lru_cache
W,H=320,180
ink='#10131f';milk='#fff3ca';gold='#ffc765';ice='#75f3d7';red='#ff5845'
def limit(a):return min(1,max(0,a))
def ease(t):
 t=limit(t);return t*t*(3-2*t)
def col(a,b,k):
 return tuple(round(x+(y-x)*k) for x,y in zip(ImageColor.getrgb(a) if isinstance(a,str) else a,ImageColor.getrgb(b) if isinstance(b,str) else b))
def paste(z,p,x,y):
 z.paste(p,(round(x),round(y)),p)
def say(z,x,y,s,c=milk,mag=1,anchor=0,edge=True):
 p=txt(s,c,mag,edge);paste(z,p,x-2-anchor*(p.width-4),y-2)
def blank(w,h):return Image.new('RGBA',(w,h))
def fill(d,x,y,w,h,c):
 if w>0 and h>0:d.rectangle((int(x),int(y),int(x)+int(w)-1,int(y)+int(h)-1),c)
def circ(d,x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def seg(d,x,y,u,v,c,w=1):d.line((x,y,u,v),c,w)
def tile(s,pal):
 rows=s.strip().split();p=blank(max(map(len,rows)),len(rows));d=ImageDraw.Draw(p)
 for y,row in enumerate(rows):
  for x,k in enumerate(row):
   if k in pal:d.point((x,y),pal[k])
 return p
P=dict(k=ink,b='#513331',h='#865038',l='#bf7742',d='#965444',s='#ed9863',w='#ffcf88',t='#ffffd6',a='#254751',g='#507b78',m='#90b390',i='#bfe8c8',f='#42463a',p='#201f2b')
knife=tile("""
...k......kk
kkkkkkkktik.
kbaktittik..
kkkkkkkk....
...k........
""",P)
sidearm=tile("""
.k....k.....
kkkkkkkkkkkk
kmmmmgggaaak
kkagkkkkkkkk
.kak........
.kkk........
""",P)
launcher=tile("""
.kk....k...............kk
kagkkkkkkkkkkkkkkkkkkkmak
kgmmmmggmmmmmmmmmmggggmgk
kaagggaaaaaggggggggaaaagk
.kkkkkkkkkkkkkkkkkkkkkkkk
......kak..kkk...........
......kkk................
""",P)
head=tile("""
....kk..kk....
..kkhhkkbhkk..
.kbhllhhhlbhk.
.khlhbhbhhbhk.
kbhbbhhbbhhbbk
kbagggggmmmmmk
kagggaaaaggakk
kbabdbkkkkkswk
khbswksbkkstkk
kbbdskdsdkswwk
.kbbhbdsswsssk
kbhkbbdhhbdbk.
kkkbdbbbssssk.
..kddkbhhbbk..
...kkkbbbbk...
......kkkk....
""",P)
# Black fabric, small warm eye slit and cool rim against the jungle.
sold=tile("""
....kkkkkk....
..kkhgggggkk..
.kghhaaaggagk.
.kgaaaaaaaagk.
khaaaaaaaaakk.
kgaaaakkkkkkkk
kgaakkwwswswkk
kgaakstkswktkk
kggaakkkkkkkk.
.kaaaagggaaak.
.kagaaaaaagak.
.kkagaaaaaak..
..kkkaagggkk..
....kkkkkk....
""",dict(P,k='#080b12',a='#11131b',g='#262a33',h='#4c535e'))
# Small silhouette for the guard sprites. Keep its colours separate
# from the olive cloth and the gold highlights on Snake's pack.
guard_ak=tile("""
...........kk..............k...
.kkkk.....kkkkkkkkkkkkkk..kkk..
kwoookkkkkhmgggkwooolkkkggggkkk
koorrkkgggaaaagkoorrrkkkkkkkkkk
krrkk.kkaakkkgkkkkkkkk.........
kkk....kgk..kagk...............
.......kkk..kkagk..............
.............kkagk.............
..............kkkk.............
""",dict(P,o='#c36b36',r='#79392a',w='#ffb158',l='#e39744',
          a='#222331',g='#484854',h='#aab6a7',m='#808880'))
boss=tile("""
....kkkkkk....
..kkwwtttwkk..
.kwwttwwttswk.
.kswtwwsswssk.
ksswsssdskssk.
kswsssdwwwkdk.
kdsssdskkkwwk.
ksdwwswtkksskk
kdswdswwsswwsk
.kdsdswwwwwsk.
.ksddswsddssk.
.kdddswwswsk..
.ksssdsskkk...
kswsksdsk.....
kwsk.kkk......
ksk...........
""",P)

FRAME=(W,H)
pen=ImageDraw.Draw
def camera(z,x,y,w,h):
 return z.crop((x,y,x+w,y+h)).resize(FRAME,0)

# Keep all portraits on the first release's 14 by 16 pixel grid.
beret=tile("""
....kkkkkkkk..
..kkrrrrroork.
.krrrrooorrrk.
kroorrrrdbbgkk
krrrdbbbkkkkkk
kdbbbhhwwwwsk.
.kkhbswwwsswk.
.khswskkkwkkwk
.khdskwtkswtkk
..kdsdsswwsswk
..kbdsswwwssk.
...kdsbbsssk..
....kdswwsk...
.....kkkkk....
""",dict(P,r='#be3035',o='#f36342',g=gold))
croc=tile("""
..........kkk...................
....kkkkkkmgmkk.................
..kkmmmmkgwywkgkk.........kkk...
.kmgggggkgykykgggkkkkkkkkkmggkk.
kmgmgmgmgkkkkmmgmmmmmmmmmmgkkggk
kggggggggmmggggggggggggggggggggk
kagaggagagagkkkkkkkkkkkkkkkkkkkk
kaaaaagagaaaktktktktktktktktktk.
.kaaaaaaaaaakkkkkkkkkkkkkkkkkk..
..kkkkkkkkkk....................
""",dict(P,y=gold,m='#b8c96b',g='#768940',a='#384d32'))

@lru_cache(None)
def portrait(kind):
 if kind=='guard':return sold
 if kind in ('boss','coat'):return boss
 if kind=='eva':
  p=boss.copy();d=pen(p)
  for j,c in enumerate(('#874635','#d48137','#ffbe57')):
   seg(d,2+j,4,1+j,14,c,2)
  seg(d,5,7,10,3,'#ffc566',2)
  fill(d,7,4,3,1,milk)
  return p
 if kind=='ocelot':return beret
 if kind=='major':
  p=beret.copy();d=pen(p)
  fill(d,0,0,14,6,(0,0,0,0))
  paste(p,tile("""
...kkkkkkkkk..
..khllwwlllhk.
.khlllhhhllhk.
.khhhbbswwwsk.
.kbhbswwwwssk.
""",P),0,1)
  return p
 p=head.copy();d=pen(p)
 # One pair of brows and pupils, with the nose separating the eyes.
 # The left-facing sidecar sprite is mirrored after compositing.
 paste(p,tile("""
kbabdswwwwswsk
khbswkkkksdkkk
kbbdsbwtksdtkk
.kbbhbdssswssk
""",P),0,7)
 if kind in ('early','dress'):
  paste(p,tile("""
kbhbhbhblhhbhk
kbabhbhhbbhssk
kbhbbsbwwwswsk
""",P),0,5)
 if kind in ('patch','dress'):
  seg(d,3,6,7,9,ink)
  fill(d,6,8,4,3,ink);fill(d,7,11,2,1,ink)
  fill(d,7,8,2,1,'#41414a')
 elif kind=='wounded':
  fill(d,6,8,4,3,P['d']);fill(d,7,9,3,1,ink)
 elif kind=='rider':
  seg(d,6,6,11,9,ink)
  fill(d,11,8,2,3,ink)
 return p

def tails(d,x,y,phase,fall=0,short=0):
 for l in (0,1):
  for i in range(1,16-short):
   a=y+int(1.8*sin(i*.42+phase*1.57+l)+fall*i)+l*3
   fill(d,x-i,a,1,3,ink);fill(d,x-i,a,1,2,['#679b8a','#375f62'][l])


# Ocelot's 48-frame gesture. All offsets belong to the same shoulder.
# Give the silhouette time to settle on either side of the spin.
FLOURISH=(
 # tick   elbow    glove   prop angle
 (0,     7,  6,   5, 10, -78),
 (4,     8,  6,   6,  7, -55),
 (9,    10,  5,  13,  0,  54),
 (13,   11,  3,  15, -3,  86),
 (18,   11,  4,  16, -2,  85),
 (22,   10,  6,  16,  2,  95),
 (26,   10,  7,  16,  5, 108),
 (30,   10,  5,  16,  3, 240),
 (34,   10,  3,  16,  0, 480),
 (38,   10,  1,  16, -3, 720),
 (41,   10,  0,  16, -4, 743),
 (45,   10,  0,  15, -1, 720),
 (47,   10,  0,  15, -1, 720),
)

def gesture(tick):
 for a,b in zip(FLOURISH,FLOURISH[1:]):
  if tick<=b[0]:
   f=(tick-a[0])/(b[0]-a[0])
   return tuple(round(v+(w-v)*f) for v,w in zip(a[1:],b[1:]))
 return FLOURISH[-1][1:]

# Dedicated Ocelot cel. The broad silver silhouette stays above the glove.
ocelot_prop=tile("""
.kk..kkkkk....kk.
.kkkkittikkkkkkkk
..kitmmimmttttttk
..kmigtmgimmmmmmk
..kgmagmgmkkkkkkk
..kkmgimgk.......
..khkkkkkk.......
.kllhkk.k........
.klhhkkk.........
kllhbk...........
khhbk............
kbbbk............
.kkk.............
""",dict(P,i='#cadde2',t='#fff8df',m='#96adb7',g='#52677d',a='#233243'))
PROP_RADIUS=16

@lru_cache(None)
def flourish_prop(angle):
 r=PROP_RADIUS
 p=blank(2*r+1,2*r+1)
 paste(p,ocelot_prop,r-3,r-8)
 return p.rotate(angle,center=(r+.5,r+.5),resample=0)

def glove(d,x,y):
 circ(d,x,y,3,ink)
 fill(d,x-2,y-1,5,3,'#8f2134');fill(d,x-1,y-2,3,4,'#c62a3d')
 fill(d,x-1,y-2,3,1,'#ff6656')

def belt_pouch(d,x,y):
 # Two vertical colour pixels within the normal one-pixel outline.
 fill(d,x-1,y-1,3,4,ink)
 d.point((x,y),'#bfbe6e')
 d.point((x,y+1),'#816838')

# Hand-drawn joints at the changes of support, sampled on the 30 fps grid.
# Each row holds time, hip offset, lean, both boots and the two arm chains.
MOTION={
 'vault':[
 (0,  2,0, 15,0, 12,9, 8,4,18,1, 7,6,15,11),
 (.16,1,2, 13,1, 10,9, 8,4,14,1, 7,6,12,10),
 (.34,0,4, 11,6,  1,8, 8,5,12,3, 1,7, 4,11),
 (.52,0,4, 12,5, -8,7, 9,3,13,-3,-9,3,-13,0),
 (.72,0,3, 10,2,-10,5, 8,4,12, 0,-9,3,-12,4),
 (.84,1,4,  9,0, -9,3, 8,5,11, 2,-7,5,-10,7),
 (.92,4,5,  5,0, -8,1, 6,6, 6, 6,-4,6, -3,9),
 (1,  1,3,  0,0, -8,0, 2,6, 0, 4,-2,6,  2,10)],
 'plunge':[
 (0, 0,3, -7,1,  7,0, 5,6, 9, 5, -7,6,-9,9),
 (.10,3,5,-9,0,  8,1, 6,4,10, 1,-10,4,-14,6),
 (.28,0,4,-9,6, 10,6, 8,0,13,-5,-10,2,-15,0),
 (.51,0,3,-8,8, 10,5, 8,-4,11,-10,-11,-3,-14,-8),
 (.73,0,2,-6,5,  6,0, 8,-4,11,-11,-10,-5,-13,-10),
 (.87,1,2,-5,1,  4,0, 8,1,13, 1,-10,2,-14,0),
 (1, 0,3, -5,0,  5,0, 6,6, 9, 6, -7,6,-8,9)]}

def joint_frame(pose,f):
 keys=MOTION[pose]
 for a,b in zip(keys,keys[1:]):
  if f<=b[0]:break
 w=limit((f-a[0])/(b[0]-a[0]))
 return tuple(round(m+(n-m)*w) for m,n in zip(a[1:],b[1:]))



@lru_cache(1900)
def person(kind,pose,step=0,phase=0,prone=8,tossing=False):
 z=blank(76,60);d=ImageDraw.Draw(z);G=kind=='guard';uniform=kind=='dress'
 captive=kind in ('captive','wounded')
 gear=kind in ('early','snake','patch','rider')
 dark,mid,hi,lit,pack={
 'captive':('#69393a','#ba6749','#f19a68','#ffda95','#504343'),
 'wounded':('#69393a','#ba6749','#f19a68','#ffda95','#504343'),
 'major':('#322532','#524445','#796451','#e7af59','#a32a35'),
 'ocelot':('#322532','#524445','#796451','#e7af59','#a32a35'),
 'coat':('#212639','#3a4151','#647184','#98a1a1','#503d34'),
 'rider':('#253635','#506337','#869347','#bfbe6e','#816838'),
 'patch':('#253635','#506337','#869347','#bfbe6e','#816838'),
 'early':('#253635','#506337','#869347','#bfbe6e','#816838'),
 'snake':('#253635','#506337','#869347','#bfbe6e','#816838'),
 'guard':('#173627','#3c763c','#80ac52','#c2dd78','#325638'),
 'boss':('#555973','#969cb0','#d5d6d1','#fffae4','#684337'),
 'eva':('#6e3e28','#a16432','#e59c42','#ffd373','#6e4534'),
 'dress':('#19272c','#2e4141','#465955','#899478','#ae8e52')}[kind]
 x=32;y=53;u=2*pi*step/12;run=pose in ('run','sneak','walk','wade');sal=pose=='salute'
 low=pose in ('low','sneak','kneel','duck');sit=pose in ('ride','passenger','rocket','ak','seated');fall=pose=='fall'
 bob=round(1.3*cos(2*u)) if run else 0 if sal else int(sin(u)>.45)
 hip=y-16+bob+low*6+sit*3;lean=5 if low or pose=="ride" else 3 if run else 0
 if pose=='flourish':
  tick=step*4+phase
  hip=37+int(23<=tick<=32)
  lean=int(tick>=32)
 if pose=='bound':hip=38
 if pose=='stun':lean=-4
 if pose in ('clasp','strike','throw','reach','push'):lean=4
 joints=joint_frame(pose,step/30) if pose in MOTION else None
 if joints:hip=y-16+joints[0];lean=joints[1]
 shoulder=hip-10+low*2
 cat=kind in ('ocelot','major')
 face=portrait(kind)
 def limb(a,b,c,r,shade=False,leg=False):
  dark1,mid1,hi1=('#222d31','#465343','#827e5d') if leg and captive else (dark,mid,hi)
  for w,k in [(r+2,ink),(r,dark1 if shade else mid1),(max(1,r-3),mid1 if shade else hi1)]:
   d.line([a,b,c],k,w,joint='curve')
   for i,j in (a,b):circ(d,i,j,w//2,k)
  fill(d,*b,3,2,dark)
 if pose=='crawl':
  # One repeat covers 20 world pixels. The planted hand retreats by
  # exactly the camera travel, then lifts while the other arm supports.
  f=prone/8
  travel=round((step*4+phase)*20/48)%20
  def mix(a,b):return round(a+(b-a)*f)
  beat=travel%10
  bob=(0,0,0,1,1,1,1,1,0,0)[beat]
  hipx=mix(32,29);hipy=mix(43,47)
  sx=mix(37,37+bob);sy=mix(35,46+bob)
  def leg(q,far):
   # Legs remain folded under the hips. The toe pushes as the knee opens.
   q%=20
   advance=q if q<10 else 10-round(10*ease((q-10)/10))
   toe=mix(26 if far else 38,26-advance)
   knee=mix(35 if far else 41,30-advance//2)
   height=mix(0,round(3*sin(pi*limit((q-10)/10))))
   limb((hipx,hipy),(knee,49-height),(toe,50-height//2),5,far,True)
   fill(d,knee-2,48-height,4,2,dark)
   fill(d,knee-1,48-height,3,1,mid if far else hi)
   fill(d,toe-4,48-height//2,6,6,ink)
   fill(d,toe-3,49-height//2,3,3,pack)
   fill(d,toe-3,49-height//2,2,1,lit)
  def reach(q,far):
   q%=20
   ext=10-q if q<10 else round(10*ease((q-10)/10))
   lift=round(3*sin(pi*limit((q-10)/10)))
   hx=mix(42 if far else 38,41+ext)
   hy=mix(44,50-lift)
   ex=mix(34 if far else 30,33+ext//2)
   ey=mix(40,50-lift//2)
   limb((sx-4,sy),(ex,ey),(hx,hy),4,far)
   fill(d,ex-1,ey-2,4,3,dark);fill(d,ex-1,ey-2,3,1,hi)
   fill(d,hx-2,hy-2,6,6,ink)
   fill(d,hx-1,hy-1,4,3,P['d'] if far else P['s'])
   fill(d,hx,hy-1,2,2,P['s'] if far else P['w'])
  leg(travel,True);reach(travel+10,True)
  for w,c in ((11,ink),(8,mid),(3,hi)):
   seg(d,hipx-1,hipy,sx+2,sy,c,w)
  fill(d,hipx,hipy-4,3,9,dark)
  leg(travel+10,False)
  belt_pouch(d,hipx,hipy-5)
  # Tuck the chin in behind the hands, keeping the face unrotated.
  fx=mix(31,34+bob);fy=mix(20,34+bob)
  if kind=='patch':tails(d,fx+1,fy+6,travel//5,-.06,5)
  paste(z,face,fx,fy)
  if not tossing:reach(travel,False)
  return z
 for side in [-1,1]:
  v=u+pi*(side<0)
  dx,dy=(round(8*cos(v)),round(7*max(0,-sin(v)))) if run else (side*5,0)
  if pose in ('idle','salute'):dx=side*3
  if pose=='push':dx=side*8
  if pose=='flourish':dx=side*(5+int(tick>=32))
  if pose in ('walk','wade','sneak'):dx,dy=round(6*cos(v)),round(4*max(0,-sin(v)))
  elif low:dx=side*7
  if sit:dx,dy=5+side*3,2
  if pose=='bound':dx=side*3+round(2*sin(u));dy=1+(side==1)
  if fall:dx,dy=side*6,4+(side==1)*3
  if joints:dx,dy=joints[2:4] if side<0 else joints[4:6]
  a=x+dx;b=y-dy-3
  kx=x+round(dx*.55)+2+int(dy*.6)+low*3
  ky=round((hip+b)/2)-max(0,dy//2)-2*low
  if sit:kx=x+11+side*2;ky=hip+1
  if pose=='kneel':
   if side<0:kx,ky,a,b=x+7,hip-1,x+8,50
   else:kx,ky,a,b=x+1,50,x-8,50
  limb((x,hip),(kx,ky),(a,b),5,side<0,True)
  fill(d,kx-2,ky-1,5,3,dark);fill(d,kx,ky-1,3,1,hi)
  fill(d,a-3,b-2,6,5,ink);fill(d,a-3,b+1,9,3,ink);fill(d,a-1,b-1,3,2,'#39404a');fill(d,a+1,b+1,4,1,'#596054')
 x+=lean
 # Swing the far arm opposite the far leg. Keep hands out of the face.
 if joints:
  ex,ey,hx,hy=joints[6:10]
  limb((x+3,shoulder),(x+ex,shoulder+ey),(x+hx,shoulder+hy),4,True)
  circ(d,x+hx,shoulder+hy,2,ink)
  fill(d,x+hx-1,shoulder+hy-1,3,2,P['s'])
 elif not G and pose in ('walk','run','wade'):
  swing=round(6*cos(u))
  limb((x+3,shoulder),(x+5+swing//2,shoulder+6),(x+6+swing,hip-abs(swing)//2),4,True)
 elif pose in ('guard','parry','strike','throw','clasp','reach'):
  limb((x+3,shoulder),(x+7,shoulder+5),(x+9,shoulder+1),4,True)
 elif fall:
  limb((x+3,shoulder),(x+8,shoulder-6),(x+10,shoulder-11),4,True)
 if G:
  fill(d,x-11,shoulder-2,10,12,ink);fill(d,x-10,shoulder-1,6,8,pack)
  fill(d,x-10,shoulder,6,1,lit);fill(d,x-9,shoulder+2,5,3,dark)
  fill(d,x-9,shoulder+7,6,2,mid)
 d.polygon([(x-6,shoulder-3),(x+4,shoulder-3),(x+6,shoulder+3),(32+5,hip+3),(32-6,hip+3)],mid,ink)
 fill(d,x-4,shoulder-2,7,4,hi)
 for j in range(3):
  fill(d,x-4+j*3,shoulder+2+j,2,4,dark);fill(d,x-4+j*3,shoulder+2+j,2,1,lit)
 fill(d,26,hip-1,13,3,ink)
 for i in range(3):fill(d,27+4*i,hip,3,2,pack)
 if gear and kind!='rider':belt_pouch(d,25,hip)

 if captive:
  fill(d,x-4,shoulder+1,8,8,hi)
  for j in (-4,4):seg(d,x+j,shoulder-2,32+j//2,hip-2,'#382c32',2)
  seg(d,x-2,shoulder+1,x+1,shoulder+5,dark)
  fill(d,x,shoulder+5,2,2,milk)
 if cat:
  seg(d,x-4,shoulder-1,x+4,hip-1,ink,3)
  for j in range(4):fill(d,x-4+j*2,shoulder+j*2,2,1,gold)
  fill(d,x-3,shoulder,9,3,'#aa2430');fill(d,x-1,shoulder+1,6,1,red)
  fill(d,27,hip,10,2,dark);fill(d,32,hip,3,2,gold)
 if kind in ('boss','coat'):
  seg(d,x-4,shoulder+2,x+4,shoulder+2,ink,1)
  fill(d,x+2,shoulder+1,1,3,lit)
  seg(d,x-5,shoulder-9,x-9,shoulder+1,ink,4)
  seg(d,x-5,shoulder-9,x-9,shoulder+1,'#dc9c5f',2)
  fill(d,x-8,shoulder-5,2,2,P['w'])
 if kind=='eva':
  fill(d,x-2,shoulder,5,8,P['s'])
  fill(d,x-2,shoulder+2,6,3,ink)
  if not sit:
   for j,c in enumerate((ink,'#d48137',gold)):
    seg(d,x-4,shoulder-10,x-9+j,shoulder+2-j,c,5-j)
  if sit:
   for i in range(10):
    h=shoulder-9+round(1.6*sin(i*.6+phase*1.57)+.2*i)
    fill(d,x-6-i,h,2,5,ink);fill(d,x-6-i,h+1,2,3,P['l']);fill(d,x-6-i,h+1,2,1,gold)
 if kind in ('snake','captive','wounded','patch','rider'):
  tails(d,x-5,shoulder-8,phase)
 if pose=='bound':
  for side in (-1,1):
   limb((x+side*5,shoulder),(x+side*10,16),(x+side*2,4),4,side==1)
   fill(d,x+side*2-2,1,5,5,ink);fill(d,x+side*2-1,2,3,3,hi);fill(d,x+side*2-1,2,2,1,lit)
  for yy in (5,7):
   fill(d,x-5,yy,11,3,ink);fill(d,x-4,yy,9,1,'#dfa957')
  paste(z,face,x-6+round(sin(u)),shoulder-14+2*(kind=='wounded'))
  return z
 paste(z,face,x-6,shoulder-face.height+1)
 if kind=='eva':
  for j in (-2,2):
   fill(d,x+j,shoulder+1,4,3,ink);fill(d,x+j+1,shoulder+2,2,1,P['i'])
 if pose=='drag':paste(z,croc,x-7,shoulder-18)
 if uniform:
  fill(d,x-7,shoulder-13,15,5,ink);fill(d,x-5,shoulder-14,12,4,mid);fill(d,x-5,shoulder-14,9,1,hi);fill(d,x+3,shoulder-13,2,2,gold)
 if (G and pose not in ('down','ride')) or pose=='ak':
  # Both hands stay on the same prop cel through each stride.
  carry=pose not in ('aim','ak')
  lift=(1+round(cos(u))) if pose=='walk' else 1
  offset=lift+1 if carry else -1
  if pose=='stun':offset=4
  # Animate the hands and the held prop together during the handoff.
  if pose=='ak' and phase:
   base=z
   z=blank(76,60);d=pen(z)
  ax=x-4;ay=shoulder+offset
  limb((x+3,shoulder),(x+8,shoulder+7),(ax+18,ay+4),4,True)
  paste(z,guard_ak,ax,ay)
  limb((x-4,shoulder),(x-5,shoulder+7),(ax+8,ay+4),4)
  for i in (8,18):
   fill(d,ax+i-2,ay+3,5,4,ink)
   fill(d,ax+i-1,ay+3,3,2,'#49352b')
   fill(d,ax+i-1,ay+3,3,1,'#ce9355')
  if pose=='ak' and phase:
   paste(base,z.rotate(-phase*12,center=(x,shoulder),resample=0),0,phase)
   return base
 elif joints:
  ex,ey,hx,hy=joints[10:]
  limb((x-4,shoulder),(x+ex,shoulder+ey),(x+hx,shoulder+hy),4)
  circ(d,x+hx,shoulder+hy,2,ink)
  fill(d,x+hx-1,shoulder+hy-1,3,2,P['s'])
 elif sal:
  f=step/11
  ex=x-6-round(4*f);ey=shoulder+7-round(11*f)
  hx=x-4+round(10*f+5*sin(pi*f));hy=shoulder+12-round(22*f)
  limb((x-3,shoulder),(ex,ey),(hx,hy),4)
  seg(d,hx-5,hy+2,hx+1,hy-1,P['w'],2)
 elif pose=='drag':
  limb((x-4,shoulder),(x+4,shoulder+6),(x+14,shoulder+1),4)
  circ(d,x+14,shoulder+1,2,ink)
 elif pose=='flourish':
  ex,ey,hx,hy,angle=gesture(tick)
  # The other red glove stays by the belt throughout the gesture.
  limb((x-4,shoulder),(x-8,shoulder+6),(x-5,hip),4)
  glove(d,x-5,hip)
  limb((x+4,shoulder),(x+ex,shoulder+ey),(x+hx,shoulder+hy),4)
  fill(d,x+2,shoulder-1,5,2,'#c4313b');fill(d,x+3,shoulder-1,3,1,gold)
  hx+=x;hy+=shoulder
  if tick>=3:
   paste(z,flourish_prop(angle%360),hx-PROP_RADIUS,hy-PROP_RADIUS)
  if 27<=tick<40:
   # Broken arcs echo the pale circular smear in the reference.
   for j in range(2):
    start=(180*j-angle)%360
    for r,offset,c in ((13,0,milk),(12,26,'#91c7bc'),(11,53,'#567579')):
     d.arc((hx-r,hy-r,hx+r,hy+r),start+offset,start+offset+98,c)
   if tick in (30,35,38):
    fill(d,hx+8,hy-9,5,1,milk);fill(d,hx+10,hy-11,1,5,milk)
  circ(d,hx,hy,2,ink)
  fill(d,hx-2,hy-1,5,3,'#ac2637')
  fill(d,hx-1,hy-1,3,1,'#ff6350')
 elif pose in ('sneak','low','hold','reach','kneel','duck'):
  reach=pose=='reach'
  hand=(x+10,shoulder-1) if reach else (x+5,shoulder+4)
  limb((x-4,shoulder),(x-4,shoulder+6),hand,4)
  circ(d,*hand,2,ink);fill(d,x-5,shoulder,4,2,hi)
  if gear and pose not in ('duck','kneel'):
   paste(z,knife,hand[0]-1,hand[1]-2)
   fill(d,hand[0]-2,hand[1]-1,4,3,'#322c22');fill(d,hand[0]-1,hand[1]-1,2,1,'#9a8464')
 elif pose=='push':
  limb((x-4,shoulder),(x+2,shoulder+3),(x+11,shoulder),4)
  fill(d,x+9,shoulder-3,5,6,ink);fill(d,x+11,shoulder-2,2,4,'#bf9765')
 elif pose=='seated':
  limb((x-4,shoulder),(x-5,shoulder+6),(x+5,hip),4)
  circ(d,x+5,hip,2,ink)
 elif pose=='down':
  limb((x-4,shoulder),(x-8,shoulder+4),(x-6,hip+2),4)
 elif pose in ('guard','parry','strike','throw','stun','clasp'):
  elbow,hand={
   'guard':((1,7),(6,-1)), 'parry':((2,2),(3,-8)),
   'strike':((6,1),(15,-2)), 'throw':((3,4),(12,7)),
   'stun':((-10,3),(-13,9)), 'signal':((1,5),(8,-3)),
   'clasp':((3,0),(11,-5))
  }[pose]
  if pose in ('parry','strike','throw','guard','clasp'):
   fill(d,x+5,shoulder+1,4,4,dark)
  hx,hy=x+hand[0],shoulder+hand[1]
  limb((x-4,shoulder),(x+elbow[0],shoulder+elbow[1]),(hx,hy),4)
  circ(d,hx,hy,2,ink)
  fill(d,hx-1,hy-1,2,1,hi)
 elif pose in ('idle','ride','fall','walk','run','wade') or uniform:
  e= (x+15,shoulder+2) if sit else (x-10,shoulder-13) if fall else (x-4-int(6*cos(u))*run,hip+3-3*run)
  limb((x-4,shoulder),(x-6-int(4*cos(u))*run if not sit else x+1,shoulder+6 if not fall else shoulder-7),e,5)
  circ(d,*e,2,ink)

  if cat:fill(d,e[0]-1,e[1]-1,3,3,'#bd2833')
 else:
  hx=x+6;hy=shoulder+1
  limb((x-4,shoulder),(x-2,shoulder+5),(hx,hy),4)
  if pose=='rocket':
   if phase==3:paste(z,launcher,x-8,shoulder-4)
   else:
    prop=blank(76,60);paste(prop,launcher,x-8,shoulder-4)
    paste(z,prop.rotate((phase-3)*15,center=(hx,hy),resample=0),0,0)
  else:paste(z,sidearm,hx-2,hy-3)
  circ(d,hx,hy+1,2,ink);fill(d,hx-1,hy,3,1,hi)
 return z
def place(z,x,y,k,pose,t,dir=1,mag=1,prone=8,tossing=False):
 if pose in MOTION:
  p=person(k,pose,round(30*limit(t)),int(t*6)%4)
 elif pose=='crawl':
  tick=round(round(t)*48/20)%48
  p=person(k,pose,tick//4,tick%4,prone,tossing)
 elif pose in ('ak','rocket'):
  s=t-starts[6]
  if pose=='ak':shift=max(1-ease((s+.18)/.4),ease((s-SWAP+.82)/.44))
  else:shift=min(ease((s-SWAP)/.42),1-ease((s-CLEAR+.4)/.4))
  p=person(k,pose,int(t*6)%12,round(3*shift))
 elif pose=='flourish':
  tick=min(47,max(0,round(t*24)))
  p=person(k,pose,tick//4,tick%4)
 else:p=person(k,pose,int(t*{'run':23,'walk':11,'wade':9,'sneak':13}.get(pose,6))%12,int(t*10)%4)
 if mag!=1:p=p.resize((76*mag,60*mag),0)
 if dir<0:p=ImageOps.mirror(p)
 paste(z,p,x-(32 if dir>0 else 43)*mag,y-53*mag)
# Sky, light, ridge, distant foliage, bark, shade, leaves, highlights
pal=[s.split() for s in [
'39456a ffc069 c17864 985967 614361 412e4c ed9760 ffd579',
'337786 ffea97 8cb884 4e9072 28594d 122e33 65863b b0c74d',
'477099 ffd592 8c9392 57687c 364257 202734 77834a b4b65b',
'141c48 68b1c4 41638b 284363 1c3052 0d172c 285664 48838b',
'6b374f ffb34c c76040 893e36 562d35 271d2a 90413a de7552',
'09122d 64ceb8 2a6378 17415c 142940 0b1225 185668 37a396',
'754670 ffc17c cb786b 87485b 523454 211e36 985465 dc8664',
'548bb2 fff7ce afc4b2 769b90 405a62 2c3549 75965e bcc874',
'872f45 ffae65 b85858 883447 631f33 2d1a2b ab3630 f35932',
'677990 ffe8b2 95a397 657c74 364756 192336 495e51 93a16c']]
pal=[['#'+k for k in p] for p in pal]
L=832
def fleck(d,r,x,y,col,size=3):
 for i in range(size):
  a=x+r.randrange(-4,5);b=y+r.randrange(-2,3)
  fill(d,a,b,r.randint(1,4),1,col)
def bush(d,r,x,y,w,h,a,b,c):
 for j in range(14):
  u=x+r.randint(-w,w);v=y+r.randint(-h,h);s=r.randint(3,9)
  circ(d,u,v,s,a);circ(d,u,v-2,s-2,b);fleck(d,r,u,v-s+1,c)
def fern(d,r,x,y,m,b,a):
 for v in [-1,1]:
  for j in range(4):
   h=int((10-j*2)*m);w=int((j+1)*4*m)
   for i in range(1,w+1):
    u=i/w
    xx=x+v*i;yy=y-round(h*(1-(1-u*1.5)**2))
    seg(d,xx,yy,xx+v*2,yy+int(4*m*(1-u)),b)
    if i%3==1:seg(d,xx,yy,xx+2*v,yy+int(4*m*(1-u)),a)
def trunk(d,r,x,y,w,h,c,b,a):
 xx=x+r.randint(-19,19)
 d.polygon([(x-w*2,y),(x-w,y-12),(xx-w,y-h),(xx+w,y-h),(x+w,y-12),(x+2*w,y)],c)
 for j in range(w*4):
  u=r.randint(0,h);xb=x+int((xx-x)*u/h)+r.randint(-w,w)
  seg(d,xb,y-u,xb+int((xx-x)*.07),y-u-int(h*.07),r.choice([b,b,c,a]),r.randint(1,2))
 for j in range(5):
  v=r.randint(30,h);q=r.choice([1,-1]);xb=x+int((xx-x)*v/h)
  d.polygon([(xb,y-v+6),(xb+q*w,y-v),(xb+q*32,y-v-21),(xb,y-v-7)],c)
  if j%2:bush(d,r,xb+q*30,y-v-20,13,4,c,b,b)
def tower(d,x,y,h,b,a):
 fill(d,x-12,y-h,24,h,b)
 for j in range(0,h,12):
  fill(d,x-10,y-h+j,20,10,a)
  seg(d,x-10,y-h+j,x+10,y-h+j+10,b,2);seg(d,x+10,y-h+j,x-10,y-h+j+10,b,2)
 fill(d,x-18,y-h-10,36,13,b);fill(d,x-14,y-h-8,28,5,a)
 for i in [-9,0,9]:fill(d,x+i,y-h-8,2,6,b)
 fill(d,x-20,y-h-13,40,3,b);fill(d,x+11,y-h-30,1,18,b);fill(d,x+10,y-h-30,3,2,red)
def grave(d,x,y,k,a,b,c):
 w=k*3
 d.ellipse((x-w,y-3*w,x+w,y-w),a)
 fill(d,x-w,y-w*2,w*2+1,2*w,a)
 fill(d,x-w,y-2*w,k,w*2,b);fill(d,x-w-1,y,2*w+3,k,b)
 for j in [0,2,4]:fill(d,x-w+2,y-w*2+j,2*w-4,1,c)
def flower(d,r,x,y,k,big=False):
 h=r.randint(2,7)+(6 if big else 0)
 seg(d,x,y,x+1,y-h,'#484c3c' if k==7 else '#631d32')
 c=r.choice(['#fff8d7','#fffdef','#e3e8e1','#abbdbd'] if k==7 else ['#ff392c','#ee332d','#ff7350','#a51d30'])
 if big:
  for a,b in [(-2,0),(0,1),(2,-1),(0,-2)]:circ(d,x+a,y-h+b,1,c)
  fill(d,x,y-h,1,1,gold)
 else:
  fill(d,x,y-h,3,1,c);fill(d,x+1,y-h-1,1,2,c)
@lru_cache(None)
def layers(k):
 r=random.Random(123+(7 if k==8 else k));R=r.randint
 sky,sun,mnt,far,bark,shade,green,lime=pal[k];jungle=k in [1,3,5];city=k in [4,6];field=k in [7,8,9]
 z=Image.new('RGB',(W,H));d=pen(z)
 for y in range(180):fill(d,0,y,320,1,col(sky,sun,min(1,(y//5*5)/121)))
 if k in (3,5):
  for i in range(104):fill(d,R(0,319),R(0,90),1,1,r.choice([mnt,sun,milk]))
 sx=225 if k!=9 else 171;sy=69 if k!=0 else 76
 for rad in range(46,18,-4):circ(d,sx,sy,rad,col(sky,sun,.56+(46-rad)/75))
 circ(d,sx,sy,20 if k!=0 else 28,'#fffbcb' if k!=5 else '#c3ffe8')
 arr=[]
 for j in range(5):
  p=blank(L+200,H);d=ImageDraw.Draw(p)
  if j==0:
   for i in range(28):
    x=R(0,L);y=R(1,100);c=col(sky,sun,.55+y/240)
    for u in range(8):
     w=R(5,33);h=R(1,7)
     fill(d,x+R(-32,40),y-h,w,h,c)
    fill(d,x-24,y,75,1,sun)
   if k!=0:
    for b in range(2):
     for x in range(L+100):
      v=int(95+14*b+11*sin(x*pi*8/L+b*4)+10*sin(x*pi*16/L+b)+5*sin(x*pi*34/L)+R(-2,2))
      fill(d,x,v,1,180-v,mnt if b==0 else far)
  if j==1:
   if k==0:
    for row in range(3):
     for x in range(0,L,2):
      h=128+row*20+int(6*sin(x*.036+row*2)+3*sin(x*.15))+R(-1,1)
      fill(d,x,h,2,180-h,[mnt,far,bark][row]);fill(d,x,h,2,2,[sun,green,mnt][row])
     for i in range(210):
      x=R(0,L);y=R(134+row*20,152+row*20)
      fill(d,x,y,R(3,22),1,[green,mnt,far][row])
   if jungle:
    for i in range(48):
     x=R(0,L);w=R(2,6);v=R(-15,15)
     seg(d,x,155,x+v,0,far,w)
     for y in [24,77,116]:
      seg(d,x+int(v*(155-y)/155),y,x+R(-28,28),y-20,far,3)
      if y!=77:bush(d,r,x,y,17,8,far,far,mnt)
    for x in range(0,L,110):
     d.polygon([(x,0),(x+29,0),(x-60,125),(x-69,125)],(*col(sun,sun,1),44))
     d.polygon([(x+36,0),(x+41,0),(x-51,125),(x-54,125)],(*col(sun,sun,1),31))
   if city:
    for x in range(0,L,32):
     y=R(82,135);fill(d,x,y,32,70,far);fill(d,x+3,y-7,9,7,far)
     for u in range(3):
      for v in range(4):fill(d,x+5+u*9,y+4+v*8,4,3,r.choice([mnt,far,far,sun]))
     if R(0,3)==0:fill(d,x+9,y-34,6,38,far);fill(d,x+9,y-35,6,2,mnt)
   if k in (2,7,8,9):
    for x in range(0,L,9):
     h=R(10,41);d.polygon([(x,123-h),(x-9,128),(x+9,128)],far)
     if k!=2:fill(d,x-9,124,18,35,green)
    if k==2:
     for x in [120,358,660]:
      fill(d,x,103,24,77,mnt)
      for i in range(70):fill(d,x+R(0,23),R(103,178),1,3,sun)
  if j==2:
   if jungle:
    for x in range(40,L,119):
     trunk(d,r,x+R(-14,14),149,R(6,12),158,shade,bark,far)
     for a in range(3):
      xx=x+R(-47,50);h=R(34,106)
      for y in range(h):
       u=xx+int(3*sin(y*.09));fill(d,u,y,1,1,bark)
       if y%9==0:seg(d,u,y,u+(-1)**(y//9)*4,y+3,green,2)
    for x in range(0,L,21):
     bush(d,r,x,R(5,19),20,8,shade,bark,bark)
     if k!=5:bush(d,r,x,R(123,145),15,10,shade,bark,green)
    if k==3:
     for x in [36,295,540]:
      for i in range(5):
       h=R(15,88);fill(d,x+i*15,151-h,15,h,bark)
       for y in range(151-h,151,6):
        fill(d,x+i*15,y,14,1,shade);fill(d,x+i*15+R(1,11),y,1,6,shade)
       if h>52:fill(d,x+i*15+3,163-h,9,18,shade);fill(d,x+i*15+4,164-h,7,3,gold)
   if city:
    for x in range(23,L,208):
     tower(d,x,153,R(49,75),bark,far)
     for v in range(x,x+208):
      y=83+round(18*sin(pi*(v-x)/208));fill(d,v,y,1,1,bark);fill(d,v,y+4,1,1,bark)
     fill(d,x+53,118,99,35,bark)
     for v in range(7):fill(d,x+58+v*13,123,8,6,r.choice([gold,far,shade]))
    for x in range(0,L,8):
     for y in range(121,153,8):
      seg(d,x,y,x+4,y+4,bark);seg(d,x,y,x-4,y+4,bark)
    fill(d,0,120,L,2,bark)
   if field:
    for x in range(0,L,37):bush(d,r,x,117,23,9,bark,far,far)
    fill(d,0,124,L,43,green)
    if k==9:
     for y in range(124,149,10):
      for x in range(0,L,18):grave(d,x+y%17,y,1,'#b5b6a6',bark,far)
    else:
     for i in range(4500):flower(d,r,R(0,L),R(127,157),k)
  if j==3:
   if k==2:
    for x in range(0,L,104):
     fill(d,x-4,84,8,96,shade);fill(d,x-2,84,3,96,'#8a5e42')
     for y in (88,112,152):fill(d,x-6,y,12,4,'#b28c58')
     for v in range(104):
      y=94+round(25*sin(pi*v/104));fill(d,x+v,y,1,3,shade)
      if v%13==0:fill(d,x+v,y,2,153-y,bark)
    for x in range(0,L,8):
     fill(d,x,152,7,7,shade);fill(d,x,152,7,3,'#977145');fill(d,x,152,7,1,'#e1b66e')
    fill(d,0,158,L,3,shade)
   elif k==5:
    fill(d,0,146,L,34,bark)
    for i in range(740):fill(d,R(0,L),R(146,179),R(1,14),1,r.choice([far,green,shade]))

   elif k>0:
    fill(d,0,152,L,28,shade)
    if city:
     fill(d,0,152,L,8,'#6c5960');fill(d,0,152,L,1,sun)
     for x in range(0,L,32):
      fill(d,x,156,16,2,'#dfad6a');fill(d,x,161,30,10,bark);fill(d,x+2,163,26,6,shade)
      for u in range(6):fill(d,x+u*4+4,164,2,4,bark)
    else:
     for i in range(2200):fill(d,R(0,L),R(152,179),R(1,6),R(1,3),r.choice([shade,bark,green]))
     for i in range(3200):
      x=R(0,L);y=R(150,158);fill(d,x,y,R(1,6),R(1,2),r.choice([bark,green,lime]))
     for i in range(85):
      x=R(0,L);fern(d,r,x,154,R(3,10)/10,bark,green)
     if k in (7,8):
      for i in range(1200):flower(d,r,R(0,L),R(155,178),k)
  if j==4:
   if k in (7,8):
    for i in range(1350):flower(d,r,R(0,L),R(170,189),k,True)
   if jungle or k==9:
    for x in range(0,L,13):fern(d,r,x,185,R(10,25)/10,ink,shade)
    if jungle:
     for x in [142,525]:
      for i in range(7):fern(d,r,x+R(-19,19),175,R(10,26)/10,ink,bark)
      bush(d,r,x,0,48,20,ink,shade,shade)
   if city:
    for x in range(0,L,52):fill(d,x,171,4,9,ink)
    fill(d,0,171,L,3,ink)
  tail=p.crop((L,0,L+130,H));p.alpha_composite(tail,(0,0))
  arr.append(p.crop((0,0,L,H)))
 return z,arr
def strip(z,p,x,dy=0):
 x=round(x)%L
 paste(z,p,-x,dy)
 if x+W>L:paste(z,p,L-x,dy)
def aircraft(z,x,y,t):
 # Oblique view of a high-wing transport. The local span coordinate
 # drives both the tapered wing and every engine centre.
 d=pen(z)
 dark='#252536';mid='#43495e';skin='#65687a';rim='#b3a69a'
 def poly(points,c):
  d.polygon([(x+u,y+v) for u,v in points],c)
 def box(u,v,w,h,c):
  fill(d,x+u,y+v,w,h,c)
 def line(u,v,i,j,c,w=1):
  seg(d,x+u,y+v,x+i,y+j,c,w)
 def wingpoint(s):
  return 1-round(1.24*s),-8+s
 def wing(side):
  front=[];rear=[]
  for span in (0,12,30,39):
   u,v=wingpoint(side*span)
   half=15-round(span*.19)
   front.append((u+half,v));rear.append((u-half,v))
  poly(rear+front[::-1],dark)
  poly([(u+2,v) for u,v in rear]+[(u-2,v) for u,v in front[::-1]],mid)
  d.line([(x+u-2,y+v) for u,v in front],skin,2)
  d.line([(x+u+4,y+v) for u,v in rear],dark,1)
  u,v=wingpoint(39*side)
  box(u-7,v,15,2,dark);box(u+4,v,3,1,red if side==1 else ice)
 def engine(span,phase):
  u,v=wingpoint(span)
  v+=3
  # The visible ends of the nacelles follow the wing's leading edge.
  h=u+19-round(abs(span)*.13)
  poly([(u-8,v-2),(h-9,v-5),(h-3,v-5),(h,v-2),
        (h,v+3),(h-5,v+5),(u-6,v+3)],ink)
  poly([(u-6,v-1),(h-9,v-4),(h-4,v-4),(h-3,v+3),(u-5,v+2)],dark)
  poly([(u-6,v-1),(h-10,v-4),(h-4,v-4),(h-4,v),(u,v+1)],skin)
  box(h-11,v-4,7,1,rim);box(h-5,v-3,1,6,mid)
  box(h-3,v-3,2,7,dark);box(h-2,v-2,1,5,skin)
  # Four blades on a single foreshortened disc. No vanishing line at
  # quarter turns. Each tip follows the same local ellipse as its hub.
  a=phase+t*11.5
  r=12 if span>0 else 11
  for j in range(4):
   q=a+j*pi/2
   dx=round(4*cos(q));dy=round(r*sin(q))
   line(h+1,v,h+1+dx,v+dy,ink,2)
   line(h+1+round(.85*dx),v+round(.85*dy),h+1+dx,v+dy,gold)
  box(h-1,v-2,5,5,ink);box(h,v-1,4,3,skin)
  box(h,v-1,3,1,rim);box(h+3,v,2,1,milk)
 wing(-1)
 engine(-30,.15);engine(-13,.72)
 # Tail, fuselage, cabin glazing and cargo hatch.
 poly([(-82,-6),(-94,-39),(-84,-39),(-59,-11),(38,-13),
       (52,-10),(62,-5),(69,1),(68,6),(60,10),(-35,10),(-65,1)],dark)
 poly([(-90,-36),(-85,-36),(-67,-12),(-80,-13)],mid)
 poly([(-88,-16),(-106,-23),(-96,-23),(-68,-17),(-64,-14)],skin)
 poly([(-83,-12),(-62,-11),(39,-12),(56,-8),(63,-3),(65,2),(-43,2)],mid)
 poly([(-75,-10),(-45,-11),(40,-13),(55,-9),(58,-6),(-49,-5)],skin)
 line(-49,-11,40,-13,rim)
 poly([(-51,2),(66,2),(60,6),(-39,6)],'#34374c')
 poly([(44,-9),(53,-9),(60,-4),(45,-4)],ink)
 line(50,-9,52,-4,skin);line(56,-8,58,-5,skin)
 box(61,-2,5,2,dark);box(65,2,3,2,rim)
 for i in range(5):box(-45+i*7,-5,3,3,ink)
 for i in range(3):box(26+i*6,-5,3,3,ink)
 box(33,1,7,6,dark);box(34,2,5,4,mid)
 poly([(-76,-3),(-57,-3),(-48,4),(-65,1)],ink)
 line(-72,0,-52,5,skin,2)
 box(-91,-39,6,2,red if t%1>.5 else milk)
 wing(1)
 engine(13,.41);engine(30,1.03)

def chute(z,x,y,t,f):
 d=pen(z);w=int(43*f);h=int(21*f)
 if w<1:return
 for u in [-w,-w//2,0,w//2,w]:seg(d,x+u,y-h-32,x+u//5,y-31,'#473a37')
 for j in range(2*w):
  u=j-w;v=round(h*sqrt(max(0,1-(u/w)**2)))
  a=sin(pi*5*j/(w*2))**2
  fill(d,x+u,y-h-v-33,1,round(v+4*a)+1,ink)
  if v>1:fill(d,x+u,y-h-v-32,1,round(v+4*a)-1,col('#4c4a33','#b1a04e',a))
  if v>3:fill(d,x+u,y-h-v-32,1,2,'#efcb71')
def boom(z,x,y,u,scale=1):
 if u<0 or u>=1:return
 d=pen(z)
 for i in range(16):
  a=i*2.4;v=scale*(12+19*sin(i*41)**2)*(u**.65)
  xx=x+round(v*cos(a));yy=y+round(v*sin(a)-21*u*u)
  r=max(1,round(scale*(3+i%7)*sin(pi*u)**.6))
  circ(d,xx,yy,r+1,ink)
  circ(d,xx,yy,r,'#75353a' if u<.6 else '#544652')
  circ(d,xx,yy-1,r*.74,'#ef4b24' if u<.59 else '#857065')
  if u<.47:circ(d,xx,yy-2,r*.52,gold)
  if u<.72:fill(d,x+round(2*v*cos(a)),y+round(2*v*sin(a)),2,2,gold)
 if u<.45:circ(d,x,y,round(scale*(1-u/.45)*15),milk)
def frog(z,x,y,t):
 d=pen(z)
 circ(d,x,y-4,5,ink);circ(d,x,y-5,4,'#83ca3f');circ(d,x+3,y-8,3,ink);circ(d,x+3,y-8,2,milk);fill(d,x+4,y-9,1,2,ink)
 fill(d,x-6,y-2,11,2,'#aee745');fill(d,x,y-4,6,1,ink)
# The ground shot starts eight seconds sooner, with the same later cues.
LANDING=4.791
FOREST_LEAD=8
starts=[0,4.125,27.458,38.125,65.458,86.791,122.125,150.125,158.125,165.458,177.081]
speeds=[56,55,48,60,62,52,133,46,46,37]
names=['HALO','DREMUCHIJ','DOLINOVODNO','RASSVET','GROZNYJ GRAD','THE RIVER','ESCAPE','ROKOVOJ BEREG','THE BOSS','ARLINGTON']
def fog(z,c,amount):
 return Image.blend(z,Image.new('RGB',z.size,c),limit(amount))
def birds(z,x,y,n,t):
 d=pen(z)
 for i in range(n):
  xx=x+i*12;yy=y+int(6*sin(i*4+t))+i%3*5
  h=round(3*sin(13*t+i))
  d.line([(xx-4,yy+h),(xx-2,yy+h//2),(xx,yy+1),(xx+2,yy+h//2),(xx+4,yy+h)],ink)
def weather(z,k,s,cam):
 d=pen(z)
 if k==3:
  for i in range(103):
   x=(i*373.43-s*(101+i%4*21))%326;y=(i*53.13+s*(248+i%6*15))%190
   seg(d,x,y,x-2,y+5,'#628fb2' if i%3 else '#406682')
  for i in range(14):
   x=(i*37.45-cam)%320;y=151+i%5;d.line([(x-2,y-2),(x,y),(x+2,y-2)],'#5685a9')
 if k in (0,1,2,4,5,6,7,8,9):
  n={0:32,1:24,2:19,4:39,5:75,6:19,7:66,8:118,9:19}[k]
  for i in range(n):
   x=(i*471.7-cam*(.55+(i%9)*.16)+9*cos(s*2+i))%322
   y=(i*71.4+s*(13+i%19)*(-1 if k in [4,5,6] else 1)+7*sin(s*2.8+i))%183
   if k==0:
    rush=ease((s-2.1)/1.22)
    y=(y-125*rush)%180
    if y>57:seg(d,x,y,x+6,y-3-round(6*rush),'#f8c093')
   if k in [1,2,9]:
    seg(d,x,y,x+2,y+round(2*sin(i+s*6)),gold if i%2 else '#c5d66a',1+i%2)
   if k in (4,5,6):
    if sin(s*3+i)>.05:fill(d,x,y,1+i%2,1,ice if k==5 else gold)
   if k in (7,8):
    c=('#fffddf' if i%2 else '#e9eaea') if k==7 else ('#ff693e' if i%2 else '#e32032')
    seg(d,x,y,x+2+i%3,y+round(2*sin(i+s*5)),c,1+i%2)
def descent(z,t):
 # A single trajectory spans the last frame of sky and first frame of trees.
 q=t-2.1
 deploy=ease((q-1.22)/.42)
 x=round(90-70*(1-limit(q/(LANDING-2.1)))**1.55)
 y=round((103+7*q+15*q*q)*(1-deploy)+(155-20*(LANDING-t))*deploy)
 chute(z,x,y,q,deploy)
 p=person('early','fall',round(q*9)%12,round(q*8)%4)
 if deploy<1:
  p=p.rotate((-69+9*cos(q*3))*(1-deploy),resample=0)
 paste(z,p,x-32,y-53)

def halo(z,s):
 aircraft(z,round(-78+s*84),round(80-s*5-24*ease((s-2.12)/1.5)),s)
 if s>2.1:descent(z,s)

def touchdown(z,t,cam):
 # The canopy loses its lift behind Snake while his feet settle.
 q=t-LANDING
 d=pen(z)
 if q<0:
  width=round(14+q*12)
  d.ellipse((90-width,149,90+width,152),'#142f2c')
  descent(z,t)
  return
 origin=90-round(cam-approach_track(LANDING-starts[1]))
 if q<2.65:
  f=ease(q/.83)
  cx=origin-round(56*f)
  cy=round(101+49*f)
  if q<.3:
   for i in (-1,1):seg(d,origin+7*i,127,cx+25*i,cy,'#473a37')
  # Fold the canopy into the grass. Do not fade or scale the shot.
  w=round(43-22*f)
  for j in range(-w,w):
   u=j/w
   arc=round(21*sqrt(max(0,1-u*u)))
   rib=cos(2.5*pi*u)**2
   top=round(cy-arc*(1-f)-f*(6-3*u+2*sin(j*.6)))
   bottom=round(cy+4*rib*(1-f)+f*2*sin(j*.5))
   fill(d,cx+j,top,1,bottom-top+1,ink)
   if bottom-top>1:
    fill(d,cx+j,top+1,1,bottom-top-1,col('#4c4a33','#b1a04e',rib))
   if bottom-top>3:fill(d,cx+j,top+1,1,2,'#efcb71')
 if q<.52:
  place(z,90,151,'early','duck',t)
 elif q<.79:
  place(z,90,151,'early','idle',t)
 else:
  stride(z,90,151,'early',cam,'run' if t<10.8 else 'sneak')
 if q<.55:
  v=q/.55
  for j in range(18):
   x=origin+round((1 if j%2 else -1)*(6+v*(10+3*(j%8))))
   y=149-round((4+2*(j%6))*sin(pi*v))
   fill(d,x,y,2+j%2,1,['#ccdc69','#89ad43','#54773c'][j%3])

def opening_title(z,t):
 if 5.458<=t<10.92:
  x=160
  if t<9.8:serpent(z,round((t-5.458)*93)-23,41,t)
  paste(z,txt('SNAKE EATER',milk,3),x-98,20)
  say(z,x,9,'M E T A L  G E A R  S O L I D  3',gold,1,.5)
  say(z,x,47,'-  8 BIT  -',milk,1,.5)

# One scale for the two bikes. Riders stay on the standard character grid.
WHEEL=9
SEAT=10
TUB=16
def bike(z,x,y,t,passenger=True,solo=False,mounted=True,turn=0,air=False,enemy=0):
 d=pen(z)
 dark='#203338';steel='#92a7a0';tire='#32343d';rim='#5d7774';paint='#3f625a'
 if enemy:
  dark='#2d3026';steel='#bbb396';rim='#a08f69'
  paint='#797744' if enemy==1 else '#925439'
 def line(a,b,u,v,c,w=1):seg(d,x+a,y+b,x+u,y+v,c,w)
 def poly(pts,c,stroke=ink):d.polygon([(x+a,y+b) for a,b in pts],c,stroke)
 def wheel(dx,r):
  a,b=x+dx,y-r
  for m,c in ((r,ink),(r-1,tire),(r-3,steel),(r-4,ink)):circ(d,a,b,m,c)
  for j in range(6):
   angle=j*pi/3+(turn if solo or turn else t*14 if passenger or t>130 else 0)
   seg(d,a,b,a+round((r-4)*cos(angle)),b+round((r-4)*sin(angle)),rim)
  circ(d,a,b,2,ink);circ(d,a,b,1,steel)
  d.arc((a-r-2,b-r-2,a+r+2,b+r+2),197,316,ink,3)
  d.arc((a-r-1,b-r-1,a+r+1,b+r+1),197,316,rim,1)
 if not air:d.ellipse((x-33,y-1,x+32,y+2),'#20212a')
 wheel(-22,WHEEL);wheel(22,WHEEL)
 for a,b,u,v in ((-22,-9,-12,-21),(-22,-9,4,-9),(-10,-22,1,-9),(0,-9,13,-23),(22,-9,12,-26)):
  line(a,b,u,v,ink,4);line(a,b,u,v,steel,2);line(a,b,u,v,dark)
 poly([(-31,-21),(-27,-24),(-4,-24),(0,-20),(-8,-18),(-31,-18)],dark)
 line(-24,-23,-6,-23,'#a98157');line(-30,-21,-28,-21,red,2)
 poly([(-8,-17),(9,-18),(9,-9),(4,-6),(-7,-7)],dark)
 for j in range(3):line(-5,-15+j*3,6,-15+j*3,rim)
 circ(d,x-5,y-10,4,ink);circ(d,x-5,y-10,3,steel);circ(d,x-5,y-10,2,dark)
 poly([(-4,-20),(1,-26),(10,-26),(15,-21),(11,-17),(0,-17)],paint)
 line(2,-25,9,-25,steel);line(2,-21,10,-21,rim,2)
 line(-30,-7,-5,-6,ink,4);line(-29,-7,-6,-6,steel,2)
 line(16,-21,11,-31,ink,4);line(16,-21,11,-30,steel,1)
 line(9,-30,14,-30,ink,3)
 circ(d,x+18,y-24,4,ink);circ(d,x+18,y-24,3,rim)
 fill(d,x+19,y-26,2,5,gold if mounted else '#9f9b85')
 if not mounted:return
 pen(z,'RGBA').polygon([(x+21,y-26),(x+70,y-29),(x+74,y-13),(x+21,y-23)],(255,226,154,32))
 place(z,x-(11 if enemy else 5),y-SEAT-(3 if enemy else 0),'guard' if enemy else 'eva','ride',t)
 line(9,-30,12,-30,ink,3);line(9,-31,11,-31,'#a9886a')
 if solo:return
 if enemy:
  # Both riders travel with the same suspension, including in the tumble.
  paste(z,person('guard','ak',int(t*6)%12,0),x+9-32,y-SEAT+1-53)
  x+=5
 elif passenger:place(z,x-TUB,y-SEAT,'rider',actor(6,t-starts[6])[1],t,-1)
 poly([(-29,-17),(-13,-17),(-7,-14),(8,-16),(15,-12),(12,-6),(-25,-5)],dark)
 poly([(-26,-15),(-12,-13),(9,-14),(12,-11),(8,-8),(-24,-8)],paint,None)
 line(-27,-17,-12,-15,steel);line(-10,-15,8,-16,steel)
 for j in range(4):line(j*3-2,-13,j*3-3,-10,dark)
 fill(d,x+11,y-13,3,2,gold)
 if enemy:
  fill(d,x-6,y-15,11,7,'#44282b')
  fill(d,x-5,y-14,9,5,'#bb372e')
  for j in range(enemy):seg(d,x-4+j*4,y-10,x-1+j*4,y-14,milk,2)
 wheel(-12,7)

def shagohod(z,x,y,t):
 d=pen(z)
 def poly(v,c):d.polygon([(x+i,y+j) for i,j in v],c,ink)
 def line(i,j,u,v,c,w=1):seg(d,x+i,y+j,x+u,y+v,c,w)
 mid='#655460';hi='#ad8370';dark='#3c3546'
 # Split armoured hull, raised cab and spiralling drive drums.
 for a in (-53,-45,-37):
  line(a,-37,a-14,-79,ink,8);line(a,-37,a-14,-79,mid,5)
 poly([(-86,-44),(-74,-63),(-34,-65),(-18,-54),(25,-54),(53,-30),(43,-14),(-74,-13)],dark)
 poly([(-83,-44),(-72,-60),(-40,-61),(-28,-47),(-33,-24),(-75,-24)],mid)
 for i in range(7):line(-72+i*5,-54,-76+i*5,-41,dark,3)
 circ(d,x-7,y-58,18,ink);circ(d,x-7,y-58,16,mid)
 d.arc((x-21,y-72,x+7,y-44),196,310,hi,3)
 poly([(-24,-48),(3,-71),(28,-69),(53,-47),(56,-36),(21,-31),(-18,-35)],mid)
 poly([(-12,-52),(5,-69),(27,-67),(45,-51)],hi)
 poly([(9,-64),(25,-63),(37,-54),(6,-55)],ink)
 line(15,-58,32,-58,red,2);line(26,-58,29,-58,milk)
 for i in range(5):line(0,-45+i*2,24,-45+i*2,dark)
 for a,b in [(-50,-12),(18,-14)]:
  poly([(a-34,b-7),(a-26,b-13),(a+22,b-13),(a+45,b),(a+22,b+11),(a-26,b+11),(a-34,b+6)],ink)
  for i in range(8):
   h=a-27+i*6+int(t*42)%6
   line(h,b-11,h+8,b+8,mid,5);line(h,b-11,h+4,b-3,hi,2)
  poly([(a+26,b-9),(a+43,b),(a+27,b+8)],mid)
  line(a+29,b-6,a+39,b,hi,2)
 circ(d,x-19,y-29,13,ink);circ(d,x-19,y-29,10,mid);circ(d,x-19,y-29,6,dark)
 for i in range(15):
  f=(i*.17+t*2)%1
  fill(d,x+45-i%5*23-f*44,y-1-f*13*sin(i)**2,4,1,gold if i%2 else red)
# Local times in seconds. The same choreography feeds art, camera and HUD.
HELD={'box':'BOX','drag':'CROC','sneak':'KNIFE','hold':'KNIFE','low':'KNIFE','reach':'KNIFE',
      'aim':'PISTOL','passenger':'PISTOL','ak':'AK','rocket':'RPG'}
PATROLS={
 'forest':[(FOREST_LEAD+4.,'reach')],
 'prison':[(3.33,'throw')],
 'return':[(9.33,'aim')]
}
# Each tuple marks the beginning of the crawl, the pause behind cover,
# the end of the pause and the point where the player stands up.
BYPASS={'forest':tuple(FOREST_LEAD+t for t in (6.35,8.53,10.94,14.34))}
def stealth_pose(scene,s):
 if scene=='return':
  if BOX_LIFT<=s<BOX_FREE:return 'box'
  q=s-PATROLS[scene][0][0]
  return 'aim' if -.36<=q<.59 else 'run'
 if scene in BYPASS:
  a,b,c,e=BYPASS[scene]
  if a<=s<e:return 'crawl'
  if a-.32<=s<e+.32:return 'duck'
 for at,move in PATROLS[scene]:
  q=s-at
  if -.25<=q<.28:return 'clasp' if move=='throw' else move
  if .28<=q<.69:return move if move=='throw' else 'duck' if move=='clasp' else 'low'
  if .69<=q<1.1:return 'low' if move=='reach' else 'duck'
 return 'sneak'

def actor(k,s):
 if k==1:return 'early',stealth_pose('forest',s)
 if k==2:return 'early','run' if s<3.3 else 'idle' if s<7.33 else 'fall'
 if k==3:
  t=starts[3]+s
  if 46.03<=t<MARSH+5.76:return 'snake','drag'
  return 'snake','climb' if t>=RUNG else 'run'
 if k==4:
  if s<10.112:return 'snake','sneak' if 1.7<s<4.86 else 'idle'
  if s<15.33:return 'captive','bound'
  return 'wounded','bound' if s<17.33 else 'run'
 if k==5:
  if s>=22:
   return ('patch' if s>=22+BOX_OUT else 'wounded'),stealth_pose('return',s-22)
  if s>=21.31:return 'wounded','duck'
  return 'wounded','wade'
 if k==6:return 'rider',chase_pose(s)
 if k==7:
  if s<3.33:return 'patch','run'
  if s<5:return 'patch','guard'
  if s<5.53:return 'patch','parry'
  if s<6.04:return 'patch','stun'
  if s<6.53:return 'patch','strike'
  if s<7.1:return 'patch','clasp'
  if s<7.82:return 'patch','throw'
  if s<8.35:return 'patch','guard'
  return 'patch','walk' if s<10.05 else 'idle'
 if k==8:return 'patch','idle'
 return 'dress','salute'

PACE=60
CRAWL=21
WADE=30

def stride(z,x,y,kind,distance,pose='run'):
 # Stride duration follows distance, including when the camera eases.
 period=32 if pose=='run' else 26
 tick=round(distance*12/period)%12
 paste(z,person(kind,pose,tick,round(distance/6)%4),x-32,y-53)

def approach_track(s):
 return PACE*(max(1.45,s)-FOREST_LEAD)

def track(scene,s):
 if scene=='forest' and s<FOREST_LEAD:return approach_track(s)
 distance=PACE*(s-sum(min(.58 if move=='aim' else 1.12,max(0,s-at)) for at,move in PATROLS[scene]))
 if scene=='return':
  distance-=PACE*min(BOX_FREE-BOX_LIFT,max(0,s-BOX_LIFT))
  distance+=30*min(BOX_STOP-BOX_ON,max(0,s-BOX_ON))
 if scene in BYPASS:
  a,b,c,e=BYPASS[scene]
  distance-=(PACE-CRAWL)*min(e-a,max(0,s-a))+CRAWL*min(c-b,max(0,s-b))
 return distance-(PACE*FOREST_LEAD if scene=='forest' else 0)

def ridge(z,scene,cam):
 center=round(98+track(scene,BYPASS[scene][1])-cam)
 jungle_floor(pen(z),center)

def jungle_floor(d,center):
 # A low trail runs behind the foreground grass. The soil reaches the
 # path and every tuft starts below the lip of its own bank.
 r=random.Random(12)
 for i in range(-174,170,2):
  x=center+i
  if not -12<=x<W+12:continue
  fall=ease((abs(i)-110)/59)
  h=round(12*(1-fall))
  if h==0:continue
  y=152-h
  fill(d,x,y,2,h+2,'#1a3930')
  fill(d,x,y,2,3,'#4d5e35')
  fill(d,x,y+3,2,2,'#30452e')
  if i%8==0:fill(d,x,y+2,4,1,'#777747')
  if i%4==0:fill(d,x,y+6,3,2,'#315439')
 for i in range(-182,165,5):
  x=center+i
  y=140+round(12*ease((abs(i)-110)/59))
  h=round((5+4*cos(i/11)+r.randrange(2,8))*(.3+.7*ease((180-abs(i))/55)))
  for j in range(4):
   dx=r.randrange(-5,6);height=r.randrange(2,max(4,h))
   seg(d,x+j,y+1,x+dx,y-height,'#153c32',3)
   seg(d,x+j,y,x+dx,y-height,r.choice(('#37663c','#537535','#66843f')))
   if j==2:fill(d,x+dx,y-height,2,1,'#92a740')

THROW_AT=21.12
STONE_HIT=21.81
def distraction(z,t,center):
 # One patrol approaches from the right, turns towards the sound
 # and follows the rear trail behind the trees at the end of the bank.
 d=pen(z)
 stop=STONE_HIT-.34
 listen=STONE_HIT+.21
 turn=STONE_HIT+.43
 dist=max(0,stop-t)*21+max(0,t-turn)*42
 gx=center+round(33+dist)
 if gx>W+28 or gx>center+119:return
 direction=1 if t>=listen else -1
 mode='walk' if t<stop or t>=turn else 'idle'
 # Let the patrol go around the bend, behind a screen of foliage.
 edge=center+84
 trail=blank(76,60)
 place(trail,36,53,'guard',mode,t,direction)
 visible=min(76,edge-gx+36)
 if visible>0:
  paste(z,trail.crop((0,0,visible,60)),gx-36,87)
  fill(d,gx-10,140,min(20,edge-gx+10),2,'#142c26')
 if STONE_HIT+.04<t<STONE_HIT+.84:say(z,gx,85,'?',gold,2,.5)

def grass_bank(d,center):
 r=random.Random(42)
 for i in range(-123,129,2):
  x=center+i
  cluster=.68+.24*cos(i*.18)+.08*sin(i*.61)
  h=round((r.randrange(9,22)+4)*cluster*ease((130-abs(i))/30))
  if h<2:continue
  for j in range(3):
   dx=r.randrange(-7,8)
   v=r.randrange(max(1,h//2),h+2)
   seg(d,x+j,153,x+dx,153-v,'#142f2b',3)
   seg(d,x+j,152,x+dx,153-v,r.choice(('#245132','#3b6634','#4e762f')),2)
   if j==2:seg(d,x+dx//2,152-v//2,x+dx,152-v,'#899f39')
  fill(d,x-2,151,r.randrange(3,7),2,'#294833')
  if i%6==0:fill(d,x,152,3,1,'#829444')
 # Fronds in front of the bend conceal the departing patrol.
 for x,y in ((84,126),(89,107),(98,96),(112,127)):
  bush(d,r,center+x,y,13,9,'#102e2b','#24503b','#456f43')
  seg(d,center+x,y+4,center+x+1,149,'#234334',4)
  fern(d,r,center+x,154,1.6,'#14372c','#446a35')

def pebble(z,t,center):
 d=pen(z)
 def stone(x,y):
  circ(d,x,y,3,ink);circ(d,x,y,2,'#928671')
  fill(d,x-1,y-2,3,2,'#fff4be')
 q=t-THROW_AT
 target=center+65
 if -.30<=q<.29:
  # Elbow and wrist follow the wind-up and the quick release.
  f=ease((q+.28)/.19)
  a=ease((q+.09)/.115)
  b=ease((q-.025)/.23)
  x=round(105-20*f+24*a-8*b)
  y=round(143-21*f-2*a+24*b)
  ex=round(93-10*f+18*a-6*b)
  ey=round(144-10*f-4*a+14*b)
  for w,c in ((6,ink),(4,'#506337'),(2,'#869347')):
   d.line([(90,138),(ex,ey),(x,y)],c,w)
  circ(d,x,y,2,ink);fill(d,x-1,y-1,3,2,'#d9945a')
  if q<0:stone(x+1,y-3)
 if 0<=q<STONE_HIT-THROW_AT:
  f=q/(STONE_HIT-THROW_AT)
  for j in (3,2,1,0):
   u=max(0,f-j*.046)
   x=round(107+(target-107)*u);y=round(118+20*u-47*4*u*(1-u))
   if j:fill(d,x,y,5-j,2 if j==1 else 1,'#f5e8aa')
   else:stone(x,y)
 h=t-STONE_HIT
 if 0<=h<1.2:
  f=limit(h/.27)
  stone(target+round(8*f),138-round(8*sin(pi*f)))
  if h<.36:
   for j in range(2):
    radius=round(4+48*h)-7*j
    if radius>0:d.arc((target-radius,135-radius,target+radius,135+radius),200,340,gold if j else milk,2)
   for i in (-1,1):fill(d,target+round(i*(5+h*22)),140-round(8*sin(h*8)),3,2,'#b7985d')



def bypass(z,scene,s,t,cam,kind,pose):
 d=pen(z)
 a,b,c,e=BYPASS[scene]
 center=round(98+track(scene,b)-cam)
 distraction(z,t,center)
 grass_bank(d,center)
 patrol(z,scene,s,cam,t)
 if pose=='crawl':
  prone=round(8*ease((s-a)/.29)*ease((e-s)/.32))
  lift=ease((t-20.65)/.25)*(1-ease((t-21.23)/.29))
  prone=round(prone*(1-.83*lift))
  tossing=-.30<=t-THROW_AT<.29
  # Quantize once, so the sprite and the background stop on the same pixel.
  place(z,90,151,kind,pose,round(cam)-round(track(scene,a)),prone=prone,tossing=tossing)
 elif pose in ('run','sneak'):stride(z,90,151,kind,cam,pose)
 elif pose:place(z,90,151,kind,pose,t)
 pebble(z,t,center)
 # Separate the foreground blades so the head and leading hand read.
 r=random.Random(876)
 for i in range(-85,86,4):
  x=center+i;h=r.randrange(4,12)
  if 66<x<118 and a-.1<s<e+.1:
   h-=round((h-3)*ease((s-a+.1)/.3)*ease((e+.1-s)/.3))
  offset=r.randrange(-6,6)+round(2*sin(i*.14+t*3))
  seg(d,x,154,x+offset,155-h,'#133431',3)
  seg(d,x,154,x+offset,154-h,r.choice(('#6a923b','#83aa45','#37703a')))
  if i%4==0:fill(d,x+offset,153-h,2,2,'#b7c950')

def body(z,x,y,kind,pose,t,angle):
 p=person(kind,pose,int(t*9)%12,int(t*10)%4)
 if kind=='boss':p=ImageOps.mirror(p)
 origin=43 if kind=='boss' else 32
 p=p.rotate(angle,center=(origin,37),resample=0)
 paste(z,p,x-origin,y-53)

def impact(z,x,y,q,c=milk):
 if not 0<=q<.26:return
 d=pen(z)
 for j in range(6):
  a=j*1.047+.33
  r=round(q*62)
  u=round(6+46*q+4*(j%2))
  seg(d,x+r*cos(a),y+r*sin(a),x+u*cos(a),y+u*sin(a),c,1+(q<.13))

def patrol(z,scene,s,cam,t):
 for at,move in PATROLS[scene]:
  q=s-at
  # The second guard waits beyond the patrol and the abandoned box.
  stroll=0 if scene=='return' else 10*min(0,q+1.6)
  gx=round(103+track(scene,at)-cam+stroll)
  if move=='aim':gx+=101
  if gx>350 or gx<-80:continue
  if move=='aim':
   hit=q-.09
   if hit<0:
    place(z,gx,151,'guard','idle',t)
    if -.31<q<-.01:say(z,gx,96,'?',gold,1,.5)
   else:
    f=ease(hit/.51)
    body(z,gx+round(16*f),151+round(7*f-10*sin(pi*f)),'guard','stun' if hit<.16 else 'down',t,-90*f)
    if hit>=.16:
     lost=limit((hit-.16)/.37)
     paste(z,guard_ak,gx+round(4+27*lost),round(128+17*lost**2-6*sin(pi*lost)))
    impact(z,gx,124,hit,gold)
    impact(z,gx+20,149,hit-.5)
   continue
  if q<0:
   place(z,gx,151,'guard','walk' if stroll else 'idle',t)
   if -.37<q<-.06:say(z,gx,96,'?',gold,1,.5)
  elif move=='throw':
   f=ease((q-.21)/.74)
   body(z,gx+round(26*f),151+round(7*f-20*sin(pi*f)),'guard','stun' if q<.27 else 'down',t,-90*f)
   impact(z,gx+21,148,q-.88,gold)
  elif move=='clasp':
   f=ease((q-.15)/.83)
   body(z,gx-round(11*f),151+round(11*f),'guard','idle',t,90*f)
   impact(z,gx+1,122,q-.07)
  else:
   f=ease((q-.27)/.66)
   body(z,gx+round(12*f),151+round(7*f),'guard','idle' if q<.27 else 'down',t,-90*f)
  if q>=.27:
   drop=limit((q-.27)/.46)
   px=gx+round(3+14*drop)
   py=round(126+20*drop**2-4*sin(pi*drop))
   paste(z,guard_ak,px,py)
  if move=='reach':impact(z,gx+5,125,q-.04)
def shaft(z,s,travel):
 # A single concrete wall extends behind both pipe runs and the ladder.
 # Formwork seams, anchors and weathering all scroll with the rungs.
 d=pen(z)
 fill(d,0,0,W,H,'#424944')
 for j in range(6):
  n=j*66
  y=(travel+n)%396-65
  if y>=H:continue
  r=random.Random(340+j)
  for a,b in ((0,44),(44,132),(132,204),(204,280),(280,320)):
   face=r.choice(('#414742','#454b45','#454944','#424843'))
   fill(d,a,y,b-a,66,face)
   fill(d,a,y,2,66,'#353c39')
   fill(d,a+2,y,1,66,'#55594e')
   for i in range(6):
    xx=r.randint(a+3,b-4)
    fill(d,xx,y+4,r.randint(1,4),r.randint(5,34),'#3c433f')
   for u in (a+7,b-6):
    for v in (y+10,y+56):
     fill(d,u,v,2,3,'#696b59');fill(d,u,v,2,2,'#272f30')
   for i in range(19):
    u=r.randint(a+3,b-5);v=y+r.randint(4,63)
    fill(d,u,v,r.randint(1,4),r.randint(1,2),r.choice(('#52554b','#393f3d','#636253')))
  fill(d,0,y,W,3,'#252d2d');fill(d,0,y+3,W,1,'#737260')
  if j%2:
   d.line([(112,y),(106,y+11),(108,y+15),(98,y+22),(100,y+33),(92,y+41)],'#252f30')
   seg(d,99,y+22,87,y+24,'#303736')
  d.line([(269,y),(257,y+8),(259,y+19),(249,y+23),(247,y+32)],'#2c3536',1)
  fill(d,171,y+15,47,7,ink);fill(d,172,y+15,43,2,'#978c69')
  seg(d,184,y+21,208,y+38,'#191f22',5)
  for x in (205,213):fill(d,x,y+17,2,2,'#a89570')
 for x,w in ((8,15),(30,10),(228,15),(280,19),(301,10)):
  fill(d,x,0,w,H,'#2c3433')
 fill(d,169,0,16,H,'#2e3635')

 for x,w in ((10,11),(33,6),(231,10),(283,15),(303,6)):
  fill(d,x,0,w,H,ink);fill(d,x+1,0,w-3,H,'#575748')
  fill(d,x+2,0,2,H,'#9f9376')
  for j in range(4):
   y=(travel+j*72+x*3)%288-10
   fill(d,x-3,y,w+6,8,ink);fill(d,x-2,y+1,w+4,4,'#675f50')
   fill(d,x-2,y+1,w+4,1,'#b4aa8e')
 for i in range(3):
  y=(travel+132*i)%396-99
  d.arc((31,y-79,92,y+15),0,170,ink,2)
  for radius in range(37,2,-4):
   circ(pen(z,'RGBA'),58,y+25,radius,(255,237,149,9))
  fill(d,53,y+4,11,41,ink);fill(d,55,y+7,7,35,'#a79e76')
  fill(d,56,y+9,5,31,'#fff6bd');fill(d,58,y+9,2,31,'#ffffea')
  for k in (10,24,38):fill(d,53,y+k,11,2,'#534e3f')
  fill(d,252,y+62,29,37,'#1e292d');fill(d,254,y+64,25,32,'#697064')
  for j in range(4):fill(d,258,y+69+4*j,17,2,'#2e3a39')
  fill(d,258,y+90,4,3,gold)
 for i in range(26):
  fill(d,(i*71+round(2*sin(s+i)))%320,(i*47+travel//2)%180,1,1,'#9f9c78')

def climber(s,travel):
 # The rails are drawn behind the full sprite so the crest never clips the head.
 z=blank(160,90);d=ImageDraw.Draw(z)
 rung=11
 # One limb remains planted for a complete rung. The releasing limb
 # lifts away and travels two rungs relative to the moving ladder.
 def contact(phase):
  q=(travel+phase)%(2*rung)
  f=limit(q/rung-1)
  return round(q-2*rung*ease(f)),round(4*sin(pi*f))
 def limb(points,far=False):
  for w,c in [(8,'#10131f'),(6,'#253635' if far else '#506337'),(3,'#506337' if far else '#869347')]:
   d.line(points,c,w,joint='curve')
   for a,b in points[:-1]:circ(d,a,b,w//2,c)
 # Hips rise as a planted boot pushes against the rung.
 bob=round(1.4*cos(travel*pi*2/rung))
 x=76+round(1.2*sin(pi*travel/rung));y=57+bob
 def leg(phase,far):
  v,out=contact(phase)
  foot=66+v
  fx=(94 if far else 91)-out
  knee=round((y+foot)/2-5-out*.7)
  limb([(x,y),(86-out,knee),(fx-5,foot-3)],far)
  fill(d,84-out,knee-2,5,3,'#253635')
  fill(d,85-out,knee-2,3,1,'#bfbe6e')
  fill(d,fx-8,foot-6,7,6,ink);fill(d,fx-7,foot-4,10,5,ink)
  fill(d,fx-6,foot-5,4,4,'#242837')
  fill(d,fx-5,foot-3,7,2,'#39404a');fill(d,fx-2,foot-3,3,1,'#596054')
 def arm(phase,far):
  v,out=contact(phase)
  hx=(95 if far else 92)-out
  hy=33+v
  elbow=50+v//3-out
  limb([(x+1,y-10),(x+7-out,elbow),(hx-2,hy+2)],far)
  fill(d,x+5-out,elbow-1,4,2,'#253635')
  fill(d,hx-4,hy,6,6,ink);fill(d,hx-3,hy+2,4,2,'#565155')
  fill(d,hx-2,hy-2,6,6,ink);fill(d,hx-1,hy-1,4,3,'#ca833a')
  fill(d,hx,hy-1,3,2,'#ffe193')
 arm(0,True);leg(rung,True)
 d.polygon([(x-6,y-14),(x+6,y-14),(x+7,y+2),(x-7,y+3)],'#506337',ink)
 fill(d,x-5,y-12,9,5,'#869347')
 seg(d,x-4,y-13,x+1,y-3,'#372a1a',2)
 fill(d,x-1,y-8,2,2,'#d8b258')
 fill(d,x-7,y-2,14,4,ink);fill(d,x-4,y-1,4,2,'#816838')
 leg(0,False)
 belt_pouch(d,x-7,y-1)
 tails(d,x-4,y-19,round(s*6)%4,.84,2)
 paste(z,portrait('snake'),x-5,y-26)
 arm(rung,False)
 return z

@lru_cache(None)
def sorrow(step):
 z=blank(76,60);d=pen(z)
 shadow='#102138';mid='#245068';lit='#67b0af'
 hood=tile('''
......kkkkk.....
....kkmmgggkk...
...kmgggaaaagk..
..kmgaakkkkkagk.
.kmgakkgggagkak.
.kgakkkkkkkkkgk.
.kgakmmkammgkak.
kgakkggaggaakagk
kgakkgaaggaakagk
kaaakkgkkgakkaak
.kgaakggggkaagk.
..kgaakkkkaagk..
...kkggkkaakk...
.....kkkkkk.....
''',dict(k=shadow,m=ice,g=lit,a=mid))
 u=step*pi/6;dx=round(2*cos(u))
 for side in (-1,1):
  for w,c in [(7,shadow),(5,mid),(2,lit)]:
   d.line([(32+side*5,21),(32+side*9,28),(32+side*(11+dx),35-dx)],c,w)
  circ(d,32+side*(11+dx),35-dx,2,ink)
 d.polygon([(25,18),(39,18),(42,45),(35,42),(32,49),(28,43),(22,47)],shadow,lit)
 d.polygon([(26,19),(35,22),(32,30),(29,40),(25,43)],mid)
 seg(d,27,22,31,25,lit)
 for j in range(3):fill(d,32,26+j*4,1,1,lit)
 paste(z,hood,24,9)
 for j in range(15):
  fill(d,21+(j*7)%23,39+(j*3-step)%12,2,1,lit if j%3 else shadow)
 return z

def interrogation(z,s,on_chain=True,escort=False):
 # Local beat 6 is the same downbeat as the health change.
 u=s-9.33
 d=pen(z)
 fill(d,0,0,320,180,'#141324')
 for j in range(13):
  for i in range(12):
   x=i*32-(j%2)*16
   fill(d,x,12*j,31,11,'#302837' if (i+j)%5 else '#382e3e')
   fill(d,x,12*j,31,1,'#493947')
 fill(d,0,96,320,48,'#462631');fill(d,0,96,320,2,'#7a4140')
 for i in range(0,320,4):
  fill(d,i,98,3,round(17+12*sin(i*43)),'#592d35')
 for i in (6,34,270,300):
  fill(d,i,0,12,145,'#151422');fill(d,i+1,0,2,145,'#554049')
  for j in (47,123):fill(d,i-2,j,16,5,'#241f31');fill(d,i-2,j,16,1,'#6b5454')
 for x in (22,254):
  fill(d,x,66,46,79,ink);fill(d,x+2,68,42,75,'#393544')
  for i in (0,20):
   fill(d,x+4+i,70,18,70,'#221e2f');fill(d,x+5+i,71,16,68,'#4c4147')
   for j in range(4):fill(d,x+8+i,76+3*j,10,2,'#201d2c')
   fill(d,x+7+i,104,2,9,'#918074')
 for j in (144,153,166):fill(d,0,j,320,1,'#54353e')
 for i in range(-4,5):seg(d,160+i*38,144,160+i*69,180,'#392736')
 # Two caged overhead lights leave the suspension chain readable.
 beam=pen(z,'RGBA')
 for a in (103,210):
  seg(d,a,0,a,40,ink,3)
  d.polygon([(a-18,49),(a-7,40),(a+7,40),(a+18,49)],ink)
  fill(d,a-13,49,26,3,milk);fill(d,a-8,52,16,1,gold)
  beam.polygon([(a-12,52),(a+12,52),(a+74,153),(a-74,153)],(255,202,147,37))
 d.ellipse((41,142,266,162),'#764a42')
 x=149
 for y in range(-2,47,6):
  d.ellipse((x-3,y,x+3,y+8),ink,'#8e7a6a')
  fill(d,x-1,y+4,3,6,'#4c4351');fill(d,x-1,y+5,1,4,'#d2b187')
 d.ellipse((127,149,170,154),'#2b1c29')
 # Fixed wrist anchor. Only the lower body swings on impact.
 kind='captive' if u<6 else 'wounded'
 p=person(kind,'bound',round(u*4)%12)
 if u>6:
  a=15*sin((u-6)*6)*math.exp(-(u-6)*1.7)
  p=p.rotate(a,center=(32,5),resample=0)
 if on_chain:paste(z,p.resize((152,120),0),x-64,42)
 ox=round(257-26*ease((u-.15)/2.0)-8*ease((u-4.68)/1.17)+ease((u-6.22)/1.32))
 bx=round(64+16*ease((u-.9)/1.7)+102*ease((u-6.07)/1.25))
 for a in (ox,bx):d.ellipse((a-23,152,a+23,159),'#291d2a')
 mode='idle' if u<.15 else 'walk' if u<2.15 else 'flourish' if u<6 else 'stun'
 place(z,ox,156,'major',mode,u-2.15 if mode=='flourish' else u,-1,2)
 mode='walk' if .9<u<2.6 or 6<u<7.1 else 'reach' if u>=7.1 else 'idle'
 if not escort:place(z,bx,158,'coat',mode,u,1,2)
 if 2.4<u<4.15:say(z,bx,50,'THE BOSS',milk,1,.5)
 # A broken shaft of light, then a suspended afterimage. No insert shot.
 q=u-6
 if 0<=q<1:
  z=fog(z,'#130f20',1-ease((q-.4)/.6))
  d=pen(z)
  for i in range(27):
   angle=i*2.4
   radius=(44+(i%7)*31)*q
   a=160+round(radius*cos(angle));b=90+round(.6*radius*sin(angle))
   w=round((18+i%4*6)*max(0,1-q*1.35))
   if w:
    d.polygon([(a-w,b+round(.46*w)),(a+2,b-2),(a+w,b-round(.46*w)),(a+4,b+2)],red if i%3 else gold)
  if q<.19:z=fog(z,milk,1-ease(q/.19))
 return z

def waterbank(z,land,bank,scroll):
 # A shallow cove: the far spit runs into the distance and the near
 # bank descends in shelves below the surface. Keep both in world space.
 if bank<-120:return
 d=pen(z)
 tiles(land,3,3,RUIN_PHASE+scroll)
 earth=pen(land)
 r=random.Random(438)
 for i in range(48):
  x=bank+3*i-20
  y=149-round(36*ease((x-bank+8)/104))
  if i%3==1:
   bush(earth,r,x,y-1,9,5,'#0f2538','#1b3945','#305359')
  if i%2==0:
   seg(earth,x,y+3,x-3,y-r.randrange(4,14),'#193642',2)
   fill(earth,x-3,y-8,3,2,'#52726a')
 for y in range(109,H):
  offset=round(99*(1-ease((y-109)/42))) if y<151 else round(.92*(y-151))
  tip=bank+offset+round(2*sin(y*.6)+sin(y*1.7))
  if tip<-18:continue
  tip=min(W+34,tip)
  if tip>0:z.paste(land.crop((0,y,min(tip,W),y+1)),(0,y))
  # Wide streaks of reflected sky break up the dark edge.
  fill(d,tip-6,y,11,1,'#182d3b' if y%3 else '#294151')
  fill(d,tip-2,y,8+y%5,1,'#305268' if y%4 else '#4b757b')
  if y%3==1:
   fill(d,tip+1,y,6+y%7,1,'#71a9a6')
   fill(d,tip+14,y,3+y%6,1,'#48849a')
 for i in range(23):
  x=bank+5*i-12
  y=150-round(38*ease((x-bank+10)/115))
  if i%4==2:continue
  w=r.randrange(4,11)
  fill(d,x-3,y,w+1,3,'#142b37')
  fill(d,x-2,y-1,w-2,2,'#385353')
  fill(d,x-2,y-1,w-4,1,'#607770')
 for i in range(6):
  x=bank-10+i*4
  y=151+i*3
  fill(d,x-5,y,18,4,'#192a37')
  fill(d,x-6,y,17,2,'#394d4e')
  fill(d,x-5,y,8,1,'#74816b')
  fill(d,x+8,y+2,13,1,'#4d8387')
 fern(d,r,bank-10,155,1.15,ink,'#315344')
 fern(d,r,bank+16,174,1.15,ink,'#25475a')



def swamp(t,s,arrival=False,coast=None):
 # Night crossing. A moving waterline hides the body until the ambush.
 # Freeze every camera plane throughout the underwater encounter.
 scroll=0 if coast is None else coast
 z=skyline(3,MARSH+scroll/PACE)
 for j in (1,2):tiles(z,3,j,scroll+RUIN_PHASE)
 land=z.copy()
 d=pen(z)
 for i in range(12):
  fill(d,0,109+i*6,W,6,col('#285579','#0b1d37',i/11))
 for i in range(98):
  x=round((i*87-scroll*.5+4*sin(i+3*t))%320)
  y=110+i*31%70
  fill(d,x,y,4+i%14,1,'#397392' if i%4 else '#16375a')
 for i in range(30):
  w=round((4+i*.5)*(1+.59*cos(i*19+s*4)))
  x=round(225-.13*scroll+sin(i*6.1+s*4)*9)
  fill(d,x-w,110+2*i,2*w,1,'#7bc9c2' if i%4 else '#aaf3d6')
 # Water ripples, a dim reflection and wake moving past the reeds.
 def ring(x,y,q,scale=1):
  if 0<=q<1:
   w=(6+32*q)*scale;h=(1+6*q)*scale
   d.arc((x-w,y-h,x+w,y+h),6,173,col('#ddfff0','#315a74',q))
   d.arc((x-w,y-h,x+w,y+h),193,337,col('#78babb','#295071',q))
 for i in range(12):
  ring((i*127-scroll)%320,112+i*13%52,(s+i*.33)%1,.42)
 gx=round(176-scroll)
 pull=ease((s-3.93)/.67)
 rise=ease((s-3.18)/.44)
 sink=ease((s-3.97)/.6)
 sx=round(87+16*min(s,3.2)+17*rise-9*sink)
 y=132+round(1.5*sin(s*5))
 for i in range(0 if arrival else 4):ring(sx-4-i*6,y+1,(s*1.28+i/4)%1,.83)
 if s<4.61:
  place(z,gx-round(8*pull),145+round(40*pull),'guard','idle' if s<3.55 else 'stun',t)
  if 3.25<s<3.7:say(z,gx+5,82,'!',gold,2,.5)
  for i in range(2):ring(gx,131,(s*1.5+i*.5)%1,.64)
 # The hood is a separate pixel sprite, also used in the inventory.
 depth=round(50*sink-22*ease((s-4.63)/.48))
 sy=y+round(36-28*rise)+depth
 if not arrival:place(z,sx,sy,'snake','drag',s)
 if 3.6<s<4.28:
  # Near arm crosses the sentry's silhouette during the pull.
  b=sy-26
  for w,c in ((6,ink),(4,'#506337'),(2,'#869347')):
   d.line([(sx-4,b),(sx+4,b+6),(sx+18,b)],c,w)
  circ(d,sx+18,b,2,ink)
 impact(z,gx,116,s-3.87,gold)
 # The surface hides the submerged parts of the sprites.
 fill(pen(z,'RGBA'),0,132,320,49,(14,47,76,255))
 for i in range(87):
  a=round((i*43-scroll+4*sin(i+s*3))%320);b=133+i*19%48
  fill(d,a,b,4+i%12,1,'#215276' if i%4 else '#356983')
 for i in range(16):
  x=round(205+12*sin(i*4+s*3))
  fill(d,x,134+i*3,4+i%13,1,'#5499a8')
 for i in range(0 if arrival else 3):ring(sx-5,133,(s*1.4+i/3)%1)
 for start,size,origin in ((3.32,.48,154),(4.08,1,171)):
  q=(s-start)/.83
  if 0<q<1:
   for i in range(34):
    dx=(i%2*2-1)*(7+i*1.34)*q
    h=(14+31*sin(i*24)**2)*sin(q*pi)*size
    a=round(origin+dx);b=round(133-h)
    seg(d,a,b,a-round(dx*.12),b+round(6*(1-q)),'#79c6c3' if i%3 else milk,1+i%2)
  ring(origin,133,q/1.8,1.52)
 if s>4.34 and coast is None:
  f=ease((s-4.34)/1.3)
  a=round(180+16*f);b=round(131+4*f+sin(6*t))
  d.ellipse((a-6,b-4,a+5,b+3),'#233246','#709595')
  fill(d,a-7,b,16,2,ink);fill(d,a-9,b+2,21,1,ice)
 r=random.Random(83)
 for i in range(11):
  a=round((i*45-scroll*1.25)%415)-25
  fern(d,r,a,183,r.randrange(10,21)/10,ink,'#0c2536')
  if i%3:
   for j in range(7):
    h=r.randrange(10,34);v=a+r.randrange(-12,12)
    seg(d,a,180,v,180-h,'#0c1b32',2)
    if j%3==0:seg(d,v,180-h,v-1,174-h,'#437976',2)
 waterbank(z,land,round(-11-scroll),scroll)
 if s>=0:viaduct(z,MARSH_ORIGIN+scroll)
 if not arrival:
  weather(z,3,s,scroll)
  gate(z,t,gate_edge(t))
 return z


def river(z,s,t,cam,player=None,left=0,right=W,landing=None):
 d=pen(z)
 for i in range(9):
  x=round((355+i*101-cam*.84)%930)-32
  y=142+round(3*sin(t*3+i))
  if x>345 or not left-8<x<right+8:continue
  p=person('guard','idle',i,0).crop((15,6,61,52))
  mask=p.getchannel('A').point(lambda a:int(a*(.25+.12*sin(t*2+i))))
  z.paste(Image.new('RGB',p.size,'#8de7dc'),(x-16,y-43),mask)
  for a in range(12):
   fill(d,x-6+round(2*sin(a+t*4)),y-6+a,13-a,1,col('#397779','#1b4056',a/12))
 if s>5:
  x=round(362-140*ease((s-5)/5)+10*sin(s*.7)-350*ease((s-12.8)/5.1))
  y=round(97+4*sin(2*s))
  ghost=sorrow(int(s*7)%12)
  paste(z,ghost,x-32,y-19)
  for i in range(10):
   phase=(s*.44+i*.103)%1
   fill(d,x+round(21*sin(i*2.7+phase)),y+31-round(phase*41),1,2,col(ice,'#254158',phase))
  if 9.7<s<13.25:say(z,x,y-28,'THE SORROW',ice,1,.5)
 # A frog on a log passes during its lyric.
 lx=round(332-42*(s-3))
 fill(d,lx-19,148,40,5,'#162738');fill(d,lx-17,147,32,2,'#508580')
 frog(z,lx,147-round(20*sin(pi*limit((s-6.4)/.8))),t)
 x=round(88+4*sin(.43*s))
 if player:
  x,y,kind,pose=player[:4]
  place(z,x,y,kind,pose,player[4] if len(player)>4 else t)
 else:place(z,x,160,'wounded','wade',t)
 left=max(0,left);right=min(W,right)
 water=pen(z,'RGBA')
 def surface(px):
  return 144 if landing is None else 144+round(14*ease((px-landing+94)/69))
 if landing is None:fill(water,left,144,right-left,36,(16,55,76,176))
 else:
  for px in range(left,right):
   h=surface(px)
   fill(water,px,h,1,H-h,(16,55,76,176))
   if px>landing-93 and px%10<7:fill(d,px,h,1,1,'#548d8f')
 for i in range(48):
  v=int(49*i-cam)%320
  if left<=v<right:fill(d,v,surface(v)+i*13%34,min(right-v,2+i%11),1,'#286474')
 if not left-4<=x<=right+4 or (player and player[3]=='plunge' and player[4]<.75):return
 for i in range(3):
  f=(s*1.4+i/3)%1
  height=surface(x)
  w=(8+24*f)*(1 if landing is None else limit((right-x+4)/44))
  d.arc((x-w,height-3*f,x+w,height+2+5*f),0,185,col(ice,'#193f50',f))

def infiltration(z,k,s,cam,t):
 d=pen(z)
 kind,pose=actor(k,s)
 if k==5:
  river(z,s,t,cam)
  return
 x=90
 if k==1 and s<FOREST_LEAD:
  ridge(z,'forest',cam)
  patrol(z,'forest',s,cam,t)
  touchdown(z,t,cam)
  return
 if k==1:
  ridge(z,'forest',cam)
  bypass(z,'forest',s,t,cam,kind,pose)

# The two pursuits resolve on successive eight-beat phrases.
CHASE_HITS=(16/3,32/3)
SHAGOHOD_CUE=12.0
SWAP=16.30
CLEAR=24.8
MEADOW_IN=starts[7]-2.525
MEADOW_OUT=starts[7]+2.745

def chase_pose(s):
 if s<SWAP-.38:return 'ak'
 if s<SWAP or s>=CLEAR:return 'seated'
 return 'rocket'

# The tire contact line determines each bike's size and its position
# relative to the road paint. The camera stays fixed on the horizon.
def lane(s,keys):
 for (a,y),(b,v) in zip(keys,keys[1:]):
  if s<=b:return round(y+(v-y)*ease((s-a)/(b-a)))
 return keys[-1][1]

def lead_y(s):
 return lane(s,[(0,151),(.96,145),(2.23,163),(3.25,159),(4.66,164),
                (6.24,140),(7.60,162),(9.08,159),(10.24,164),(11.8,144),
                (13.24,158),(14.9,146),(16.86,162),(18.63,147),
                (20.5,161),(22.32,145),(23.8,161),(25.45,151)])

def enemy_y(s,index):
 q=s-CHASE_HITS[index]
 return lane(q,[(-4.8,159),(-3.96,163),(-3.18,139),(-2.45,142),
                (-2.03,139),(-1.22,141),(-.76,139),(0,153+index*7)])

def road_scale(y):
 return 1+(y-151)/104

def asphalt(z,s):
 d=pen(z)
 amount=ease(s/1.1)*(1-ease((s-24.12)/1.33))
 if amount<=0:return
 top=round(152-20*amount)
 bottom=round(160+10*amount)
 fill(d,0,top,W,bottom-top+1,'#50414d')
 fill(d,0,top,W,3,'#231d32')
 fill(d,0,top+1,W,1,'#c38568')
 fill(d,0,bottom-2,W,3,'#312b43')
 fill(d,0,bottom-2,W,1,'#d39364')
 for j in range(56):
  y=top+3+(j*13)%(bottom-top-5)
  x=round((j*47-133*s*road_scale(y))%360)-22
  fill(d,x,y,4+j%14,1,'#604b52' if j%3 else '#433747')
 for i,y in enumerate((145,157)):
  if top+3<y<bottom-3:
   period=52+i*12
   for x in range(-round(s*133*road_scale(y))%period-period,W,period):
    fill(d,x,y,19+6*i,1+i,'#dba06a')
    fill(d,x,y,16+5*i,1,'#f0bf86')

def lane_sprite(z,spr,x,y,pivot_x,pivot_y):
 scale=road_scale(y)
 if scale!=1:
  spr=spr.resize((round(spr.width*scale),round(spr.height*scale)),0)
 paste(z,spr,x-round(pivot_x*scale),y-round(pivot_y*scale))

def road_bike(z,x,y,t,enemy=0):
 spr=blank(160,86)
 bike(spr,70,80,t,not enemy,turn=t*(16 if enemy else 14),air=True,enemy=enemy)
 r=round(32*road_scale(y))
 pen(z).ellipse((x-r,y-2,x+r,y+1),'#241f2f')
 lane_sprite(z,spr,x,y,70,80)



def road_dust(d,x,y,t,shade):
 for i in range(8):
  f=(t*2.9+.143*i)%1
  circ(d,x-24-round(f*49),y-3-round(f*(7+i%4*2)),round(1+2*sin(f*pi)),shade)
  if i%3==0:fill(d,x-43-round(f*51),y-i,13,1,'#d39862')

def lead_x(s):
 return round(98+120*ease(s/3.36)+8*sin(s*1.7)+17*sin(1.2*s)*ease(s/2)*(1-ease((s-11)/2)))

def pursuer_x(s,index):
 q=s-CHASE_HITS[index]
 # Reach the lead bike, slip back, then try to close the gap again.
 entry=ease((q+4.8)/2.48)
 advance=146+15*index
 bx=round(-52+advance*entry-33*ease((q+2.35)/.84)+36*ease((q+1.36)/1.32)+4*sin(s*4))
 if index:
  bx+=round(15*ease((q+3.1)/.66)-25*ease((q+2.3)/.62)+10*ease((q+1.3)/.51))
 return bx

def pursuit(z,t,s,x,index):
 d=pen(z)
 hit=CHASE_HITS[index]
 q=s-hit
 if not -4.8<q<1.26:return
 bx=pursuer_x(s,index)
 if q<0:
  by=enemy_y(s,index)
  road_dust(d,bx,by,t+.2,'#87525a')
  road_bike(z,bx,by,t,index+1)
  # Alternate the passenger's warm flashes with Snake's white accents.
  for cue in (-3.21,-2.11,-1.08):
   for i in range(3):
    v=q-cue-i*.13
    if not 0<=v<.5:continue
    # Each orange streak keeps the screen row on which it appeared.
    origin=s-v
    row=enemy_y(origin,index)
    sx=pursuer_x(origin,index)+round(36*road_scale(row))
    sy=row-round(30*road_scale(row))+int(sin(int((t-v)*6)*pi/6)>.45)
    if v<.073:
     flash=bx+round(36*road_scale(by))
     d.polygon([(flash-1,sy),(flash+7,sy-3),(flash+6,sy-1),(flash+14,sy),(flash+7,sy+2),(flash+8,sy+4)],'#ff762d')
     fill(d,flash,sy-1,8,3,milk)
    px=sx+round(505*v)
    if px>W+15:continue
    tail=max(sx,px-14)
    fill(d,tail,sy,px-tail+1,2,'#ff8b45')
    fill(d,px-5,sy,6,1,'#fff2ae')
  if q>-.94:
   for i in range(6):
    f=(s*3+i*.17)%1
    circ(d,bx-9-round(f*46),by-15-round(15*f),round(1+f*2),'#654559')
  # Brief, separated pixel streaks leave the silhouettes readable.
  for n in range(3):
   for j in range(3):
    a=q+2.51-n*1.04-j*.14
    if not 0<=a<.33:continue
    row=lead_y(s);scale=road_scale(row)
    ox=x-round((TUB+27)*scale)
    oy=row-round(31*scale)
    tx=bx+12-j*5
    ty=by-22+n*4-j*2
    if a<.075:
     d.polygon([(ox,oy),(ox-10,oy-4),(ox-7,oy-1),(ox-15,oy+1),(ox-6,oy+2),(ox-9,oy+5)],gold)
     fill(d,ox-8,oy-1,8,3,milk)
    if a<.15:
     u=a/.15
     px=round(ox+(tx-ox)*u);py=round(oy+(ty-oy)*u)
     seg(d,px,py,px+12,py-1,gold,2);fill(d,px,py,6,1,milk)
    else:impact(z,tx,ty,a-.15,milk if j==0 else gold)
  return
 # The wreck tips, scrapes the ground and falls behind the camera.
 fade=limit(q/1.03)
 bx=round(bx-143*fade**1.35)
 tilt=ease(q/.52)
 ground=enemy_y(hit,index)
 by=ground-round(19*4*fade*(1-fade))
 if q<.87:
  spr=blank(144,108)
  bike(spr,72,77,t,False,turn=t*16,air=True,enemy=index+1)
  spr=spr.rotate(round((63 if index else -72)*tilt),center=(72,56),resample=0)
  lane_sprite(z,spr,bx,ground,72,77+ground-by)
 for i in range(16):
  a=limit((q-i*.009)/.73)
  if 0<a<1:
   xx=bx+round((i%5-2)*a*18)
   yy=ground-7-round((12+i%6*8)*sin(pi*a))
   fill(d,xx,yy,4 if i%2 else 2,2,gold if i%3 else '#443744')
 boom(z,bx+7,ground-22,q/.79,1.23)
 boom(z,bx-17,ground-12,(q-.17)/.68,.88)

def chase(z,t,s):
 d=pen(z)
 x=lead_x(s);y=lead_y(s)
 asphalt(z,s)
 for index in range(2):pursuit(z,t,s,x,index)
 # The larger pursuer takes the left lane after the two sidecars.
 u=s-SHAGOHOD_CUE
 a=round(-98+155*ease((u-.16)/4.27)+7*sin(u*2.7)+19*ease((u-5.9)/1.74)-23*ease((u-8.2)/1.6)-161*ease((u-10.19)/2.15))
 heavy_y=lane(u,[(0,151),(4,148),(6,156),(8,146),(10,154)])
 if .16<u<12.34:shagohod(z,a,heavy_y+round(sin(t*14)),t)
 if 3.42<u<5.18:say(z,a+7,56,'SHAGOHOD',gold,1,.5)
 road_dust(d,x,y,t,'#a06b69')
 road_bike(z,x,y,t)
 for j in range(3):
  q=u-16/3-j*2
  tx=a+38-12*j
  ty=heavy_y-31-12*j
  if 0<=q<.46:
   f=q/.46
   oy=y-round(35*road_scale(y))
   px=round(x-36+(tx-x+36)*f)
   py=round(oy+(ty-oy)*f)
   for i in range(4):circ(d,px+i*4,py,3-i,'#fa692e' if i<3 else gold)
   fill(d,px-6,py-1,9,3,milk)
  boom(z,tx,ty,(q-.46)/.93,.88+j*.2)
  if .67<q<3.6 and u<10.3:
   for i in range(7):
    f=(q*1.76+i/7)%1
    circ(d,tx-round(58*f),ty-round(5+19*f),round(2+3*sin(f*pi)),'#61414e' if i%3 else '#8a5453')
 for i in range(12):
  boom(z,a+44-8*i,heavy_y-26-14*(i%4),(u-9.91-i*.092)/1.23,1.47)



def encounter(z,k,s,t):
 d=pen(z)
 kind,pose=actor(k,s)
 if k==2:
  f=ease((s-7.33)/1.56)
  x=round(90+16*ease(s/3.3)-57*f);a=round(370-149*ease(s/4.8)-94*ease((s-6.4)/.93))
  place(z,a,151,'boss','walk' if s<4.5 or 6.4<s<6.91 else 'reach' if 6.91<=s<=7.8 else 'idle',t,-1)
  if s<3.3:stride(z,x,151,kind,track('forest',t-starts[1]))
  elif s<7.33:place(z,x,151,kind,pose,t)
  else:
   body(z,x,151+round(90*f-35*sin(pi*f)),kind,pose,t,130*f)
  if 4.8<s<6.45:say(z,a,95,'THE BOSS',milk,1,.5)
 if k==6:chase(z,t,s)
 if k==7:
  # One connected exchange: block, reversal, fall, then silence.
  f=ease((s-3.7)/1.4)
  a=round(353-142*ease(s/3.7)-53*f+20*ease((s-7.04)/.86))
  x=round(83+34*ease(s/3.33)+21*f-14*ease((s-5.33)/.52)+16*ease((s-5.85)/.36)-19*ease((s-7.15)/1.15)+16*ease((s-8.35)/1.7))
  if s<7.06:
   mode='walk' if s<3 else 'guard' if s<4.79 else 'strike' if s<5.7 else 'parry' if s<6.32 else 'stun'
   place(z,a,151,'boss',mode,t,-1)
  elif s<8:
   r=ease((s-7.06)/.84)
   body(z,a,151+round(8*r-28*sin(pi*r)),'boss','stun',t if r<1 else 0,-90*r)
  else:fallen(z,s-8)
  if pose=='walk':stride(z,x,151,kind,x-121,'walk')
  elif s>=10.05:place(z,x,151,kind,pose,0)
  else:place(z,x,151,kind,pose,t)
  impact(z,148,119,s-5.16);impact(z,151,125,s-6.16,gold);impact(z,181,146,s-7.88)
  if 2.2<s<4.73:say(z,a,92,'THE BOSS',milk,1,.5)
  if s>8:
   birds(z,round(348-(s-8)*46),87,7,s)
   for i in range(40):
    q=(s-7.84)*.72
    if q<1:fill(d,178+round(75*q*cos(i*2.3)),148-round((12+i%9*4)*sin(q*pi)),3,2,milk)

# Horizontal tracking. Each stretch has a single floor coordinate and
# two tile origins. The actor is drawn only once, above both pieces.
RATES=(.13,.29,.60,1,1.58)
def distance_at(t,start,end,d,v0,v1):
 u=limit((t-start)/(end-start))
 return d*ease(u)+(end-start)*u*(1-u)*((1-u)*v0-u*v1)

@lru_cache(None)
def distant(k):
 # Recolour a common cloud and mountain sheet without touching terrain RNG.
 src=np.array(layers(1)[1][0])
 for j in (2,3):
  mask=(src[:,:,:3]==ImageColor.getrgb(pal[1][j])).all(axis=2)
  src[mask,:3]=ImageColor.getrgb(pal[k][j])
 cloud=(src[:,:,3]>0)&(np.arange(H)[:,None]<78)
 for y in range(78):
  src[y,cloud[y],:3]=col(pal[k][0],pal[k][1],.55+y/240)
 return Image.fromarray(src)

def skyline(k,t):
 # Same mountain profile on both sides of each biome boundary.
 z=layers(k)[0].copy()
 strip(z,distant(k),6*t)
 return z

def tiles(z,k,j,cam,left=0,right=W,dy=0):
 left=max(0,round(left));right=min(W,round(right))
 if left>=right:return
 p=layers(k)[1][j]
 u=(round(cam*RATES[j])+left)%L
 n=min(right-left,L-u)
 paste(z,p.crop((u,0,u+n,H)),left,dy)
 if n<right-left:paste(z,p.crop((0,0,right-left-n,H)),left+n,dy)

def milestone(z,x,a,b):
 # Bridge abutment, river landing or the last fence of the base.
 d=pen(z);r=random.Random(32)
 if (a,b)==(1,2):
  trunk(d,r,x-13,151,9,163,'#122e33','#28594d','#4e9072')
  for j in range(3):bush(d,r,x-20-j*10,8+12*j,15,9,'#122e33','#28594d','#4e9072')
  for i in range(7):
   fill(d,x-34+i*5,153+i*4,37-i*4,5,'#263b3b')
   fill(d,x-32+i*5,153+i*4,32-i*4,1,'#506256')
  fill(d,x-4,81,9,84,ink);fill(d,x-2,82,4,79,'#976340')
  for h in (84,90,112,148):fill(d,x-6,h,13,3,'#d99d62')
  seg(d,x,89,x+12,100,'#815941',2)
  fern(d,r,x-14,159,.9,'#122e33','#6b9041')
 elif a==5 and b==4:river_landing(z,x)
 elif a==5 or b==5:
  trunk(d,r,x+(16 if b==5 else -16),148,8,163,'#101c34','#1a3041','#244953')
  for i in range(4):bush(d,r,x,4+3*i,23,10,'#101c34','#1a3041','#244953')
  for i in (-22,-11,1,12):
   h=9+r.randint(0,17)
   fill(d,x+i,151-h,5,h+8,ink);fill(d,x+i+1,151-h,2,h,'#5a5150')
  for i in range(4):
   fill(d,x-20+i*9,148+i%2,11,6,ink);fill(d,x-19+i*9,148+i%2,8,2,'#82705f')
  fern(d,r,x,157,.85,ink,'#396964')
 elif a in (4,6):
  tower(d,x,151,83,'#342737','#754650')
  for i in range(3):fill(d,x-10+8*i,59,4,3,gold)
  fill(d,x-4,113,9,39,ink)
  for i in range(5):seg(d,x-4,119+7*i,x+4,115+7*i,gold,2)
  if b==7:
   for i in range(44):flower(d,r,x+r.randint(-32,40),r.randint(150,165),7)
 else:
  trunk(d,r,x,151,10,164,'#242538','#424653','#635263')
  for i in range(5):bush(d,r,x,8+i*6,26,8,'#242538','#424653','#766552')
  for i in range(37):flower(d,r,x+r.randint(-33,22),r.randint(150,168),8)

def landscape(t,a,b,ca,cb,x,f,night=0):
 # Only the skylight changes colour. Ground, actors and scenery are opaque.
 z=Image.blend(skyline(a,t),skyline(b,t),f)
 for j in (1,2,3):
  edge=x
  if j==1:edge=round(150+(x-150)*.88)
  if j==2:edge=x+(9 if a==1 else 0)
  tiles(z,a,j,ca,0,edge)
  tiles(z,b,j,cb,edge,W)
 if night:z=fog(z,'#122446',.48*night)
 milestone(z,x,a,b)
 return z

def near(z,a,b,ca,cb,x):
 edge=round((x-120)*1.58+120)
 tiles(z,a,4,ca,0,edge)
 tiles(z,b,4,cb,edge,W)

BRIDGE_APPROACH=15.35
RUN_TO_BRIDGE=starts[1]+BYPASS['forest'][3]+.32
def footbridge(t):
 end=starts[2]+3.3
 s=t-starts[1]
 ca=track('forest',s)
 # The first post is fixed to an actual 104-pixel bridge span.
 cb=PACE*3.3+ca-track('forest',end-starts[1])
 x=104-round(cb)
 z=landscape(t,1,2,ca,cb,x,ease((365-x)/425))
 if x>7:
  road=z.copy()
  ridge(road,'forest',ca)
  pose=stealth_pose('forest',s) if t<RUN_TO_BRIDGE else None
  bypass(road,'forest',s,t,ca,'early',pose)
  z.paste(road.crop((0,0,min(W,x-7),H)),(0,0))
 if t>=starts[2]:encounter(z,2,t-starts[2],t)
 elif t>=RUN_TO_BRIDGE:stride(z,90,151,'early',ca)
 dip=round(12*ease((s-BYPASS['forest'][0]+.65)/1.6)*ease((BYPASS['forest'][3]+.71-s)/1.6))
 edge=min(x-5,round((x-120)*1.58+120))
 tiles(z,1,4,ca,0,edge,dy=dip)
 tiles(z,2,4,cb,edge,W)
 weather(z,1 if x>90 else 2,s if x>90 else t-starts[2],ca if x>90 else cb)
 return z


def banks(t,empty=False):
 start,end=82.63,90.91
 # Slow the pan on contact with the water, rather than at takeoff.
 def distance(at):
  q=max(0,at-87.03)
  return PACE*(at-start)-(PACE-WADE)*(q*q/1.2 if q<.6 else q-.3)
 d=distance(t);length=distance(end)
 a,b=4,5
 ca=track('prison',6.6)+d
 cb=WADE*(end-starts[5])+d-length
 x=340-round(d)
 f=ease(d/length)
 z=landscape(t,a,b,ca,cb,x,f)
 u=t-starts[5];p=pen(z)
 cam=cb
 cx=round((154-66*ease((t-82.63)/3.75))*(1-f)+(88+4*sin(.43*u))*f)
 # Plant, jump, enter the water, dip below the wake and recover.
 leap=limit((t-86.52)/.95)
 arc=limit((leap-.1)/.74)
 cx+=round(9*sin(pi*leap))
 cy=151+round(13*arc-18*4*arc*(1-arc)-4*ease((leap-.84)/.16))
 pose='run' if t<86.52 else 'plunge' if leap<1 else 'wade'
 if not empty:
  river(z,u,t,cam,(cx,cy,'wounded',pose,leap if pose=='plunge' else t),x+6,W)
  h=t-87.19
  if 0<h<.9:
   origin=round(96-32*h)
   for i in range(26):
    v=limit((h-i%5*.025)/(.39+.07*(i%4)))
    if 0<v<1:
     dx=(1 if i%2 else -1)*(5+(9+i%7*5)*v)
     px=origin+round(dx);py=145-round((7+4*(i%5))*4*v*(1-v))
     seg(p,px,py,px-round(dx*.08),py+round(6*(1-v)),ice if i%3 else milk,1+i%2)
   for i in range(2):
    r=round((h+.09*i)*40)
    p.arc((origin-r,142,origin+r,149),4,174,col(ice,'#225067',h/.9))
 near(z,a,b,ca,cb,x)
 weather(z,5,u,cb)
 return z

# Return to the base. World distances stop when the player hides.
BOX_LIFT=0
BOX_ON=.70
BOX_STOP=3.65
BOX_OUT=6.43
BOX_FREE=7.06
DRY=starts[5]+22
BANK_IN=99.3

@lru_cache(None)
def carton():
 # Dark fold lines, reinforced seam, hand opening, handling marks and label.
 z=blank(42,32);d=pen(z)
 d.polygon([(0,4),(7,0),(40,0),(41,28),(35,31),(0,31)],ink)
 fill(d,1,5,34,25,'#bd7940')
 fill(d,2,6,32,21,'#cd8b4a')
 d.polygon([(2,4),(8,1),(39,1),(34,4)],'#f6c37a')
 d.polygon([(36,5),(40,2),(40,27),(36,29)],'#87512d')
 fill(d,1,5,34,1,'#734329')
 fill(d,16,5,5,25,'#ddad64');fill(d,16,6,1,23,'#efc67f')
 d.polygon([(16,4),(21,1),(25,1),(20,4)],'#ffe1a3')
 for x in (4,27):
  fill(d,x,9,5,1,'#efa654')
  fill(d,x,26,5,1,'#965a32')
 fill(d,12,10,13,4,'#e7af67');fill(d,12,9,13,4,'#744021')
 fill(d,13,10,11,3,'#37252a')
 for x in (6,11):
  seg(d,x,23,x,17,'#603726',2)
  d.polygon([(x-2,19),(x,16),(x+2,19)],'#603726')
 fill(d,4,24,10,1,'#603726')
 fill(d,23,18,10,7,'#ffe1a2')
 for i in (0,2,3,5,7):fill(d,24+i,21,1,3,'#624438')
 fill(d,24,19,5,1,'#986635')
 fill(d,1,29,34,1,'#814829')
 return z

def box_prop(z,x,y,angle=0):
 spr=carton()
 if angle:spr=spr.rotate(angle,resample=0,expand=True)
 paste(z,spr,x-spr.width//2,y-15-spr.height//2)
 
def box_scene(z,u,cam,t):
 d=pen(z)
 # The box is first a fixed prop, then carried, then left on the road.
 if u<BOX_ON:
  # Tip the carton towards the crouching sprite, then slide underneath.
  f=limit(u/BOX_ON)
  entering=blank(W,H)
  tuck=ease((f-.12)/.64)
  place(entering,90,151+round(6*tuck),'wounded','duck' if f<.17 else 'kneel',t)
  paste(z,entering.crop((0,0,W,152)),0,0)
  bx=115-round(25*ease((f-.06)/.82))
  by=151-round(18*sin(pi*f)+5*ease((f-.62)/.38))
  box_prop(z,bx,by,round(-21*sin(pi*f)))
 elif u<BOX_OUT:
  if u<BOX_STOP:
   beat=(cam-track('return',BOX_ON))*pi/10
   for phase in (0,pi):
    x=round(90+6*cos(beat+phase))
    y=149-round(2*max(0,sin(beat+phase)))
    fill(d,x-3,y-4,6,6,'#465343')
    fill(d,x-3,y,8,3,ink);fill(d,x,y,4,1,'#626669')
   lift=round(4+abs(sin(beat))*2)
   box_prop(z,90,151-lift,round(2*cos(beat)))
  else:
   settle=limit((u-BOX_STOP)/.16)
   box_prop(z,90,151-round(5*(1-settle)))
 else:
  f=limit((u-BOX_OUT)/.79)
  bx=round(90-31*ease((f-.12)/.70)+track('return',BOX_FREE)-cam)
  by=151-round(39*sin(pi*f))
  if u<BOX_FREE:
   emerging=blank(W,H)
   place(emerging,90,151+round(6*(1-ease(f/.18))),'patch','kneel' if f<.3 else 'parry' if f<.56 else 'duck',t)
   paste(z,emerging.crop((0,0,W,152)),0,0)
  else:stride(z,90,151,'patch',cam)
  if bx>-32:box_prop(z,bx,by,round(22*sin(pi*f)))
 # One guard passes on the near side of the road. His pause finishes
 # before he crosses in front of the still box.
 walk=60*(5.10-u)-60*limit((4.38-u)/.38)*.38
 gx=round(90+track('return',BOX_STOP)-cam+walk+36*max(0,4-u)-16*max(0,u-5.10))
 if -38<gx<W+36:
  pause=4<=u<4.38
  d.ellipse((gx-12,155,gx+12,158),'#241f29')
  place(z,gx,156,'guard','idle' if pause else 'run' if u<3.66 else 'walk',t,-1)
  if 3.96<u<4.48:say(z,gx,96,'?',gold,2,.5)

def old_box(z,cam):
 bx=round(59+track('return',BOX_FREE)-cam)
 if bx>-32:box_prop(z,bx,151)



def river_landing(z,x):
 # Step the wet ground up from the river bed to the concrete road.
 d=pen(z);r=random.Random(63)
 if x<-16 or x>W+96:return
 trunk(d,r,x-5,147,8,160,'#101c34','#1a3041','#244953')
 for i in range(5):bush(d,r,x,4+3*i,23,10,'#101c34','#1a3041','#244953')
 for j in range(5):
  px=x-36+j*9
  h=r.randrange(8,22)
  seg(d,px,154,px-3,154-h,'#132839',3)
  seg(d,px+1,152,px-1,155-h,'#4c6256')
 for i in range(0,96,2):
  px=x-94+i
  y=151+round(17*(1-ease(i/86)))
  fill(d,px,y,2,32,'#152536')
  fill(d,px,y,2,7,'#31414a')
  fill(d,px,y,2,2,r.choice(('#79725b','#616650','#4b605c')))
  if i%8==2:fill(d,px-3,y+5,6,2,'#1b2936')
  if i%10==0:fill(d,px-5,y+8,8,1,'#35535b')
 for i in range(19):
  px=x-93+5*i
  y=153+round(17*(1-ease(i/17)))+r.randint(-4,4)
  w=r.randint(4,10)
  fill(d,px,y,w,3,'#182934');fill(d,px+1,y,w-2,1,'#667367')
 for i in range(4):
  px=x-23+i*7
  fill(d,px,154-i,8,18,'#272338')
  fill(d,px,154-i,8,3,'#655651')
  fill(d,px,154-i,7,1,'#b0986d')
 fern(d,r,x-15,151,1.1,'#102234','#355453')

def return_bank(t):
 # Accelerate gradually out of the current and reach road speed on land.
 u=t-DRY
 if u<0:
  ramp=DRY-103.7
  cb=WADE*u+(PACE-WADE)*.5*(max(0,u+ramp)**2/ramp-ramp)
 else:cb=track('return',u)
 ca=WADE*(DRY-starts[5])+(PACE-WADE)*.5*(DRY-103.7)+cb
 x=44-round(cb)
 tint=ease((395-x)/440)
 z=landscape(t,5,4,ca,cb,x,tint,tint)
 if u<0:
  cx=round(88+4*sin(.43*(t-starts[5]))+(2-4*sin(.43*(t-starts[5])))*tint)
  rise=ease((cx-x+73)/92)
  cy=160-round(9*rise)
  kind='wounded'
  pose='wade' if u<-.25 else 'duck'
  river(z,t-starts[5],t,ca,(cx,cy,kind,pose),0,x-25,landing=x)
  if .05<rise<.94:
   d=pen(z)
   for i in range(8):
    a=(t*2.4+i*.27)%1
    fill(d,cx-round(a*16),cy-round(8*sin(pi*a)),2,1,'#8fc5b9')
  bx=round(115+track('return',BOX_LIFT)-cb)
  if bx<W+25:box_prop(z,bx,151)
 else:
  patrol(z,'return',u,cb,t)
  box_scene(z,u,cb,t)
 near(z,5,4,ca,cb,x)
 if tint<1:
  mist=z.copy()
  weather(mist,5,t-starts[5],ca)
  z=Image.blend(z,mist,1-tint)
 if tint>0:
  air=z.copy()
  weather(air,4,t-starts[5],cb)
  z=Image.blend(z,air,tint)
 return z



def pickup(t):
 # Keep the base and the escape road on one continuous camera path.
 start,end=116.13,124.25
 origin=track('return',start-DRY)
 v=track('return',starts[6]-DRY)-origin
 s=t-starts[6]
 d=track('return',min(t,starts[6])-DRY)-origin+133*max(0,s)
 length=v+133*(end-starts[6])
 ca=origin+d
 cb=133*(end-starts[6])+d-length
 x=353-round(d);f=ease(d/length)
 z=landscape(t,4,6,ca,cb,x,f,1-f)
 s=t-starts[6];u=t-DRY
 patrol(z,'return',u,ca,t)
 old_box(z,ca)

 if s>=0:
  encounter(z,6,s,t)
 else:
  # EVA clears Snake's lane in the air. As she brakes, the tracking
  # camera catches up with the sidecar and the two speeds converge.
  launch=119.54
  touch=120.80
  f=limit((t-launch)/(touch-launch))
  slow=limit((t-touch)/(starts[6]-touch))
  bx=round(147-202*(1-f)**1.85-49*ease(slow))
  q=limit((s+.63)/.63)
  if launch<=t<touch:
   arc=1-((f-.42)/.58)**2
   lift=round(59*arc)
   spr=blank(160,112)
   bike(spr,80,80,t,False,turn=t*14,air=True)
   angle=round(18-30*ease(f/.86)+12*ease((f-.86)/.14))
   spr=spr.rotate(angle,center=(80,80),resample=0)
   p=pen(z)
   for j in range(3):
    a=bx-44-j*5-round(7*sin(t*32+j))
    fill(p,a,129-lift+j*6,11+j*6,1,'#dfac79')
   paste(z,spr,bx-80,71-lift)
  elif t>=touch:
   p=pen(z)
   for j in range(8):
    h=(t-touch)*1.9-j*.06
    if 0<h<1:
     circ(p,bx-22-round(55*h),148-round((6+j%3*5)*h),round(4*sin(pi*h)),'#bb805c' if j%2 else '#956052')
   bounce=round(4*sin(pi*limit((t-touch)/.23)))
   bike(z,bx,151-bounce,t,q>.96,turn=t*14)
  if q<.1:
   mode=stealth_pose('return',u)
   if mode in ('run','sneak'):stride(z,90,151,'patch',ca,mode)
   else:place(z,90,151,'patch',mode,t)
   fire=u-PATROLS['return'][0][0]
   if 0<=fire<.115:
    p=pen(z)
    p.polygon([(106,124),(115,119),(113,123),(121,124),(111,126),(115,130)],gold)
    fill(p,106,123,9,3,milk)
    fill(p,127+round(300*fire),124,13,1,'#ffe6a8')
  elif q<=.96:
   cx=round(90+(bx-TUB-90)*ease(q))
   cy=151-round(SEAT*q+12*sin(q*pi))
   if q<.72:place(z,cx,cy,'patch','fall',t)
   else:place(z,cx,cy,'rider','ak',t,-1)

 near(z,4,6,ca,cb,x)
 weather(z,6,s,cb)
 return z

def meadow(t):
 start,end=MEADOW_IN,MEADOW_OUT
 slow=starts[7]-.215
 length=133*(slow-start)+PACE*(end-slow)
 d=133*(min(t,slow)-start)+PACE*max(0,t-slow)
 ca=133*(start-starts[6])+d
 cb=PACE*(end-starts[7])+d-length
 x=356-round(d);f=ease(d/length)
 z=landscape(t,6,7,ca,cb,x,f)
 s=t-starts[7];u=t-starts[6]
 q=limit((s+1.02)/.81)
 bx=round(218+8*sin(u*1.7)-72*ease((s+2.5)/1.72)+256*ease((s+.83)/1.58))
 if bx<385:bike(z,bx,151,t,q<=0)
 if q>0:
  launch_x=round(218+8*sin((starts[7]-1.02-starts[6])*1.7)-72*ease(1.48/1.72))-TUB
  cx=round(launch_x+(83-launch_x)*ease(q)+34*ease(s/3.33))
  cy=151-round(SEAT*(1-q)+12*sin(pi*q))
  place(z,cx,cy,'patch','fall' if q<1 else 'run',t,-1 if q<.24 else 1)
 if s>0:
  a=round(353-142*ease(s/3.7))
  place(z,a,151,'boss','walk',t,-1)
 near(z,6,7,ca,cb,x)
 weather(z,7,s,cb)
 return z

@lru_cache(None)
def crown(night=False):
 p=blank(W,53);r=random.Random(77);d=pen(p)
 colors=('#0e192d','#122a40','#22506a') if night else ('#122e33','#28594d','#4e9072')
 for i in range(0,344,15):
  bush(d,r,i,32+round(6*sin(i*.07)),18,9,*colors)
 return p

def treetops(t):
 f=ease((t-3.02)/1.59)
 cam=approach_track(0)
 z=Image.blend(layers(0)[0],layers(1)[0],f)
 tiles(z,0,0,t*56,dy=-round(37*ease((t-2.1)/1.95)+75*f))
 tiles(z,0,1,t*56,dy=round(68*f))
 strip(z,distant(1),6*t,round(183*(1-f)))
 birds(z,round(370-t*34),78-round(116*f),5,t)
 for j in (1,2,3):
  y=round((218+23*j)*(1-f))
  tiles(z,1,j,cam,dy=y)
  if j<3:paste(z,crown(),0,y-32-round(24*f**6))
 aircraft(z,round(-78+t*84),round(80-t*5-24*ease((t-2.12)/1.5)-109*f),t)
 descent(z,t)
 tiles(z,1,4,cam,dy=round(360*(1-f)))
 weather(z,0 if f<.58 else 1,t if f<.58 else t-starts[1],t*56 if f<.58 else cam)
 return z

# Shared cue times for the ruins, crossing and fixed-scale ladder.
HIT=44.16
MARSH=48.08
RUNG=57.90
CREST=64.77
DECK=65.61

def ravine(t):
 s=t-starts[2]
 drop=ease((s-7.76)/1.96)
 cam=PACE*3.3
 z=Image.blend(skyline(2,t),skyline(3,t),drop)
 ruins=RUIN_PHASE-MARSH_ORIGIN
 tiles(z,2,1,cam,dy=-round(188*drop))
 for j in (1,2):
  y=round((218+j*28)*(1-drop))
  tiles(z,3,j,ruins,dy=y)
  paste(z,crown(True),0,y-32-round(24*drop**6))
 dy=round(245*(1-drop))
 deck=dy-245
 p=pen(z)
 for i in range(4):
  x=round(312+i*104-cam)
  for w,c in ((12,'#1a2031'),(6,'#474052'),(1,'#85605c')):
   seg(p,x,159+deck,x,236+deck,c,w)
   seg(p,x,228+deck,x+104,161+deck,c,w)
   seg(p,x,228+deck,x-104,161+deck,c,w)
 tiles(z,2,3,cam,dy=deck)
 place(z,127,151+deck,'boss','reach' if s<7.8 else 'idle',t,-1)
 tiles(z,3,3,ruins,dy=dy)
 scout(z,t,0,dy)
 f=ease((s-7.33)/1.56)
 x=round(106-57*f+14*ease((s-8.75)/1.05))
 y=151+deck+round(90*f-35*sin(pi*f)+155*limit((s-8.55)/1.19)**2)
 if s<9.74:
  body(z,x,y,'early','fall',t,130*f+round(230*ease((s-8.73)/1.01)))
 else:
  place(z,63,151,'early','duck',t)
  q=(s-9.74)/.55
  for j in range(19):
   u=round(63+(1 if j%2 else -1)*(9+(j+12)*q))
   v=round(151-(6+j%4*4)*sin(pi*limit(q)))
   fill(p,u,v,3,1,'#89bac3' if j%2 else '#457687')
 tiles(z,3,4,ruins,dy=round(305*(1-drop)))
 if drop>.65:weather(z,3,t-MARSH,-MARSH_ORIGIN)
 return z

# Movement along the bank is independent of all three performance cues.
# Only camera framing moves Snake slightly within the screen.
LAND_RUN=37.64
PARK=452
CONTACT=552
MOUNT=43.32
def bank_walk(t):
 distance=PACE*(t-LAND_RUN)
 x=round(63+18*ease((t-LAND_RUN)/2.4)+39*ease((t-LAND_RUN)/2.15)*(1-ease((t-40.25)/2.25))-19*ease((t-40.3)/2.5)+25*ease((t-44.7)/2.1))
 return distance+63-x,x

MARSH_ORIGIN=bank_walk(MARSH)[0]
# The centre of the Rassvet masonry visible in v10 is at camera 510.
RUIN_PHASE=510-bank_walk(42.65)[0]+MARSH_ORIGIN

SCOUT=39.33
def scout(z,t,cam,dy=0):
 # Follow the patrol down into the same rain-soaked lane seen at Rassvet.
 q=t-SCOUT
 if q>2.48:return
 pivot=63+PACE*(SCOUT-LAND_RUN)+16
 f=limit((q-.10)/.61)
 dx=-18*min(0,max(q,LAND_RUN-SCOUT))
 gx=round(pivot-cam+dx+6*ease(q/.13)-19*ease(f))
 gy=151+dy+round(7*f-39*sin(pi*f)-4*sin(pi*limit((q-.71)/.21)))
 if q<0:
  place(z,gx,gy,'guard','idle' if t<LAND_RUN else 'walk',t,-1)
  if -.37<q<-.05:say(z,gx,96,'!',gold,1,.5)
 else:
  spr=ImageOps.mirror(person('guard','stun' if f<.04 else 'down',0,0))
  paste(z,spr.rotate(round(94*ease(f)),center=(43,37),resample=0),gx-43,gy-53)
  # Keep the dropped prop separate from the tumbling sprite.
  lost=limit((q-.07)/.44)
  if q>=.07:paste(z,guard_ak,round(pivot-cam-9+12*lost),round(126+19*lost**2-5*sin(pi*lost)))
  impact(z,gx-7,124,q)
  impact(z,gx-6,149,q-.71,gold)
  if .71<q<1.1:
   d=pen(z)
   v=(q-.71)/.39
   for i in range(10):
    x=gx+round((1 if i%2 else -1)*(7+i*2+v*12))
    fill(d,x,148-round((4+i%3*3)*sin(v*pi)),2,1,'#76a6ad')


def viaduct(z,cam):
 # A second lane follows the far bank; the near side remains open for Snake.
 d=pen(z)
 origin=round(556-cam)
 for i in range(0,177,2):
  x=origin+i
  if x<-3 or x>W:continue
  y=round(151-45*ease(i/166))
  if i%32==6:
   base=round(159-32*ease(i/122))
   fill(d,x-3,y+3,7,base-y-3,'#112035')
   fill(d,x-2,y+4,2,base-y-5,'#38475a')
   seg(d,x,y+12,x+8,y+4,'#112035',3)
   fill(d,x-5,base-2,11,2,'#12283c')
   if i>=70:
    fill(d,x-7,base,15,1,'#578396')
    fill(d,x-3,base+2,9,1,'#325b71')
  fill(d,x,y,2,7,'#0c1629')
  fill(d,x,y+1,2,3,'#304259' if i%14 else '#223040')
  fill(d,x,y,2,1,'#578182' if i%10 else '#4c6855')
  if i%14==4:fill(d,x,y-1,3,2,'#375b58')

def roadside(t):
 cam,cx=bank_walk(t)
 water_cam=cam-MARSH_ORIGIN
 ruins=water_cam+RUIN_PHASE
 bank=round(-11-water_cam)
 if bank<W+34:
  z=swamp(t,t-MARSH,True,water_cam)
 else:
  z=skyline(3,t)
  for j in (1,2,3):tiles(z,3,j,ruins)
 p=pen(z)
 scout(z,t,cam)
 viaduct(z,cam)
 # Ocelot walks into view and completes the original 48-frame spin.
 q=t-HIT
 ox=round(CONTACT-cam+24*(1-ease((t-40.85)/1.09)))
 if q<0:
  if t<42:place(z,ox,151,'ocelot','walk',t,-1)
  else:place(z,ox,151,'ocelot','flourish',t-42,-1)
  if 42.12<t<43.94:say(z,ox,93,'OCELOT',gold,1,.5)
 else:
  flight=limit(q/.73)
  dx=round(32*flight-16*flight*flight)
  dy=round(-33*4*flight*(1-flight)+13*flight-4*sin(pi*limit((q-.73)/.26)))
  sprite=ImageOps.mirror(person('ocelot','stun',0,0))
  sprite=sprite.rotate(-90*ease(q/.66),center=(43,37),resample=0)
  paste(z,sprite,ox+dx-43,151+dy-53)
 # EVA crosses in front of the parked machine, mounts and accelerates.
 run=limit((t-MOUNT)/(HIT-MOUNT))
 gap=CONTACT-PARK-31
 advance=gap*run**2+max(q,0)*2*gap/(HIT-MOUNT)+175*max(0,q-.11)**2
 bx=round(PARK+advance-cam)
 if -50<bx<W+40:
  if run and advance<108:
   for j in range(6):
    a=(t*3+.17*j)%1
    circ(p,bx-26-round(a*23),148-round(a*7),1+round(a),'#705b48')
  rise=ease((PARK+advance-556)/166)
  if rise:
   # Rotate around the midpoint of the two wheel contacts.
   strip_bike=blank(160,112)
   bike(strip_bike,80,80,t,False,solo=True,turn=advance/WHEEL)
   angle=round(19*sin(pi*limit((PARK+advance-556)/166)))
   flight=limit((PARK+advance-733)/118)
   angle+=round(9*sin(pi*flight))
   if angle:strip_bike=strip_bike.rotate(angle,center=(80,80),resample=0)
   paste(z,strip_bike,bx-80,71-round(45*rise+17*flight)+round(2*sin(rise*pi)))
  else:bike(z,bx,151,t,False,solo=True,mounted=t>=MOUNT,turn=advance/WHEEL)
 if t<MOUNT:
  mount=ease((t-42.49)/.83)
  ex=round(407-13*ease((t-39.42)/1.32)+53*mount-cam)
  pose='ride' if mount>.68 else 'walk' if t<40.74 or mount else 'idle'
  place(z,ex,151-round(SEAT*mount+7*sin(pi*mount)),'eva',pose,t,-1 if t<42.27 else 1)
  if 39.94<t<42.48:say(z,ex,94,'EVA',gold,1,.5)
 impact(z,ox-3,136,q,gold)
 # One continuous stride all the way through the collision.
 if t<46.03:
  grapple=t-SCOUT
  if -.12<=grapple<.66:
   mode='clasp' if grapple<.13 else 'parry' if grapple<.33 else 'throw' if grapple<.51 else 'duck'
   place(z,cx,151,'snake',mode,t)
  else:stride(z,cx,151,'early' if t<38.125 else 'snake',PACE*(t-LAND_RUN))
  if t>45.63:
   v=ease((t-45.63)/.4)
   paste(z,croc,cx+round(12-19*v),round(122-14*v-9*sin(pi*v)))
 else:
  deep=ease((cx-bank+2)/82)
  cy=round(151+17*deep)
  swimmer=blank(W,H)
  if deep<.63:
   stride(swimmer,cx,cy,'snake',cam+cx,'wade')
   paste(swimmer,croc,cx-4,cy-44)
  else:place(swimmer,cx,cy,'snake','drag',t)
  if cx>bank:
   line=round(152-20*deep)
   paste(z,swimmer.crop((0,0,W,line)),0,0)
   for j in range(3):
    w=round(4+(8+14*deep)*((t*1.8+j/3)%1))
    p.arc((cx-w,line-2,cx+w,line+3),0,185,ice)
   for i in range(7):
    u=(t*3+i*.17)%1
    x=cx+round((-1)**i*(5+14*u))
    fill(p,x,line-round(10*sin(pi*u)*sin(pi*deep)),2,1,'#a1d3c4')
  else:paste(z,swimmer,0,0)
 fg=round(1.58*bank-42)
 tiles(z,3,4,ruins,0,fg)
 weather(z,3,t-MARSH,water_cam)
 gate(z,t,round(LOCK_EDGE-water_cam))
 return z

def rails(z,cx,offset,top,bottom):
 d=pen(z)
 for y in range(top+(offset-top)%11,bottom,11):
  seg(d,cx-4,y+1,cx+4,y-1,'#141819',4)
  seg(d,cx-4,y,cx+4,y-2,'#8d8761',2)
  seg(d,cx-3,y,cx+4,y-2,'#d8cf8a')
 for x,edge,mid in [(cx-4,'#948e5d','#555646'),(cx+4,'#e6d786','#8a8956')]:
  fill(d,x-2,top,5,bottom-top,'#101414');fill(d,x-1,top,3,bottom-top,mid)
  fill(d,x-1,top,1,bottom-top,edge)
  for y in range(top+(offset-top)%44,bottom,44):
   fill(d,x-2,y,5,4,'#2e3028');fill(d,x-2,y,5,1,edge);fill(d,x,y+1,1,1,'#b8b498')

@lru_cache(None)
def hall_tile():
 z=Image.new('RGB',(256,H),'#171b28');d=pen(z)
 for j in range(12):
  for i in range(-1,9):
   x=i*32+16*(j%2);y=j*13
   fill(d,x,y,31,12,'#313343' if (j+i)%5 else '#3c3a46')
   fill(d,x,y,31,1,'#494951')
 for i in (0,128):
  fill(d,i+9,86,111,65,'#563239')
  fill(d,i+9,88,111,3,'#995144')
  for j in range(4):fill(d,i+17+j*26,101,25,48,'#432a32')
 for y in [7,23,32]:
  fill(d,0,y,256,8,ink);fill(d,0,y+1,256,4,'#696158')
  fill(d,0,y+1,256,1,'#ab9280')
 for x in [0,119,244]:
  fill(d,x,0,12,155,ink);fill(d,x+1,0,7,155,'#45404a');fill(d,x+1,0,2,155,'#70616a')
  for y in [26,48,117,141]:fill(d,x-1,y,14,5,'#23212b');fill(d,x-1,y,14,1,'#836357')
 fill(d,28,59,77,92,ink)
 fill(d,31,61,71,90,'#68636a')
 for x in (34,66):
  fill(d,x,64,31,87,'#262b37');fill(d,x+2,66,28,82,'#4c4d59')
  for y in range(69,90,4):fill(d,x+5,y,21,2,'#242837')
  fill(d,x+5,113,23,30,'#343844')
 fill(d,60,100,11,3,'#e7ba6e')
 fill(d,149,66,79,46,ink);fill(d,152,69,73,40,'#753338')
 for j in range(4):
  for i in range(6):fill(d,154+i*12,71+j*9,10,7,'#a14436' if (i+j)%3 else '#c3633c')
 for i in range(6):fill(d,155+i*13,67,3,44,ink)
 for y in [78,93,106]:fill(d,151,y,74,3,ink)
 for x in [65,188]:
  fill(d,x-21,42,42,10,ink);fill(d,x-16,48,32,4,'#f3ce8d')
  fill(d,x-14,49,28,2,milk)
  pen(z,'RGBA').polygon([(x-16,52),(x+16,52),(x+58,153),(x-58,153)],(255,207,131,32))
 fill(d,0,152,256,28,'#252332')
 fill(d,0,152,256,5,'#716069');fill(d,0,152,256,1,'#d7b083')
 for i in range(8):
  fill(d,i*32,160,31,15,'#46353d')
  for j in range(5):fill(d,i*32+4+j*5,163,3,8,'#242330')
 return z

def corridor(cam):
 z=Image.new('RGB',FRAME)
 for x in range(-round(cam)%256-256,W,256):z.paste(hall_tile(),(x,0))
 return z

LOCK_EDGE=342
PUSH=54.80
OPEN=55.44
def gate_edge(t):
 # Pan after the splash settles, then follow the hand on the handle.
 if t<PUSH:
  u=limit((t-MARSH-4.81)/(PUSH-MARSH-4.81))
  return LOCK_EDGE-round((LOCK_EDGE-162)*u*u*(2.35-1.35*u))
 if t<OPEN:return 162-round(25*ease((t-PUSH)/(OPEN-PUSH)))
 return round(173*(RUNG-t)/(RUNG-OPEN))-36

@lru_cache(None)
def shingle():
 z=blank(126,49);d=pen(z);r=random.Random(156)
 for i in range(126):
  y=round(18*ease((74-i)/74))+20
  for h,c in [(0,'#162438'),(2,'#2b3d49'),(5,'#4d5653'),(9,'#343e42'),(14,'#1d2c38')]:
   fill(d,i,y+h,1,29,c)
  fill(d,i,y,1,2,r.choice(('#a59c78','#827f68','#666c60')))
  if i%4==0:
   fill(d,i,y+r.randrange(4,12),r.randrange(2,7),2,'#222c36')
   fill(d,i,y+3,3,1,'#676d60')
 for i in range(28):
  x=r.randrange(11,123)
  y=round(18*ease((74-x)/74))+r.randrange(16,24)
  w=r.randrange(3,9)
  fill(d,x,y,w+1,4,'#172634')
  fill(d,x+1,y-1,w-1,3,'#546062');fill(d,x+1,y-1,w-2,1,'#879186')
 return z

def gate(z,t,edge):
 if edge>W+142:return
 p=pen(z)
 # Speckled wet stones emerge from the surf into a dry path.
 beach=edge-126
 paste(z,shingle(),beach,131)
 for j in range(13):
  a=round(beach+14+j*4+3*sin(4*t+j))
  y=167-j+round(sin(t*5+j))
  fill(p,a-12,y,13+j%6,1,ice if j%4==0 else '#468794')
  fill(p,a-18,y+1,4,1,'#6ea9a8')
 if edge>W+16:return
 room=Image.new('RGB',FRAME)
 shaft(room,0,0)
 z.paste(room,(edge+36,0))
 rails(z,edge+216,79,0,152)
 fill(p,edge,152,W,30,'#272831')
 fill(p,edge,152,W,3,'#8b7c64')
 for j in range(36):fill(p,edge+36+10*j,158,7,3,'#50554c')
 # Cutaway wall. Closed, only the narrow edge of the door is visible.
 # The far hinge stays fixed and the near edge follows Snake's palm.
 fill(p,edge-6,0,42,89,'#424944')
 for y in (12,40,68):
  fill(p,edge-6,y,42,2,'#252d2d')
  fill(p,edge-6,y+2,42,1,'#696b59')
  for x in (4,28):fill(p,edge+x,y+6,2,2,'#252d2d')
 fill(p,edge-9,0,6,89,'#252d2d')
 fill(p,edge-8,0,2,88,'#8b8270')
 for j in range(7):fill(p,edge-10,j*13,9,2,'#161c27')
 fill(p,edge-10,82,22,8,ink);fill(p,edge-9,83,20,4,'#777665')
 fill(p,edge-8,83,18,1,'#c6b58a')
 fill(p,edge-2,89,38,63,'#404842')
 fill(p,edge+2,105,34,3,'#2a3430')
 fill(p,edge+2,108,34,1,'#737360')
 for y in (96,139):
  for x in (8,30):fill(p,edge+x,y,2,2,'#20292b')
 fill(p,edge-5,151,41,3,'#a29678');fill(p,edge-5,154,40,1,ink)
 f=ease((t-PUSH)/(OPEN-PUSH))
 fill(p,edge-5,76,13,7,ink);fill(p,edge-3,78,9,3,ice if f>.1 else gold)
 fill(p,edge,90,4,61,ink);fill(p,edge+1,91,2,58,'#998467')
 w=round(25*f)
 # Perspective foreshortens the threshold as the slab rotates away.
 top=89+round(3*(1-sqrt(max(0,1-f*f))))
 bottom=151-(top-89)
 a=edge+w
 p.polygon([(edge+1,92),(a+2,top),(a+2,bottom),(edge+1,148)],'#42514a',ink)
 if w>5:
  fill(p,edge+3,95,w-4,50,'#59675b')
  fill(p,edge+4,98,w-6,11,'#142329')
  fill(p,edge+5,100,w-8,7,'#386474')
  for j in range(1,3):
   fill(p,edge+4+round((w-6)*j/3),99,1,9,'#15232a')
  for y in (115,139):fill(p,edge+2,y,w-4,2,'#313e3a')
  fill(p,edge+2,93,2,54,'#222d2b')
 # The exposed thickness and the latch are visible from the side.
 fill(p,a-2,top,6,bottom-top+1,ink)
 fill(p,a-1,top+1,4,bottom-top-1,'#7b7965')
 fill(p,a-1,top+1,1,bottom-top-1,'#e0c388')
 for y in (95,141):fill(p,a-2,y,6,3,'#353c39')
 fill(p,a-5,122,6,5,ink);fill(p,a-4,123,5,2,gold)



def entry(t):
 s=t-MARSH
 edge=gate_edge(t)
 scroll=LOCK_EDGE-edge
 z=swamp(t,s,True,scroll)
 p=pen(z)
 gate(z,t,edge)
 x=146+round(3*ease((s-4.81)/1.8)+12*ease((t-OPEN)/(RUNG-OPEN)))
 land=ease((x-edge+147)/99)
 cy=round(178-10*ease((s-4.81)/.32)-17*land)
 if land<1:
  swimmer=blank(W,H)
  place(swimmer,x,cy,'snake','drag' if s<5.76 else 'wade',t)
  waterline=round(132+29*land)
  paste(z,swimmer.crop((0,0,W,waterline)),0,0)
  for j in range(3):
   w=round(6+(1-land)*17*((t*1.8+j/3)%1))
   p.arc((x-w,waterline-2,x+w,waterline+2),0,185,'#93d8cb')
  for j in range(7):
   u=(t*3+j*.17)%1
   fill(p,x-round(4+14*u),waterline-round(9*sin(pi*u)),2,1,'#91ccd0')
 elif PUSH-.16<=t<OPEN+.10:
  place(z,x,151,'snake','push',t)
 elif t>=RUNG-.21:
  place(z,x,151,'snake','guard',t)
  hand=x+7+round(10*ease((t-RUNG+.21)/.21))
  seg(p,x+5,127,hand,118,ink,6)
  seg(p,x+5,127,hand,118,'#73863a',4)
  circ(p,hand,118,3,ink);circ(p,hand,118,2,'#ce8d4a')
 else:stride(z,x,151,'snake',scroll+x)
 if edge>0:
  if s>=5.76:
   drift=s-5.76
   paste(z,croc,round(141-74*drift-15*ease(drift/.3)),124+round(2*sin(t*7)-9*sin(pi*limit(drift/.36))))
  a=round(180+16*ease((s-4.34)/1.3)-scroll)
  p.ellipse((a-6,128,a+5,134),'#233246','#709595')
  fill(p,a-7,132,16,2,ink);fill(p,a-9,134,21,1,ice)
  rain=z.copy();weather(rain,3,s,scroll)
  z.paste(rain.crop((0,0,edge,H)),(0,0))
 return z


def ladder(s):
 return ascent(RUNG+s)

def ascent(t):
 # Fixed 320 x 180 window. Every planted hand and boot follows the
 # same integral rung displacement as the masonry and the lamps.
 u=t-RUNG
 progress=round(352*limit(u/(CREST-RUNG)))
 step=ease((t-CREST)/(DECK-CREST))
 up=round(53*ease(u/2.35)*(1-step))
 travel=progress-up
 roof=151-352+travel
 floor=151+travel
 # Pan from the edge of the hatch to the usual tracking position.
 elapsed=max(0,t-DECK)
 cam=PACE*elapsed+103*ease(elapsed/2.66)
 cx=180-round(cam)
 z=Image.new('RGB',FRAME);shaft(z,u,travel)
 if cam:z.paste(z.copy(),(-round(cam),0))
 p=pen(z)
 if floor<H:
  fill(p,0,floor+1,W,30,'#272831')
  fill(p,0,floor+1,W,3,'#8b7c64')
  for j in range(35):fill(p,j*10,floor+7,7,3,'#50554c')
 if roof>-26:
  hall=corridor(cam)
  if roof>0:z.paste(hall.crop((0,151-roof,W,151)),(0,0))
  for a,b in ((0,cx-43),(cx+10,W)):
   a=max(0,a);b=min(b,W)
   if a>=b:continue
   z.paste(hall.crop((a,151,b,180)),(a,roof))
  for a in (cx-43,cx+10):
   fill(p,a-3,roof-6,6,37,ink)
   for i in range(4):seg(p,a-2,roof+6*i,a+2,roof-3+6*i,gold,2)
 rails(z,cx,79+travel,max(0,roof-42+round(16*ease((step-.25)/.58))),min(180,floor+1))
 if t<CREST:
  layer=climber(u,progress)
  paste(z,layer,cx-95,79-up)
 elif t<DECK:
  # Push off the last rung, clear the opening, then land in stride.
  f=limit((t-CREST)/(DECK-CREST))
  ox=161+round(distance_at(t,CREST,DECK,48,0,PACE))
  oy=roof-round(17*4*limit(f/.84)*(1-limit(f/.84)))
  place(z,ox,oy,'snake','vault',f)
 else:
  waiting_room(z,cam)
  x=round(209-103*ease((t-DECK)/2.66))
  stride(z,x,151,'snake',cam+x,'run' if t<67.64 else 'sneak')
 return z

def waiting_room(z,cam):
 wall=176+round(103+PACE*(70.53-DECK)-cam)
 if wall<=W+18:
  cell_wall(z,wall,True)
  room=interrogation(Image.new('RGB',FRAME),0,False,True)
  z.paste(room.resize((160,90),0),(wall,75))
  p=pen(z)
  fill(p,wall-16,0,15,158,ink);fill(p,wall-14,0,9,156,'#533841')
  fill(p,wall-13,0,2,155,'#936355')
  for j in range(6):
   fill(p,wall-18,4+j*27,18,6,'#241f31')
   fill(p,wall-18,4+j*27,18,2,'#936355')

def capture(t):
 # The Boss blocks the passage, catches Snake's arm and sweeps behind him.
 cam=103+PACE*(min(t,70.53)-DECK)
 z=corridor(cam)
 waiting_room(z,cam)
 f=ease((t-70.72)/.83)
 grab=ease((t-71.56)/.58)
 turn=ease((t-72.2)/.62)
 bx=round(365-145*ease((t-68.46)/2.15)-93*f-14*grab-41*turn)
 x=round(106-9*grab-7*turn)
 direction=-1 if turn<.48 else 1
 bpose='walk' if t<70.54 else 'guard' if t<70.8 else 'run' if t<71.39 else 'clasp' if t<72.21 else 'reach'
 if 69.16<t<71.38:say(z,bx,94,'THE BOSS',milk,1,.5)
 if t<71.46:
  if t<70.53:stride(z,x,151,'snake',cam+x,'sneak')
  else:place(z,x,151,'snake','guard',t)
  place(z,bx,151,'coat',bpose,t,direction)
 else:
  place(z,bx,151,'coat',bpose,t,direction)
  mode='stun' if t<71.94 else 'kneel' if t<73.27 else 'idle'
  place(z,x,151,'snake',mode,t)
  # A gloved hand stays on Snake's upper arm through the turn.
  if t>71.63:
   a=bx+direction*4
   b=x+(-5 if direction>0 else 5)
   h=128+(6 if mode=='kneel' else 0)
   for width,c in ((6,ink),(4,'#424754'),(2,'#737780')):
    seg(pen(z),a,125,b,h,c,width)
   circ(pen(z),b,h,3,ink)
  impact(z,114,125,t-71.62,gold)
  if 71.56<t<72:say(z,x,91,'!',red,2,.5)
 return z

# One lens for the final two shots. Keep Snake's feet and head aligned
# on either side of the flash; only the costume and setting change.
def close_view(z,zoom=1):
 return camera(z,round(56*zoom),round(54*zoom),round(320-112*zoom),round(180-63*zoom))

@lru_cache(None)
def flower_delay():
 # Colour spreads outward from the fallen Boss, crossing each bed
 # of flowers at a slightly different time, in native pixel steps.
 y,x=np.indices((H,W))
 delay=np.hypot(x-180,(y-145)*2.5)/195
 grain=np.random.default_rng(1964).random((H//3,W//4))
 return delay+.09*grain.repeat(3,0).repeat(4,1)

def fallen(z,u):
 # Fade a single, still prone cel so its silhouette never changes pose.
 fade=ease((u-.38)/4.72)
 if fade<1:
  cel=blank(W,H)
  body(cel,178,159,'boss','stun',0,-90)
  alpha=cel.getchannel('A').point(lambda a:round(a*(1-fade)))
  z.paste(cel,(0,0),alpha)
 d=pen(z)
 for j in range(39):
  f=(u-.42-j*.094)/2.14
  if not 0<f<1:continue
  x=round(165+j*13%38-47*f*f+8*sin(j+6*f))
  y=round(145-7*(j%3)/2-(38+j%5*9)*f)
  width=1+round(2*abs(sin(7*f+j)))
  fill(d,x,y,width,2,milk if j%3 else '#ffb5a4')

def blossom(t):
 s=t-starts[7];u=t-starts[8]
 cam=PACE*min(s,3.33)+7*max(0,min(s,8)-3.33)
 tint=ease((u-.44)/4.78)
 # The paired layer sets share the same seed, down to the individual stems.
 z=skyline(7,t)
 if tint:z=Image.blend(z,skyline(8,t),tint)
 mask=None
 if u>.16:
  weight=np.clip(((u-.16)/4.12-flower_delay())/.235,0,1)
  # Only the flowers change locally; the trees follow the sky.
  weight=weight*weight*(3-2*weight)
  weight[:124,:]=tint
  mask=Image.fromarray(np.uint8(255*weight))
 for j in range(1,5):
  if j==4:encounter(z,7,s,t)
  white=layers(7)[1][j]
  offset=RATES[j]*cam
  if mask is None:
   strip(z,white,offset)
  else:
   red_field=layers(8)[1][j]
   if j<=1:strip(z,Image.blend(white,red_field,tint),offset)
   else:
    a=blank(W,H);b=blank(W,H)
    strip(a,white,offset);strip(b,red_field,offset)
    paste(z,Image.composite(b,a,mask),0,0)
 # Airborne petals keep their trajectories through the colour change.
 d=pen(z)
 for i in range(66):
  x=(i*471.7-cam*(.55+i%9*.16)+9*cos(s*2+i))%322
  y=(i*71.4+s*(13+i%19)+7*sin(s*2.8+i))%183
  c=col('#fffddf' if i%2 else '#e9eaea','#ff693e' if i%2 else '#e32032',ease((u-.34-(i*17%41)*.09)/1.14))
  seg(d,x,y,x+2+i%3,y+round(2*sin(i+s*5)),c,1+i%2)
 return close_view(z,ease((s-6.75)/4.2))

def memorial(t):
 s=t-starts[9]
 cam=PACE*6.85-38
 z=skyline(9,t)
 for j in (1,2,3):tiles(z,9,j,cam)
 d=pen(z)
 grave(d,210,151,5,'#d1cabb','#555566','#9c9a91')
 fill(d,198,119,24,21,'#d1cabb')
 say(z,210,122,'THE',ink,1,.5,False);say(z,210,131,'BOSS',ink,1,.5,False)
 seg(d,195,150,176,146,ink,2)
 for i in range(6):circ(d,179+i%3*3,145-(i//3)*3,2,milk)
 # Raise the hand as the light clears and hold the final salute.
 pose=round(11*ease(s/.54))
 paste(z,person('dress','salute',pose,0),137-32,151-53)
 birds(z,round(224-s*24),83,6,t)
 tiles(z,9,4,cam)
 weather(z,9,s+8,cam)
 return close_view(z)



def cell_wall(z,wall,enter):
 d=pen(z)
 fill(d,wall,0,160,75,ink)
 for j in range(7):
  for i in range(6):
   u=wall+i*32-16*(j%2)
   if u<wall or u>=wall+160:continue
   fill(d,u,12*j,min(31,wall+160-u),11,'#302837' if (i+j)%5 else '#382e3e')
   fill(d,u,12*j,min(31,wall+160-u),1,'#493947')
 for h in [3,41,68]:
  fill(d,wall,h,160,8,ink);fill(d,wall,h,160,2,'#65444b')
 for i in (24,98):
  fill(d,wall+i,15,42,22,ink)
  for j in range(6):fill(d,wall+i+3+j*6,17,4,17,'#cf743b' if j%2 else '#8b4437')
  fill(d,wall+i,25,42,2,ink)
 if not enter:
  for i in range(4):
   a=wall+168+19*i
   fill(d,a,0,7,154,ink);fill(d,a+1,0,2,154,'#734449')

def cell_passage(t,enter):
 # One continuous tracking shot. The cutaway room is built at 2x
 # resolution, so the old close framing can be reached without a cut.
 s=t-starts[4]
 if enter:
  f=limit((t-73.58)/1.99)
  zoom=ease((t-74.75)/1.38)
  wall=80+round(96*(1-f))
  x=round(90+64.5*f)
  cam=103+PACE*(70.53-DECK)+176-wall
  on_chain=t>=75.57
 else:
  f=limit((t-82.55)/3.69)
  zoom=1-ease((t-82.35)/1.35)
  wall=80-round(323*f)
  cam=track('prison',6.6)
  x=round(154-66*ease((t-82.63)/3.75))
  on_chain=t<82.56
 if enter:
  z=corridor(cam)
 elif t>=82.63:
  z=banks(t,empty=True)
 else:
  z=skyline(4,t)
  for j in (1,2,3):tiles(z,4,j,cam)
  tiles(z,4,4,cam)
  weather(z,4,s,cam)
 cell_wall(z,wall,enter)
 # The room has a 76-pixel-high floor in world space. The actor
 # crosses the doorway at his normal size before the camera closes in.
 hi=z.resize((640,360),0)
 room=interrogation(Image.new('RGB',FRAME),s,on_chain,enter and not on_chain)
 hi.paste(room,(wall*2,150))
 if enter and not on_chain:
  # There is one Boss. She comes in behind Snake and takes her place.
  b=round(x*2-36-49*ease((t-74.66)/.91))
  place(hi,b,306,'coat','reach' if t<74.2 else 'walk',t,1,2)
 if not on_chain:
  if enter:
   kind='snake' if x<wall else 'captive'
   mode='walk' if t>75.36 else 'run'
   place(hi,x*2,304,kind,mode,t,1,2)
  else:
   h=ease((t-82.56)/.26)
   place(hi,x*2,round(293+10*h),'wounded','duck' if h<1 else 'run',t,1,2)
 d=pen(hi)
 pillar=(wall if enter else wall+160)*2+(-18 if enter else 18)
 fill(d,pillar-15,0,30,316,ink);fill(d,pillar-11,0,18,311,'#533841')
 fill(d,pillar-9,0,4,310,'#936355')
 for i in range(6):
  fill(d,pillar-18,8+i*54,36,12,'#241f31')
  fill(d,pillar-18,8+i*54,36,3,'#936355')
 if zoom>=1:return hi.crop((160,150,480,330))
 return camera(hi,round(160*zoom),round(150*zoom),640-round(320*zoom),360-round(180*zoom))


def world(t,k):
 if 3.02<=t<4.61:return treetops(t)
 if BRIDGE_APPROACH<=t<starts[2]+3.3:return footbridge(t)
 if starts[2]+7.76<=t<LAND_RUN:return ravine(t)
 if LAND_RUN<=t<MARSH:return roadside(t)
 if MARSH<=t<MARSH+4.81:return swamp(t,t-MARSH)
 if MARSH+4.81<=t<RUNG:return entry(t)
 if RUNG<=t<68.27:return ascent(t)
 if 68.27<=t<73.58:return capture(t)
 if 73.58<=t<76.13:return cell_passage(t,True)
 if 82.35<=t<86.24:return cell_passage(t,False)
 if 86.24<=t<90.91:return banks(t)
 if BANK_IN<=t<116.13:return return_bank(t)
 if 116.13<=t<124.25:return pickup(t)
 if MEADOW_IN<=t<MEADOW_OUT:return meadow(t)
 if k in (7,8):return blossom(t)
 if k==9:return memorial(t)
 return stage(t,k)


def stage(t,k):
 s=t-starts[k];cam=s*speeds[k]
 if k==1:cam=track('forest',s)

 if k==4:return interrogation(Image.new('RGB',FRAME),s)
 if k==5:cam=WADE*s
 if k==2:cam=PACE*min(s,3.3)
 z,arr=layers(k);z=z.copy()
 for j,rate in enumerate([.13,.29,.60,1,1.58]):
  if j==4:
   if k in [0,2,4,6,7,8,9]:birds(z,round(370-(s*34)%515),78,5,t)
   if k==0:halo(z,s)
   elif k in [1,3,4,5]:infiltration(z,k,s,cam,t)
   else:encounter(z,k,s,t)
  if k!=0 and j==0:strip(z,distant(k),t*6)
  elif k==0 and j==0:strip(z,arr[j],rate*cam,-round(37*ease((s-2.1)/1.95)))
  else:strip(z,arr[j],rate*cam)
 weather(z,k,s,cam)
 if k==1:opening_title(z,t)
 return z
def compass(z):
 d=pen(z,'RGBA')
 x,y=23,154
 glass=(10,21,22,196);edge='#97ada0'
 d.ellipse((4,135,42,173),glass,edge)
 d.ellipse((10,141,36,167),outline='#61796e')
 for i in range(24):
  a=i*pi/12
  r=13 if i%3 else 11
  seg(d,x+round(r*cos(a)),y+round(r*sin(a)),x+round(15*cos(a)),y+round(15*sin(a)),edge)
 for i,label in enumerate('NESW'):
  a=i*pi/2
  say(z,x-2+16*sin(a),y-3-16*cos(a),label,red if i==0 else milk)
 d.polygon([(23,143),(20,154),(26,154)],red)
 d.polygon([(23,165),(20,154),(26,154)],edge)
 d.polygon([(19,151),(32,154),(19,157),(21,154)],milk,ink)

def equipment(z,item):
 d=pen(z,'RGBA')
 edge='#9cae99';dim='#495e56'
 d.rectangle((265,138,314,173),(10,16,21,200),edge)
 fill(d,266,162,48,11,(8,16,18,222))
 fill(d,266,161,48,1,dim)
 if item=='BOX':
  paste(z,carton().resize((24,18),0),278,142)
 elif item=='STONE':
  d.polygon([(282,154),(285,147),(291,145),(297,150),(295,155),(287,157)],'#857f6a',ink)
  fill(d,286,148,6,3,'#ded1a0');fill(d,288,147,3,1,milk)
 elif item=='CROC':
  paste(z,croc,274,145)
 elif item=='NONE':
  seg(d,281,150,298,150,edge,2)
 else:
  p={'AK':guard_ak,'RPG':launcher,'PISTOL':sidearm,'KNIFE':knife}[item].copy()
  # A light inventory silhouette traced from the same pixels as the hand sprite.
  for y in range(p.height):
   for x in range(p.width):
    r,g,b,a=p.getpixel((x,y))
    if a:
     p.putpixel((x,y),(69,88,90,255) if r==16 else (245,238,203,255) if max(r,g,b)>143 else (151,166,154,255))
  p=ImageOps.mirror(p.resize((39 if item in ('RPG','AK') else 30,11 if item!='PISTOL' else 15),0))
  paste(z,p,290-p.width//2,149-p.height//2)
  if item=='KNIFE':say(z,267,134,'CQC',gold)
 say(z,290,164,item,milk,1,.5)

def hud(z,t,k,s):
 if k==0:return
 kind,pose=actor(k,s)
 d=pen(z,'RGBA')
 glass=(8,16,29,191);c=ice if k not in (7,8) else gold
 d.polygon([(4,4),(94,4),(94,16),(88,22),(4,22)],glass)
 fill(d,4,4,2,19,c);paste(z,portrait('patch' if kind=='rider' else kind),9,5)
 say(z,27,6,'SNAKE',milk)
 life=12-3*(t>34.78)-2*(t>=71.62)-5*(t>=starts[4]+15.33)+4*(t>100)+6*(t>=108.791)-3*(t>starts[7]+5.875)-2*(t>starts[7]+6.875)
 if k==9:life=12
 for j in range(12):fill(d,27+5*j,16,4,4,(c if life>3 else red) if j<life else '#485064')
 label=names[k]
 if 37.1<=t<40.5:label=names[3]
 if 46.03<=t<MARSH+6.14:label='SWAMP'
 if MARSH+6.14<=t<65.458:label='KRASNOGORJE'
 if k==5 and s>=22:label=names[4]
 if k==8:label=names[7]
 left=303-6*len(label)
 d.polygon([(left,4),(315,4),(315,19),(left+5,19),(left,14)],glass)
 fill(d,313,4,2,16,c)
 say(z,309,8,label,milk,1,1)
 compass(z)
 if RUN_TO_BRIDGE<=t<30.76 or starts[7]-1.02<t<MEADOW_OUT:pose='run'
 if starts[6]-.176<=t<starts[6]:pose='ak'
 if k!=9:equipment(z,'STONE' if 20.73<=t<STONE_HIT+.30 else HELD.get(pose,'NONE'))
def lyric(z,t):
 for i,(a,st) in enumerate(lines):
  b=lines[i+1][0] if i<len(lines)-1 else 171.7
  if a-.26<=t<b-.26:
   f=(t+.26-a)/(b-a)
   u=ease((t+.26-a)/.23)
   y=32+round((1-u)*11)
   w=6*len(st)-1;x=160-w//2
   d=pen(z,'RGBA')
   fill(d,x-16,29,w+32,14,(9,15,28,152))
   if u<1 and i:
    p=txt(lines[i-1][1],'#8ba5a6')
    p=p.crop((0,round(11*u),p.width,11))
    paste(z,p,160-p.width//2,30)
   p=txt(st,'#fffdf1').copy();c=txt(st,'#ffda69')
   size=int(c.width*limit((f-.035)*1.12))
   if size>0:p.paste(c.crop((0,0,size,11)),(0,0))
   if y<43:
    p=p.crop((0,0,p.width,min(11,45-y)))
    paste(z,p,x-2,y-2)
   a=round(sin(t*pi*3))
   say(z,x-14+a,32,'<<',ice);say(z,x+w+3-a,32,'>>',ice)
   break
def frame(t):
 if t>=173.14:
  z=Image.new('RGB',FRAME,ink)
  serpent(z,round((t-173.1)*136)-27,121,t)
  say(z,160,76,'SNAKE EATER',milk,2,.5)
  say(z,160,99,'-  MISSION COMPLETE  -',gold,1,.5)
  return z
 k=min(9,sum(t>=st for st in starts)-1)
 s=t-starts[k];z=world(t,k)
 # The light blooms over the red field and resolves on the same framing.
 dt=t-starts[9]
 if -.21<dt<.32:
  glow=ease((dt+.21)/.21) if dt<0 else 1-ease(dt/.32)
  z=fog(z,'#fff8df',glow)
 if 11.1<t<starts[8]+2.5:
  if t<=starts[8]:hud(z,t,k,s)
  else:
   hud_layer=z.copy();hud(hud_layer,t,k,s)
   z=Image.blend(hud_layer,z,ease((t-starts[8])/2.5))
 lyric(z,t)
 return z
def serpent(z,x,y,t):
 d=pen(z)
 for j in range(105):
  u=x-104+j;v=y+round(4*sin((u+t*46)*.098))
  w=min(3,1+j//21)
  fill(d,u,v-w,1,2*w+1,ink)
  fill(d,u,v-w+1,1,2*w-1,'#718d48' if (j//6)%2 else '#384f3a')
  if w>2:fill(d,u,v+1,1,1,'#dcc060')
 d.polygon([(x-5,v),(x-1,v-4),(x+6,v-3),(x+11,v),(x+9,v+3),(x,v+3)],'#82934b',ink)
 fill(d,x+4,v-2,3,2,ink);fill(d,x+5,v-2,1,1,gold)
 if sin(t*19)>0:
  seg(d,x+11,v+1,x+15,v+1,red);seg(d,x+15,v+1,x+18,v-1,red);seg(d,x+15,v+1,x+18,v+2,red)
