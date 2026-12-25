set -e
A="-loglevel error -y -f concat -safe 0 -i list.txt"
V="-c:v libx264 -b:v 1280k -maxrate 4M -bufsize 8M -preset medium -pix_fmt yuv420p"
ffmpeg $A $V -pass 1 -an -f null /dev/null
ffmpeg $A -i mixn.wav -map 0:v -map 1:a $V -pass 2 -c:a aac -b:a 160k -movflags +faststart -shortest final.mp4
ffmpeg -loglevel error -y -i final.mp4 -vf scale=1280:720 -c:v libx264 -crf 25 -preset veryfast -c:a aac -b:a 128k -movflags +faststart /tmp/claude-0/quiz_verdade_ou_lorota_720p.mp4
echo FIM
