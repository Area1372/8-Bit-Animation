import numpy as np
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
S=44100;N=round(S*177.080375)
rng=np.random.default_rng(83)
base=np.zeros((N,2),np.float32);lead=base.copy()
def put(t,x,pan=0,dest=base):
 i=round(t*S);l=min(len(x),N-i)
 if l>0:dest[i:i+l]+=x[:l,None]*np.sqrt([1-pan,1+pan])
def tone(t,n,L,v,k='p',pan=0,bend=0):
 a=np.arange(int((L+.032)*S))/S
 f=440*2**((n-69)/12)
 vib=.0 if k in 'bat' else .004*np.sin(a*32)*np.minimum(1,a*3)
 ph=np.cumsum(f/S*(1+vib+bend*np.exp(-a*35)))%1
 if k in 'bt':
  x=np.round((1-4*abs(ph-.5))*7)/7
 else:
  duty={'a':.125,'p':.25,'s':.5,'l':.375,'h':.25}[k]
  x=((ph<duty)*1.-duty)*1.45
 decay={'b':1,'a':9,'p':3.8,'s':1.6,'l':1.1,'t':1.4,'h':.75}[k]
 sus={'b':.62,'a':.08,'p':.15,'s':.34,'l':.73,'t':.5,'h':.65}[k]
 env=np.clip(a/.003,0,1)*np.clip((L+.032-a)/.032,0,1)*(sus+(1-sus)*np.exp(-a*decay))
 x=x*env*v
 put(t,x,pan,lead if k=='l' else base)
 if k in 'lh':
  for j in (1,2,3):put(t+j*.25,x*.29**j,(-1)**j*.56,lead if k=='l' else base)
