# Molde NARRAÇÃO "BATERIA DO PERFUME" · PETRÓLEO (1º uso: v117 "Seu perfume pode estar estragado", 02/12/2026)
Ref.: reel @albertokouty.perfumes Db3YhrWASgW (talking head sobre perfume estragado). Pedido: "de uma forma bem dinâmica… seja criativo na edição pra chamar atenção".
Conceito "perfume na UTI": 1 frasco genérico SEM MARCA no centro o vídeo todo (frascos/frasco.png, foto CC0 Smithsonian, recorte com contorno convexo)
+ BATERIA "VIDA" à direita (x 836, y 648; verde > 50, amarelo > 20, Pimenta piscando ≤ 12) + MONITOR CARDÍACO embaixo (y 1290, BPM muda, zera em "morreu").
Cada vilão tira vida: "-15%" Pimenta subindo + tremida de câmera; o líquido perde a cor (saturate/brightness pela vida) e fica "doente" (hue-rotate).
Cenas = camadas atrás/na frente do frasco com corte lateral. Fotos de prova em polaroide (img/*.jpg, Commons/Openverse livres) — não precisam de recorte.
Pirâmide SAÍDA/CORAÇÃO/FUNDO com notas reais (fimgs); "sumiu" = saída cinza. CTA do grupo no meio (o frasco sai pra baixo). Validade = recarga com raio + calendário.
Fim = guarda-roupa com portas que abrem (img/guarda.jpg cortado só nas portas) + caixinha FRÁGIL subindo + 100%.
Fluxo: roteiro.txt/roteiro_voz.txt → node tools/voz.js → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py → filtro do ronco (narracao_175_limpa.wav)
→ frasco + José → notas/ + img/ + fontes/ + grupo.png → VEL=1.75 python3 moldes/narracao-bateria-perfume/gen.py output/vN/ → daphne --quadros → plano.js → daphne.
Trilha: TRILHA=trilha_ciencia_comica BGMV=0.11 (env do gen.py). Âncoras I(i,'palavra') — imprimir palavras_1x.json com índice antes.
