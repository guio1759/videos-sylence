"""SOM DO RANKEADO (pedido do usuário 28/12/2026: "vc não tá usando efeitos nem musiquinhas... pegue os efeitos e musiquinhas
de vídeos do Sylence e do Contos, use os que achar melhor, e músicas virais; faz muita diferença"). Vale para TODO short do canal.
Medido nos shorts de 27 e 28/12 com o diretor_som: fundo 18 a 20 dB ABAIXO da voz = ninguém ouvia. Aqui: -13 sob a fala, -7 nas pausas.

É o som_vivo.Mix (o do Sylence) SEM o ambiente de estádio, com os sons do Contos junto e apelidos prontos.
  import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som, virais
  print(virais())                       # trilhas virais livres, das menos usadas para as mais usadas
  M = Som("voz_unica.wav", total)       # voz já posicionada no tempo, mono
  M.trilha("Monkeys_Spinning_Monkeys"); M.trilha("Hall_of_the_Mountain_King", ss=40, de=30.1)   # troca no re-gancho
  M.pensar(t0, 3)                       # contagem: tique que acelera + suspense, com a trilha abafada
  M.revela(t, forte=False)              # resposta/posição: silêncio curtinho + batida + brilho (forte = nº 1/última)
  M.aparece(t); M.troca(t); M.susto(t); M.pulo(t); M.erro(t); M.carimba(t); M.foto(t); M.explode(t); M.ev("nome", t)
  M.render("mixn.wav"); print(M.relatorio())
Regras: 2 trilhas por short (a 2ª entra no meio, com mais energia); 18 a 40 efeitos por minuto (sem contar tiques), cada um colado em algo que
APARECE ou se MEXE; nunca o mesmo som em seguida (os apelidos revezam sozinhos); nenhum efeito mais alto que a voz;
grito/criatura do Contos só se alguém em cena faz o som. Longos do canal seguem o SOM LIMPO (diretor_som)."""
import json, os, sys, subprocess, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import som_vivo as SV, musicas
from scipy.io import wavfile
SR = 44100; TD = os.path.join(AQ, "..", "..", "assets", "sfx_terror"); CAT = json.load(open(os.path.join(TD, "catalogo.json"))); _l = SV.sfxlib.load; _c = {}
def _load(n):
    if n in CAT:
        arq = os.path.join(TD, CAT[n]["arq"])
        if not os.path.exists(arq):   # clone enxuto (sem *.wav): baixa só o som pedido
            arq = os.path.join("/home/claude/sfx_terror", CAT[n]["arq"]); os.makedirs(os.path.dirname(arq), exist_ok=True)
            if not os.path.exists(arq): subprocess.run(["curl", "-sfL", "-o", arq, "https://raw.githubusercontent.com/guio1759/videos-sylence/videos/assets/sfx_terror/" + CAT[n]["arq"]], check=True)
        if n not in _c: _c[n] = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", arq, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]), np.float32)
        return _c[n]
    return _l(n)
SV.sfxlib.load = _load
# virais e livres (Kevin MacLeod, CC BY 4.0: crédito pequeno SÓ na tela, nos últimos segundos, com credito_tela())
VIRAIS = {"Monkeys Spinning Monkeys": "engraçado, fofo, bagunça", "Sneaky Snitch": "aprontando, mistério leve, quiz", "Fluffing a Duck": "bobo, fofo", "Hall of the Mountain King": "contagem que acelera, top 10, reta final (ss=60 já vem rápido)",
          "Scheming Weasel faster": "plano maluco, correria", "Carefree": "alegre, comida, viagem", "Run Amok": "caos, correria", "Local Forecast - Elevator": "espera, ironia", "The Path of the Goblin King": "aventura, fantasia", "Investigations": "detetive, pista",
          "Pixelland": "videogame", "Itty Bitty 8 Bit": "videogame", "Spazzmatica Polka": "comédia rápida", "Dance of the Sugar Plum Fairy": "mágico, delicado", "Merry Go": "parque, circo", "Hyperfun": "energia, esporte", "Hustle": "competição", "Quirky Dog": "malandro, animal"}
def virais():
    rec, todas = [], {}; ls = [l for l in open(musicas.LOG, encoding="utf-8").read().splitlines() if l.strip()]
    for i, l in enumerate(ls):
        for n in VIRAIS:
            if n in l: todas[n] = todas.get(n, 0) + 1; rec += [n] if i >= len(ls) - 40 else []
    return "\n".join(f"{n.replace(' ', '_')}: {VIRAIS[n]} (usos: {todas.get(n, 0)})" for n in sorted(VIRAIS, key=lambda n: todas.get(n, 0)) if n not in rec)
