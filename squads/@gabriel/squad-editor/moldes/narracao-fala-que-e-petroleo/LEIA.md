# Molde NARRAÇÃO "FALA QUE É" PETRÓLEO (1º uso: v99 "Nunca fale o nome desses perfumes", 28/11/2026)
Formato "não fala que é o árabe X, fala que é a grife Y": capa (chamada em 3 linhas y 262–700, "NUNCA" amarelo + pílula;
3 frascos borrados com "?", o 3º amarelo) → 1 tela por par: "N DE 3" + SE PERGUNTAREM + pílula da pergunta,
árabe à esquerda ("NÃO FALA QUE É", contorno) → seta → grife à direita ("FALA QUE É", amarelo, brilho pulsando),
extra antes da grife entrar (foto real em card inclinado OU notas em pílulas), rodapé de piada (pílula com destaque)
→ 3º = segredo: borrado com "?", notas, foto real, desfoque some na palavra do nome → CTA com os 3 frascos → assinatura.
Fluxo: tools/voz.js (roteiro_voz.txt) → aprovar voz → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/
→ fontes/ (copiar de um vídeo anterior) + frascos/*.png + fotos/*.jpg → VEL=1.75 python3 moldes/narracao-fala-que-e-petroleo/gen.py output/vN/
→ node daphne.js output/vN/index_175.html 37 --quadros ... (revisar) → plano.json (tools/plano.js preparar/aprovar) → daphne com audio_map_175.json.
Frascos: Fragrantica direto por curl (funciona): https://fimgs.net/mdimg/perfume-thumbs/375x500.<ID>.2x.jpg (ID no fim da URL da Fragrantica)
→ direcao-de-arte/ferramentas/recortar-fundo-branco.swift (frasco BRANCO: recortar-objeto.swift) → aparar-recorte.swift.
Fotos: API do Commons por curl (generator=search, prop=imageinfo, iiurlwidth=1200) + crédito do autor na foto.
gen.py: âncoras A('palavra', 'palavra-anterior') — conferir quando o roteiro mudar.
