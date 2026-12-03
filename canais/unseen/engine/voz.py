import base64,json,os,urllib.request,sys,subprocess,concurrent.futures as cf
sys.path.insert(0,'.'); import importlib; S = importlib.import_module(os.environ.get('SCR','script')).S
k=open(os.path.expanduser("~/.secrets/gtts_key")).read().strip()
VOICE=sys.argv[1] if len(sys.argv)>1 else "en-US-Chirp3-HD-Algenib"; RATE=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
os.makedirs(os.environ.get("VO","vo"),exist_ok=True)
def one(i):
    out=f"{os.environ.get('VO','vo')}/{i:03d}.wav"
    if os.path.exists(out): return
    body={"input":{"text":S[i][1]},"voice":{"languageCode":"en-US","name":VOICE},"audioConfig":{"audioEncoding":"LINEAR16","sampleRateHertz":44100,"speakingRate":RATE}}
    r=urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":k})
    d=json.load(urllib.request.urlopen(r,timeout=120)); open(out,"wb").write(base64.b64decode(d["audioContent"]))
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(one,range(len(S))))
tot=0
for i in range(len(S)):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{os.environ.get('VO','vo')}/{i:03d}.wav"])); tot+=d
print("total voice",round(tot,1))
