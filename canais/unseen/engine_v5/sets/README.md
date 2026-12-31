# Sets, props and shared renderer

    cd /home/claude/filme && python3 -m http.server 8141      # serve the filme/ folder
    bash sets/b.sh                                            # bundle demo.js -> demo.bundle.js, open /sets/demo.html
    python3 sets/hint.py out.jpg 960 540 2 "tent:winter_sick:nursing|ada_indoor@ada_stove_sit@c.setPose('sew',{on:'sitGround'})"
    python3 sets/evidence.py [prefix ...] ; python3 sets/maps.py ; python3 sets/sheet.py out.jpg all 10

## Use in a shot
```js
import {createStage} from '../sets/post.js';                       // import sets/ before creating any material (it patches three's shader chunks)
import {loadSet, setBase, walkTracks, makeLine, plume} from '../sets/sets.js';
import {loadChar, LOOK} from '../chars/char.js';
setBase('../sets/');                                               // where tex/ and out/ live, relative to the page ('' if the page is in sets/)
const st = createStage({w:1920,h:1080});
const set = await loadSet('tent');  st.use(set);  set.setState('winter_sick');   // use() first, then setState()
st.scene.add(ada.group);
// every frame, any order:
set.update(t); ada.update(t);
st.render({pos,target,fov, roll, focus:[x,y,z]|metres, aperture:0..1, near, shadow:[x,y,z,r], grade:{...}, fade:[r,g,b,a], bino:{x,y,r}});
```
* One set is active at a time (lights, fog and sky are global uniforms). `loadSet` is cached; beach_camp and tent share the same terrain and camp.
* `st.snap(o)` = render + dataURL. `st.size(1080,1920)` for shorts (or pass w,h in the options).
* `aperture`: 0 off, .25 gentle, .6 close-up, 1 strong. `focus` = distance along the lens axis, or a world point.
* `shadow`: the box is fitted to the target automatically (radius ~ frame width). Force it when a caster is out of frame, e.g. `[0,0,0,6]` for the bear.
* `grade` overrides: exposure contrast sat lift gamma gain shadowTint highTint bloom bloomT vignette ao aoR. Each state has its own grade.
* `bino` draws the two-lobe field-glasses mask (s10b04): `{x:0,y:0,r:.40}`; shake it with x,y.
* Set `LOOK.catch.value` to about .5 in winter_sick / winter_dusk, 1 elsewhere.

### On every set
`states`, `setState(n)`, `update(t)`, `anchors{name:[x,y,z,yaw]}`, `camHints{name:{pos,target,fov}}`, `groundY(x,z)`, `props` (named objects in place), `lib.get(name)` (fresh clone of any prop), `bounds`, `mount(char,y)`.
**Characters always set their own y to 0.** When an anchor has y > 0 and the character stands there (platform, porch floor, beach slope) call `set.mount(char, y)`; world targets for reach/point then need y subtracted. Seat/bed heights go to the pose (`seat`, `h`) and need no mount. Animals: use `lift`.

## Sets and states
| Set | States |
|---|---|
| nome_porch | sept1921_dusk, sept1921_morning, sept1923_morning. `camHints.master` is the locked 1921/1923 frame. `setDoor(0..1)` |
| beach_camp | autumn1921, autumn1921_snow (November, s03b03-05), summer1922 (alias summer1922_to_winter), winter_dusk, gale, may_midnight_sun, june_morning (s08b05, cold-open exteriors), july_august, fog_dawn |
| tent | first_winter, winter_sick, winter_dawn (door open on the pink morning, s05b08), june_light, second_tent_june, second_tent_august, second_tent_dawn (s10b03) |
| snowfield | winter_dusk, morning, july |
| desk | london1923, papers1924, photo_print |

+z is the sea on the island and the street in Nome. Maps with all anchors: `evidence/map_*.jpg`.

