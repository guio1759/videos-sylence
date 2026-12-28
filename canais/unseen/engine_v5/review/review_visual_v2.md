# Second visual QC: film_v2_previa.mp4 and current code

## Verdict
**Go for the final render after 3 MUST fixes.** All ten former blockers are gone as blockers: 9 solved, 1 partly. The 3 MUST items are small and local; two of them are skin colour.

| Area | v1 | v2 | Why |
|---|---|---|---|
| Characters | 5.5 | 6.5 | Better hands, fur, parka and bears, thinner Knight. Still: beards made of scales, helmet hair, kneeling skirt like a rug, skin colour changing between scenes. |
| Acting | 5.5 | 7 | Contacts now tell the story: rope, trap, book and cup, hands, hug. Still a little stiff; the collapse is only correct. |
| Cinematography | 6.5 | 7.5 | Strong opening with the bear on the canvas, fox under the snow, hug on Ada's face, clean step into the real photograph. |
| Sets / light | 7 | 7.5 | White house no longer burnt, water and ice better. Hard shadow bars on Knight's bed. |
| Technical cleanliness | 4 | 6.5 | No missing limbs or tutu in what I checked. Small clipping remains. |

## How this was checked, and limits
- All 17 v2 sheets; 111 stills rendered at 1080p and viewed reduced to 800x450; 12 motion strips; frames around 32 sound anchors.
- **The preview (19:40) is older than the code.** Preflight changed skin and light afterwards (PATCHES.md 14-16). Stills show the current code, strips show the preview. Skin was compared side by side.
- I cannot hear the mix. Measured on the preview: -14.0 LUFS, peak -1.1 dBFS. Mouths were not sampled again line by line.

## Former blockers
| v1 row | Result | What I saw |
|---|---|---|
| s04_08/11 arm at the pole | SOLVED | Forearm and grip visible, wave from the shoulder. (New skin problem: MUST 1.) |
| s05_09 diary hand | SOLVED | Real pencil grip, tip on the letters. |
| s08_08 hands | SOLVED | Her palm lies on the back of his hand. His hand is still big; acceptable. |
| s09_07 tutu run | SOLVED by framing | Waist up, bear readable behind. |
| s10_14 cap | SOLVED | No sleeve or cap through the face in the strip. |
| s10_21 "this tall" | PARTLY | Flat palm and both looks are there, but it is at his waist, close to his other hand. Understandable with the line. |
| s11_04 fold (now s11_05) | SOLVED | Both hands bring the page down, then press the crease. |
| s12_06/07 hug | SOLVED | No near-kiss in the strip. Ada's face is held. Best shot of the ending. |
| s12_09 arm | SOLVED | Hand on his far shoulder. |
| s12_09/10 real photograph | SOLVED | Colour drains, white, whole print. No blended faces. |

## MUST (3)
| # | Time | Shot | Problem | Minimal fix | Owner |
|---|---|---|---|---|---|
| 1 | 153.95-162.25 | s04_08, s04_09, s04_11 | The new skin correction turns Knight and Crawford brown. Knight (blue eyes) looks like another man than at 126 or 183. Not in the preview; seen in stills 155, 159, 161. At 159 Ada's profile is also too dark. | Lower the weight for these shots only: `face:{skin:[1.16,1,.76,.25]}` (state value is .78), then a still of each. Keep the state value for Ada alone in s05: it looks right there. If one value cannot serve Ada and the men, make the weight per character. | FW |
| 2 | 438.7-460.0 | s11_02, 04, 05, 07, 09 | Ada is pale pink, almost white, right after brown skin in s10; at 458.5 her hands are browner than her face. It looks as if she was whitened, in the scene about her reputation. `papers1924` has no entry in SKIN. | Add `papers1924`, start at `[1.10,1,.80,.6]`, lower the face gain about 15%, compare stills 444 and 458.5 with 416. | FW |
| 3 | 288.8-291.9 | s07_10 | The goose's black wingtip covers Ada's right eye for 3 s, during her proud line. It looks like a hole in her head. | Move the goose hand 15-20 cm away from her head, or fold that wing. Check 289.5, 290, 291.2. | AN s07 |

The skin and gain numbers above are starting values from reading `core.js`; I have not rendered them.

## SHOULD (cheap and visible), in this order
| # | Time | Shot | Problem | Minimal fix | Owner |
|---|---|---|---|---|---|
| 1 | 397.7-400.3 | s10_04 | Half-closed eyes show only bright white slits in the dark. Reads as possessed. | Close the lids fully from 398, or lower the `eye` light and bring the gaze down. | AN s10 |
| 2 | 180.4-181.9 | s05_03 | Ada's far hand dangles under her other sleeve like a third arm; Knight's shirt hem is an open ring with no legs under it. | Hide that hand behind him; move the frame up about 15% so the hem is out. | AN s05 |
| 3 | 295.6-301.2 | s07_13 | Hard dark shadow bars across Knight and the cover look like an error. Also faint at 288. | Turn off shadow casting of the tent poles for these shots. | SET |
| 4 | 63.9-66.7 | s02_07 | The mitten stands upright beside the kitten: two similar yellow shapes, one unreadable. | Lay the mitten flat on his palm, away from the kitten. | AN s02 |
| 5 | 393.5-397.7 | s10_03 | The end of the braid comes through her sleeve in black pieces (396). | Move the braid forward 3 cm: `braids(a,6)`. | AN s10 |
| 6 | 173.3-175 | s04_17 | Hands pink-white, face brown. | Same skin weight on hands as on face; solve with MUST 1. | FW |
| 7 | 311-314.5 | s08_05 | One eye has a highlight, the other is dead black; the eyes seem to look in two directions on his key line. | Move the highlight light so both eyes catch it. | AN s08 |
| 8 | 431.9-433.2 | s10_21 | Height gesture too low. | Raise the palm 20 cm, drop the other hand. | AN s10 |
| 9 | 91.8-93.3 | s02_19 | Suitcase seen edge-on, looks like a plank. | Turn it 40 degrees. | AN s02 |

If time is short, do 1 to 5 and stop.

## LEAVE
- Kneeling skirt like a rug with loose hem points (211-222): needs a new mesh.
- Beards like scales (145-147, 288, 313) and the master's rope hair: new meshes.
- Toe like a pink ball and clog slippers (62, 87): the idea reads.
- Fur cover still a high mound (238.5).
- Bowl hides Knight's mouth (230-231.5).
- Scissors small (358.5); hammer sound over a time-lapse (344.3).
- Knight's leaning head in the two-shots: no longer looks broken.
- Bears friendly from the front (11): the shadow and Ada's face carry the fear.
- Bennett's stiff shirt front (478.3).
- Print cross-fades into the end card (494.5).
- Credits: legible, small on a phone, and the full list is in the description.

## Sound against picture
All 32 anchors tested have a visible action near them. The five gaps from v1 that needed a picture source (snow knock, book and cup, puddle, knot, bead tin) are closed. The cap cue (417.06) starts when his hand rises, about 0.3 s before the cap lifts: harmless.

## Animators' ticks
Mostly honest. I disagree on three: s05_03 (hem and third arm are visible, not "mostly out of frame"), s07_10 goose "fixed" (wing over the eye), s02_19 suitcase "fixed" (hard to read).

## After the fixes
Render one 1080p still of each changed shot and look at the skin of every character next to one still from the scene before and after. No third full review is needed.
