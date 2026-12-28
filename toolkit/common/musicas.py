"""Acervo de trilhas (Kevin MacLeod, incompetech.com, CC BY 4.0) — ampliado em 10/12/2026 a pedido do usuário
("pegue mais musiquinhas de fundo... vamos ampliar nossas musiquinhas").

REGRAS (valem para TODOS os canais):
1. Antes de escolher, rode `python3 musicas.py sugerir <clima> <quantas> [canal]`: devolve faixas do clima pedido que NÃO
   aparecem nas últimas 40 linhas de musicas_usadas.txt (todos os canais), das menos usadas para as mais usadas.
2. Dentro de um vídeo longo: uma faixa DIFERENTE por capítulo. Short: faixa que não está no longo do mesmo dia.
3. Depois de usar, anote no musicas_usadas.txt: `AAAA-MM-DD HH:MM [Canal] Faixa (tema)` e faça commit.
4. Crédito CC BY só na TELA (tela final do longo / últimos segundos do short), NUNCA no texto do post.
0. VÍDEO NARRADO = trilha SUAVE (lofi_chill, suave_alegre, jazz_bossa, calmo_emocional). hype_esporte/epico só em trecho curto SEM narração
   (bronca do usuário 21/12/2026: Exhilarate/Cut and Run/Clash Defiant/Heroic Age no longo dos países ficaram "horríveis").
5. As faixas "cansadas" (Darkest Child, Lightless Dawn, Ghost Story, Dark Fog, Interloper, Hitman) ficam de molho:
   só voltam se não houver outra opção do clima.
Baixar: `python3 musicas.py baixar [clima|todas]` → /home/claude/musica/<Nome_Com_Underscore>.mp3
"""
import os, sys, re, subprocess, urllib.parse, json, shutil
from collections import Counter

# ACERVO SUAVE (21/12/2026, pedido do usuário): fica SALVO no repo em assets/musicas (catalogo.json + CREDITOS.md),
# já nivelado em -20 LUFS. É A PRIMEIRA OPÇÃO para vídeo narrado de qualquer canal.
REPO_MUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "musicas")
RAW = "https://raw.githubusercontent.com/guio1759/videos-sylence/videos/assets/musicas/"
try: ACERVO = {x["nome"]: x for x in json.load(open(os.path.join(REPO_MUS, "catalogo.json"), encoding="utf-8"))}
except FileNotFoundError: ACERVO = {}

DEST = "/home/claude/musica/"
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "musicas_usadas.txt")
DESCANSO = {"Darkest Child", "Lightless Dawn", "Ghost Story", "Dark Fog", "Interloper", "Hitman"}

# clima -> faixas (todas testadas: baixam do incompetech em 10/12/2026)
CATALOGO = {
    "misterio": ["Ether Vox", "Night Vigil", "Gathering Darkness", "Hiding Your Reality", "Deep Haze", "Penumbra", "Long Note Three",
                 "Long Note Four", "Apprehension", "Comfortable Mystery", "Comfortable Mystery 4", "Nowhere Land", "Some Amount of Evil",
                 "Myst on the Moor", "Moorland", "Return of Lazarus", "Dark Walk", "Nerves", "Ice Flow", "Rites", "Darkness Speaks",
                 "Bump in the Night", "Clenched Teeth", "Ossuary 1 - A Beginning", "Oppressive Gloom", "Constance", "Echoes of Time",
                 "Unseen Horrors", "Crypto", "Dark Times", "Darkest Child", "Lightless Dawn", "Ghost Story", "Dark Fog", "Interloper"],
    "emocao": ["Anguish", "Lost Frontier", "Dreams Become Real", "Eternal Hope", "Sad Trio", "Private Reflection", "Wounded", "Healing",
               "Despair and Triumph", "Ossuary 5 - Rest", "Clean Soul", "Heartbreaking", "Dreamer", "Wholesome", "Lasting Hope"],
    "espiao_noir": ["Covert Affair", "Spy Glass", "Hard Boiled", "Cut and Run", "Mining by Moonlight", "Bass Walker", "Investigations", "Hidden Agenda"],
    "curioso_negocios": ["Thinking Music", "Fretless", "Daily Beetle", "Bossa Antigua", "Funky Chunk", "Groove Grove", "Off to Osaka",
                         "Hep Cats", "Pamgaea", "Vibing Over Venus", "Easy Lemon", "Opportunity Walks", "Local Forecast - Elevator",
                         "Wallpaper", "Carefree", "Life of Riley", "Breaktime", "Sneaky Snitch", "Sneaky Adventure", "Airport Lounge",
                         "Backbay Lounge", "Inspired", "Lobby Time"],
    "leve_divertido": ["Happy Alley", "Monkeys Spinning Monkeys", "Fuzzball Parade", "Merry Go", "The Path of the Goblin King", "Five Card Shuffle"],
    "epico": ["Heroic Age", "Crusade", "Achilles", "Unity", "Prelude and Action", "Heavy Interlude", "Atlantean Twilight", "Desert City",
              "Eastern Thought", "Mesmerize", "Stay the Course", "Five Armies", "Impact Prelude", "Crossing the Chasm"],
    "hype_esporte": ["Hustle", "Pump", "Hyperfun", "Raving Energy", "Big Rock", "Rocket", "Volatile Reaction", "Killers", "Exhilarate",
                     "Movement Proposition", "Clash Defiant", "Rynos Theme", "Galactic Rap", "Take a Chance", "Rising Game"],
    "viral": ["Monkeys Spinning Monkeys", "Sneaky Snitch", "Fluffing a Duck", "Hall of the Mountain King", "Scheming Weasel faster", "Carefree", "Run Amok", "Local Forecast - Elevator", "The Path of the Goblin King",
              "Investigations", "Pixelland", "Itty Bitty 8 Bit", "Spazzmatica Polka", "Dance of the Sugar Plum Fairy", "Merry Go", "Hyperfun", "Hustle", "Quirky Dog"],   # 28/12/2026: virais e livres, para os shorts do Rankeado (som_rankeado.py)
    "tensao_conta": ["Hitman", "Malicious", "Night of Chaos", "Ouroboros", "Interloper"],
}

