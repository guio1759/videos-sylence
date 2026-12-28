# How to animate a scene (read s01.js next to this; it is the reference for look, pace and acting)

One file per scene, `sNN.js`, exporting `shots`. You only write your own `sNN.js` (start from `template.js`). `core.js`, `lib.py`, other scenes, `chars/`, `sets/` are shared: if the framework needs something, add it to your scene file first and report it. Read CONTRATO.md, the beats of your scene in `story/script.json` (action, camera, emotion are the brief), chars/README.md, sets/README.md.

## Commands (from `shots/`; each opens its own browser, max 2 at once on this machine)
| | |
|---|---|
| `python3 preview.py s02 -n 1` | storyboard: one frame per shot -> boards/s02.jpg |
| `python3 preview.py s02_03 -n 8` / `-e 2 -a 61 -b 62.5` | contact sheet of a shot / every 2nd film frame of a time span. `-g` guides (9:16 crop, thirds), `-v` vertical, `-w` width |
| `python3 still.py 61.2 70` | full 1080p stills by film time, with ms. **Judge faces, hands and fur only here** |
| `python3 clip.py s02` | moving clip with the real mix -> boards/s02.mp4 (cached per shot: repeats only draw changed shots) |
| `python3 strip.py s02 60 66 -e 2` | dense motion sheet cut out of that clip, free |
| `python3 check.py s02 --pix` | gaps, out of frame, hidden/turned/shut eyes, mute speech, feet, hands inside furniture, jumps, black/flat. Warnings: look and decide |
| `python3 render.py s02 [-p 2]` | final pictures, resumable, skips shots whose fingerprint (motion, light, camera, texts, GLBs) did not change. `--plan` lists what would be drawn, `--vertical` 1080x1920 |
| `python3 join.py s02` / `join.py all` | out/s02.mp4 / out/film.mp4 (video copied, mix added, loudness printed) |

Workflow that worked: 1 blocking stills of the whole scene -> 2 storyboard sheet, fix cutting and screen direction -> 3 act each shot, contact sheet of 8, fix -> 4 `clip.py` + `strip.py` for motion and cuts against sound -> 5 stills at 1080p -> 6 cues -> 7 render. Expect at least four rounds.

## A shot
```js
{id:'s02_03', beats:['s02b02'], t0, t1, set, state, step:12,           // absolute film seconds
 relight:{sun:[az,el],sunC,sunI,ambI,rimI,rimC,rimD:[az,el],grade:{..}}, // any key of the state table in sets.js, for this shot only
 async setup(c){ ... declare the whole performance once ... },
 camera: rig([...]) or t=>({pos,target,fov,focus,aperture,roll,grade,shadow,fade}),
 post:{shadow:[x,y,z,r], aperture, grade:{exposure,ao:0..}}, catch:.6,  // catch = eye highlight, .5-.7 in dim interiors
 text:[{kind:'label'|'title',text,sub,t0,t1,x,y,align,color,size}],
 fade:{in,out,color}, xfade:.8,                                         // xfade dissolves from the end of the previous shot of the file
 update(t,c){}, ok:['EYES'], cast:['ada'], pose:24 }
```
* `step:12` (default): everything on twos. `step:24`: smooth camera, acting still on twos: use it for pushes, tilts, cranes and long holds (costs double). `pose:24` also puts the acting on ones: only for very fast contacts.
* Everything is a function of t. **No state between frames**, no Math.random; use `h1(seed)`, `n1(seed,t)`. `c.word('s02b03','mother')` gives the time a word starts: hang gestures on words instead of typing numbers.
* Coordinates: metres, world, y up. `look`, `reach`, `aim`, `touch`, `grab` targets are always **true world points**, even when the character stands on something: core.js subtracts the mount for you (the note in chars/README about subtracting y does not apply here).

`c` in setup: `c.set` (anchors, props, camHints, `lib.get`), `await c.actor(id[,key])` human or animal, reset; `c.speak(actor,beat,{accents,hands,mouth,brows})`; `c.prop(name,parent)` clone; `c.add(obj)`; `c.hide(obj..)`, `c.touch(obj)` before you move anything that belongs to the set (it is put back after the shot); `c.before(f)` / `c.after(f)` per-frame, before the set/actors or after the actors are posed; `c.rifle(actor)` (hides the wall rifle), `c.gunfire(rifle,[t])`; `c.tracks([[actor,'foot'|'paw'|'bear']],older)` footprints pressed as each foot lands; `c.onGround(actor)` follows slopes, or `actor.mountY=.36`; `c.cutaway()` films through the tent wall from outside (see s01_01); `c.dim(t=>..)` a shadow over the soft light; `c.relight({...})`.

Set `c.set.setFlap/ setDoor/ timelapse/...` inside `c.before(t=>...)`, never once in setup, if it changes in time.

## Acting layer (on top of pose/look/emotion of chars/README)
* `a.key('hd',[[t,[pitch,yaw,roll],ease],...])` adds to any pose parameter: hd head (+pitch = down), sp spine [fwd,twist,side], hip, hipR, sh shoulders [L,R], hL/hR, wL/wR, cL/cR, oL/oR (offset in metres of a hand placed by IK). Always start and end at 0.
* `a.face_('browUpR',[[t,0],[t2,.35]])` adds to a face morph; `'gaze'` = [yaw,pitch] moves only the eyes.
* `a.lungs([[t,0..1],...])` a breath you can see; `a.holdBreath(t0,t1)`.
* `a.grab('R',{at:t=>[x,y,z],f:fingers dir,n:palm dir,curl,index,thumb,w:[[t,0],[t,1]]})` one hand to a world point over any pose. `at` is the **palm**; a fingertip is about 9 cm further along `f`.
* `a.stare(t0,t1)` no blinking; `a.blinkAt(t)`; `look(p,{blink:false})`. Every look key blinks by itself: with three looks in two seconds she seems to have something in her eye.
* Eases: s, ss, in, out, l, h (hold), `a` = anticipation + overshoot.
* `mixPose('name',{base:'rifleLap',R:'cup'})` a new pose from the arms of two.

