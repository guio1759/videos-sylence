set -e
for i in $(ls sc/*.mp4 | sort -V); do echo "file '$i'"; done > list.txt
A="-loglevel error -y -f concat -safe 0 -i list.txt"; V="-c:v libx264 -b:v 1150k -maxrate 4M -bufsize 8M -preset veryfast -pix_fmt yuv420p"
ffmpeg $A $V -pass 1 -an -f null /dev/null
ffmpeg $A -i mixn.wav -map 0:v -map 1:a $V -pass 2 -c:a aac -b:a 160k -movflags +faststart -shortest final.mp4
