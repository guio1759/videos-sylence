# Character system

    python3 build_char.py [id ...] [--fast]     # cfgs.py -> out/<id>.glb  (~60 s each, --fast = 1k skin texture, ~35 s)
    bash lk.sh                                  # bundle demo.js -> demo.bundle.js   (serve this folder over http, open index.html)
    python3 -m http.server 8131                 # look.py / dm.py expect this port
    python3 evidence2.py [line faces photo poses animals] ; python3 act_ada.py 0 2 & python3 act_ada.py 1 2   (rt.py = foot-slide/determinism/time check)

Files: `cfgs.py` characters · `mh.py` base mesh/targets/rig access · `body.py` stylising warp, morphs, skin painting · `hair.py` clump groomer, beards, brows ·
`eyes.py` · `outfit.py` cloth-simulated clothes, boots, hats, glasses · `blend.py` Blender AO bake/cloth sim · `glb.py` GLB writer · `char.js` runtime · `materials.js` shaders · `demo.js`, `dm.py`, `act.py`, `evidence.py` demo/tests.

## Runtime
```js
import {loadChar, LOOK, POSES, EMO} from './char.js';
const c = await loadChar('ducat', {base:'out/', scale:1, seed:7});  scene.add(c.group);
// Declare the whole performance once (times in seconds), then c.update(t) per frame, in ANY order.
c.path([{t:0,x:-3,z:0},{t:3.2,x:0,z:0},{t:4,x:0,z:0,yaw:.3}], {gait:'walk'})   // or 'run'; repeat a point with a new yaw = turn on the spot with steps; o.stride scales step length
 .look([x,y,z], {t:2.8, blend:.5})            // world point, function(t) or null (ahead). Eyes lead, head follows, chest last; a blink covers the change
 .pose('point', {t:5, blend:.6, target:[x,y,z], side:'L'})
 .emotion('worried', .9, {t:3, blend:.4})     // brows/eyes lead the mouth
 .speak([{t:0,viseme:'AA',weight:1},...], {t0:4.9})
 .hold('R', object3D, {pos,rot}).hat(true);
c.place(x,z,yaw);  c.setPose(name,opts);  c.setEmotion(name,w);   // static versions (clear that track)
c.update(t);
```
* World units are metres, characters face +z at yaw 0, +x is the character's left. Call `path()` first if other calls use positions.
* **Poses**: idle alert slump recoil point{target,side} reach{target,side,grip} carry hold{side,at,wrist} lantern crossed hips chin plead sit{seat} write{seat,table} kneel. Walking blends arm swing into arms that hang; busy arms keep their pose. `seat`/`table` = heights in metres. Add your own to `POSES`: return only the parameters that differ from `P0` (documented there).
* **Emotions**: neutral worried sad afraid angry determined relieved thinking happy surprised (weights up to ~1.2).
* **Visemes**: AA EE OO MM FV L plus phoneme aliases (A E I O U M B P F V S T TH R K ...); `X`/`sil` closes. Leave ~0.08-0.12 s between keys.
* Hand sockets `c.sock.L/R`: +y = along the fist (a stick held), +z = out of the palm.
* `LOOK.catch.value` scales the eye catch-lights (lower it in dark scenes, 0 = off), `LOOK.rim.value` the fresnel sheen.
* `c.override={jaw:.5}` forces morphs. `c.lid`, `c.gaze` = resting lid closure and downward gaze bias.
* Morphs: blinkL/R midL/R browUpL/R browDown browSad smile frown jaw AA EE OO MM FV L squint wide sneer stretch (+ `hat` on hair: flattens it under the hat).
* Lights: needs one shadow-casting key; use shadow normalBias ~.006, bias ~-.0003 and a tight shadow camera (±1.5 m) for close-ups. Works with GTAO (radius ~.16), ACES.

## Film cast (phase 2)
Humans: ada_nome, ada_island, ada_indoor, knight_strong, knight_weak, knight_dying, crawford_suit, crawford_parka, bennett_small, bennett_taller, maurer, galle, noice, master, sailor. Animals: `loadAnimal('vic'|'kitten'|'bear'|'cub'|'dog'|'fox')` from animals.js.
* `.hood(true|false)` ada_island, crawford_parka, knight_strong, maurer, galle, master. `.mittens(true)` ada_island, crawford_parka. `.hat(true)` crawford_suit (cap), crawford_parka (knit cap), noice, master, sailor, bennett_* (pom-pom cap). These are plain switches, not keyed: to change them inside a shot call them per frame from t, before `update(t)`. Do not combine hood and hat. With mittens on, hide small props (fingers are inside).
* Rebuild: `IDS="ada_nome ..." bash cast.sh`; animals `python3 build_animals.py [vic bear dog fox]`.

