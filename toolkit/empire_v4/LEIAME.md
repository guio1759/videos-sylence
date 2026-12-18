# Empire Math — motor v4 (17/12/2026)
Montagem: copiar toolkit/empire_v2/* e toolkit/empire_v4/* para /home/claude/em4 (v4 sobrescreve nada do v2; só acrescenta),
`ln -s <fotos> /home/claude/em4/fotos`, `ln -s /home/claude/em/music /home/claude/em4/music` (ou o acervo de musicas.py), roteiro.py no formato do v2 +:
- frase que começa com "[V2] " é lida pela 2ª voz (VOICE2, padrão Chirp3-HD Kore) — documentos, manchetes, citações lidas como texto;
- cenas novas: ("doc", cabeçalho, [linhas], carimbo) e ("scene", chave_da_foto, legenda_opcional);
- END = False para demo sem tela final; SCENE_BG funciona como no v2.
Comandos: python3 render4.py voz | timeline | prev t1 t2... | video A B saida.mp4 (2 processos) | audio ; mux com ffmpeg.
Transições automáticas (v4.pick_tr): zoom (capítulo/documento), circle (entra/sai foto), slide / push_up (entre números), flash (antes de BUT/WAIT/CLOSED…),
cada uma com som próprio; a música fica muda na 1ª cena e cai antes de cada "flash" (respiro antes da virada).
Fontes: Inter Tight (assets/fonts/v3) substitui Anton/Bebas em tudo; Caveat continua nas anotações à mão.
