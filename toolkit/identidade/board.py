"""Prancha da identidade Sylence FC: 8 telas 16:9 + 2 telas 9:16 de exemplo (python3 board.py saida_dir)."""
import sys, os
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from sylence_brand import *
from PIL import Image, ImageDraw
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
LG = "/home/claude/work/logos/"
def L(k, h=200):
    im = Image.open(LG + k + ".png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); im.thumbnail((h, h), Image.LANCZOS); return im
def put(img, el, x, y): img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))
W, H = 1920, 1080
CH = ["QUEM É", "COMO JOGA", "ONDE SANGRA", "O DUELO", "O PERIGOSO"]
fr = []
# 1 vinheta
im = bg(W, H, 0.3); put(im, wave(1500, 160, 1, 0.5), W / 2, H * 0.72); put(im, wordmark(150), W / 2, H * 0.42); fr.append(im)
# 2 gancho + chamada + selo
im = bg(W, H, 1.0, (0.3, 0.5)); put(im, L("PSG", 330), 420, 540)
put(im, title("CAMPEÃO DE TUDO.", 120, CREME, ["TUDO."]), 1240, 380); put(im, title("MAS ELE SANGRA.", 150, CREME, ["SANGRA."], VERMELHO), 1240, 540)
put(im, callout("PRESTA ATENÇÃO NISSO", "EU TE MOSTRO ONDE", 70), 1240, 800); im.alpha_composite(promise_badge("O MAIS PERIGOSO • NO FIM", 0.15), (W - 470, 40)); fr.append(im)
# 3 capítulo + barra
im = bg(W, H, 2.0); put(im, chapter(3, 5, "ONDE O PSG SANGRA", 1300), W / 2, 470); put(im, progress(CH, 2, 1500), W / 2, H - 90)
im.alpha_composite(promise_badge("O MAIS PERIGOSO • NO FIM", 0.5), (W - 470, 40)); fr.append(im)
# 4 imagem real com etiqueta
im = bg(W, H, 3.0, (0.5, 0.5), VERDE, 0.1); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, H), fill=(28, 92, 52)); [d.line((x, 0, x, H), fill=(34, 104, 60), width=120) for x in range(0, W, 240)]
d.rectangle((160, 120, W - 160, H - 120), outline=(230, 240, 230), width=6); d.line((W / 2, 120, W / 2, H - 120), fill=(230, 240, 230), width=6); d.ellipse((W / 2 - 150, H / 2 - 150, W / 2 + 150, H / 2 + 150), outline=(230, 240, 230), width=6)
d.text((W / 2, H / 2), "CLIPE DO DRIVE", font=A(110), fill=(255, 255, 255, 120), anchor="mm")
im.alpha_composite(lower_third("PSG x ARSENAL • FINAL DA CHAMPIONS 2026", "LANCE"), (60, H - 140)); im.alpha_composite(promise_badge("O MAIS PERIGOSO • NO FIM", 0.6), (W - 470, 40)); fr.append(im)
# 5 cards com escudo + carimbo
im = bg(W, H, 4.0); put(im, title("O CAMPEÃO DE TUDO", 96, CREME, ["TUDO"]), W / 2, 160)
put(im, crest_card(L("PSG", 200), "CHAMPIONS", "BI • 2025 E 2026"), 560, 560); put(im, crest_card(L("FLA", 200), "FLAMENGO", "FINAL INTERCONTINENTAL 2025", "VICE"), 960, 560)
put(im, crest_card(L("ARS", 200), "ARSENAL", "FINAL DA CHAMPIONS 2026", "VICE"), 1360, 560); put(im, progress(CH, 0, 1500), W / 2, H - 90); fr.append(im)
# 6 lista de resultados
im = bg(W, H, 5.0, (0.7, 0.4)); put(im, title("NEM O PSG É PERFEITO", 96, CREME, ["PERFEITO"], VERMELHO), W / 2, 170)
for k, (lg, t, s, kd) in enumerate([(L("ARS", 80), "PSG 1 x 1 ARSENAL", "FINAL CHAMPIONS • 4x3 NOS PÊNALTIS", "win"), (L("FLA", 80), "PSG 1 x 1 FLAMENGO", "FINAL INTERCONTINENTAL • 4 DEFESAS DO SAFONOV", "win"), (None, "MONACO 2 x 1 PSG", "LIGUE 1 • 04/09/2026", "loss")]):
    put(im, result_row(lg, t, s, kd, 1100, 120), W / 2, 380 + k * 160)