### Lower body + upper body
`c.pose('sew',{on:'sitGround'})`: lower-body poses are stand, sit{seat}, sitLog{seat}, sitGround, heels (sitting on heels), kneel (one knee), kneelBoth, crouch, lieBack{h,raise 0..1}, lieKnees, lieSide{h,side}. `h` = height of the mattress/ground surface. A person lying has the hips at the root and the head toward -z.
Every pose key restarts nothing: loops run on absolute t. Poses with an onset (trace, tuck, throwIt, weakHand) start at their own key time.

| Script need | Pose (options) |
|---|---|
| sewing | sew{period}; needle = `sock.Rp`, cloth = `sock.L` |
| diary | writeLap, writeBed{h}, write{seat,table}; pencil `sock.Rp` |
| typing with one finger | type{table (key height), period} |
| knot, buttoning | tie{at:[x,y,z] body space}, button{target} |
| rifle | first `c.rifle(obj,{fore:.27,butt:.30})`; then aim{target, shots:[t...], kick, shake, crouched, on:'kneel'|'crouch'}, rifleLap, rifleHold. Object origin = rear grip, +z = muzzle, +y up. It is hidden while no rifle pose is active. Being pushed back a step: add a path key `{t,x,z,yaw,step:1}` just after the shot |
| axe, saw | `c.tool(obj)`; chop{target,period}, saw{target,speed}: +z along the handle / blade |
| hauling | haul, haulUp (halyard), haulShoulder (tow line, works while walking) |
| suitcase, bucket | suitcase (hand R), carry, hold |
| snow and traps | dig{y}, press{target}, trace{target}, tuck{target} |
| cooking, care | stir{y}, pour, cup{up 0..1}, feed{target}, feelForehead{target}, touch{L,R,fL,nL,fR,nR world points and directions} |
| goose and egg | raiseR (goose up in R, L behind back) then showL (egg in L) |
| looking | glasses (object on `sock.face`), hole (tin can) |
| gestures | coverMouth{two}, wipeEyes, smoothHair, wave{side,big}, shrug, salute, toast, hatInHands, hatChest, offer, showR, holdPet, holdFace{target,width}, throwIt, weakHand{side,amt,on:'lieBack'} |
| hug | `pairHug(big, small, {x,z,yaw,t,blend,stand})` places both and keys both; call it before other path/pose calls of that shot |

Effects (keyed, eased): `.cry(0..1,{t})` wet drops running down plus sob, `.shiver()`, `.laugh()`, `.eyes(0..1)` closes the lids (sleep, wake = key 1 then 0), `.cough(t,power)`.
Sockets: `sock.L/R` palm, `sock.Lp/Rp` finger pinch, `sock.face` in front of the eyes. `c.at('mouth'|'eyes'|'chin'|'brow'|'earL'...)` gives a world point after `update`, useful for aiming hands of another character.

Tested placements: buttoning Bennett: Ada `button{on:'kneel',target:[0,.55,.42]}`, Bennett at `place(0,.48,PI)` in her space. Vic on Crawford's shoulder: `place(-.235,-.02,.15)`, `lift=1.33`, pose sit. Vic in Ada's arms: Ada holdPet, Vic held at `place(.02,.265,-1.35)`, `lift=.60`.
Known limits: a person lying shows a gap at the shirt hem when the knees are up, so cover the waist with the furs; an ankle-length skirt lies in points on the floor when kneeling (keep feet and hem out of close-ups); seated parkas can show lining at the sides. Extra garment meshes that are hidden cost nothing at render time.