**beach_camp**: `timelapse(u)` runs a whole day of light and cloud over the current state (s04b01). `buildPlatform(u)` raises the lookout piece by piece (s09b01). `setTracks(list, now)`: footprints and sled lines, `[]` = clean snow, `null` = default camp tracks; make lists with `walkTracks([[x,z],...],{t0,speed,kind:'foot'|'paw'|'bear'})` or `{kind:'sled',x,z,x2,z2,t}`. `D.ship`, `D.boat`, `D.boat1`, `D.boat2`, `D.bw` (water in boat 1), `D.sledge`, `D.canTin`, `D.log`, `D.barrel` (open, the cat fits) are real objects: move or show them. boat1/boat2 are hidden by default. `camp.flagUp` 0..1 hoists the flag. `camp.main` / `camp.second` are the tents (`.flap`, `.fire`).

**tent**: `setFlap(l,r)` 0 closed .. 1 tied back (light really enters through the opening). `setStoveDoor(u)`, `setFire(u)`, `setFireGain(g)` (1 for wides; about .45 when a face is within a metre of the stove door, or it burns out), `setCoats([1,0,0,1])` (pegs 1-4, 4 = Knight's), `setCover('coverlet'|'coverletFlat')` (body-shaped or empty bed). Props in place: main tent `set.pm`, second tent `set.ps` (rifle, cup, book, diary, kettle, typewriter, calendar, foot, slipperL/R ...): hide the one on the set when a hand takes a clone.
The outside is hidden while the camera is inside a closed tent; the inside is hidden when it is outside a closed tent (`showInside=true` disables that).
**Bear shadow (s01b01, s01b03)**: walk the bear outside from `bear_path0` to `bear_path1` with `bear.group.scale.setScalar(1.4)` (applied after update) in `second_tent_june`. The shadow falls on the canvas by itself. Cameras `bear_shadow`, `bear_shadow_front`. Reset the scale before the bear is seen directly. The interior sun is 6 deg high for this; the outside state uses 17 deg.
**Match cut s04b05/s04b06**: `departure` in winter_dusk then gale, same hint. For the flap closing over the lens use the tent set, winter_dawn or first_winter, camera at z 1.2 looking +z, `setFlap(1->0)`.

**snowfield**: `setTrap(bare, open)`: false = buried, only the prints; true = bare on the snow with bait. `props.trap3.userData.setOpen(0..1)`. `setTracks`, `trackList.fox/ada`, `dig` holes.
**desk**: `slide([u0..u3])` slides the newspapers in. `D.letter.userData.setRing(u)` draws the pencil ring. Match dissolve to the photo: `camHints.photo` frames the whole print.

## Props (`lib.get(name)`, see evidence/props_sheet.jpg)
Origin = grip point, or ground contact for furniture.
* rifle: rear grip at origin, +z muzzle, +y up; use with `c.rifle(obj,{fore:.27,butt:.30})`. L K scratched on both sides of the butt. rifle_sling is a separate strap in the same space.
* axe, saw, hammer, file: +z along the handle (`c.tool`). snow_knife, pencil, pencil_stub, needle, pen, ladle: +y up the shaft, tip at -y.
* tin_cup, tin_cup_water, tin_cup_egg: origin on the wall of the cup, body toward +z (matches the palm socket). bowl, pot, kettle, frying_pan: centre. bucket, lantern, suitcase: handle.
* book, bible, diary, ada_diary: spine at origin, body +z. diary_open, ada_diary_open: flat, writing on the right page. goose: see Round 2.
* trap: `userData.setOpen(u)`. typewriter: `userData.setTyped(n)` prints n characters of the note and moves the carriage; `userData.text`. calendar: `userData.setDays(n)` crosses n days from 1 June (22 June = 22, 1 Aug = 62, 19 Aug = 80). flag: `userData.update(t, wind)`.
* tin_can (whole) and tin_can_hole (shot through on the z axis, eye fits behind it). egg, eggshellA/B. slipperL/R (beaded), slipper_wip, slipper_wornL (toe hole), slipper_wornR. foot_outline, sewing_kit, bead_white, bead_blue, fur_scrap, mitten, mitten_hide, boot, boot_heap, sand_bag, sand_pile, snowball, pot_snow, bait, seal, sledge + sledge_load, boat1, boat2, paddle, camera (tripod) + camera_bulb + focus_cloth, photo_self, typed_note, times_letter, newspaper1-4, photo_print, stool, chair, crates, sacks.
* `makeLine(r,color)` then `.set(a,b,sag)` each frame: thread, tow line, harness, halyard. `plume({...})` then `.set(t,[r,g,b],alpha)`: breath, steam, muzzle smoke.

## Rules that keep it looking good
Aim the camera so the key comes from the side or behind; every state has a cool shadow and a warm light, so do not light flat. Keep one soft foreground object. Outdoors keep `near` >= .1. Papers: no DOF.

## Files
`lib.js` atmosphere, sun mask, material library · `world.js` sky, ground, sea, ice, snow · `camp.js` tents, camp, fire, smoke · `props.js`, `docs.js` props and documents · `sets.js`, `sets2.js` the five sets · `post.js` renderer · `src/*.py` generators (`dl.py` re-downloads sources, `env.py`, `sky.py`, `texprep.py`, `canvas_tex.py`, `models.py`, `props.py`, `exterior.py`, `interior.py`, `tent.py` ~8 min with the Cycles irradiance bake) -> `out/*.glb`, `tex/`.

## Sources and licences
Poly Haven (polyhaven.com), **CC0**: ground/wood/cloth/metal textures, nine pure-sky HDRIs (repainted), models lantern, suitcase, barrel, bucket, two chests, stool, oil tin, basket, books, lidded pot, field glasses, driftwood, two rocks (list in `src/dl.py`). Fonts: Special Elite (Apache 2.0), La Belle Aurore (OFL), IM Fell English (OFL), Cardo (OFL). `tex/photo_ada_bennett.jpg` = story/ref/ada_bennett.jpg (PD-US-expired). Everything else is generated here.
Documents are recreations: only words from script.json are legible. The Times page carries the paper's name, date and the quoted three words; the text around them is deliberately smudged. Newspaper names and headlines are invented.

## Round 2 (new and changed)
**Automatic, no shot edit needed:** shell fur on both coverlets, bunk and floor pelts and `fur_scrap` (swap.js/fur.js); contact shadows under every foot and paw on snow, shingle and ice (post.js finds the bones); camp flat is now exactly y=0 (it was 2.5 cm lower, everybody hovered), plus 1.6 cm of soft snow over the soles in snow states; falling/blowing snow is visible again (its quads were culled in every shot before); rounded ice; darker boards of the 1923 house; iron trap you can read; unreadable news print.
* Kept from round 1: `backup_r1/`. To go back to the old furs comment out `swapFurs(` in camp.js.
* **Fur cover.** kit_bed `furs()` clones `T_.parts.coverletFlat`: it gets the new cover by itself. Free-standing: `const f=c.prop('fur_cover')` (.98 x 1.25 m, origin = middle of the bed top, head end -z, hem hangs at -x); `f.userData.drape({x:0,z0:-.55,z1:.60,w:.21,h:.21,feet:.13,knee:0,breath:0})` lays it over a body along z (metres; breath 0..0.012 per frame) or `drape((x,z)=>height)`. Normals follow by themselves. Fur mesh name stays `fleece` (throws no shadow), the hide is `weave` (throws it).
* **goose** (origin = fist round the neck, body hangs to -y, 70 cm) and **goose_feet** (held by the feet). `userData.sway(t,amp)`. s07 still builds its own bird with `snowGoose(c)`: replace by `c.prop('goose')`.
* **rope_waist** `userData.set(u,{rx,rz,y,hem,ground,side})`: 0 tied, 1 loose loops lying on the ground; place it at the root of the body. Never hidden.
* **puddle** `userData.splash(age,strength,t)`: age = seconds since the hit, < 0 = still water.
* **trap** `userData.setOpen(u)`: 1 set, 0 shut. `setTrap(bare,open)` buried or on top of the snow. `S.setCaught()` = shut, bait gone; fox pose `sleep` at anchor `fox_caught`, camera hint `fox_caught`; `trap_close` for the iron.
* **slippers**: `slipper_cut` -> `slipper_wip` -> `slipperL/R`; one flower everywhere (blue heart, 5 white, 3 blue). `bead_tin`, `scissors` (`setOpen(u)`), `nail`, `mitten`, `mitten_hide`.
* **s06 exterior**: `beach_camp` state `winter_haul`; anchors `haul0 > haul1 > haul2`; hints `haul`, `haul_front`, `haul_wide`; `wood_sled` 1.75 m behind the root, tow ring at local (0,.19,.71), line with `makeLine(.006,0x9c8a68,20).set(a,b,sag)`; Ada: pose `haulShoulder`. `wood_bundle` to carry.
* **Documents**: `times_letter` carries the genuine letter of John A. Brewer (1 Aug 1923) and `father_letter` the genuine sentence of J. I. Knight, both as printed in Stefansson, *The Adventure of Wrangel Island*, 1925 (archive.org scan). `D.fatherLetter()` (docs.js) is the 800x1030 canvas; the line "Ada Blackjack was" starts at (96,512), "a real heroine" at (96,602). `noice_card` .15x.195 m, `noice_frame` with frame: own rendering of our character, not a photograph.
* `snow_dust`: thin snow for a rifle stock.
* Rebuild: `cd src && python3 props2.py` (needs bpy), `bash b.sh`.

## Lightoller film: Titanic sets
Files: `titanic.js` (deep, boatdeck, nightsea), `night.js` (sky, stars, black water, bursts), `home.js` (home, desk with photographs), `boat.js` (`board`, `Bag`). Stills `evidence_l/{deep,nightsea,boatdeck,home,desk}_*.jpg`, overview `evidence_l/titanic_sheet.jpg`; `python3 evidence_titanic.py [name part ...]` redraws them, `--time` measures the set alone. Bundling needs `NODE_PATH=/home/claude/v5/node_modules`.

**All setters are plain numbers, reset before every shot by core.js and by `setState`. Call them every frame from `c.before(t=>S.sink(...))`, never once in setup.**

### Actors on something that moves
`S.board(actor,'man07'[,{x,y,z,yaw}])` in setup, once, before the other calls of that actor. It parents `actor.holder` to the hull (`set.boat`), so feet follow roll, swell and draught. From then on `place / path / mountY` are LOCAL metres of the hull; `look / reach / grab / contact / touch` targets stay true WORLD points. `S.world([x,y,z])` = hull point to world (nightsea), `S.deckY(x,z)` = height of the planks, `S.deckMatrix()` = matrixWorld. On other moving things: `import{board}from'../sets/sets.js'; board(actor,group,{x,y,z,yaw})`; `board(actor,null)` puts him back. core.js was not changed. The actor stands square to the hull: `setRoll` tilts him with it, his lean comes from his pose.
On the boat deck people stay upright on the slope: `c.onGround(actor)` (uses `S.groundY`). Only for the roof and inside the lifeboat use `S.board(actor,'pusher1')`, `'seat1'`.

### deep {pinned, blast}
The wire (4.7 x 3.7 m) leans back 30 degrees; under it a vertical shaft of 30 m. `S.board(actor,'pinned')`: his y runs up the mesh, back on the wire.
`bend(u)` wire pushed in up to 34 cm · `mouth([x,y,z],gain)` where his air leaves (use `actor.at('mouth')` in `c.after`; gain 0 = holds his breath) · `flow(u)` pull of the water · `lights(u,flicker)` ship lamps · `glow(u)` light rising in the shaft · `blast(u)` 0..1 = 4.5 s of real time: .22 reaches the wire, .3-.5 whitest, 1 gone · `dive(age s,[x,y,z])` white bubbles of a body hitting the water (-1 = off).
`S.wisps([r,g,b])` loose hair or tapes: `actor.B.head.add(w)`, `w.userData.set(t,[local direction],gain)` each frame (basic, look at it close before using it).
Anchors: pinned, hang, drift_in (on the wire), up0 up1 up2 (rising, free), dive. Hints: pinned (first frame), face, eyes, wide, hand, shaft_up, shaft_side, down; blast adds rise, rise_low, glow.

### nightsea {sinking, lights_out, starlight, dawn}
Hull at the origin, bow +z, 8.4 x 2.45 m. His left = port = +x.
`setRoll(angle,pitch)` radians, + = port side down (the men lean right, -x) · `draught(u)` 0 planks 14 cm dry .. 1 awash over the soles · `swell(u)` long swell from the side, the reflected stars bend in it and the hull follows · `sink(u)` .10 bow under, .35, .6 stern rising, .8 almost upright, 1 gone · `lights(u)` · `funnel(u)` 0 standing, .15 sparks, 1 in the water · `wave(u)` start it at funnel 1; .3 under the hull, which is thrown 9 m clear; about 8 s for 0..1 · `surface(age,x,z)` splash where he comes up · `rescue(u)` lifeboat 0 far .. 1 alongside to port (dawn) · `men(n,lean -1..1)` plain figures for EXTREME WIDES only (raft under a quarter of the picture height; in closer shots they look like dolls).
Set `S.crowd_=1` when real actors fill the hull: their reflection darkens the water.
Anchors man01..man30 (odd port, even starboard, pairs from the bow aft, .49 m apart), officer (at the bow, facing the men), officer_fwd, climb_out, swimmer, step_off; in the lifeboat rescue_step, rescue_cox, rescue_man1/2, rescue_bow. Hints per state: sinking ship, ship_far, surface, funnel, wave, hull · lights_out stern, stern_low, face, hull · starlight high, high_drift, wide_low, line, front, officer, feet, side, orbit · dawn whistle, line, rescue_far, rescue_near, last, empty.

### boatdeck {night}
Port side; +z = bow, +x = sea. `lower(u)` lifeboat, 15 m · `slide(u)` Collapsible B: .45 at the roof edge, .7 tipping, 1 upside down on deck (last part with an `in` ease) · `ramp(1)` the two oars before the slide starts · `slam(age)` · `list(u)` 8 degrees to port and 9 by the head (starts at .35) · `water(u)` .25 at the forward end, .8 at the shoes at z=1; use with list >= .6 · `lampGain(g)`.
Anchors officer, woman, woman2, wilde, boat_foot, jump_land, sailor_fwd/aft, pusher1/2 (roof), catcher1/2, look_roof, water_edge, dive, crowd1..5, seat1..3, boat_stand. Hints loading, empty_seats, wilde, jump, roof, roof_low, water, dive, aft, wide.

### home {telephone, inquiry}
`S.handset`: `c.touch(S.handset); actor.hold('R',S.handset,...)`, the cord follows · `ringing(u)` · `setPortrait(texture|canvas|image 3:4)` puts Brian in the frame; the default is a faceless grey placeholder, do not film it close. Anchors phone, phone_side, photo, handset, window, door, sylvia. Hints phone, phone_wide, face, telephone, photo, over_photo.
inquiry: anchors witness (y .12: `mountY=.12`), senator, clerk, public1/2. Hints witness, witness_close, court, low_plan.

### desk {photos1912, photos1940}
`prints([u0,u1,u2])` slides them in: 1912 = Titanic, Lightoller, the four officers; 1940 = Sundowner today, Lightoller · `medals(cross,bar,envelope)` lays them down. Hints photos, portrait, ship_print, sundowner, medals, low.
Prints are uncropped with a wide white lower margin for the credit: centre in local space `S.D.pSun.userData.credit` (also pLight, pTitanic, pOfficers, pLight40).
Photographs `tex/l_*.jpg`, copies and one extra in `story/ref/`, authors, licences and URLs in `credits_l.json` (both folders). **Required credit: "Photo: Stavros1 / Wikimedia Commons, CC BY 3.0" for Sundowner.** The others are marked public domain on Commons.
* The portrait is dated about 1920-1930 (naval uniform), not 1912. Only the officers print shows him in 1912 (May), so do not caption the portrait "1912".
* Medals are the DSC and the bar for the second award, on its own piece of ribbon: that is what the "two medals" were.


# Lightoller film: Sundowner (SET-S)
Sets `yacht` and `cabin`. Files: `yacht.js`, `cabin.js`, `plane.js`, `ykit.js` (builder, hull, ocean, smoke, splashes), `src/yacht_tex.py` (teakdeck, varnish, steel, ashlar, houses). Everything is procedural and generated here; the `src/yacht_tex.py` textures are our own.
Tools (own bundle, does not touch demo.bundle.js): `bash yb.sh`; `python3 ysnap.py out.jpg W H cols "state:hint:js" "cabin/full:saloon"`; `python3 yevidence.py [name]` -> `evidence_l/y_*.jpg` (its table `E` is the best collection of working examples).
esbuild needs `NODE_PATH=/home/claude/v5/node_modules` on this machine (there is no node_modules above filme/): export it before `shots/*.py` too.

## Space
Metres. **Bow +z, port = +x, starboard = -x.** Deck is flat at y 0, coach roof y .50 (x +-.98, z -4.10..-.30), sea -.95. The boat stays near the origin, the sea runs past under it.
Hull 17.45 x 3.8 m, wheelhouse x +-1.14, z .40..2.90, floor 0, sill .98, head 1.80, roof top about 2.09, side doors z .55..1.21. Colour (navy, white wheelhouse) is our choice, not verified. Pennant number of the destroyer left out on purpose.

## Riding the boat (do this for everybody and everything on board)
```js
const S=c.set, r=await c.actor('roger'), a=S.anchors.wheel;
S.ride(r);                                   // right after c.actor(), before look/pose/grab
r.place(a[0],a[2],a[3]).pose('helm',{hub:1.06,r:.28,turn:()=>-S.wheelNow}); if(a[1])r.mountY=a[1];
c.before(t=>{S.setRoll(...);S.setHeading(...)});           // every frame, never only once if it moves
camera:t=>S.cam({pos:[..],target:[..],fov:36,focus:[..]},1)  // boat coordinates in, world out
```
* After `ride` : **place, path, mountY = boat coordinates (the anchors). look, grab, contact, reach, aim targets = world points**, as everywhere in core.js. A point fixed to the boat is `t=>S.toWorld([x,y,z])` (function, not a constant). `S.toBoat(p)` is the inverse. Tested with roll -30..+30 and heading: hand and eyes stay put to the millimetre.
* `S.ride(obj)` also takes props (Object3D). `S.ride(c,y)` sets the height at once. The actor is released by core.js at the end of the shot.
* Crowd: `const cr=await makeCrowd(['soldier1','soldier3'],46,{hat:true}); S.rideCrowd(cr); c.after(t=>cr.update(t))` seats everybody on `S.deckPlaces` (yacht) or `S.places` (cabin); third argument = first place used.
* `S.cam(o,lean)`: lean 1 = the camera is bolted to the boat and the horizon tips; 0 = the position rides, the horizon stays level (the boat tips). A camera without `S.cam` stands still over the sea. `focus:()=>eyesOf(a)` is a world point: add `focusWorld:true` if you pass an array.
* People who are NOT on the boat use `S.worldAnchors` and plain core.js (`mountY`), no `ride`.

## yacht: states
| state | what is there | key light |
|---|---|---|
| evening | masts, furled sails, tea table, ensign, mugs | gold from port, low |
| grey | same, no ensign, overcast (Sept 1939) | flat, cool |
| mud | the bare hull leaning in the creek, reeds, plank path | low sun from port |
| channel_out | stripped 1940 boat, smoke on the horizon ahead, burning cruiser on the port side | hazy, front starboard |
| harbour | destroyer on the starboard side, pier with men, wrecks, smoke | sun behind the destroyer: the yacht lies in her shadow |
| channel_home | empty sea, smoke astern, fighter | behind, starboard |
| ramsgate | harbour mouth, lighthouse, cliff, terraces | low gold from starboard quarter, lights the town |
| quay | stone quay on starboard, plank, trawler, houses | low gold from port |
Match cut of s05b05: hint `mud_wide` (mud) and `this_one` (evening) are the same camera.

## yacht: controls (plain values, all deterministic)
`setRoll(deg)` + = port side down · `setPitch(deg)` + = bow up · `setHeave(m)` · `setHeading(deg)` + = to port · `setOffset(x,z)` · `setBob(0..2)` ambient motion · `setWheel(rad)` + = to port, see note · `setWash(0..1.5)` bow wave and wake · `setTravel(m)` (default speed x t; needed for stops) · `setLine(1..0)` mooring line to the destroyer, 0 = in the water · `setAway(x,z)` moves the destroyer away · `setFire(0..1)`, `setCruiser(x,z,yaw)` · `setShore(z)` distance of the harbour mouth (58) · `cut('front','roof',...)` hides wheelhouse parts for the lens (front back port star roof inside), `cut()` = all back; hints with a `cut` list need it.
Note on the wheel: `setWheel(+)` turns the top of the wheel towards port (+x), which is the way the boat turns in `setAttack({turn:+1})`. The pose `helm` counts the other way round (+ = clockwise as he sees it), so give it `turn:()=>-S.wheelNow` (`S.wheelNow` = angle of this frame, attack included).
**Attack**: `S.setAttack([{T,turn:1}])` once in setup. T = film time at which the nose comes up. turn +1 port, -1 starboard, 0 none. Included: dive from astern (visible 9 s before T), nose lift, guns T+.02..1.05, two rows of splashes T+.2..1.25 along the side the boat has just left, boat heels outwards 22 deg, turns 34 deg and shifts 3.7 m from T+.12, wheel spins, plane passes over at about T+1.1 and climbs. Options `heel, pass (height), dive, from (side slant), miss, v, lead, tail, dodge:false, guns:false`. `S.planePos(t)` for looks and focus. `S.planeScale`. Own path: `S.setPlane({pos:t=>[..],dir,bank,fire})`. Own rows: `S.bullets([{t0,dt,from:[x,z],to:[x,z],rows:2,gap,h}])` (call after setAttack).
Objects: `S.D.wheel, hatchCover, rails, wheelhouse`, `S.props.mugA/mugB` (B is Brian's), `S.X.<part>` whole groups (masts, peace, war, fend, flag, cruiser, destroyer, dunkirk, shore, quay, mud, smokeH, smokeA). Use `c.touch`/`c.hide`.

## yacht: anchors (`S.anchors`, boat coordinates)
wheel, beside_wheel, beside_wheel_star, behind_wheel, door_port, door_star, bow, bow_look_aft, stern, stern_fwd, rail_port, rail_star, rail_port_aft, rail_star_aft, hatch_mouth, hatch_climb (chest out of the hatch), hatch_climb2, hatch_out, hatch_sit, roof_hand (on the coach roof behind the wheelhouse), trunk_stand, tea_a, tea_b (stools, `seat:.44`), rope_coil, cleat_star, evening_couple_a/b, step_between, deck01..deck54.
`S.deckPlaces[i]` = {x,y,z,yaw,pose,opts}: 1-10 fore deck, 13-17 side decks, 18-23 coach roof, 24-34 after deck, the rest sitting; 47-54 fill the last gaps.
`S.targets` (boat coordinates, use with toWorld): wheel_hub, roof_palm, mug_a, mug_b, tea_middle, aft_window, cleat, compass, throttle, empty_side.
`S.worldAnchors`: officer, rail1-3, ladder_top/mid/foot, net_a, net_b, cruiser1-5, quay_officer, quay_foot, quay_queue1-3, mud_a, mud_b.
Hints: evening_beauty this_one tea tea_top tea_wide · mud_wide mud_knock · out_wide out_smoke deck_side cruiser cruiser_hand pipe · harbour_in under_wall wall_up from_rail officer climb hatch_down let_go slide_out · deck_above deck_above34 wheelhouse wheelhouse_plane wheel_hands soldier_point astern dodge dodge_deck heel_front heel_rail roof_hand · ramsgate_in ramsgate_faces ramsgate_heel · quay_wide quay_petty quay_hatch quay_alone. heel_rail, dodge_deck, ramsgate_heel are meant for `S.cam`.

## cabin (filling, full)
Cut open on the port side, camera on +x. Sole y 0, deck 2.0, water 1.05. Same `ride`, `cam`, `toWorld`, `setRoll/Pitch/Heave/Bob`; `setLamp(k)`, `setShaft(k)` (daylight in the hatch).
`S.places[0..24]` in the order in which she fills (show the first n), `anchors` c01..c25, roger, soldier_l, soldier_r (Roger squeezed between two), bath, bath2, steps_top, steps_foot, saloon. Settee `seat:.46`. Place 4 is the bath tub. Places 23-25 stand; leave them for Roger's trio.
Hints: cutaway (best), cutaway_wide, cutaway_close, saloon, bath, bow_cabin, roger, steps.

## Cost (1080p, second draw, machine shared with two other heavy jobs, load 5-6)
Set alone: 1.9-2.8 s in all states. With 1-3 full characters 2.5-3.7 s. With a crowd of 46 (2.9 M triangles) 4.8-10.7 s, cabin with 22 men 3.6-5.8 s. For wides use lod characters, and leave out of `deckPlaces` whoever is out of frame.

## Limits
* Quay houses are painted boxes: aperture .25+ when they stand behind a head. Ramsgate is a free composition of pier, lighthouse, arches and terraces, not a survey.
* The sea reflects sky, yacht hull and destroyer/quay wall, not people, plane or fire. The hull throws no shadow on the water.
* The wake does not bend much in a turn; do not hold a high wide on it for more than 3 s after the dodge.
* The net and ladder hang still. The rope line has no knot. No doors in the wheelhouse.
* In `harbour` faces need the camera-side light (rimI is 1.7, or `face:{fill}`): everything is in the destroyer's shadow.
* Horizon smoke is a flat card: do not move the camera more than about 100 m.
* `cutaway_wide` shows the empty ends of the hull; prefer `cutaway`.
### Titanic sets: cost and limits
Set alone, 1080p, machine shared (load about 6 on 2 cores), `evidence_l/timing_titanic.json`: nightsea 1.7-2.1 s (wave with spray 3.4), boatdeck 2.0-2.4, deep 2.8-3.0 (blast 3.2), home 1.7-3.1, desk 1.7-2.0. Each full character adds .3-1 s.
* MEMORY: about ten full characters at once crash the browser (machine limit). Fill the hull with `chars/crowd.js`, not with thirty `actor()` calls.
* `board` was tested with a dressed core.js actor (roll +-7 degrees: feet, look, hand). It has not been through a complete shot file, because audio/timeline.json did not exist yet.
* The ship is made for night: the bow is under water in every state, the bridge front is plain. Keep `ship` cameras at 25 m or more.
* The falling funnel passes through the superstructure in the last quarter: the spray hides it, cut on the splash.
* `nightsea.high`: the Milky Way lies in the water around the raft; below 15 m camera height the hull planks look coarse.
