"""English lyrics supplied by the user. Cue times are relative to the film."""
from pixel import *

phrases = [
 (10.40,11.58,"LET'S GO",[10.4,10.8]),
 (28.94,30.06,"I DO CONCEDE,",[28.94,29.16,29.38]),
 (30.06,32.47,"TOO MANY THINGS I ONCE BELIEVED",[30.06,30.38,30.88,31.27,31.49,31.85]),
 (32.47,36.22,"TURNED OUT NOT TO BE AS TRUE",[32.47,32.79,33.09,33.35,33.51,34.32,34.67]),
 (38.03,40.52,"TIMES ARE A'CHANGING, GOT TO FACE IT",[38.03,38.36,38.59,39.46,39.71,39.93,40.28]),
 (40.52,45.14,"TRY NEW TRICKS AND LEARN TO FIX IT FOR YOU",[40.52,40.78,41.06,41.42,41.68,42,42.24,42.55,42.9,43.53]),
 (47.02,51.46,"CAN I",[47.02,47.45]),
 (55.92,60.22,"RECOGNIZE",[55.92]),
 (60.32,64.36,"BRAND NEW TIME",[60.32,60.61,60.97]),
 (65.15,67.35,"MY PEOPLE ARE DIVIDED",[65.15,65.44,66.12,66.52]),
 (67.35,69.51,"THE NATIONS ONCE UNITED",[67.35,67.57,68.19,68.69]),
 (69.51,71.24,"COLLIDED",[69.51]),
 (71.25,73.94,"HEAVEN KNOWS WHO TO SIDE WITH",[71.25,71.94,72.28,72.55,72.83,73.48]),
 (74.03,76.48,"THEIR SHOUTS FOR LIBERATION",[74.03,74.32,74.8,75.24]),
 (76.48,78.78,"MY DOUBTS AND HESITATION",[76.48,76.84,77.26,77.55]),
 (78.78,80.48,"BUT I WILL",[78.78,79.08,79.46]),
 (80.48,82.92,"PRESERVE, PROTECT, DEFEND, SECURE,",[80.48,81.12,81.71,82.29]),
 (82.92,86.45,"AND CARRY ON",[82.92,83.09,83.65]),
 (101.45,104.12,"THE SIMPLE PRIDE I USED TO FIND",[101.45,101.72,102.45,102.87,103.03,103.31,103.57]),
 (104.12,105.37,"IN SACRIFICE",[104.12,104.22]),
 (105.37,108.74,"IS ANOTHER LIFE I KNEW",[105.37,105.55,106.35,106.92,107.22]),
 (110.47,112.71,"HOW SHOULD A MAN",[110.47,110.88,111.45,111.94]),
 (112.71,115.24,"PRETEND AND FOLLOW BLINDLY",[112.71,113.37,113.57,114.21]),
 (115.24,117.06,"CAN I STAND",[115.24,115.76,116.24]),
 (117.06,122.73,"IF MY FOUNDATION'S GONE?",[117.06,117.54,117.97,119.36]),
 (137.46,139.26,"DEFINE",[137.46]),
 (139.26,141.49,"RECOGNIZE",[139.26]),
 (141.55,143.66,"DECLINES",[141.55]),
 (143.66,146.38,"BRAND NEW TIMES",[143.66,144.09,144.5]),
 (146.49,148.58,"GOT NOTHING LEFT,",[146.49,146.85,147.63]),
 (148.58,151.48,"THERE'S NOTHING I CAN GIVE",[148.58,148.98,149.65,149.91,150.31]),
 (151.48,153.91,"ONLY THE WILL TO ANSWER",[151.48,152.05,152.4,152.93,153.14]),
 (153.91,160.06,"IF MY DUTY CALLS",[153.91,154.39,154.76,155.84]),
 (160.16,162.44,"MY PEOPLE ARE DIVIDED",[160.16,160.48,161.14,161.61]),
 (162.44,164.68,"THE NATIONS ONCE UNITED",[162.44,162.66,163.32,163.79]),
 (164.68,166.43,"COLLIDED",[164.68]),
 (166.43,169.23,"HEAVEN KNOWS WHO TO SIDE WITH",[166.43,167.11,167.47,167.69,168.02,168.66]),
 (169.23,171.62,"THEIR SHOUTS FOR LIBERATION",[169.23,169.57,170.04,170.4]),
 (171.62,173.94,"MY DOUBTS AND HESITATION",[171.62,171.89,172.34,172.6]),
 (173.94,176.34,"BUT I'LL GIVE IT ALL",[173.94,174.26,174.64,175.63,175.88]),
 (176.34,178.47,"LIKE BRAVE MEN BEFORE DID",[176.34,176.55,176.96,177.19,178.01]),
 (178.47,180.63,"THOUGH LED BY FEEBLE-MINDED",[178.47,178.77,179.11,179.33]),
 (180.63,182.87,"WHO SPEAK AND THINK ONE-SIDED",[180.63,180.91,181.32,181.52,181.86]),
 (182.87,184.53,"AND I GET",[182.87,183.15,183.54]),
 (184.53,187.33,"AFRAID, RETREAT INTO MY HEAD",[184.53,185.18,185.89,186.22,186.71]),
 (187.33,189.63,"THEIR SHOUTS FOR LIBERATION",[187.33,187.62,188.05,188.47]),
 (189.63,191.95,"GOD KNOWS MY MOTIVATION",[189.63,189.99,190.38,190.74]),
 (191.95,193.54,"YEAH I WILL",[191.95,192.32,192.68]),
 (193.54,196.03,"PRESERVE, PROTECT, DEFEND, SECURE,",[193.54,194.14,194.8,195.42]),
 (196.03,199.92,"AND CARRY ON",[196.03,196.23,196.86]),
 (199.92,201.68,"ON",[199.92]),
 (202.22,204.47,"OH,",[202.22]),
 (204.47,208.98,"CARRY ON",[204.47,205.43]),
 (213.94,216.62,"MOVING ON",[213.94,215.04]),
]

