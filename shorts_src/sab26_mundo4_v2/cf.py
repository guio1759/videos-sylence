"""Imagens no Cloudflare Workers AI (grátis) com FLUX.2: gen(prompt, saida, w, h, refs=[arquivos], model=...)"""
import os,json,base64,subprocess,sys
R=lambda f:open(os.path.expanduser(f)).read().strip()
def gen(prompt,out,w=768,h=1344,refs=(),model="@cf/black-forest-labs/flux-2-klein-9b",seed=None,steps=None):
    c=["curl","-s","-m","180","-X","POST",f"https://api.cloudflare.com/client/v4/accounts/{R('~/.secrets/cf_account')}/ai/run/{model}","-H","Authorization: Bearer "+R('~/.secrets/cf_token'),"--form-string","prompt="+prompt,"--form-string",f"width={w}","--form-string",f"height={h}"]
    if seed: c+=["--form-string",f"seed={seed}"]
    if steps: c+=["--form-string",f"steps={steps}"]
    for i,r in enumerate(refs): c+=["-F",f"input_image_{i}=@{r}"]
    o=subprocess.run(c,capture_output=True).stdout
    try: d=json.loads(o); b=d["result"]["image"]
    except Exception: print("ERRO",out,o[:400]); return None
    open(out,"wb").write(base64.b64decode(b)); return out
