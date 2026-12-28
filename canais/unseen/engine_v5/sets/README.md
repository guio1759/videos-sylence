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
