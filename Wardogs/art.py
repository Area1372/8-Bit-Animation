"""All time arguments are in seconds from the first frame of the film."""
from overlay import *
from lyrics import lyrics
def frame(t):
 if 136.81<=t<137.29:return Image.new('RGB',(320,180))
 cam=camera(min(t,FINAL_HIT))
 z=vista(t,cam)
 z.contacts=[]
 z.impacts=[]
 z.opposing=[]
 z.assists=[]
 if 138<=t<147:
  airlift(z,t)
  detail(z,t,cam)
 else:
  if t<51:convoy(z,t,cam)
  if 43<t<68 or 167<t<242:pool(z,t,cam)
  if 59<t<112:town(z,t,cam)
  if 106<t<138:forest(z,t,cam)
  if 147<=t<175:reunion(z,t,cam)
  if 160<t<236:recapture(z,t,cam)
  ride(t,cam,z)
  enemy_withdrawals(z,t,cam)
  for pair in z.assists:npc_rescue(z,t,*pair)
  rescue_smoke(z,t,cam)
  if 73.15<=t<84:park_hammer(z,t,cam)
  squad(z,t,cam)
  if 153.55<=t<158.46:bad_landing(z,t,cam)
  helicopter_pass(z,t,cam)
  gate_worker(z,t,cam)
  if 68.45<t<73.15:park_hammer(z,t,cam)
  if 117<t<138:foreground_team(z,t)
  if 155<t<205:pressure(z,t,cam)
  grenade_events(z,t,cam)
  opposing_effects(z,t,cam)
  detail(z,t,cam)
  if t>249.4:finale(z,t,cam)
 for impact in (125.04,127.36,130.0,198.24,FINAL_HIT):
  if 0<=t-impact<.13:tint(z,W,.32*(1-u(t,impact,impact+.13)))
 title(z,t);hud(z,t);end(z,t)
 if 136.24<t<138.83:tint(z,'#000000',window(t,136.24,136.81,138.01,138.83))
 lyrics(z,t)
 return z
def sheet(times,name,n=4,m=1):
 z=Image.new('RGB',(320*n,180*((len(times)+n-1)//n)))
 for j,t in enumerate(times):z.paste(frame(t),(320*(j%n),180*(j//n)))
 z.resize((round(z.width*m),round(z.height*m)),0).save('work/'+name+'.png')
