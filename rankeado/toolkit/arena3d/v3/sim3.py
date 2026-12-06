"""V3 — torneio de DUELOS 100→50→25→12→6→3→1; cada duelo SORTEIA a prova.
LUTA   : chance pela força F = peso^0.45 × arma × (1 + vel/150); P(A) = Fa^2/(Fa^2+Fb^2) (+ sorte).
         Regra da arena: o atacante tem 30 s para derrubar o rival. Bicho minúsculo (< 1 kg) contra um rival
         50× mais pesado tenta SE ESCONDER (fresta/buraco); se conseguir, o grandão perde pela regra dos 30 s.
         Chance de esconder = habilidade do bicho × (0,15 se o rival come bichinhos: galinha, tamanduá, suricato...).
         Fora isso, briga direta: barata NUNCA vence tigre na porrada (P ≈ 0).
CORRIDA: maior km/h vence.  FÔLEGO: mais minutos sem respirar vence.  FORÇA: maior tração estimada vence.
         (fora da LUTA não há sorte; empate no dado = sorteia outra prova)
R1 (100→50) = PANCADARIA GERAL: 50 lutas ao mesmo tempo (só LUTA; bichinhos usam o reflexo de fuga).
R3 (25→12) = 11 duelos + 1 trio (A×B, o vencedor encara C). FINAL (3→1) = semifinal + grande final.
uso: python3 sim3.py busca [N]   → grava a melhor semente em torneio3.json"""
import json, random, sys
E = {e["k"]: e for e in json.load(open("especies3.json"))}
PICK = [k for k in E if E[k]["pick"]]
K = 2.0
HIDE = {"barata": 0.8, "formiga": 0.6, "escorpiao": 0.55, "tarantula": 0.5, "besouro": 0.45, "rato": 0.5, "esquilo": 0.35,
        "suricato": 0.3, "galinha": 0.1, "pato": 0.1, "coruja": 0.2, "lemure": 0.2, "mangusto": 0.3}
COME_BICHO = {"galinha", "galo", "peru", "pato", "suricato", "mangusto", "tamandua", "texugo", "macaco", "babuino", "lemure", "rato",
              "coruja", "ema", "emu", "ornitorrinco", "tatu", "raposa", "gato", "coiote", "lince", "iguana", "jabuti", "tarantula", "escorpiao"}
EVW = [("LUTA", 0.4), ("CORRIDA", 0.2), ("FOLEGO", 0.2), ("FORCA", 0.2)]
VAL = {"CORRIDA": "vel", "FOLEGO": "folego", "FORCA": "forca"}

def F(k):
    e = E[k]; return max(e["peso"], 0.0001) ** 0.45 * e["arma"] * (1 + e["vel"] / 150)
def p_luta(a, b):
    fa, fb = F(a) ** K, F(b) ** K; return fa / (fa + fb)
def p_hide(small, big):
    if E[small]["peso"] >= 1 or E[big]["peso"] < 50 * E[small]["peso"]: return 0.0
    return HIDE.get(small, 0.25) * (0.15 if big in COME_BICHO else 1.0)

def luta(a, b, rnd):
    small, big = (a, b) if E[a]["peso"] < E[b]["peso"] else (b, a)
    ph = p_hide(small, big)
    if ph > 0 and rnd.random() < ph:
        return dict(w=small, l=big, modo="esconde", p=round(ph, 3))
    p = p_luta(a, b); w = a if rnd.random() < p else b
    return dict(w=w, l=b if w == a else a, modo="briga", p=round(p if w == a else 1 - p, 3))

def duelo(a, b, rnd, ev=None):
    evs = [x for x in EVW]
    while True:
        if ev is None:
            r = rnd.random() * sum(w for _, w in evs); acc = 0
            for nm, w in evs:
                acc += w
                if r <= acc: ev = nm; break
        if ev == "LUTA":
            d = luta(a, b, rnd); d.update(a=a, b=b, ev="LUTA", pf=round(p_luta(a, b), 3)); return d
        va, vb = E[a][VAL[ev]], E[b][VAL[ev]]
        if ev == "FOLEGO" and E[a]["folego_aprox"] and E[b]["folego_aprox"]: va = vb  # dois chutes não decidem
        if va != vb:
            w = a if va > vb else b
            return dict(a=a, b=b, ev=ev, w=w, l=b if w == a else a, va=va, vb=vb, pf=round(p_luta(a, b), 3))
        evs = [x for x in evs if x[0] != ev]; ev = None   # empate → sorteia outra prova

def trio(ks, rnd):
    d1 = duelo(ks[0], ks[1], rnd); d2 = duelo(d1["w"], ks[2], rnd)
    return dict(trio=ks, lutas=[d1, d2], w=d2["w"])

