import os
V = os.environ.get("V", "win")
PEN = os.environ.get("PEN", "")   # frase dos pênaltis com o herói, preenchida quando o resultado sair
if V == "win":
    NEWS = [('O Palmeiras tá na FINAL contra o PSG!', 1.12, 0.1),
            ('Zero a zero em Doha. Gol do Sosa anulado, bola na trave do Giay, e cento e vinte minutos de sufoco.', 1.13, 0.08),
            (PEN or 'Nos pênaltis, o Verdão não tremeu!', 1.1, 0.1),
            ('Quarta, às treze horas, é o PSG valendo o mundo.', 1.08, 0.1),
            ('O Verdão bate o PSG? Comenta sim ou não!', 1.12, 0.1)]
else:
    NEWS = [('ACABOU o sonho do Mundial do Palmeiras.', 1.0, 0.12),
            ('Zero a zero em Doha. Gol do Sosa anulado, bola na trave do Giay, e cento e vinte minutos de sufoco.', 1.1, 0.08),
            (PEN or 'E nos pênaltis, deu Mamelodi Sundowns.', 1.02, 0.12),
            ('Quem pega o PSG na quarta é o time africano.', 1.05, 0.1),
            ('O Palmeiras merecia a final? Comenta sim ou não!', 1.1, 0.1)]