for start, stop, line, words in phrases:
 assert start == words[0] and len(line.split()) == len(words) and stop > words[-1], line

def inkline(idx, t):
 start, stop, line, words = phrases[idx]
 img = txt(line, '#fffdeb').copy()
 marks = list(zip(words, [2+6*i for i in range(len(line)) if i == 0 or line[i-1] == ' ']))
 marks.append((stop-.07, img.width))
 n = round(key(t, *marks))
 if n > 0:
  img.paste(txt(line, '#ffda63').crop((0, 0, n, 11)), (0, 0))
 return img

def position(a):
 if 110<a<123:
  return 220, 6
 if 38<a<46:
  return 181, 163
 if a<12:
  return 160, 161
 if 137 < a < 146.4:
  return 160, 6
 if 184.4 < a < 202:
  return 160, 158
 return 160, 24

def connected(left, right):
 return (0 <= left < right < len(phrases)
         and phrases[right][0] - phrases[left][1] < .39
         and position(phrases[left][0]) == position(phrases[right][0]))

def caption_width(index):
 _, _, line, _ = phrases[index]
 return 6*len(line) + 24

def caption(panel, idx, cx, top, t):
 en = inkline(idx, t)
 put(panel, en, cx-en.width//2, top)

def lyrics(z, t):
 for idx, (start, stop, _, _) in enumerate(phrases):
  lead = start-.16
  if not lead <= t < stop+.23:
   continue
  if idx+1 < len(phrases) and t >= phrases[idx+1][0]-.16:
   continue
  previous = connected(idx-1, idx)
  following = connected(idx, idx+1)
  progress = e(t, lead, start+.075)
  cx, y = position(start)
  width = caption_width(idx)
  if previous:
   width = round(mix(caption_width(idx-1), width, progress))
  # Keep the text clipped inside the moving panel.
  out = z.copy()
  b(pen(out, 'RGBA'), cx-width//2, y, width, 13, (6,13,25,213))
  strip = layer(320, 11)
  slide = round(11*(1-progress)) if previous else 0
  if previous and slide:
   caption(strip, idx-1, cx, slide-11, t)
  caption(strip, idx, cx, slide, t)
  lo = cx-width//2+10
  hi = cx+width//2-10
  put(out, strip.crop((lo, 0, hi, 11)), lo, y+1)
  for sign in (-1, 1):
   say(out, cx+sign*(width//2-6), y+4, '>' if sign<0 else '<', C)
  strength = (1 if previous else progress) * (1 if following else 1-e(t, stop, stop+.22))
  z.paste(Image.blend(z, out, strength))
  return

