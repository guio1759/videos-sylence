"""Google Cloud Chirp 3 HD, cached takes. Key is read from ~/.secrets/gtts_key and never written anywhere."""
import base64,json,os,urllib.request,urllib.error,hashlib,time
K=open(os.path.expanduser("~/.secrets/gtts_key")).read().strip(); C="/home/claude/work/takes"; os.makedirs(C,exist_ok=True)
U="https://texttospeech.googleapis.com/v1/text:synthesize"
IPA={"Lightoller":"ˈlaɪtɑːlɚ","Ramsgate":"ˈræmzɡeɪt","Dunkirk":"dʌnˈkɜːrk","Iñupiat":"ɪnˈjuːpiæt","Wrangel":"ˈræŋɡəl","Galle":"ˈɡæli","Maurer":"ˈmaʊrər","Noice":"nɔɪs"}
GB={"Lightoller":"ˈlaɪtɒlə","Dunkirk":"dʌnˈkɜːk"}   # en-GB rejects a final r
def say(text,voice,rate=1.0,take=0,pron=True):
    """voice = "Algenib" (en-US) or "en-GB:Orus" (locale:name). text may hold Chirp pause tags ([pause short] [pause] [pause long]). take = any int, a new roll of the same line."""
    f=f"{C}/{hashlib.md5(f'{text}|{voice}|{rate}|{take}|{pron}'.encode()).hexdigest()[:14]}.wav"
    if os.path.exists(f): return f
    lo,vn=voice.split(":") if ":" in voice else ("en-US",voice)
    i={"markup" if "[pause" in text else "text":text}
    p=[{"phrase":k,"phoneticEncoding":"PHONETIC_ENCODING_IPA","pronunciation":v} for k,v in (GB if lo=="en-GB" else IPA).items() if k in text]
    if p and pron: i["customPronunciations"]={"pronunciations":p}
    b={"input":i,"voice":{"languageCode":lo,"name":f"{lo}-Chirp3-HD-{vn}"},"audioConfig":{"audioEncoding":"LINEAR16","sampleRateHertz":48000,"speakingRate":rate}}
    for a in range(5):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(U,data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":K}),timeout=90)); break
        except urllib.error.HTTPError as e:
            m=e.read()[:300].decode()
            if e.code in(429,500,503) and a<4: time.sleep(5*(a+1)); continue
            raise RuntimeError(f"{e.code} {m}")
    open(f,"wb").write(base64.b64decode(d["audioContent"])); return f
