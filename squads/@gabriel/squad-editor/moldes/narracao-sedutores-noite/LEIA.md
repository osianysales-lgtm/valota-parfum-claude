# Molde NARRAÇÃO "SEDUTORES · NOITE" (1º uso: v111 "Perfumes sedutores para quem tá sem grana", 30/11/2026)
Ref.: reel @albertokouty DcWY92kDVa5 (talking head 137 s) → narração 75 s a 1,75x. Pedido: igual, "do meu jeitinho", clima do tema, fotos, NOTAS NO FUNDO.
Visual: noite petróleo + bokeh âmbar de VÍDEO REAL (Mixkit 18111, gray+curves+colorchannelmixer, vai-e-volta) em screen
+ notas do perfume da vez flutuando em 3 profundidades (explodem na troca) + clarão real (Mixkit 48011 girado 90°) encaixado nas revelações
(gen.py monta luz/leak_track.mp4 com ffmpeg: trecho 3,2–5,2 s do leak.mp4, pico +1,2 s em cada nome).
Capa (quadro 0): PERFUMES / SEDUTORES (amarelo) / caixa "PRA QUEM TÁ SEM GRANA" + fileira dos 4 frascos → aviso (textos grandes; frascos viram SILHUETA).
Perfume: chip "01 · O CAFAJESTE" · nome GB (fit 860) · marca · "A PARTIR DE R$" amarelo · frasco nasce silhueta com contorno âmbar e ACENDE no nome
· notas faladas pipocam (foto + nome) numa grade 2x2 à esquerda · 1 foto de cena em card creme inclinado · carimbos das piadas em y 1194
· o frasco desliza de cx 540 → 715 sempre que a coluna da esquerda tem conteúdo. Ponte: frase grande + fileira colorida. CTA: pílulas do grupo.
Camadas: #bg · #bokeh(video) · #nt z0 · #veu z0 · #stage z1 · #leak(video) z2 · #vin z2 · #leg z3 (sem z-index no #nt as notas da frente cobriam o texto).
Tudo encolhe até caber em 860 px (função caber() no template).
Assets na pasta do vídeo: frascos/ (Fragrantica dark-375x500.ID.2x.webp → sharp trim; José), notas/ (o.ID.jpg → nota_alpha: flood do branco da borda,
modo 'buracos' p/ lavanda/pimenta, 'escuro' p/ incenso, fade redondo só nas fotos que encostam na borda), fotos/ (Openverse CC0 via Chrome headless:
curl leva 403; HeyGen só deu 626 px), luz/, fontes/.
Fluxo: voz.js → cortar_pausas_energia.py → VEL=1.75 python3 moldes/narracao-sedutores-noite/gen.py output/vN/ → daphne --quadros (zona segura)
→ plano.js preparar/aprovar → node daphne.js output/vN/index_175.html DUR output/vN/audio_map_175.json --plano output/vN/plano.json --out "…mp4".
Trilha: trap_luxo 0,16 com ducking.
