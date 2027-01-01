I="-f concat -safe 0 -i out/l.txt"
ffmpeg -loglevel error -y $I -c:v libx264 -preset fast -b:v 1360k -maxrate 5000k -bufsize 9000k -pix_fmt yuv420p -pass 1 -passlogfile out/p -an -f null /dev/null
ffmpeg -loglevel error -y $I -i out/mix.wav -c:v libx264 -preset fast -b:v 1360k -maxrate 5000k -bufsize 9000k -pix_fmt yuv420p -pass 2 -passlogfile out/p -c:a aac -b:a 192k -shortest -movflags +faststart out/longo.mp4 && echo done > out/enc.ok