def torneio(seed):
    rnd = random.Random(seed); vivos = list(E); R = []
    for n in (100, 50, 25, 12, 6, 3):
        rnd.shuffle(vivos)
        if n == 100:
            ds = [duelo(vivos[2 * i], vivos[2 * i + 1], rnd, "LUTA") for i in range(50)]
            nv = [d["w"] for d in ds]; R.append(dict(n=n, duelos=ds, trios=[], vivos=nv)); vivos = nv; continue
        if n == 3:
            t = trio(vivos, rnd); R.append(dict(n=3, duelos=[], trios=[t], vivos=[t["w"]])); break
        if n == 25:
            ds = [duelo(vivos[2 * i], vivos[2 * i + 1], rnd) for i in range(11)]; t = trio(vivos[22:25], rnd)
            nv = [d["w"] for d in ds] + [t["w"]]; R.append(dict(n=25, duelos=ds, trios=[t], vivos=nv)); vivos = nv; continue
        ds = [duelo(vivos[2 * i], vivos[2 * i + 1], rnd) for i in range(n // 2)]
        nv = [d["w"] for d in ds]; R.append(dict(n=n, duelos=ds, trios=[], vivos=nv)); vivos = nv
    return R

def todos(R):
    for i, r in enumerate(R):
        for d in r["duelos"]: yield i + 1, d
        for t in r["trios"]:
            for d in t["lutas"]: yield i + 1, d
def saida(R, k):
    for i, r in enumerate(R):
        if k not in r["vivos"]: return i + 1
    return 7
def zebra(d):  # o favorito na porrada perdeu por causa da prova sorteada
    pw = d["pf"] if d["w"] == d["a"] else 1 - d["pf"]
    return d["ev"] != "LUTA" and pw < 0.25

def nota(R):
    camp = R[-1]["vivos"][0]
    if not E[camp]["pick"]: return -99
    fin = R[-1]["trios"][0]["lutas"][-1]
    if fin["ev"] != "LUTA" or not (E[fin["a"]]["pick"] and E[fin["b"]]["pick"]): return -50
    s = 0.0
    sb = saida(R, "barata")
    if sb != 4: return -40
    # caminho da barata: cada vitória tem que ser inteligente (esconder ou fôlego)
    for r, d in todos(R):
        if "barata" in (d["a"], d["b"]):
            if d["w"] == "barata" and not (d.get("modo") == "esconde" or d["ev"] == "FOLEGO"): return -30
            if r == 4 and d["l"] == "barata": s += {"LUTA": 2, "CORRIDA": 1.5, "FOLEGO": 0, "FORCA": 1}[d["ev"]]
    evs_b = {d["ev"] for r, d in todos(R) if "barata" in (d["a"], d["b"]) and d["w"] == "barata"}
    s += 3 * len(evs_b)                                   # passa de jeitos diferentes
    if camp != "elefante": s += 4
    z = [(r, d) for r, d in todos(R) if zebra(d) and (E[d["w"]]["pick"] or E[d["l"]]["pick"])]
    s += min(len(z), 4) * 2
    if any(d["w"] == "guepardo" and d["ev"] == "CORRIDA" for r, d in z): s += 3
    if any(d["w"] == "crocodilo" and d["ev"] == "FOLEGO" for r, d in todos(R)): s += 2
    six = R[3]["vivos"]; s += 1.0 * sum(E[k]["pick"] for k in six)
    s += 2 * sum(E[k]["pick"] for k in R[4]["vivos"])
    if saida(R, "macaco") >= 3: s += 1.5
    if saida(R, "leao") <= 3 or saida(R, "tigre") <= 3: s += 1.5
    # porrada improvável (sorte pura) com escolhível = ruim (o usuário rejeitou 'ganhou na sorte')
    s -= 2.5 * sum(1 for r, d in todos(R) if d["ev"] == "LUTA" and d.get("modo") == "briga" and d["p"] < 0.25 and (E[d["w"]]["pick"] or E[d["l"]]["pick"]))
    # variedade de provas nas rodadas finais
    s += len({d["ev"] for r, d in todos(R) if r >= 4})
    return s

def mostra(R):
    print("campeão", E[R[-1]["vivos"][0]]["nome"], "| barata cai na R", saida(R, "barata"))
    for i, r in enumerate(R):
        pk = [E[k]["nome"] for k in r["vivos"] if E[k]["pick"]]
        print(f"R{i+1} {r['n']}→{len(r['vivos'])} dos 20: {len(pk)} {pk}")
    for r, d in todos(R):
        if r >= 2 and (E[d["a"]]["pick"] or E[d["b"]]["pick"] or r >= 4):
            x = f"{d.get('va','')}×{d.get('vb','')}" if d["ev"] != "LUTA" else f"{d.get('modo')} p={d['p']}"
            print(f"  R{r} {d['ev']:7s} {E[d['a']]['nome']} × {E[d['b']]['nome']} → {E[d['w']]['nome']}  {x}  pf={d['pf']}{'  ZEBRA' if zebra(d) else ''}")
        elif r == 1 and "barata" in (d["a"], d["b"]):
            print("  R1", d)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "busca":
        N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
        sc = sorted(((nota(torneio(s)), s) for s in range(N)), reverse=True)[:12]
        print(sc)
        best = sc[0][1]
    else:
        best = int(sys.argv[1])
    R = torneio(best); mostra(R)
    json.dump(dict(seed=best, rodadas=R), open("torneio3.json", "w"), ensure_ascii=False, indent=1)
