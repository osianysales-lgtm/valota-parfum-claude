# Molde NARRAÇÃO "ETIQUETA DE PREÇO" · PETRÓLEO (1º uso: v114 "8 perfumes que parecem caros, mas não são", 01/12/2026)
Ref.: reel @albertokouty.perfumes DgYJBAEpp2l (talking head, lista 1/8…8/8). Pedido: "faz um desse, muda algumas coisas pra não ficar tão parecido" + "um pouco do meu jeitinho".
Visual (diferente do v111 sedutores, que era o post anterior): petróleo aveludado (ruído SVG) + faixa de brilho dourado passando + poeira dourada subindo
+ notas do perfume da vez flutuando (2 profundidades, acompanham o corte lateral). Título fixo 2 linhas em y 252 (8 PERFUMES QUE PARECEM CAROS / MAS NÃO SÃO).
Perfume: contador "1/8" (y 372) · nome GB (fit 860) · marca · frasco no centro (FXC 580, base 1150, h 520, w ≤ 330) com piso âmbar + REFLEXO
· ETIQUETA de loja de luxo pendurada à direita (x 740): frente creme "PARECE CARO?" → vira (rotateY) no nome + 1 s e mostra "A PARTIR DE R$ ___" amarela, com caixa registradora
· coluna da esquerda (x 40–420) troca de grupo: notas (≤3 em linha 150 px + rótulo 34 px; 4–5 em grade 2 col 124 px) · lembra (card creme "INSPIRADO NO" + frasco da grife)
· mistura (2 frascos + "+") · liquidificador (SVG; frascos da grife caem e o copo enche no "bater") · lista (✓ pílulas) · selo (círculo girando)
· carimbos das piadas em y 1200 (um substitui o outro). Troca de perfume = corte lateral (cena entra da direita, sai pra esquerda, com borrão).
CTA do grupo no meio (pílula + print marcas/valota-parfum/grupo-whatsapp.png → grupo.png + LINK NA BIO + ✓ + slogan). Fim: 8 frascos + pergunta + carimbo.
Cuidado: o render força display; elementos flex precisam de disp:'flex' no E(). caber() encolhe rótulos da coluna esquerda até x 430.
Fluxo: roteiro.txt + roteiro_voz.txt (pronúncias de claude-config/memoria-home/pronuncias-perfumes.md, MESMO nº de palavras) → node tools/voz.js → 
VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/ → frascos (Fragrantica o.ID.jpg fundo branco → recortar-fundo-branco.swift
+ aparar-recorte.swift; frasco branco/prata ou vidro claro serrilhado = máscara por linha rowfill, ver v114) → José → notas/ (fimgs.net/mdimg/sastojci/o.ID.jpg
→ nota_alpha.js do molde sedutores; IDs: lavanda 1, íris 11, jasmim 14, neroli 17, âmbar 54, gengibre 62, cardamomo 63, canela 65, tonka 73, baunilha 74,
bergamota 75, toranja 76, limão 77, mandarina 82, pimenta-rosa 91, tabaco 96, rosa 105, pêssego 117, chocolate 136, abacaxi 170, mel 181, pera 182,
caramelo 183, couro 196, madeira 38, cedro 41, sálvia 52; uva/caju = Commons) → fontes/ → VEL=1.75 python3 moldes/narracao-etiqueta-preco/gen.py output/vN/
→ daphne --quadros → plano.js preparar/aprovar → daphne com audio_map_175.json (trilha árabe luxo 0,13).
Âncoras por índice: I(i,'palavra') (imprimir palavras_1x.json com índice antes).
