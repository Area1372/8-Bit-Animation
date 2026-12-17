from pixel import *

# Forward distance in world pixels. Rounded corners keep entries and stops continuous.
stops = [
 (0,0),(1.5,17),(7.7,230),(10.1,230),(12,395),(21.2,1522),(22.66,1620),
 (30,1620),(31.4,1712),(34.26,2130),(35.6,2210),(37.6,2210),
 (40.6,2320),(44.3,2320),(51.5,2652),(64.7,3260),
 (79,3260),(88,3680),(90,3770),(95.45,3770),(99,3960),(103.55,3960),
 (114,4470),(136,4470),(138,5000),(147.4,5000),(154.86,5370),(157.4,5370),(160,5510),
 (161,5556),(164.4,5591),(166,5706),(168,5742),(170,5900),(172,5948),(175,6150),(181,6210),(189,6210),(195,6280),(199,6280),
 (204,6400),(207,6460),(211,6460),(215,6580),(218,6580),(224,6700),
 (228,6760),(233,6760),(242,7100),(244,7100),(246,7220),(256,8360)]
@cache
def path(t):
 if 136 <= t < 138:
  return 4470
 t=max(0,min(256,t))
 for j,((a,x),(h,y)) in enumerate(zip(stops, stops[1:])):
  if t>h:continue
  slope=(y-x)/(h-a)
  value=x+(t-a)*slope
  if j and t-a<.38 and a not in (136,138):
   time,prior=stops[j-1]
   value+=(slope-(x-prior)/(a-time))*(.38-t+a)**2/1.52
  if j+2<len(stops) and h-t<.38 and h not in (136,138):
   time,nxt=stops[j+2]
   value+=((nxt-y)/(time-h)-slope)*(.38-h+t)**2/1.52
  return value-102*window(t,167,175,199,205)
def speed(t):
 return (path(t+.03)-path(t-.03))/.06
def window(t,a,b,c,d):
 return e(t,a,b)*(1-e(t,c,d))
rides=[(7.7,10.1,35.6,37.6,'kodiak'),(242,244,270,271,'ural')]
def camera(t):
 car_lead=sum(24*window(t,a,b,c,d) for a,b,c,d,k in rides)
 pause=window(t,21.3,22.9,28.9,30.3)
 follow_pair=window(t,51.3,53.5,54.1,57.4)
 rescue=window(t,62,65,78,82)+window(t,97,99,103,106)+window(t,88,89.85,94.8,96.4)+window(t,205,207,211,213)
 return path(t)-155-22*rescue+33*window(t,10.3,12.6,21.34,22.94)+car_lead-29*pause-50*follow_pair+10*window(t,50,55,136.82,137.26)

