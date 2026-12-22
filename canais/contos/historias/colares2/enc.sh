cd /home/claude/c2; O=/home/claude/vs/contos/2026-12/Colares_v2_LONGO.mp4
P="-c:v libx264 -preset slow -b:v 1350k -maxrate 6000k -bufsize 12000k -pix_fmt yuv420p -g 150 -x264-params aq-mode=3:aq-strength=0.9:deblock=1,1 -vf hqdn3d=1.5:1.5:4:4"
ffmpeg -nostdin -y -loglevel error -i long_master.mp4 $P -pass 1 -an -f null /dev/null && ffmpeg -nostdin -y -loglevel error -i long_master.mp4 $P -pass 2 -c:a aac -b:a 160k -ar 44100 -movflags +faststart enc.mp4 && cp enc.mp4 $O
ffmpeg -nostdin -y -loglevel error -i long_master.mp4 -vf scale=1280:-2 -c:v libx264 -preset fast -crf 27 -c:a aac -b:a 128k -movflags +faststart lite.mp4
echo ENCOK