### Animals
Same calls: path{gait:'walk'|'trot'|'gallop', back:true}, look, pose, place, update. `lift` = metres above ground (cat in arms or on a shoulder: `cat.lift=.8`, pose 'held' or 'sit').
Poses: stand alert sit lie flat curl startle crouch groom lookUp sniff sniffAir rear drag headIn pet rub held harness sleep. Tracks: `.ears(0..1 back)`, `.earYaw(-1..1)`, `.eyes(closure)`, `.jaw(open)`. Sockets: mouth, back. cub = bear x .80, kitten = vic x .62.
Paws stay planted by travelled distance; keep speeds plausible (cat .5 m/s, bear walk 1.1, bear gallop 5+, dog trot 1.8+).

## Phase 3: faces
* **No API change.** New and optional: `c.wear(0..1)` (ada_* only): thinner cheeks and wind-burn. A plain switch like `hood()`: set once per shot, or per frame before `update(t)`.
* **Rebuild your bundle.** The new GLBs need the new char.js/materials.js; an old bundle draws fur and hairline strands as solid cards.
* Emotion weight 1 is now small and true, 1.5 is broad.
* Head proportions are fitted numerically: `fit=dict(fore,crown,nose,mouth,W,temple,jaw,chin,mouthW,noseW)`, unit = brow to chin, estimated by eye from the photos. `hline` shifts the hairline at 11 azimuths, front to nape.
* Brows and Crawford's moustache are painted in the skin texture (`brow`, `browAmt`, `browArch`, `browY`, `browTilt`, `mpaint`). Lashes: one line on the upper lid (`lash`, `lashLen`).
* Fur and hairline strands are alpha-tested cards (vertex alpha 1 on cloth meshes, .5 on hair), left out of the shadow map. three's GTAOPass redraws them as solid quads with dark blocks: use `noao:1` on the demo page. sets/post.js reads depth and is not affected.
* Tools: `python3 cmp.py <ids>` (character beside its photo), `bash setdemo.sh && bash sets3.sh` (faces in set light, needs `python3 -m http.server 8142` in filme/), `python3 ev3.py` (v3 sheets), `python3 rt.py` (regression).
* Phase 2 files are in backup_phase2/.

## Phase 4: defects before the final render
* **Rebuild your scene bundle** (`preview.py`, `still.py` and `render.py` do it by themselves). GLBs, char.js, poses.js, animals.js and materials.js belong together.
* New, optional: `c.grip('R','rifle'|'tool'|'cup'|'needle'|'pencil'|'book'|'flap'|{r:radius}|null,{t,blend})` closes the fingers until they touch an object of that size; keyed, null opens again. `c.hold('R',obj,{grip:'cup'})` also seats the object against the palm (your own `pos` wins). `grab()` in shots/core.js still overrides the fingers with its own curl/index/thumb: leave those out to keep the grip.
* `aim` places both palms on the stock and the fore-end by itself. Skirts and parkas sag between the knees when sitting and kneeling.
* Clothes: hidden parts of inner layers are deleted at build time and the rest is pushed under the outer layer (`Out.cull` in outfit.py), so nothing can poke through. Ada's parka has no separate guard hairs any more.
* Vertex alpha on cloth: 1 = fur card, .995 = card lit exactly like the coat below it, 0..0.98 = smoothness.
* Animals: short overlapping fur cards laid in the growth direction; upper lids turn, lower lids are fixed. Bear: head +z is about .05 longer than before, so breath belongs at `at('head',[0,-.05,.62])`.
* `python3 cu4.py`-style close-ups in set light: `python3 ev4.py c a` (serve filme/ on port 8151, still.py starts it).

## Phase 5 (round 2): hands, contacts, new Knights
Nothing old was removed. Rebuild your bundle; GLBs, char.js, contacts.js (new), poses.js, animals.js and materials.js belong together. In a shot: `import{holdHands,pencilOn,...}from'../chars/char.js'`.
All helpers declare keys, take world points or functions of t, and accept `w:[[t,0..1],...]` (eased) for "from when to when". Omit `w` = always. They win over the arm targets of poses and over `grab`, and `shape` wins over all finger curls.

