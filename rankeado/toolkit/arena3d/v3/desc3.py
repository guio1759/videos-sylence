# descrição do YouTube (capítulos + fontes) e arquivo completo de créditos das fotos
import json
P = json.load(open("plan3.json")); E = {e["k"]: e for e in json.load(open("especies3.json"))}; M = json.load(open("fotos/meta.json"))
def ts(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
cap = [(0, "100 entram, só 1 sai")]
for c in P["cenas"]:
    if c["tipo"] == "regras": cap.append((c["t0"], "As regras: luta, corrida, fôlego e força"))
    if c["tipo"] == "escolha": cap.append((c["t0"], "Escolha o seu (20 opções)"))
    if c["tipo"] == "titulo":
        r = c["r"]; cap.append((c["t0"], {1: "Rodada 1: pancadaria geral", 2: "Rodada 2: duelos sorteados", 3: "Rodada 3: a fresta da barata", 4: "Rodada 4: top 12", 5: "Rodada 5: top 6", 6: "A final"}[r]))
    if c["tipo"] == "campeao": cap.append((c["t0"], "O campeão"))
CRED = "https://github.com/guio1759/videos-sylence/blob/videos/rankeado/longos/2026-12-13_creditos_fotos_v3.txt"
d = f"""100 animais entram na arena e só 1 sai. Mas aqui tamanho não é tudo: cada duelo SORTEIA a prova — LUTA, CORRIDA, FÔLEGO ou FORÇA. Escolha o seu entre 20 animais e veja até onde ele chega. O guepardo cai pra uma barata? O elefante perde uma corrida? 🦏🪳

👉 Comenta: qual você escolheu e em que rodada ele caiu?

⏱️ Capítulos
""" + "\n".join(f"{ts(t)} {n}" for t, n in cap) + f"""

📊 Como funciona
• LUTA: chance calculada com dados reais (peso, arma natural e velocidade) + um pouco de sorte. Regra da arena: o atacante tem 30 s para derrubar o rival — por isso bichos minúsculos podem se esconder numa fresta.
• CORRIDA: velocidade máxima real (km/h). FÔLEGO: tempo real sem respirar. FORÇA (cabo de guerra): tração estimada = peso × fator do corpo (1,5× para animais de carga e grandes primatas; insetos puxam dezenas de vezes o próprio peso, mas em gramas).
• Fora da luta, vence quem tem o número real melhor. Valores com "~" são estimativas.
• Alguns dados citados: barata segura a respiração ~40 min; hipopótamo ~5 min; barata passa por frestas de ~3 mm e reage em ~0,05 s; gnu 80 km/h × elefante 40 km/h.
• Lutas em 3D simuladas (animais modelados pelo canal). Torneio sorteado com semente fixa; nenhum animal real foi ferido.

📷 Fotos: Wikimedia Commons (licenças CC BY / CC BY-SA / domínio público). "Ser humano" é ilustração. Créditos completos (autor, licença e link de cada uma das 99 fotos):
{CRED}
Destaques: """ + "; ".join(f"{E[k]['nome']} — {M[k]['artist'][:40]} ({M[k]['license']})" for k in ["rinoceronte", "leao", "macaco", "barata", "guepardo", "elefante", "gnu", "camelo"]) + """

#animais #batalha #rankeado #100animais #curiosidades"""
open("descricao_v3.txt", "w").write(d); print(len(d))
L = ["Créditos das fotos — Rankeado BR · \"100 ANIMAIS ENTRAM, SÓ 1 SAI\" (V3, 13/12/2026)", "Todas do Wikimedia Commons. Formato: animal — autor — licença — link", ""]
for k in sorted(M, key=lambda k: E[k]["nome"]):
    m = M[k]; L.append(f"{E[k]['nome']} — {m['artist'].replace(chr(10), ' ')} — {m['license']} — {m['url']}")
L.append("Ser humano — ilustração do Rankeado BR (sem foto de pessoa real)")
open("../../../longos/2026-12-13_creditos_fotos_v3.txt", "w").write("\n".join(L) + "\n"); print(len(M))