for _x in ACERVO.values():
    CATALOGO.setdefault(_x["clima"], []).append(_x["nome"])


def credito(nomes):
    """texto da TELA FINAL (nunca do post): só as faixas CC BY precisam; CC0 não precisa."""
    ns = [n for n in nomes if ACERVO.get(n, {"credito_na_tela": True})["credito_na_tela"]]
    return f"Música: Kevin MacLeod (incompetech.com) — {', '.join(ns)} · CC BY 4.0" if ns else ""


def arquivo(nome): return DEST + nome.replace(" ", "_") + ".mp3"


def baixar(nomes):
    os.makedirs(DEST, exist_ok=True); ok = []
    for n in nomes:
        f = arquivo(n)
        if n in ACERVO and (not os.path.exists(f) or os.path.getsize(f) < 10000):
            l = os.path.join(REPO_MUS, ACERVO[n]["arquivo"])
            if os.path.exists(l): shutil.copy(l, f)
            else: subprocess.run(["curl", "-s", "-f", "-o", f, RAW + ACERVO[n]["arquivo"]])
        if not os.path.exists(f) or os.path.getsize(f) < 10000:
            u = "https://incompetech.com/music/royalty-free/mp3-royaltyfree/" + urllib.parse.quote(n) + ".mp3"
            subprocess.run(["curl", "-s", "-f", "-o", f, u])
        if os.path.exists(f) and os.path.getsize(f) > 10000: ok.append(n)
        else: print("falhou:", n)
    return ok


def usos(n_linhas=40):
    if not os.path.exists(LOG): return [], Counter()
    ls = [l for l in open(LOG, encoding="utf-8").read().splitlines() if l.strip()]
    todas = Counter(); rec = []
    for i, l in enumerate(ls):
        for nome in {x for xs in CATALOGO.values() for x in xs}:
            if re.search(r"\b" + re.escape(nome) + r"\b", l):
                todas[nome] += 1
                if i >= len(ls) - n_linhas: rec.append(nome)
    return rec, todas


def sugerir(clima, k=5):
    rec, todas = usos()
    cands = [n for n in CATALOGO[clima] if n not in rec]
    cands.sort(key=lambda n: (n in DESCANSO, todas[n]))
    return cands[:k]


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "baixar":
        alvo = sys.argv[2] if len(sys.argv) > 2 else "todas"
        nomes = sorted({x for xs in CATALOGO.values() for x in xs}) if alvo == "todas" else CATALOGO[alvo]
        print(len(baixar(nomes)), "faixas prontas em", DEST)
    elif c == "sugerir":
        print("\n".join(sugerir(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5)))
    elif c == "climas":
        for k, v in CATALOGO.items(): print(k, len(v))
