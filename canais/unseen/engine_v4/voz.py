import base64,json,os,urllib.request,concurrent.futures as cf,hashlib
from story import L
k=open(os.path.expanduser("~/.secrets/gtts_key")).read().strip(); os.makedirs("vo",exist_ok=True)
def f(t): return f"vo/{hashlib.md5(t.encode()).hexdigest()[:10]}.wav"
def one(t):
    if not t or os.path.exists(f(t)): return
    b={"input":{"text":t},"voice":{"languageCode":"en-US","name":"en-US-Chirp3-HD-Algenib"},"audioConfig":{"audioEncoding":"LINEAR16","sampleRateHertz":44100,"speakingRate":0.95}}
    d=json.load(urllib.request.urlopen(urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":k}),timeout=90)); open(f(t),"wb").write(base64.b64decode(d["audioContent"]))
if __name__=="__main__":
    with cf.ThreadPoolExecutor(4) as e: list(e.map(one,[x[0] for x in L]))
