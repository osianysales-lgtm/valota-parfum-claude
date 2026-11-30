# Molde NARRAÇÃO "ICEBERG" PETRÓLEO (1º uso: v98 "O iceberg da perfumaria", 27/11/2026)
Iceberg desenhado em SVG com 7 faixas; câmera desce nível a nível (cabeçalho "NÍVEL N DE 7" + nome), marcas/pílulas entram na palavra falada,
fundo com "?" até a revelação (foto real em card), "a volta" (seta do fundo pro topo), ponte com foto grande, CTA salva + segue, assinatura.
Capa (0–8 s): chamada em y 260–620 (miolo 3:4) + iceberg inteiro pequeno com rótulos 1–7 à direita e "?" no 7.
Fluxo: tools/voz.js (roteiro_voz.txt) → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/
→ copiar fontes/ (Montserrat Black/ExtraBold/Bold de claude-config/skills/animador-zero/motor/fonts + GothamBlack.otf de @valotaparfum/direcao-de-arte/grade-base/img) e fotos/
→ VEL=1.75 python3 moldes/narracao-iceberg-petroleo/gen.py output/vN/ → quadros pra revisar → plano.json (tools/plano.js preparar/aprovar) → daphne.
Para outro iceberg: no gen.py trocar ROWS (itens por nível com a palavra-âncora), NOMES_NIV, t_l (palavra que abre cada nível), CAB, VOLTA, PONTE, CTA, FOTOS_MUNDO.
Cuidado com âncora: A('No') pega o 1º "no" da fala; use A('No', 'palavra-anterior').