### Rules of the acting
1. **Thought first**: eyes, then head, then body, then hand. `look` at t, gesture at t+.2..+.4, the word at t+.3. Never everything in one frame.
2. **Something is already happening at the first frame of a shot and still happening at the last**: start pose blends .3-.6 s before t0; do not let a move end exactly on the cut.
3. Every line has one change of mind. Find it (s01b03: mother -> no -> cub -> no -> the cat) and put look, brow and barrel on it. Between changes: stillness, breath, eyes.
4. Weight: before standing up lean forward (`key('sp')` +.2), before sitting let the breath go; after a fall the head arrives .1-.2 s later. Landing = `in` ease, never `s`.
5. Emotion weights .4-.8 in close-up, 1-1.35 only for terror or wide shots. Two emotions with a blend are better than one strong one.
6. Listeners act too: a look, a breath, a blink on the end of the other's sentence.
7. Hands: fingers never spread for no reason; props lie on a surface or in a palm. Check every hand at 1080p.
8. `accents` .6-1 for speech, `hands` only when the arms are free and the character is relaxed.

## Camera
* `rig(keys,{hand,shakes,flow,seed})`. Lens by meaning: LENS.xwide 58 (small in a big place), wide 44, normal 34, mid 26, close 19, tight 14, macro 9 (vertical degrees). Hand: tripod 0-.1, watching .14, nervous .45-.55. `flow:true` for one continuous path through 3+ keys.
* Average shot 3-5 s; one held shot per scene (s01_12, 6.8 s). Cut on a look or on an action, .1-.2 s after it has started. Do not cut on a blink.
* **Screen direction**: decide per place where "danger/away" and "home" are and stay on that side. In s01 threat = left, she faces left in every shot, inside and outside. On the island film the shore from the +x side (sea on the left, light from behind-left).
* Faces: the camera at eye height or lower, 25-60 degrees off the nose. From above the high forehead takes over and the eyes vanish: raise the look target or lower the camera. Head height at least 1/3 of the frame when a line matters.
* Focus always on the eyes: `focus:()=>eyesOf(a)` is allowed in `rig` keys (the camera is evaluated after the actors). Aperture .25-.35 medium, .5 close-up, 0 for wides and papers. Above .5 thin dark things in the background show rings.
* One soft foreground object, one light shape behind the head. Pay attention to things that grow out of heads.
* 9:16: keep the acting head inside x .30-.70 when it costs nothing; `check.py` writes suggested crop centres to out/crop_sNN.json. `vertical:(t,c)=>({...})` in a shot gives its own framing.

## Light
Key from the side or behind, then a face light: `relight:{rimI:.7-1.5,rimC,rimD:[az,el]}` is an unshadowed soft light from azimuth az (0 = +z, 90 = +x). Use it towards the camera side whenever a face is in silhouette; .7 indoors, 1.3 outdoors. The constants FACE, SUN, DAY in s01.js can be copied. Force `post.shadow:[x,y,z,r]`: r 1.6-2.6 for close-ups (crisp), 7-10 for wides, and always when the shadow caster is out of frame.

## Sound
Picture and sound meet in `audio/cues.json`: change `beat`/`offset` of an effect so that it lands on your action, or add one from audio/lib, then `cd audio && python3 mix.py` (2 min). Edit only the cues of your scene, re-read the file just before saving (three people share it), never run make_cues.py, never move voices or music phrases. A visible contact without a sound, or a sound without a visible cause, is a mistake. Effects 0-40 ms after the picture feel right, before it feels wrong.

## Cost
About 2.2-3.8 s per 1080p picture alone on the machine, set + 1-3 characters. Exteriors with everything in view cost most; `grade:{ao:0}` saves .2 s in wides; aperture and shadow size save nothing worth having. A shot of 4 s = 48 pictures at step 12, 96 at step 24.

* This sandbox's ffmpeg replaces the requested x264 settings (medium, crf 16) by veryfast, crf 13; all s01 shots are like that. Render all final shots on the same machine: `join.py` refuses to join shots with different stream settings.

## Traps already met
* Bones of another character: `look(vic)`, `look(()=>vic.at('head'))` and `grab('R',{at:()=>{const p=b.at('chin');return[p.x,p.y,p.z]}})` are safe, also when two people look at each other (core.js poses in three passes, independent of frame order). Do not read `x.at()` directly in setup.
* Hand-written `.eyes(1)` = asleep; also give the wake-up key. Emotion `sad` lowers the head a lot, `afraid` lifts it.
* Bed/seat heights go to the pose (`h`, `seat`), floor heights to `mountY`.
* Lying: head toward -z of the actor. `lieSide side:'L'` shows the face to +x. Legs come up too far: `key('ft',..)` as in s01.
* Animals: turn them on the spot with a repeated point and a new yaw taking >= .6 s, then run; without it they pivot in two frames.
* A shadow play on canvas needs the actor 1.1-1.4 m outside the wall; `big()` in s01.js scales it, and other tents throw shadows unless `cutaway()` or the camera is inside.
* `mitten` prop is a fur ball on camera; `mitten_hide` reads as a mitten.
* Snow at the feet: long skirts/parkas hide them; do not pay for perfect feet in mediums.
* White text dies on snow: use `color:'#2b2723',shadow:'rgba(255,255,255,.55)'`.
