# baixa de novo os vídeos do Pixabay usados (ids em vidcred.json) para vid/<id>.mp4
import json, os, urllib.request
K = open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip(); os.makedirs("vid", exist_ok=True); H = {"User-Agent": "Mozilla/5.0"}
for i in json.load(open("vidcred.json")):
    if os.path.exists(f"vid/{i}.mp4"): continue
    h = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://pixabay.com/api/videos/?key={K}&id={i}", headers=H), timeout=60).read())["hits"][0]["videos"]; f = h["large"] if h["large"].get("url") and h["large"]["width"] <= 2560 else h["medium"]
    open(f"vid/{i}.mp4", "wb").write(urllib.request.urlopen(urllib.request.Request(f["url"], headers=H), timeout=200).read()); print(i)
