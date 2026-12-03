import sys, json, os, concurrent.futures as cf
sys.path.insert(0, "/home/claude/work/common"); import cfimg
STY = ("Dark atmospheric 2D illustration, flat graphic-novel style with clean shapes and subtle grain, "
       "muted desaturated palette of deep navy, teal and warm amber lamplight, heavy shadows, cinematic composition, "
       "eerie Brazilian countryside horror mood, no text, no letters, no logos, no watermark. ")
JU = "a 19-year-old Brazilian girl with light-brown skin and dark curly hair tied in a messy bun, wearing an oversized gray hoodie"
VO = "a small 75-year-old Brazilian grandmother with white hair in a bun, wrinkled kind face, wearing a faded blue floral nightgown and a wooden rosary"
def run(item):
    name, prompt = item
    out = f"img/{name}.jpg"
    if os.path.exists(out): return name, "skip"
    p = STY + prompt.replace("{JU}", JU).replace("{VO}", VO)
    for k in range(3):
        try: cfimg.gen(p, out, steps=8, style=False); return name, "ok"
        except Exception as e: err = str(e)
    return name, "ERR " + err
if __name__ == "__main__":
    items = json.load(open(sys.argv[1]))
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(run, items.items()): print(*r, flush=True)
