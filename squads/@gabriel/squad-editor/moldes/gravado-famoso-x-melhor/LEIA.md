# Molde GRAVADO · FAMOSO × MELHOR (v108, 30/11/2026)
Ref.: reel Db_EeWQIs4t (@la.utileria, "FAMOSO vs MEJOR"). Ela grava falando direto pra câmera e aponta:
"esse é o mais famoso… mas esse é muito melhor". Não segura os frascos: eles entram em 2 cartões de vidro.

Camada (overlay.html):
- Rótulos FAMOSO (bege em pílula petróleo) e MELHOR (petróleo em pílula amarela) logo abaixo do queixo (y 978).
- Cartão de vidro esquerdo = famoso; direito = melhor (x 570–930, respeita a zona dos botões).
- O cartão MELHOR fica virado com "?" amarelo e gira (rotateY) pra mostrar o frasco no "mas esse".
  Na troca de par, o famoso gira pro próximo e o melhor volta pro "?". Aro amarelo + rótulo pulsa na revelação.
- Legenda da fala no topo (y 232), caixinha escura opaca com filete âmbar, desde o 1º quadro.
- Final: segura 1,5 s o último quadro, com desfoque e CTA do grupo (ENTRA NO MEU GRUPO / link na bio / SEGUE A VALOTA PARFUM).

Fluxo (rodar dentro de output/vN/edicao):
1. `ffmpeg -i <video> -vn -ac 1 -ar 16000 audio/c1.wav` e transcrever com large-v3-turbo (transcrever.py do molde
   gravado-pergunta-resposta-quadro), palavras em audio/c1.json.
2. Medir as pausas pelo VOLUME (blocos de 20 ms < -41 dB). O whisper chega a marcar 0,2–0,3 s fora.
3. pares.json: `manter` (trechos do original), `pares` (tf = início do famoso, tm = "mas esse", frascos + marca/nome), `fix` (legenda).
   Cortar o começo em que ela estica a mão pro celular e o fim em que ela se inclina pra desligar.
   Ênfases ("esse… é muito melhor") ficam; as pausas entre pares saem.
4. `python3 <molde>/montar.py base` → base.mp4 (zoom 1.0/1.1 alternado por trecho, áudio limpo, SFX, 1.1x, cauda 1,5 s).
5. `node <molde>/render.js previa 0.5 2.6 …` → qd/ ; `node <molde>/render.js final "<nome>.mp4"`.
Frascos: Fragrantica dark-mode transparente `fimgs.net/mdimg/perfume-thumbs/dark-375x500.<ID>.2x.webp` (curl direto),
em ../frascos/raw/<img>.webp, SEMPRE pelo José antes.
Áudio: highpass 85 + afftdn nf -50 + anlmdn + gate leve + EQ (-2 dB 220 Hz, +2 dB 3,2 kHz) + compressor + loudnorm -16,
fade de 15 ms em cada corte (sem estalo).

## Correção de 30/11 (pedido dela)
- Cada trecho de `manter` começa NA 1ª sílaba (~30 ms antes de passar de -35 dB em blocos de 10 ms). Antes da fala ela faz um estalo/barulho de boca, que fica de fora.
- O fim corta antes da mão começar a descer pra parar a câmera (no v108: 33,70 s, e não 34,20 s). Conferir numa folha a 10 fps.
- Legenda: a palavra entra no 1º trecho em que realmente aparece (o whisper marca o início cedo e às vezes com duração zero).
