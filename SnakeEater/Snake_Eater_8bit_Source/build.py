"""Portable MP4 renderer for the 8-bit MV. Run python build.py --help."""
import argparse
from pathlib import Path
import subprocess
import shutil
from art import frame

ROOT = Path(__file__).resolve().parent
FPS = 30
FRAMES = 5313

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start', type=float, default=0, help='start in seconds')
    parser.add_argument('--duration', type=float, help='clip length in seconds')
    parser.add_argument('--scale', type=int, default=8, choices=range(1, 9), help='output multiplier relative to the 320x180 world (8 = 1440p)')
    parser.add_argument('--out', type=Path, default=ROOT/'build'/'MV.mp4')
    parser.add_argument('--audio', type=Path, default=ROOT.parent/'Snake_Eater_8bit_Melody.mp3')
    args = parser.parse_args()
    first = round(args.start * FPS)
    last = FRAMES if args.duration is None else min(FRAMES, first + round(args.duration * FPS))
    if first < 0 or first >= last:
        parser.error('Invalid clip range')
    exe = shutil.which('ffmpeg')
    if not exe:
        import sys
        sys.path.insert(0, str(ROOT/'.deps'))
        try:
            from imageio_ffmpeg import get_ffmpeg_exe
            exe = get_ffmpeg_exe()
        except (ImportError, RuntimeError):
            parser.error('Install ffmpeg or run python -m pip install imageio-ffmpeg')
    if not exe or not args.audio.is_file():
        parser.error('Check ffmpeg on PATH and the audio file')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    scale = f'scale={320*args.scale}:{180*args.scale}:flags=neighbor:out_color_matrix=bt709,format=yuv420p'
    cmd = [exe, '-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
           '-video_size','320x180','-framerate',str(FPS),'-i','pipe:0',
           '-ss',str(first/FPS),'-t',str((last-first)/FPS),'-i',str(args.audio),
           '-vf',scale,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
           '-c:v','libx264','-threads','7','-preset','veryfast','-crf','16',
           '-c:a','aac','-b:a','256k','-movflags','+faststart',
           '-metadata','title=Snake Eater | 8-bit Melody v18',str(args.out)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for i in range(first,last):
            if (i-first)%300 == 0:
                print(f'{i-first}/{last-first}', flush=True)
            enc.stdin.write(frame(i/FPS).tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit('FFmpeg failed')
    print(args.out)

if __name__ == '__main__':
    main()

