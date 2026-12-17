"""Create the storyboard and pixel-art model sheet next to the source."""
from art import frame
from motor import *
def main():
 times=[0.45,1.65,4.86,7.21,10.63,12.02,13.16,17.9,20.2,21.31,21.95,25.92,27.6,28.32,31.4,34.0,39.1,42.05,47.77,53.91,62.96,69.95,77.25,85.08,86.18,89.95,93.81,102.42,116.41,120.92,121.44,124.82,127.61,133.2,136.18,144.37,156.2,167,181.7,184.13,187.89,197.22,198.53,201.6,205.34,209.7,216.11,226.94,231.8,239,244.7,252.1]
 z=Image.new('RGB',(1280,2340))
 for j,t in enumerate(times):z.paste(frame(t),(320*(j%4),180*(j//4)))
 z.resize((2560,4680),0).save('Preview.png')
 z=Image.new('RGB',(448,200),'#141f30')
 d=pen(z)
 say(z,224,12,'BLUE SQUAD',W,2)
 for slot,i in enumerate([1,2,3,0,6,7,8]):
  x=38+62*slot
  b(d,x-28,39,56,58,'#76909c')
  for v in range(39,97,8):b(d,x-28,v,56,1,'#819fa9')
  o(d,x-5,84,12,K,2)
  stamp(z,body(i,'idle',0,False),x-5,84,ay=44/52)
  say(z,x,103,str(i)+'P' if slot<3 else 'NPC '+str(slot-2),C)
 for slot,(k,label) in enumerate([('apc','APC'),('bird','LITTLE BIRD'),('viper','ATTACK')]):
  x=78+146*slot
  b(d,x-70,121,140,57,'#93becc')
  p=vehicle(k,0) if slot==0 else aircraft(k,1)
  if k=='bird':p=occupied_bird(1,(0,6,7),0)
  p=p.crop(p.getbbox())
  stamp(z,p,x,149,.72,1,.5,.5)
  say(z,x,184,label,C)
 z.resize((1344,600),0).save('Squad.png')

def timed_text():
 from lyrics import phrases
 from pathlib import Path
 def at(t):
  m,r=divmod(round(t*100),6000)
  return f'[{m:02}:{r//100:02}.{r%100:02}]'
 lines=['[ti:Times Are Changing - Blue Squad]']
 for j,(a,h,s,_) in enumerate(phrases):
  lines.append(at(a)+s)
  if j+1==len(phrases) or phrases[j+1][0]-h>.39:lines.append(at(h))
 Path('Times_Are_Changing_English.lrc').write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__':
 main()
 timed_text()

