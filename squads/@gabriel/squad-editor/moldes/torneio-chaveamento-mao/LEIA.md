# Molde TORNEIO · CHAVEAMENTO + MÃO REAL (1º uso: v112 "16 perfumes masculinos, escolhi só um", 01/12/2026)
Ref.: reel @AZIZ DdJ_cAJBGs6 (mata-mata de perfumes). Só narração + MÃO REAL dela gravada na frente da TV verde, sobre uma mesa de madeira.
Visual "Champions": petróleo e dourado. Chaveamento de vidro no topo (16 miniaturas → linhas douradas acendem → taça desenhada acende).
Placar de TV (FASE · JOGO n/N + NOME VS NOME). Os frascos caem na mesa, a câmera fecha no vencedor (Z=1.06, CAPX=565) e a mão real pega e tira o vencedor.
Carimbos CLASSIFICADO (amarelo) e ELIMINADO (bege; vermelho está fora da paleta). Vinhetas de fase com holofote.
Campeão com fumaça real (Mixkit 50951 girado) e confete. Tela de VAR (piada) e card do perfil Seguir → Seguindo. Legenda desde o 1º quadro.

Arquivos: gen.py (linha do tempo, respiros, áudio, efeitos, legenda → dados.json + narracao_final.wav + audio_map.json),
template.html (render(t); PASS A = fundo/mesa/frascos/chaveamento/placar; PASS B = textos/carimbos/vinhetas/VAR/CTA/legenda, com --alpha),
make_mao.js (camada da mão: chroma por quadro + tira o frasco dela + frasco vencedor sobe preso nos dedos (rastreio pela PONTA DOS DEDOS, pele estrita)),
montar_html.py (index_A/index_B), quadros_aprovacao.html (5 quadros parados pra aprovar antes).
Assets na pasta do vídeo: quadros/base/mesa.png (madeira recolorida a partir do canal G do quadro vazio), fx/fumaca_final.mp4, fontes/ (Montserrat, Gotham, avatar),
../frascos-torneio/final + bbox.json (Fragrantica dark, José).

Fluxo: voz.js → cortar_pausas_energia.py (VEL=1.5) → gen.py (TAKES com tempos das tomadas da mão: entra/pega/sobe/sai/cap/bbox) → montar_html.py
→ mao/make_mao.js → plano.js preparar/aprovar → daphne A (com audio_map, --qualidade maxima) + daphne B (--alpha)
→ ffmpeg: A + track/%05d.png + B (overlay) → mp4 final.
Cuidados: o rastreio pelo centro da mão falha quando a mão sai da tela (o frasco descola) → usar a ponta dos dedos.
A vinheta de luz (#vinh) fica ENTRE a mesa e os frascos, senão escurece os frascos. O placar some durante as vinhetas.
