from art import *
import sys
if len(sys.argv)>1:
 for i in range(5313):
  sys.stdout.buffer.write(frame(i/30).tobytes())
else:
 out=Image.new('RGB',(2560,360*6))
 for i,t in enumerate([3.8,21.42,39.66,46.8,55.3,64.8,65.19,65.53,79.4,86.93,87.36,99.34,109.13,110.43,113.85,115.65,124.4,130.8,136.97,139.37,144.53,158.71,160.92,167]):
  out.paste(frame(t).resize((640,360),0),((i%4)*640,i//4*360))
 out.save('render.png')
