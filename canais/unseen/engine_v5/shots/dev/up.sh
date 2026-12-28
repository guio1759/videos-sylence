# upload version: system ffmpeg by its full path (the launcher's documented way to get the named preset)
cd /home/claude/filme/shots; F=/usr/bin/ffmpeg
V="-c:v libx264 -preset slower -tune animation -b:v 1348k -maxrate 8000k -bufsize 16000k -profile:v high -pix_fmt yuv420p -x264-params aq-mode=3 -g 240 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
$F -v warning -y -i out/film.mp4 $V -pass 1 -passlogfile /tmp/w/up2 -an -f null /dev/null
$F -v warning -y -i out/film.mp4 -i ../audio/mix.wav -map 0:v -map 1:a -t 504.5 $V -pass 2 -passlogfile /tmp/w/up2 -c:a aac -b:a 160k -movflags +faststart ../review/up.tmp.mp4 && mv ../review/up.tmp.mp4 ../review/TheSeamstress_1080p.mp4
touch log/U2
