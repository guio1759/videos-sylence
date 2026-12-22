import base64,json,os,urllib.request,subprocess
L=["Look at this photograph. July, eighteen ninety seven. Everybody looks at the balloon.",
"Now count the men. One. Two. But three men flew in it.",
"The third one is standing here. His name is Nils Strindberg. He is twenty four years old. And in three months, he will be dead.",
"He takes the picture. He puts the film away. And they start to walk.",
"The food is that way. So they pull, for days. But the ice under their boots is moving too. The other way.",
"They walk forward. And the ice carries them back.",
"In October, they reach an island. And there, it ends. The snow comes down on the tent. On the boat. On a small tin box.",
"And then, nothing. For thirty three years.",
"Until somebody opens the box.",
"This is the picture that was inside. And now you know who was standing behind it."]
k=open(os.path.expanduser("~/.secrets/gtts_key")).read().strip(); os.makedirs("vo",exist_ok=True)
for i,t in enumerate(L):
    b={"input":{"text":t},"voice":{"languageCode":"en-US","name":"en-US-Chirp3-HD-Algenib"},"audioConfig":{"audioEncoding":"LINEAR16","sampleRateHertz":44100,"speakingRate":0.93}}
    d=json.load(urllib.request.urlopen(urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":k}),timeout=90))
    open(f"vo/{i}.wav","wb").write(base64.b64decode(d["audioContent"])); print(i,subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vo/{i}.wav"]).decode().strip())