def credito_tela(*nomes): return "Música: " + " / ".join(n.replace("_", " ") for n in nomes) + ", Kevin MacLeod (CC BY 4.0)"
SV.FAM.update({"whoosh_grave": (-11, -7, .2), "swish_1": (-13, -9, .05), "swipe_rapido": (-12, -8, .1), "glitch_1": (-13, -9, .02), "obturador": (-13, -9, .02), "apito_curto": (-15, -11, .02), "explosao": (-6, -3, .05), "coracao_batida": (-9, -6, .02), "stinger_3": (-10, -7, .03),
    "tique": (-15, -11, .003), "tecla": (-17, -13, .003), "batida_media_1": (-9, -6, .1), "batida_media_3": (-9, -6, .1), "batida_grave_2": (-8, -5, .1), "riser_suspense": (-11, -7, None), "swell_stinger": (-11, -8, .5), "timpano_sobe": (-10, -7, None), "vidro_quebra": (-11, -8, .02), "porta_bate": (-10, -7, .03),
    "destranca": (-12, -9, .02), "metal_tine_1": (-13, -10, .02), "trovao_forte": (-9, -6, .3), "passagem_sombria_2": (-12, -9, .5), "luz_vento_estranho": (-13, -9, .6), "lorota_bolha": (-13, -9, .02), "lorota_bipe": (-14, -10, .02), "lorota_vento": (-13, -9, .15),
    **{f"lorota_tempo_{i}": (-14, -10, .01) for i in range(1, 6)}, **{f"lorota_nariz_{i}": (-13, -9, .05) for i in (1, 2, 3)}, **{f"lorota_verdade_{i}": (-10, -7, .02) for i in (1, 2, 3)}, "lorota_vinheta": (-11, -8, .05)})
class Som(SV.Mix):
    def __init__(s, voz, total): super().__init__(voz, total); s.n = {}; s.rev = 0
    def _vez(s, k, ls): i = s.n.get(k, 0); s.n[k] = i + 1; return ls[i % len(ls)]
    def aparece(s, t, k=0): s.ev(s._vez("ap", ["pop", "lorota_bolha", "swish_1", "pop", "lorota_nariz_2"]), t, k)
    def troca(s, t, k=0): s.ev("whoosh", t, k)
    def pulo(s, t, k=0): s.ev(s._vez("pu", ["lorota_nariz_1", "lorota_bolha", "lorota_nariz_3"]), t, k)
    def susto(s, t, k=0): s.ev(s._vez("su", ["stinger_3", "batida_media_1", "tambor_impacto", "batida_media_3"]), t, k)
    def erro(s, t, k=0): s.ev("buzzer", t, k)
    def carimba(s, t, k=0): s.ev("carimbo", t, k)
    def foto(s, t, k=0): s.ev(s._vez("fo", ["camera_click", "obturador"]), t, k)
    def explode(s, t, k=0): s.ev("explosao", t, k)
    def pensar(s, t0, dur=3.0, abafar=True):
        if abafar: s.abafa(t0, t0 + dur - .05)
        p = [0, 1, 2, 2.5] if dur >= 2.9 else list(np.arange(0, dur - .1, .5))
        for x in p: s.ev("tique", t0 + x * dur / 3.0, 2 if x >= 2 else 0)
        s.ev(s._vez("ri", ["riser", "timpano_sobe", "riser_suspense"]), t0 + dur)
    def revela(s, t, forte=False):
        s.rev += 1; s.drop(t); s.ev("boom" if not forte else "batida_grave_2", t, -2 if not forte else 0); s.ev(s._vez("re", ["lorota_verdade_1", "ding", "lorota_verdade_2", "brilho", "lorota_verdade_3"]), t + .24, 1)
        if forte: s.ev("torcida_comemora", t + .5)
    def _efeitos(s):   # trava: nenhum efeito passa da voz (envelope de 0,1 s até -1 dB)
        f = super()._efeitos(); e = np.sqrt(np.convolve(f ** 2, np.ones(4410) / 4410, "same")); return (f * np.minimum(1, s.rv * 10 ** (-1 / 20) / (e + 1e-9))).astype(np.float32)
    def render(s, out):
        x = s.v + s._musica() + s._efeitos(); x /= max(1, np.abs(x).max() / .98); r = out + ".raw.wav"; wavfile.write(r, SR, (x * 32767).astype(np.int16)); subprocess.run(f"ffmpeg -loglevel error -y -i {r} -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 {out}", shell=True, check=True); s.fundo = x - s.v * 1.0
        e = s.fala; q = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); f = s._musica(); s.med = (q(f[e]) - q(s.v[e]), q(f[~e]) - q(s.v[e]))
    def relatorio(s):
        q = [n for _, n in s.usados if n not in ("tique", "tecla")]; b = s.v + 0; e = np.sqrt(np.convolve(s._efeitos() ** 2, np.ones(4410) / 4410, "same")).max() / s.rv; a = (len(q) - s.rev) / s.T * 60
        return super().relatorio() + f"; SEM tiques: {a:.0f}/min ({'ok' if 18 <= a <= 40 else 'FORA da faixa 18 a 40, ajuste'}); efeito mais forte x voz: {20 * np.log10(e):.1f} dB (máx. 0); trilha x voz: falando {s.med[0]:.1f} dB, pausas {s.med[1]:.1f} dB (alvo -13 / -7)"
if __name__ == "__main__": print(virais())