def drum(t,k,v=1):
 L={'k':.32,'s':.24,'h':.066,'o':.21,'c':1.38,'r':.29}[k]
 a=np.arange(int(S*L))/S
 r={'k':4,'s':5,'h':2,'o':2,'c':3,'r':9}[k]
 x=np.repeat(rng.choice([-1.,1.],len(a)//r+1),r)[:len(a)]
 x=sosfilt(butter(2,{'s':1150,'r':400}.get(k,4100),'highpass',fs=S,output='sos'),x)
 x*=np.exp(-a*5/L)*{'k':.14,'s':.52,'h':.18,'o':.18,'c':.32,'r':.23}[k]
 if k in 'ksr':
  freq={'k':49,'s':171,'r':87}[k]
  x+=np.sin(6.283*(freq*a+2.9*(1-np.exp(-a*65))))*np.exp(-a*{'k':15,'s':30,'r':17}[k])*{'k':.91,'s':.38,'r':.54}[k]
 put(t,x*v,{'h':.37,'o':.38,'c':-.32,'r':-.22}.get(k,0))
def brass(t,n,l,v=1):
 tone(t,n,l,.26*v,'h',-.14,.025);tone(t+.012,n-12,l,.25*v,'s',.26)
for i in range(3):
 t=.41+.35*i
 drum(t,'r',.7+i*.23)
 for n in [49,56+i,61]:tone(t,n,.19,.115+i*.036,'p')
for t in [1.46,2.78,6.126,6.79,9.45]:
 drum(t,'k');drum(t,'c');tone(t,30,1.25,.58,'b',0,.36)
 for n in [42,49,58,64]:tone(t,n,1.33,.119,'s',.2)
for i in range(42):
 t=1.46+i*.25;tone(t,[42,49,58,64,61,58,54,49][i%8],.16,.105,'a',(-1)**i*.5)
for t,n,l in [(3.72,73,.48),(4.27,68,.46),(4.78,66,.35),(5.23,61,.25),(5.55,64,4.9)]:brass(t,n,l)
for i in range(16):tone(8.12+i/6,[88,85,82,78,76,73,70,66][i%8],.1,.09,'a',.45)
C=dict(f=[30,54,57,61,64,68],b=[35,54,57,59,62,66],d=[38,54,57,61,64,69],e=[40,52,56,59,62,66],a=[37,52,56,59,61,64],x=[37,53,56,59,61,68],g=[35,51,54,57,61,66],u=[37,51,56,59,63,68],w=[34,52,55,58,61,64],j=[40,52,55,60,64,67],z=[30,53,56,61,66,69])
q=1/6
def bar(t,key,style,i,fill=False,hit=False,half=False):
 soft=style==0;bridge=style==2;power=[.72,1,.94,1.08][style]
 length=8 if half else 16
 def chord(j):return C[key[min(len(key)-1,int(j*len(key)/16))]]
 def at(j):return t+j*q
 if hit:drum(t,'c',power)
 for j in range(0,length,2):
  drum(at(j),'o' if j==14 and i%2 else 'h',power*(.55 if j%4==0 else .87))
  if soft or bridge:drum(at(j+1),'h',.27)
 for j in ([0,6,8,13] if soft else [0,3,6,8,11,14] if bridge else [0,6,8,11] if i%2 else [0,3,8,10,14]):
  if j<length:drum(at(j),'k',power*.82)
 for j in [4,12]:
  if j<length:drum(at(j),'r' if soft else 's',power)
 if fill:
  for j in [10,11,12,13,14,14.5,15,15.5]:
   if j<length:drum(at(j),'r' if j<14 else 's',.36+(j-10)*.09)
 pat=([0,3,6,8,11,14] if soft else [0,2,3,6,8,10,12,14] if bridge else [0,3,6,8,11,14] if i%2 else [0,4,6,8,10,14])
 for h,j in enumerate(pat):
  if j>=length:break
  n=chord(j)[0];l=min(length,pat[h+1] if h+1<len(pat) else length)-j
  if soft and key=='f':n={0:30,3:37,6:35,8:30,11:37,14:42}[j]
  elif j in (3,11):n+=12
  elif j in (6,10):n+=7
  tone(at(j),n,l*q*.86,.55*power,'b',0,.035)
  tone(at(j),n+12,l*q*.73,.083*power,'p',-.1)
 for j in ([0,3,7,10,14] if soft else [0,3,6,8,11,14] if bridge else [0,6,8,11,14]):
  if j>=length:break
  c=chord(j)
  for h,n in enumerate(c[1:5]):
   tone(at(j)+h*.002,n,(.18 if j else .52)*(.7 if bridge else 1),power*(.08 if j else .092),'p',(-1)**h*.44)
 for j in range(length):
  c=chord(j)
  if soft and j in (0,4,5,8,12,13):continue
  idx=[[1,3,4,2,5,4,3,2],[2,3,5,4,3,1,2,4],[1,2,3,5,4,3,2,3]][i%3][j%8]
  tone(at(j),c[idx]+(12 if j%8 in [2,3,4] or style==3 else 0),.124,power*(.128 if j%2==0 else .097),'a',-.5 if j<8 else .5)
 if not soft:
  for j in range(0,length,8):
   c=chord(j)
   tone(at(j),c[4]+12,1.24,.079*power,'s',-.32)
   tone(at(j),c[2]+12,1.18,.088*power,'t',.45)
 if fill or (soft and i%2):
  for h,j in enumerate([10,12,13,14,15]):
   if j<length:tone(at(j),chord(j)[[5,4,3,2,3][h]]+12,.15,.154,'p',.29)
T=12.125;B=16*q
for i,key in enumerate('f f b f b b d f fe je g gx'.split()):
 bar(T+B*i,key,0 if i<9 else 1,i,i in [7,11],i==10)
for i,n in enumerate([68,66,64,63,64,67,68,69,71,73,75,76,78,80,81,83]):
 tone(38.79+i/3,n,.29,.135,'h',.33)
for r,start in enumerate([44.125,109.45833]):
 for i,key in enumerate('d d a a ewb b u u d d a a b ax f f'.split()):
  bar(start+B*i,key,1+r*2,i,i in (3,7,11,15),i in (0,4,8,12,14))
 for i in [0,8]:
  for j,n in enumerate([83,81,80,78,76,74,73,71]):tone(start+B*i+j/6,n,.14,.14,'p',.43)
 for i,n in enumerate([73,76,80,83,80,76,73,71]):tone(start+8+i/4,n,.195,.18,'h',-.25)
 for i,n in enumerate([73,76,78,80,81,80,78]):brass(start+40+i/3,n,.245,.56)
for i,key in enumerate('b b x x b g x x x'.split()):
 bar(86.79167+B*i,key,2,i,i in (1,3,5,7),i in (0,4,6),i==8)
 if i in (1,3,5):
  for j,n in enumerate([73,74,76,78,80,81]):brass(86.79167+B*i+1.33+j/6,n,.125,.6)
for i,key in enumerate(['f','f','d','x','f']):
 bar(152.125+B*i,key,1,i,i==3,i in [0,2])
for j,n in [(0,78),(4,85),(6,84),(8,85),(14,80),(18,78),(20,80),(24,78)]:
 brass(152.125+j*q,n,.48,.86)
for j in [0,2,4,6,8,10,12,14]:
 tone(165.458+j*q, [54,61,66,69,73,77,80,85][j//2],.3,.17,'a',.36)
for t in [165.458,168.125]:
 drum(t,'c');drum(t,'k')
 for i,n in enumerate([30,42,49,54,57,61,65,68,73]):
  tone(t,n,2.54 if t<168 else .56,.54 if i==0 else .125,'b' if i==0 else 'h',(-1)**i*.3)
for i,n in enumerate([73,71,69,66,65,66]):
 tone(169.45+i*.34,n,.33,.135*.76**i,'h',.28)
def line(t,seq):
 for item in seq.split():
  j,n,l=map(float,item.split('/'))
  tone(t+j*q,n,l*q-.034,.30,'l',0,-.034 if l>3 else 0)
line(11.458,'2/56/2 4/59/2 6/61/7 26/61/2 28/66/1 29/68/2 31/66/2 33/61/3 37/64/2 39/62/2 42/57/1 43/59/3 46/61/1 47/59/5')
line(22.125,'1/54/2 3/57/2 5/59/4 9/54/4 26/61/2 28/69/2 31/68/2 34/61/3 37/64/1 38/66/2 40/64/2 43/56/2 45/61/2 47/59/5')
line(32.79167,'1/54/2 3/57/2 6/69/2 8/68/2 10/66/2 12/66/1 13/68/1 14/66/1 15/64/3 18/63/3 26/64/2 28/69/1 29/71/3 32/69/1 33/68/6 39/66/21')
for t in [43.45833,108.79167]:
 line(t,'0/66/2 2/69/3 5/71/1 6/69/1 7/66/6 16/66/2 18/69/3 21/71/1 22/69/1 23/68/4 28/69/1 29/71/4 33/73/3 36/68/17')
 line(t+64*q,'0/61/5 6/66/15 22/61/2 24/69/2 26/68/2 28/66/2 30/69/3 33/71/1 34/69/6 40/68/17 57/69/6')
 line(t+128*q,'4/69/1 5/71/10 17/66/1 18/69/3 21/71/1 22/68/5 28/69/1 29/71/3 32/73/5 38/74/1 39/76/2 41/75/1 43/68/16')
 line(t+192*q,'0/61/3 4/69/13 17/68/2 19/69/2 21/71/10 32/71/1 33/73/3 36/68/1 37/71/2 39/69/1 40/66/2 42/65/8 50/66/6')
line(86.125,'2/61/3 5/54/1 6/62/3 10/61/3 13/62/3 18/61/2 20/64/1 21/66/2 23/63/1 24/61/6 31/61/1 33/59/3 36/61/4 42/61/2 44/63/1 45/61/3 50/61/2 52/66/1 53/68/2 55/63/2 57/61/5')
line(96.79167,'1/68/1 2/61/3 5/61/1 6/62/3 10/61/3 13/62/3 18/62/1 19/61/1 20/75/1 21/71/1 22/68/3 25/66/6 33/68/1 34/66/2 36/69/2 38/69/1 39/71/5 45/69/2 48/66/2 50/71/2 52/73/19')
line(154.79167,'1/61/3 5/68/4 9/71/3 12/73/3 15/71/1 16/69/12 28/68/2 30/69/2 32/71/11 43/71/2 45/73/3 48/69/1 49/71/2 51/69/1 52/66/2 54/65/5 59/66/10')
for name,arr in [('Backing',base),('Melody',base*.87+lead)]:
 y=sosfilt(butter(2,[32,11000],fs=S,btype='band',output='sos'),arr,axis=0)
 y=np.tanh(y*1.04)*.89
 print(name,np.max(abs(y)),np.mean(y**2)**.5)
 write(name+'.wav',S,(y*32767).astype('int16'))
