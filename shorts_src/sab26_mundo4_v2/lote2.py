import sys;sys.path.insert(0,'/home/claude/m5')
from cf import gen
from concurrent.futures import ThreadPoolExecutor
I='/home/claude/m5/i/'
ST="Same art style as the reference image: modern animated feature film illustration, thin clean ink outlines, soft painterly shading. Full-bleed illustration that fills the entire tall vertical frame from edge to edge, detailed painted background everywhere, no black bars, no borders. Clothing is plain: no logos, no letters, no numbers, no text anywhere. Cinematic lighting, rich colors. "
BM="the curly-haired boy from the reference image (Bento, 8 years old, white t-shirt, blue shorts)"
BA="the curly-haired bearded football player from the reference image (Bento, 28 years old, sky-blue football shirt with white sleeves, white shorts)"
FL="wearing football shirts with thick horizontal red and black stripes and white shorts"
S={
'adulto':(['menino'],"Full body character portrait of the same boy grown up: Bento at 28 years old, athletic Brazilian football player, same face and big brown eyes, same very curly dark brown hair but shorter, short stubble beard, plain sky-blue football shirt with white sleeves, white shorts, sky-blue socks, standing, simple warm background."),
'gancho':(['menino'],"Extreme close-up seen from above: the chubby bare forearm of a newborn baby lying diagonally on a soft white blanket, palm up, inner wrist and inner forearm facing the viewer, wide area of bare smooth skin in the center of the image, golden magic light glowing around the wrist and golden sparks flying, dark blue hospital room around. No other people."),
'vazio':(['gancho'],"The same baby forearm and blanket seen from above, same composition and same art style, but without any glow or sparks: cold sad blue night light, bare empty skin on the wrist."),
'gemeos':(['menino'],"Christmas dinner in a cozy Brazilian home at night: two identical 10 year old twin brothers with short straight dark hair, standing side by side behind the dinner table, facing the viewer, arms crossed, glaring sideways at each other. The left twin wears a plain dark green football shirt, the right twin wears a plain white football shirt with black collar. Big decorated Christmas tree with glowing lights behind, roast turkey and food on the table. Funny mood."),
'pulseira':(['menino'],"Funny scene in a cozy living room: a nervous sweating young man in a grey t-shirt sits on a sofa facing the viewer and covers his wrist, which has a big white sweatband, with his other hand. Right behind him stands his big mustached father, in a plain black football shirt with one white diagonal sash, arms crossed, looking down at the wrist with suspicion."),
'parto':(['menino'],"Hospital room at night: a young Brazilian mother with curly dark hair in bed holds a newborn baby wrapped in a blue blanket, looking worried at a big old television mounted on the wall in the upper half of the image. The television screen is large, faces the viewer frontally and is plain flat bright green. Warm lamp light."),
'escola':(['menino'],"School courtyard in Brazil, sunny morning: in the front, "+BM+" sits alone on a bench, sad, hiding his bare wrist with his other hand. Behind him, a group of five happy kids in white school shirts raise their forearms proudly in the air, wrists facing the viewer."),
'desenha':(['menino'],"Early morning golden sunlight through a bedroom window: "+BM+" sits at a small wooden desk, concentrated, tongue slightly out, holding a blue ballpoint pen and drawing on the inside of his left forearm. The forearm rests on the desk in the foreground, palm up, large, skin still bare."),
'pia':(['menino'],"Night, dim bathroom: "+BM+" stands at a white sink, crying silently, water from the tap runs over his forearm and washes away blue ink, blue ink stains swirl in the sink water. Mirror on the wall shows his sad face. Cold blue light."),
'mae':(['menino'],"Tender scene in a humble Brazilian kitchen, warm golden light: a young mother with long curly dark hair and a yellow dress kneels in front of "+BM+", holds his forearm gently and draws on his wrist with a blue ballpoint pen, smiling with tears in her eyes, the boy looks at her with wonder. Close shot."),
'time':(['menino'],"A dirt football pitch in a Brazilian hillside favela neighborhood at sunset, colorful houses behind: a ragtag team of seven smiling kids covered in mud, all in plain sky-blue t-shirts, stand arm in arm like a team photo facing the viewer, "+BM+" in the center but also wearing a plain sky-blue t-shirt, holding an old worn ball. A crooked wooden goal behind."),
}
def f(k):
    r,p=S[k]
    for sd in (None,7,21):
        if gen(ST+p,I+k+'.jpg',model="@cf/black-forest-labs/flux-2-dev",refs=[I+x+'.jpg' for x in r],seed=sd): print(k,'ok',flush=True); return
if __name__=='__main__':
    ks=sys.argv[1:] or list(S)
    if 'gancho' in ks: f('gancho'); ks.remove('gancho')
    with ThreadPoolExecutor(3) as e: list(e.map(f,ks))
