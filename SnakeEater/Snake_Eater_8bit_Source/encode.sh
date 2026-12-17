set -eo pipefail
python render.py go | ffmpeg -y -hide_banner -loglevel error -f rawvideo -pix_fmt rgb24 -video_size 320x180 -framerate 30 -i pipe:0 -c:v libx264rgb -crf 0 -preset veryfast -threads 4 master.mkv
ffmpeg -y -loglevel error -i master.mkv -i ../Snake_Eater_8bit_Melody.mp3 -vf "scale=2560:1440:flags=neighbor:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 7 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -metadata title="Snake Eater | 8-bit Melody v18" Snake_Eater_8bit_MV_Melody_v18.mp4

