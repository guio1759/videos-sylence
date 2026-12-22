"""Fotos do Commons via commons.wikimedia.org/w/thumb.php (22/12/2026: upload.wikimedia.org e as APIs deram 429; thumb.php respondeu 200).
Uso: python3 fotos_thumbphp.py "chave=Nome do arquivo.jpg" ... (salva fotos/<chave>.jpg, largura 1280)"""
import sys, subprocess, urllib.parse, time
for arg in sys.argv[1:]:
    key, name = arg.split("=", 1); q = urllib.parse.quote(name.replace(" ", "_"))
    r = subprocess.run(["curl", "-s", "-L", "-o", f"fotos/{key}.jpg", "-w", "%{http_code}", "-A", "EmpireMathBot/1.0 (https://github.com/guio1759/videos-sylence)",
                        f"https://commons.wikimedia.org/w/thumb.php?f={q}&w=1280"], capture_output=True, text=True)
    print(key, r.stdout); time.sleep(3)
