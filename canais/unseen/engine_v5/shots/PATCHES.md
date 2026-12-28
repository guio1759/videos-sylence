# Runtime fixes made by the shot team (originals in shots/backup/)
1. chars/animals.js, eyelids: `eul(-.66+cl_*1.98,0,0)` -> `eul(-.66+Math.min(cl_,1)*1.52,0,0)`. With closure 1 (sleep, curl, blinks) the lid shell turned past the eye and showed the lower half of the open eye. API unchanged.

# Framework, finishing pass (originals in shots/backup/td/)
2. **Order independence.** Every shot starts from the pristine state of its set and its actors, whatever was drawn before.
   * `core.js` `pristine()/restoreSets()`: transforms, visibility, lights, materials of all set objects, plain fields of the set/camp/tents (flap, fire, flagUp, cloudT...) and the global uniforms are recorded when a set is loaded and put back before each shot. Typewriter and letter go back to blank paper.
   * `resetActor()`: grips, hood, mittens, hat, wear, eyes, cry, tears, wrapped methods, seed, lift, bones, morphs, braids offset.
   * `sets.js`: lantern light and kettle steam are switched off outside the tent; tent interiors no longer appear on the beach; the other tent's light map is reset. `sets2.js`: `setTracks(null)` on the snowfield. `world.js`: footprint signature covers the whole list; environment maps are freed.
   * `pose()` runs two rounds, so `c.at()`, `eyesOf()`, socks read in `before/after` hooks always belong to this frame (also with one actor).
   * Proof: `python3 order.py [scenes]` (everything the renderer reads, alone vs shuffled) and `order.py --pix 4` (real pictures). Run it after touching the framework.
3. `braids(a)` (kit_bed.js) used to stay on for all later shots. It now lives in core.js; every Ada gets 2 cm by default, `braids(a)` = 3 cm, `braids(a,0)` = off.
4. **Light on the faces.** `chars/materials.js`: character-only uniforms `LOOK.fill` (soft light from the lens side, w = small constant light in the eyes) and `LOOK.fx` (skin gain, highlight shoulder: skin and white cloth never clip). One constant value per shot in `facelight.json`, measured on face pixels: `python3 face.py solve [scenes]` then `python3 face.py collect`. Target ranges per light state: `RANGE` in face.py. A shot overrules it with `face:{gain,fill,eye,col}`. Changed the lighting or framing of a shot? Solve its scene again.
5. `lib.py` Page: lost WebGL context, exceptions and black/uniform pictures -> new browser, drawn again; browser restarted every 5 shots or 150 pictures. Intentionally black shot: `black:true`.
6. `render.py`: fingerprint covers every bundled module (kit_bed.js, helpers imported from other scenes, core, sets, chars), set geometry/textures, font, facelight.json. `--size 960x540` -> out/960x540/ ; `join.py all 960x540` -> out/film_960x540.mp4 ; `sheets.py film.mp4 prefix` -> contact sheets.
7. s01_04: breath smaller, below the muzzle and drifting to the side.
8. Scene files touched in the finishing pass: s01_04 (breath), s02_08 (`braids(a,8)`: a piece of braid stuck out of the blouse), s04/s05 `breath()` (never veils a face that looks into the lens), s04_15 (Knight's coat hidden: grey ghost in the blizzard light), s12_10 (caption moved off the photograph).
9. `render.py --stamp`: accept finished pictures after a change that cannot alter them.

# Round 2, shared label style (s02/s03/s11/s12 animator)
10. `core.js` `drawText()`: every `kind:'label'` now has one look: 66 px at 1080p (was 46-54), warm white, dark halo in two passes, faint dark smudge behind. `size/color/shadow` written in a shot are ignored for labels; use `raw:true` to opt out. New optional fields `font`, `weight`, `back`. Titles unchanged. Round-1 file: `backup/r2A/core.js`.

# Round 2, s01 animator
11. `core.js` `ctx.gunfire()`: the flash is a ragged flame that starts at the muzzle (was a detached white oval), two pictures, less white. Affects every shot that fires (s01, s07, s09): look at those frames again. Round-1 file: `backup/r2D/core.js`.
12. s01 was renumbered (16 -> 18 shots). `facelight.json`: old s01 keys removed, only s01_07 and s01_16 set. Do not run `face.py collect` with an older log/face_solve_s01.json.
13. s01.js exports `press(c,bear,{depth,flank})` (tent wall pushed in from outside, copy of the wall mesh, the set is untouched) and `floorBed(c,ada)`.

# Preflight before the final render (originals in shots/backup/pre/)
14. **Skin in coloured light.** `LOOK.skin` (rgb light, w): the hue of the skin goes back towards its own albedo, so brown skin no longer turns grey-white in snow light; fur, cloth and snow keep the blue. Table `SKIN` per state in core.js, `face:{skin:[r,g,b,w]}` in a shot wins. `KNEE` = highlight shoulder per state, lower by the stove (cheeks, eyelids) and in cold light. Face light solved again for the whole film with darker targets in cold light (`RANGE` in face.py).
15. `post.js` grade `shoulder` (0 = off): highlight roll-off of the whole picture. Used by sept1923_morning (white wall in s12).
16. Parka: the painted grain is softened (`material.userData.soft`, only ada_island): no more wood-grain swirls in close-ups. Skirt mesh unchanged.
17. Leaks closed: the master's cap stayed in his hand in later shots, Bennett's toe kept the deformed mesh of s02_16. `resetActor` now restores meshes/materials and removes whatever a shot hung on the body.
18. Speed: texture anisotropy 2 (was 4-8), browser restart every 8 shots/260 pictures, s12_09/10/11 at step 12 (camera does not move).
19. `freeze.py make|check|thaw`: list of the files a picture depends on. render.py (final size) stops if one of them changed.
20. Round-1 pictures moved to out/shots_r1 and out/960x540_r1 (old shot numbers would have broken join.py).

# After the second visual QC
21. Skin correction is per character: `PALE` men (Knight, Crawford, Maurer, Galle, Noice...) take 30 % of it. New SKIN entries for sept1921_dusk, autumn1921, sept1923_morning, summer1922_to_winter, may_midnight_sun, papers1924. Proof sheet: review/skin_consistency.jpg (dev/skin.py + dev/skins.py).
22. Shot field `catchAt:[x,y]` moves the eye highlight. `noBars(c)` (kit_bed.js): tent poles throw no shadow on the bed (s07/s08).
23. Shots changed: s01_01 label, s02_07, s02_19, s04_08/09/11/17, s05_03, s07_08/10, s08_05, s09_05, s10_03, s10_04, s10_19-22 (palm 20 cm higher).

# Delivery block, 28/12
24. s01_11: stovepipe and smoke of the other tent hidden (it read as a hook on the muzzle). Only this shot was drawn again.
25. `dev/up.sh`: upload version with /usr/bin/ffmpeg (preset slower, tune animation: measured better than film or none on opening, blizzard, fog and dark tent).
26. `shorts.py` + `shorts2.py`: vertical shorts drawn from the 3D scenes. They only read the film files (own bundles dist/v_*.js, own frames), so freeze.json stays valid. Framing is solved per segment into v916.json; corrections in v916_hand.json. `solve [shots]` -> `look s1` -> `render` -> `make s1` -> `sheet s1`.
27. `s97.js` + `thumbs.py [-r]`: the two thumbnails (own scene file, not part of the film).