| Need | Call |
|---|---|
| finger shape | `c.shape('R','rest'|'open'|'flat'|'drape'|'wrap'|'fist'|'pinch'|'pencil'|'needle'|'crease'|'poke'|'mug'|'bowl'|'book'|'handle'|'press'|'edge'|null,{t,blend})` |
| any contact | `c.contact('R',{ref:'palm'|'pinch'|'index'|'thumb'|'middle'|'heel'|'back', at, f, n, w, shape})` f = where the fingers point, n = where the palm looks |
| single fingers | `c.fingers('L',{index:pt,thumb:pt},{w})` |
| elbow | `c.elbow('R',[x,y,z]|t=>dir,{w})` world direction the elbow points to |
| pencil on a page | `pencilOn(c,{at:writing({from,u:[-1,0,0],n:[0,1,0],len:.12,t0,t1}),u:[-1,0,0]})`; pencil object: `c.hold('Rc',obj)`, origin between the finger tips, lead at y=-.034, blunt end +y |
| needle | `needleAt(c,{at})`, needle in `sock.Rc`; other hand `pinchEdge(c,{side:'L',at})` |
| flap, page corner, thread | `pinchEdge(c,{side,at,dir,n})` |
| thumb along a crease | `thumbRun(c,{side,a,b,t0,t1,n})` |
| cup by the handle | `cupHandle(c,{at: middle of the handle})` |
| bowl/cup in both hands | `bowl2(c,{at:centre,r:.066})` |
| book, letter | `bookHands(c,{at:centre,width:.22,n:page normal to the reader,up:top edge})` |
| hand on hand | `holdHands(a,b,{a:'R',b:'L',at:[x,y,z] on the bed/knee,w,pat})`; without `at` a follows b's hand wherever b's acting puts it |
| hand on shoulder | `handOnShoulder(a,b,{side:'R',on:'near'|'far'})` far = photo pose, hand shows on the other shoulder |
| hug | `pairHug(big,small,{x,z,yaw,t,blend,face:'over'|'in',side:-.09 mirrors})`; into an existing hug: `handOnBack(big,small,{side:'L',u:.86,w})`, `{side:'R',u:.42}` |
| sleeve, wrist, upper arm | `grabArm(a,b,{side,on:'L'|'R',u:0..1,part:'upper'})` |
| "this tall" | `showHeight(c,{h:.9,side})` |
| cap off | `capOff(c,{t0,t1})` peak, forward and up, down to the chest; the cap stays in the hand |
| pole, rope | `gripPole(c,{side,at,axis,r})`, `windRope(c,{at,r,t0,t1,turns})` returns the rope end as a function of t |
| finger through a tin | `fingerThrough(c,{at:hole,dir,push:t=>depth})` |
| steel trap | `setTrap(c,{at,half:.13,down:t=>0..1})` one hand on each spring, trap at most .40 m in front of the knees |
| palm on anything | `palmOn(c,{side,at,n})` |

* If a contact is out of arm's reach the spine bends forward by itself (`lean:false` in the contact switches it off). The collar bone follows raised arms.
* A forearm pointing at the lens looks like a stump whatever the hand does: turn the character or the camera 25 degrees, or push `elbow` sideways.
* New ids: `knight_beard` (parka, short beard), `knight_indoor_beard` (shirt, short beard, `.wear(0..1)` healthy to sick), `crawford_stubble` (parka, autumn 1921). Order: knight_strong, knight_beard / knight_indoor_beard, knight_weak, knight_dying.
* `bennett_small`: `.toe(false)` hides the toe, the hole stays dark.
* `.cry(x)`: wet lower lids, one tear from .28, a second one only above .72; the eyes stay open. `lieBack` limits the head turn to about 16 degrees.
* Bear: head 15 % larger, head .10 m further forward (nose .14 m), so check breath and bite distances.

## New character
Copy a dict in `cfgs.py`:
* `sex` 0-1, `age` (.5=25 y ... .62=45 ... .88=70), `muscle`, `weight` 0-1, `height` -1..1, `headScale` ~1.5, `handScale`, `legLen` .88, `eyeScale`, `eyeOpen` 0-1, `lid`, `iris`, `ridge` (brow ridge).
* `face`: list of `(target, weight)`; any file under `cc0/targets` (prefix `LR:` applies the l-/r- pair). This is where likeness/caricature comes from.
* `skin`: base, blush, lips colours, flush, freckles, lipAmt. `eye` colour. `wrinkles`, `stubble`.
* `hair`: style sidepart | short | balding | gibson | bald, color, grey, vol, recede 0-1, seed. `beard`: full 0/1, length, mLength, mCurl, color, grey, moustache 0/1. `brow`, `browColor`.
* `outfit`: kind coat | suit | dress plus colours (see `dress()` in outfit.py for every key), `weave` twill|herringbone|plain|knit, `hat` (peaked|bowler|wide, colour, band), `glasses` colour.

