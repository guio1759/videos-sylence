import sys, concurrent.futures as cf, os
sys.path.insert(0,'/home/claude/videos-sylence/toolkit/common'); import cfimg
S=("simple 2D cartoon illustration, thick clean black outlines, flat bold colors, webcomic style, expressive exaggerated faces, "
   "Brazilian lower middle class house, vertical composition, no text, no letters, no speech bubbles. ")
KID="a skinny 14-year-old boy with a simple round pale face, big round eyes, messy short black hair, wearing an orange hoodie"
MAE="a chubby Brazilian mother in her forties with curly brown hair tied in a high bun, round face with rosy cheeks, gold hoop earrings, purple floral dress"
VO="a tiny old Brazilian grandmother with white hair in a bun, round glasses, blue cardigan"
DOG="a caramel-colored Brazilian mutt dog with one floppy ear"
P={
'hook': f"{MAE} standing in a dark bedroom doorway at night, smiling way too wide with sharp teeth, glowing red eyes, holding a flip flop, eerie red backlight; {KID} in bed in the foreground terrified under the blanket",
'chinelo': "a pair of blue rubber flip flops on a wooden bedroom floor at night, one flip flop lying upside down with the sole facing up, cold blue moonlight beam, ominous, close-up",
'vo': f"{VO} writing in an old worn notebook at a kitchen table at night, warm yellow lamp light, serious face, coffee cup",
'mae_brava': f"{MAE} in a bright kitchen during the day, angry funny face, raising a flip flop like she is going to throw it, warm sunny light, comedic",
'cama': f"{KID} sitting up in bed at night holding the blanket, terrified, looking at the closed bedroom door, a red digital alarm clock on the nightstand, blue moonlight",
'porta': "a closed wooden bedroom door seen from inside a dark bedroom at night, warm light coming through the gap under the door with the shadow of two feet standing behind it, tense",
'dog': f"{DOG} in a dark hallway at night growling with teeth showing and fur raised, staring at a bedroom door, dramatic low angle",
'cozinha': f"{MAE} wearing pajamas standing in a dark kitchen at night holding a glass of water, confused and worried face, light from the open fridge",
'mae_game': f"full body front view of {MAE}, standing straight facing the viewer, neutral polite smile, arms down, wearing flip flops, plain flat light beige background, centered",
'fresta': f"extreme close-up of the face of {MAE} peeking through a narrow door gap in the dark, smile far too wide, glowing red eyes, creepy",
'manha': f"bright sunny kitchen in the morning, {MAE} smiling too wide with slightly red eyes, singing and stroking the hair of her terrified tall 15-year-old son sitting at the breakfast table, unsettling",
}
def run(k):
    out=f"img/{k}.jpg"
    if os.path.exists(out): return k
    try: cfimg.gen(S+P[k],out,8,style=False); return k
    except Exception as e: return f"ERR {k} {e}"
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(run, list(P) if len(sys.argv)<2 else sys.argv[1:]): print(r)
