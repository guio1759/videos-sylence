# junta os pedaços, põe crédito na tela final e o som
cd /home/claude/mula; ls /home/claude/m3d/seg/*.mkv | grep -v tmp | sed "s/.*/file '&'/" > l.txt; F=/home/claude/videos-sylence/assets/fonts/BebasNeue-Regular.ttf
T0=$(python3 -c "import json;print(json.load(open('tempo.json'))['segs']['END'][0]+.2)")
printf 'MÚSICA: KEVIN MACLEOD (INCOMPETECH.COM) - CC BY 4.0' > c1.txt; printf 'RELINCHO: PEET J VAN EEDEN - GALOPE: ALAN MCKINNEY (OPENGAMEART) - CC BY 3.0' > c2.txt; printf 'HISTÓRIA FICTÍCIA INSPIRADA NO FOLCLORE - NARRAÇÃO E VOZES GERADAS POR IA' > c3.txt
D=""; i=0; for c in c1 c2 c3; do D="$D,drawtext=fontfile=$F:textfile=$c.txt:fontsize=30:fontcolor=white@.85:borderw=2:bordercolor=black@.7:x=(w-tw)/2:y=h-150+$((i*40)):enable='gte(t,$T0)'"; i=$((i+1)); done
VF="hqdn3d=2:1.5:3:3,format=yuv420p$D"
C="-c:v libx264 -preset medium -b:v 1330k -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -tune animation -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -vf "$VF" $C -pass 1 -passlogfile p2 -an -f null - && ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -i mixn.wav -vf "$VF" $C -pass 2 -passlogfile p2 -c:a aac -b:a 144k -shortest -movflags +faststart ${1:-longo.mp4}; echo PRONTO > fim.ok
