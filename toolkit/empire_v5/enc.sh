for k in $(seq 0 16); do echo "file '/home/claude/em5/seg/$k.mp4'"; done > out/l.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i out/l.txt -i out/mix.wav -c:v libx264 -preset medium -crf ${1:-20} -maxrate 5000k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/longo.mp4 && echo done > out/enc.ok
