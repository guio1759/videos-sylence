"""1/3 BUSCAR — efeitos sonoros CC0 no Openverse (5 mi de áudios, sem chave), baixa, limpa e guarda em assets/sfx.
Aprendido do vídeo de referência de 29/11/2026 (Openverse + encaixe no frame + "ouvido").
Uso:
  python3 sfx_busca.py "glitch transition" [n=5]          -> lista candidatos (título, duração, licença, link)
  python3 sfx_busca.py "glitch transition" 5 --baixar nome -> baixa o melhor (curto, CC0) como assets/sfx/<nome>.wav
  python3 sfx_busca.py --id <openverse_id> nome            -> baixa um candidato específico
Só licença CC0 (sem crédito obrigatório); o crédito vai mesmo assim para assets/sfx/CREDITOS.md.
O arquivo sai mono 44,1 kHz, silêncio cortado no começo/fim, pico em -1 dBFS, fade-out curto.
"""
import json, os, subprocess, sys, tempfile, urllib.parse, urllib.request
import numpy as np
from scipy.io import wavfile

SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx")
SFX = os.path.abspath(SFX); SR = 44100
UA = {"User-Agent": "videos-sylence/1.0 (sfx)"}


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def buscar(q, n=5, max_s=6.0):
    d = json.loads(_get(f"https://api.openverse.org/v1/audio/?q={urllib.parse.quote(q)}&license=cc0&page_size=20"))
    rs = [r for r in d.get("results", []) if r.get("url") and (r.get("duration") or 0) <= max_s * 1000]
    rs.sort(key=lambda r: (r.get("duration") or 99999))
    return rs[:n], d.get("result_count", 0)


def limpar(src, out, max_s=6.0):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), "-t", str(max_s), tmp], check=True)
    _, x = wavfile.read(tmp); x = x.astype(np.float32) / 32768
    a = np.abs(x); thr = a.max() * 0.02; idx = np.where(a > thr)[0]
    if len(idx): x = x[max(0, idx[0] - 220): min(len(x), idx[-1] + 2200)]
    x = x / (np.abs(x).max() + 1e-9) * 0.89
    f = min(len(x) // 4, int(0.08 * SR)); x[-f:] *= np.linspace(1, 0, f)
    wavfile.write(out, SR, (x * 32767).astype(np.int16)); os.remove(tmp)
    return len(x) / SR


def baixar(r, nome):
    raw = tempfile.mktemp(suffix="." + (r.get("filetype") or "mp3"))
    open(raw, "wb").write(_get(r["url"]))
    out = os.path.join(SFX, nome + ".wav"); dur = limpar(raw, out); os.remove(raw)
    with open(os.path.join(SFX, "CREDITOS.md"), "a") as f:  # cai na tabela "Baixados pelo sfx_busca.py" (fim do arquivo)
        f.write(f"| {nome} | Openverse/{r.get('source','')} \"{r.get('title','')}\" – {r.get('creator','')} – CC0 – {r.get('foreign_landing_url','')} |\n")
    print(f"ok {out} ({dur:.2f} s)")
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--id":
        r = json.loads(_get(f"https://api.openverse.org/v1/audio/{a[1]}/")); baixar(r, a[2]); sys.exit()
    q = a[0]; n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 5
    rs, total = buscar(q, n)
    print(f"{total} resultados CC0 para '{q}'")
    for r in rs:
        print(f"  {r['id']}  {(r.get('duration') or 0)/1000:5.2f}s  {r.get('title','')[:50]}  ({r.get('source')})")
    if "--baixar" in a and rs:
        baixar(rs[0], a[a.index("--baixar") + 1])
