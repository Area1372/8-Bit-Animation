"""Render the 320x180 authored frames at integer scale with original stereo mix."""
from pathlib import Path
import argparse,shutil,subprocess as sp
from art import frame
ROOT=Path(__file__).resolve().parent
FPS=30
ORIGIN=46
N=7674
def ffmpeg():
    prog=shutil.which('ffmpeg') or next((ROOT.parent/'Archive').rglob('ffmpeg*.exe'),None)
    if not prog:
        import imageio_ffmpeg
        prog=imageio_ffmpeg.get_ffmpeg_exe()
    return prog
def get_audio():
    return next(ROOT.parent.glob('*VoN - Times Are Changing.mp3'),None)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--audio',type=Path,default=get_audio())
    p.add_argument('--start',type=float,default=0,help='seconds in the finished animation')
    p.add_argument('--duration',type=float)
    p.add_argument('--out',type=Path,default=ROOT.parent/'WARDOGS_Times_Are_Changing_Watchtower_MV.mp4')
    p.add_argument('--scale',type=int,default=8,choices=range(1,13))
    args=p.parse_args()
    if not args.audio or not args.audio.exists():p.error('Use --audio with the supplied vocal soundtrack')
    first=round(FPS*args.start)
    stop=N if args.duration is None else min(N,first+round(args.duration*FPS))
    if first<0 or first>=stop:p.error('Invalid time range')
    m=args.scale
    args.out.parent.mkdir(parents=True,exist_ok=True)
    filters=f'scale={320*m}:{180*m}:flags=neighbor:out_color_matrix=bt709,format=yuv420p'
    cmd=[ffmpeg(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-video_size','320x180','-framerate',str(FPS),'-i','pipe:0',
         '-ss',str(ORIGIN+first/FPS),'-t',str((stop-first)/FPS),'-i',args.audio,'-map','0:v','-map','1:a:0',
         '-vf',filters,'-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',
         '-c:v','libx264','-crf','16','-preset','veryfast','-threads','10','-g','60',
         '-af','afade=t=in:st=0:d=0.045,apad','-c:a','aac','-b:a','256k','-t',str((stop-first)/FPS),
         '-map_metadata','-1','-metadata','title=WARDOGS | Blue Squad - Times Are Changing','-movflags','+faststart',args.out]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i in range(first,stop):
            if (i-first)%300==0:print(i-first,'/',stop-first,flush=True)
            z=frame(i/FPS)
            assert z.size==(320,180) and z.mode=='RGB'
            enc.stdin.write(z.tobytes())
        enc.stdin.close()
        if enc.wait():raise RuntimeError('Encoding failed')
    print(args.out,flush=True)
if __name__=='__main__':main()

