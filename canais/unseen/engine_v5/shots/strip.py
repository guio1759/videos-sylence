#!/usr/bin/env python3
"""python3 strip.py <clip.mp4|scene> t0 t1 [-e 2] [-c 8] [-w 320] [-o out.jpg]  dense motion sheet cut out of boards/<scene>.mp4 (no rendering): every e-th film frame."""
import argparse;from lib import *
p=argparse.ArgumentParser();p.add_argument('f');p.add_argument('a',type=float);p.add_argument('b',type=float);p.add_argument('-e',type=int,default=2);p.add_argument('-c',type=int,default=8);p.add_argument('-w',type=int,default=320);p.add_argument('-o');a=p.parse_args()
f=a.f if a.f.endswith('mp4') else f'{S}boards/{a.f}.mp4';off=0
if not a.f.endswith('mp4'):
    b=[b for b in json.load(open(R+'audio/timeline.json'))['beats'] if b['id'].startswith(a.f[:3])][0]['t0'];off=round(b*24)/24
t0=round((a.a-off)*24)/24;h=a.w*9//16;r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,t0-.001):.4f}','-i',f,'-t',str(a.b-a.a),'-vf',f"select='not(mod(n\\,{a.e}))',scale={a.w}:{h}",'-fps_mode','vfr','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
n=len(r)//(a.w*h*3);I=[Image.frombytes('RGB',(a.w,h),r[i*a.w*h*3:(i+1)*a.w*h*3]) for i in range(n)];o=a.o or S+'boards/strip.jpg';sheet(I,a.c,o,[f'{off+t0+i*a.e/24:.2f}' for i in range(n)]);print(o,n)
