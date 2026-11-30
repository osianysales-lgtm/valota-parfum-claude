# Molde GRAVADO · CARTELAS + SELO VALE O FRASCO (v100 Lattafa Dynasty, 28/11/2026)
Vídeo gravado da Osiany (vários clipes em ordem) + camada clean: cartelas petróleo com filete âmbar no topo
(sobre o teto claro), fotos das notas do Fragrantica dentro da cartela, selo amarelo VALE O FRASCO (SVG, −8°,
anel "VALOTA PARFUM" / "NA PELE, NÃO NO HYPE") com som de carimbo, legenda branca Montserrat sobre a blusa (y 1140),
destaques em âmbar. Nada colorido além da paleta.

Fluxo (copiar estes arquivos para output/vN/ e rodar lá dentro):
1. Áudio 16 kHz de cada clipe → audio/lN.wav ; `.venv-whisper/bin/python -I transcrever.py` (large-v3-turbo, palavras)
2. Conferir quadros de TODA pausa antes de cortar (ela cheira/mostra o frasco nas pausas).
3. base.mp4: concat 1080×1920 30 fps, sem hflip, loudnorm I=-15 (comando no histórico do v100).
4. gen_tl.py: OFF dos clipes, FIX (correções da transcrição), EV (capa, nota+fotos, preço, selo, cta) → timeline.json
5. Fotos das notas: https://fimgs.net/mdimg/sastojci/o.<ID>.jpg (IDs vêm do t.<ID>.jpg da página) → notas/
6. `node render.js previa 0.5 60 …` (conferir em zoom) → `node render.js final "<nome>.mp4"` (~4 min p/ 3 min de vídeo)

## v100b (28/11/2026, aprovado como padrão novo)
- montar2.py substitui gen_tl.py: EDL (clipe, entrada, saída) + VEL 1.1 (setpts/atempo, voz sem mudar o tom) + base + timeline.
- Capa discreta: Montserrat 300 espaçada (DYNASTY), "vale o frasco?" itálico fino. SEM selo na capa.
- Selo só quando ela fala "vale a pena / vale o frasco".
- Cartela de notas: todas as fotos aparecem apagadas e cada uma acende quando ela fala a nota.
- Cartela "PERFUME SUPER / COMPARTILHÁVEL": nunca escrever "segundo o Fragrantica" como opinião.
- Cortar o fim de cada clipe assim que ela termina de falar (ela estica o braço pra pausar a câmera).
