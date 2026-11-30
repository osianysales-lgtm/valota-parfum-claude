# Molde GRAVADO · PERGUNTA × RESPOSTA + QUADRO DE HORAS (v107, 30/11/2026)
Ela grava respondendo; uma voz masculina (ElevenLabs Davi Andrei 2CECaLAGTS5NRGxgbcxr, eleven_v3 com tags
[excited]/[curious], stability 0) faz as perguntas. A voz que vazou na gravação é silenciada e trocada pela limpa.
Camada: chamada no topo (miolo 3:4), frasco aparece à direita com halo âmbar + rótulo (marca/nome), voa em arco
até a coluna 6·8·10·12 HORAS (cabeçalhos petróleo-claro / bege / âmbar / amarelo + barrinha de fixação),
legenda com pílula escura logo abaixo do queixo (y 1118), perguntas dele em itálico bege, horas em amarelo. CTA do grupo no fim.

Fluxo (rodar dentro de output/vN/edicao):
1. Áudio 16 kHz → audio/cN.wav; transcrever.py (large-v3-turbo, palavras).
2. Achar onde o áudio-guia vazou: correlação do clipe limpo com a gravação + mapa de tom (M < 165 Hz = ele).
3. montar.py: P = perguntas/respostas (Q e A em tempos do arquivo), davi=(clipe, tempo), pousa = palavra das horas.
   Zoom alterna 1.0/1.12 a cada perfume (esconde o corte). Voz dela: highpass + afftdn + anlmdn + gate + loudnorm,
   e silêncio total durante cada pergunta. VEL 1.1.
4. `python3 montar.py base` → base.mp4 ; `node render.js previa …` ; `node render.js final "<nome>.mp4"`.
Cuidados: segmentos em quadros inteiros (trim=end_frame) e SEM segundo fps=30 no meio (somava 11–22 quadros e
desencaixava a boca). Imagem e som concatenados separados. Conferir nb_frames(vídeo) ≈ duração do áudio × 30.
Frascos sem fundo: fimgs.net/mdimg/perfume-thumbs/dark-375x500.<ID>.2x.webp (curl direto funciona).

## v107b (30/11/2026) — VIDRO (aprovado como padrão novo; o v1 sólido foi achado "amador")
- Vidro de verdade: render.js extrai os quadros da base e põe cada um de fundo no Chrome; backdrop-filter blur(26px)
  saturate(165%) desfoca o vídeo atrás dos painéis (.glass .escuro = tom petróleo pra contraste na parede clara).
- Quadro único de vidro com 4 colunas (6h 8h 10h 12h, medidor de 4 barrinhas âmbar→amarelo), 2 prateleiras com reflexo.
- Cartão de vidro do frasco à direita (x 806, 250 px, "05 / 13"), longe do rosto. Sem selo solto de horas.
- Degradê petróleo embaixo (y 1380+): acabamento e esconde mão/celular no canto.
- Cortes: zoom da pergunta ≠ zoom da resposta (punch-in quando ela responde); pausa > 0,45 s entre pergunta e resposta é cortada.
- Início das respostas medido pelo VOLUME (whisper marca até 0,3 s atrasado). Se ela começa colada na pergunta, a0 manual.
- Cortar todo trecho em que ela estica o braço pra câmera/celular (começo e fim de cada arquivo): conferir folha a 2 fps.
- Renderizar num arquivo .renderizando.mp4 e renomear no fim (protocolTimeout 600000): com o Mac carregado o Chrome travou e o MP4 final ficou corrompido. Iconic = Fragrantica dark 78475 (o blue_iconic do banco v106 tem o canto mordido).
