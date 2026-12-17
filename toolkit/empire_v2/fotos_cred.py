import sys, json, re, subprocess, time, html, urllib.parse
cf="fotos/creditos.json"
try: C=json.load(open(cf))
except: C={}
for arg in sys.argv[1:]:
    key,name=arg.split("=",1); page="https://commons.wikimedia.org/wiki/File:"+urllib.parse.quote(name.replace(" ","_"))
    h=subprocess.run(["curl","-s","-A","EmpireMathBot/1.0 (https://github.com/guio1759/videos-sylence)",page],capture_output=True,text=True).stdout
    i=h.find('Author</td>'); art=re.sub(r"\s+"," ",html.unescape(re.sub('<[^>]+>',' ',h[i+11:i+700]))).strip() if i>0 else "?"
    art=re.split(r" from | Camera location| \(|  ",art)[0].strip()[:50]
    lic=re.search(r'(CC[ -]BY(?:[ -]SA)?[ -]\d\.\d|CC0|Public domain|public domain)',h)
    lic=lic.group(1).replace("-"," ") if lic else "?"
    C[key+".jpg"]={"credit":f"Photo: {art} / Wikimedia Commons, {lic}","page":page}; print(key,"|",art,"|",lic); time.sleep(2)
json.dump(C,open(cf,"w"),indent=1)