## Source and licence
Base mesh, morph targets, rig weights and UV masks: MakeHuman / MPFB2 (https://github.com/makehumancommunity/mpfb2, `src/mpfb/data`), **CC0 1.0** (`cc0/LICENSE.ASSETS.md`). No MPFB code (GPL) is used. Everything else (warp, textures, hair, clothes, hats, runtime) was generated here. ducat, mary and muirhead are generic. The film cast is modelled by eye on the public-domain photos in story/ref (Ada, Bennett, Knight, Crawford, Maurer); no photo is used as a texture. master, sailor, galle and noice are invented or loosely based on the script text.

# Lightoller film
Rebuild: `IDS="light12 roger" bash cast_l.sh` (60-130 s each; log `bl.log`, end marker `bl.done`; a build needs about 2 GB). Bundle/demo: `bash lk.sh`, `python3 -m http.server 8131`. Tools: `fl.py out.jpg ids ["js"]` faces, `bl.py out.jpg ids ["js"]` bodies, `pl.py` pose sheets, `ev_l.py` all evidence, stills in `evidence_l/`.
New modules: `crowd.js`, `props_l.js`. Rebuild your scene bundle: GLBs, char.js, poses.js belong together.

## Ids
| id | who | switches (plain, not keyed) |
|---|---|---|
| light12 | 1912: navy sweater, striped pyjama collar, wet hair | `.lifebelt(bool)` |
| light12_suit | same head, dry hair, dark three-piece suit | |
| light40 | 66, grey, reefer jacket over roll-neck | `.hat(bool)` white-topped yachting cap |
| wilde | navy greatcoat, collar and tie, painted moustache; also the destroyer officer | `.hat` peaked cap |
| roger | cream roll-neck | |
| gerald | 18, big ears, navy sweater | `.hat` knitted cap |
| brian | 21, fair, RAF tunic with belt and wings | |
| sylvia | printed dress, rust cardigan, bun | |
| petty | navy jacket, tie | `.hat` peaked cap |
| soldier1 (hero mesh), soldier2 older, soldier3 very young, soldier4 thin with moustache | battledress, gaiters, sooty faces | `.hat` Brodie helmet with strap, `.webbing(bool)` |
| crew1 (hero mesh, stoker), crew2 officer, crew3 older in a long coat, crew4 young in a sweater | wet hair | `.hat`, `.lifebelt` |

Everything switchable is OFF after loading. petty, soldier2-4, crew2-4 are light meshes (27 000 triangles, 1024 px skin): medium shots, not full-face close-ups. The hero meshes have about 50 000 triangles.

## New poses (all have loops on absolute t; `f(t)` = number or function of t)
| pose | options |
|---|---|
| `balance` | `lean` f(t) -1..1: **+1 = to his own RIGHT**, -1 = to his LEFT. `hands:'free'\|'front'\|'down'`; 'front' = on the shoulders of the man `dist` (.50) metres ahead who leans the same, or exactly on `front:otherChar`. `crouch` f(t) .35, `wob` .5 |
| `lieDeck` | on the back, head towards -z, hips at the root. `side:'L'\|'R'` = on that side; `knees` 0..1; `raise` f(t) 0..1 head and chest up; `hands:'chest'\|'helmet'\|'side'`; `h` deck height |
| `sitDeck` | knees up. `hands:'knees'\|'helmet'\|'lap'`, `bend` f(t) 0..1, `h` |
| `helm` | `turn` f(t) radians, + = clockwise seen by him; hands hold the rim, then re-grip by themselves (a hand is in the air for about a fifth of its cycle: end a turn on 0 or test the angle). `hub` 1.08 height, `z` .47 in front (or `at:[x,y,z]` in his space), `r` .28, `tilt`. The wheel object facing him needs `rotation.z = +turn` when he faces +z |
| `swimUp` | `period` 1.5, `power`; the body stays at its root, move it with mountY |
| `pinned` | mesh plane about .15 m behind the root. `push` f(t) 0..1, `slack` f(t) 0..1 right hand lets go and floats, `tilt` radians he and the mesh lie back |
| `whistle` | `side`, `up` f(t) 0 chest .. 1 mouth, `blow` f(t) breath. `c.hold('Rc',makeWhistle())` |
| `phone` | `up` f(t). `c.hold('R',makeHandset())`; `userData.cord` = where the cord starts |
| `pipe` | `mode:'smoke'` with `u` f(t) 1 mouth .. 0 chest, or `mode:'fill'` (bowl in L, right index tamps). Pipe in the teeth: `c.sock.mouth.add(makePipe())` works with any pose; in the hand: `c.hold('R',makePipe('hand'))`. `userData.ember`, `userData.bowlTop` (smoke) |
| `planeHand` | `target` world point or function (palm), `dir` nose direction (default: along the path), `nose` f(t) extra pitch up, `bank` f(t) + = right wing down, `side`. Keep the nose pointing away from or across his chest, never at it |
| `climbDown` | faces the ladder, which stands `dist` .36 ahead. `speed` .45 m/s, `rung` .30, `width` .17; body height = `climbY(t,{speed,y0,t0})` from char.js as mount height |

Upper-body poses combine as before: `c.pose('point',{on:'lieDeck',target:[..]})`. The finger shapes of these poses are keyed by `pose()` itself, so declare the poses of one character in time order. `c.shape` still wins if you call it afterwards.
`balance`: the body leans, the feet stay on the plane y=0 of the group: tilt the hull under them by mounting the group on the hull (then counter it with `lean`).
New socket `c.sock.mouth` (+z out of the mouth). With no look target, lying and sitting heads now look straight ahead of the face instead of showing the whites.

## Crowd
```js
import{makeCrowd}from'../chars/crowd.js';
const k=await makeCrowd(['crew1','crew2','crew3','crew4'],14,{base:'../chars/out/',seed:3,mood:['worried','afraid','determined'],moodAmt:.9,hat:i=>i%5==1,lifebelt:i=>i%3==0,tint:.12,sizes:.035,eyes:.1,shadow:'light'});
scene.add(k.group); k.two({x,z,yaw,dx:.56,dz:.54,lean:t=>...,gap:[7]});   // two abreast on the hull; gap = empty places
k.each((c,i,h)=>{c.place(...);c.setPose('lieDeck',{raise:.1+.3*h(4)})});   // h(k) = stable random 0..1
k.update(t);
```
Members are real Chars (pose, look, place, path, hat), but the expression is baked: no `emotion`, `speak`, `cry` on them. Blinks work. Use a normal `loadChar` for whoever speaks. `shadow:false` is the cheapest.
Measured 1080p, SwiftShader, demo page with a plain ground, one shadow light, no GTAO (other jobs running on the machine): 14 men on the hull 1.2-2.4 s, 16 soldiers on a deck 1.6-1.7 s, first picture +1.5 s, `update` 4-6 ms for everybody, creation .6-.8 s.

## New cfgs.py keys
`hair.style:'swept'` (combed back; `part, side, vol, len, fine, wet, drop` = locks on the forehead, `sv` = volume at the sides), `folds` nose-mouth lines, `dirt`/`dirtSeed`, `mpaint`+`mpH` painted moustache and its height. Outfits: `kind:'battledress'`(+`web`), `suit`+`tunic`, `coat`+`short,length,flare,tie`, `sweater`+`pyjama=(base,stripe)`, `dress`+`cardigan,print,stockings,hem`; `lifebelt:1` on coat and sweater. Hats: `yacht`, `brodie`. Skin textures of `lod` characters are 1024 px. `man(fit,face,skin,...)` is the template for a new man.

## Known defects
* Polish round: hero heads have lower foreheads (`fit.fore` .315-.34), sweaters of light12 and roger end at the hip, so a raised thigh only touches the hem. Cap peaks now sit nearer the brows: with a high key light the eyes fall in shadow, so add a face light (`rimI`) or lower the key.
* lieDeck/sitDeck with `hands:'helmet'`: the sleeve stretches under the armpit and shows dark inside. Not in close-up from the side of the armpit.
* Small dark notches where lapel meets collar (coats). Sweater hems and trouser cuffs are slightly ragged at 1080p close-up.
* Hair and lifebelt do not stream in water; for the grating shots move loose things (straps, bubbles) in the set.
* `helm`: during fast spinning the hands swap about every 1.45 rad; the wheel must use the same angle function.
* Half-closed lids for one or two frames of a blink are normal: choose stills with `a.stare`.