put(im, stamp("SEMPRE NO MESMO LUGAR", 60, AMARELO, -4), W / 2, 880); fr.append(im)
# 7 revelação
im = bg(W, H, 6.0, (0.7, 0.5), AMARELO, 0.18); put(im, title("O MAIS", 120), 520, 420); put(im, title("PERIGOSO", 180, AMARELO), 560, 570)
put(im, pill("REVELAÇÃO NO FIM DO VÍDEO", "info", 30), 520, 720); put(im, silhouette_reveal(820), 1360, 620); fr.append(im)
# 8 CTA + fim
im = bg(W, H, 7.0); put(im, title("E VOCÊ? DÁ VERDÃO?", 110, CREME, ["VERDÃO?"]), W / 2, 250); put(im, comment_cta("DÁ PRA GANHAR", "COMENTA", "e o seu placar", 1100), W / 2, 560)
put(im, wordmark(70, sub=False), W / 2, 900); fr.append(im)
for k, f in enumerate(fr): f.convert("RGB").save(f"{OUT}/id_{k + 1}.jpg", quality=90)
sheet = Image.new("RGB", (W // 2 * 2 + 20, (H // 2 + 10) * 4), (0, 0, 0))
for k, f in enumerate(fr): sheet.paste(f.convert("RGB").resize((W // 2, H // 2)), ((k % 2) * (W // 2 + 20), (k // 2) * (H // 2 + 10)))
sheet.save(f"{OUT}/identidade_16x9.jpg", quality=88)
# 9:16
VW, VH = 1080, 1920; vs = []
im = bg(VW, VH, 0.5, (0.5, 0.35)); put(im, L("PSG", 300), VW / 2, 520); put(im, title("ELE SANGRA.", 170, CREME, ["SANGRA."], VERMELHO), VW / 2, 820)
put(im, callout("EI, VOCÊ", "FICA ATÉ O FIM", 90), VW / 2, 1100); im.alpha_composite(promise_badge("REVELAÇÃO NO FIM", 0.2), (VW - 420, 230))
d = ImageDraw.Draw(im); x = 140
for wd, c in [("ONDE", BRANCO), ("O PSG", VERDE), ("SANGRA", BRANCO)]:
    f = I(80, "Black"); d.text((x + 4, 1530 + 4), wd, font=f, fill=(0, 0, 0)); d.text((x, 1530), wd, font=f, fill=c, stroke_width=6, stroke_fill=(0, 0, 0)); x += f.getlength(wd) + 26
put(im, lower_third("SYLENCE FC", "SHORT", 600), VW / 2, 120); vs.append(im)
im = bg(VW, VH, 2.5); put(im, chapter(2, 5, "COMO JOGA", 1000), VW / 2, 520); put(im, crest_card(L("PAL", 200), "PALMEIRAS", "SÁB 12/12 • SEMIFINAL"), 300, 1050)
put(im, crest_card(L("PSG", 200), "PSG", "QUA 16/12 • FINAL"), 780, 1050); put(im, progress(["1", "2", "3", "4", "5"], 1, 900), VW / 2, 1420); put(im, comment_cta("SIM", "COMENTA", "se dá Verdão", 960), VW / 2, 1680); vs.append(im)
sh = Image.new("RGB", (VW + 30, VH // 2 * 1), (0, 0, 0))
sh = Image.new("RGB", (VW // 2 * 2 + 20, VH // 2), (0, 0, 0))
for k, f in enumerate(vs): sh.paste(f.convert("RGB").resize((VW // 2, VH // 2)), (k * (VW // 2 + 20), 0)); f.convert("RGB").save(f"{OUT}/id_v{k + 1}.jpg", quality=90)
sh.save(f"{OUT}/identidade_9x16.jpg", quality=88)
print("ok")
