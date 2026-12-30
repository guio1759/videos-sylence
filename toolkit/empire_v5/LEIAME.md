# Empire Math — motor v5 (29/12/2026, ep. refrigerante): 100% ilustrado e animado
Tudo desenhado em Skia (`pip install skia-python fonttools faster-whisper`), 40–90 ms por quadro em 1080p, sem slides de papel. Copiar a pasta para /home/claude/em5.
- `act.py`: lápis (classe G) + atores (lata, caixa de 12, etiqueta, moeda, nota, caminhão, barril, balão, pessoa, máquina, carimbo, olhos). `overlay()` = grão + vinheta numa imagem só (grão que muda a cada quadro estoura o tamanho do arquivo e dobra o tempo).
- `cenas1.py`/`cenas2.py`: uma função `s_<nome>(g,t,d,A)` por cena; `A('palavra',n)` = segundo em que a palavra é dita (whisper), então todo evento cai na palavra certa. REDESENHAR por episódio; os atores e fundos se reaproveitam.
- `roteiro.py` (CAPS): frases seguidas com o mesmo nome de cena = cena contínua. `voz5.py longo [caps]` (Orus + Kore, cache por frase).
- `rend.py info | sheet cena1,cena2 n | video a b saida`; `segs.sh` renderiza em blocos de 900 quadros (2 processos), dá para refazer só um bloco. Ajustar o total de quadros no segs.sh.
- `audio5.py`: efeitos por palavra (FX) pelo diretor_som, trilha -21 dB. `shorts5.py voz|sheet|render`: cenas 9:16 em `cenasp.py`, legenda amarela, tela final com a thumb.
- `thumb5.py`: recorte por contorno da foto real + fonte do tema.
- Fontes estáticas: gerar ITBlack/ITBold/ITMed do InterTight variável com fontTools.instancer (900/750/560) em /home/claude/em5/fonts.
