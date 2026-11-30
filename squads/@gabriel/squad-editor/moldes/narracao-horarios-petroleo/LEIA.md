# Molde NARRAÇÃO "CADA UM NA SUA HORA" PETRÓLEO (1º uso: v103 família 9 PM da Afnan, 29/11/2026)
Ref.: reel @pulso.perfumeria Df7qQwMCAMo (espanhol). Ela pediu "igual, em português, nossa paleta, mais sofisticado e mais bonito".
Capa: 5 FRASCOS, / 5 HORÁRIOS (5 amarelo) + pílula "e quase todo mundo erra" + 5 frascos na prateleira com reflexo;
lua na palavra "noite", chips de horário em "ordem", anel amarelo no último e sol atrás dele em "quebra a regra". Prévia feed34.png OK.
Depois: letreiro de aeroporto (plaquinhas giram letras e param na hora + lugar) + linha do tempo 18H→9H no topo;
1 cenário ilustrado em SVG por horário, só com a paleta: pôr do sol com varal de luzes · jantar (boiserie, arandelas, velas, taças)
· encontro (cidade à noite, lua, cortinas) · balada (feixes, globo espelhado, público, foco atrás do frasco escuro) · piscina
(sol, palmeira, azulejo, água animada; o frasco pula na água e volta com a placa PROIBIDO NADAR COM PERFUME + antes ✓ depois ✓ durante ✗)
· padaria 07:00 (toldo listrado, vitrine de pães; o 9 PM sai e o 9 AM Dive entra). Frasco oficial no centro com reflexo,
nome (9 PM amarelo + variante creme), 3 notas em medalhão com foto real no topo, "LEMBRA O" opcional. CTA do grupo do WhatsApp + segue.
Fluxo: roteiro.txt + roteiro_voz.txt (mesmo nº de palavras; "9 PM" = "Náin piêm", "9 AM" = "Náin eiêm") → node tools/voz.js → aprovar voz →
VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/ → fontes/ + frascos/ + notas/ (420 px quadradas) →
VEL=1.75 python3 moldes/narracao-horarios-petroleo/gen.py output/vN/ → node daphne.js ... --quadros (revisar) → plano.json (plano.js preparar/aprovar)
→ daphne com audio_map_175.json --workers 2 → áudio a −14 LUFS (volume −1,5 dB saiu certo).
Frascos: loja oficial afnan.com (Shopify: /search/suggest.json e /products/<handle>.json, ?width=1600) → recortar-objeto.swift + recorte_fino.py simetrico + aparar.
Notas: IDs pela página da Fragrantica no Playwright (fetch das páginas de dentro do navegador) → fimgs.net/mdimg/sastojci/o.<ID>.jpg.
Banco: output/frascos-9pm/ (frascos + notas). Efeitos novos: flap_letreiro.mp3 e agua_mergulho_piscina.mp3.
Pra outra família/tema de horário: trocar BOARD, TL, BLOCOS, CENAS, PONTE e CTA no gen.py (âncoras A('palavra','palavra-anterior')).
Cuidado: #scenes precisa de z-index:0 (sem isso as cenas cobrem letreiro, frasco e legenda).
