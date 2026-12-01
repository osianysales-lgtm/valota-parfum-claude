---
name: ref-torneio-aziz-DdJ_cAJBGs6
description: "Ref 30/11/2026 @AZIZ DdJ_cAJBGs6: torneio mata-mata de 16 masculinos (campeão Absolu Aventus); levantamento feito, pedido dela ainda por vir"
metadata:
  type: project
---

Em 30/11/2026 ela mandou o reel @AZIZ (loja saudita) DdJ_cAJBGs6. É um chaveamento de 16 perfumes de grife masculinos com frases curtas por duelo, e o campeão é o Creed Absolu Aventus. Ela pediu primeiro só o levantamento dos perfumes e a tradução fiel do que ele fala, e vai dizer depois o que quer fazer.

**How to apply:** o levantamento (duelos, vencedores e falas traduzidas) está em `squad-editor/output/ref-DdJ_cAJBGs6/PERFUMES E FALAS - ref DdJ_cAJBGs6.md`. O árabe do Golfo só saiu legível com o faster-whisper **large-v3** + initial_prompt com nomes dos perfumes em árabe; o "small" sai inutilizável. Ver [[referencia-igual-traducao-fiel]].

**Atualização 30/11:** ela trocou 3 duelos das oitavas e escolheu as quartas, as semis e a final (o Absolu Aventus continua campeão). O roteiro fechado está no mesmo .md. CTA: "Me segue para mais dicas e achados de perfumaria", com o avatar e o botão Seguir → Seguindo. O vídeo é só narração, com a mão real dela.
- A mão foi gravada em `~/Downloads/Referencia de minha mao perfumes.MOV` (4K vertical, 30 fps, 79 s). O fundo é a TV verde, sobre uma mesa de madeira real, e ela fez os gestos de pôr e de tirar o frasco com Le Male, MYSLF, Sauvage, D&G azul e um frasco quadrado verde.
- Chroma: `chromakey=0x2CE920:0.22:0.08,despill=green`. A mão recorta limpa. A mesa reflete o verde e some no key, então o key vale só acima da borda da mesa. Embaixo aparecem pés de cadeira, então recortar ali.
- O guia de gravação ficou em `output/ref-DdJ_cAJBGs6/guia-gravacao/`.
- **v112 (30/11):** fundo B (escuro, foco de luz sobre a mesa). Gancho na tela: "16 PERFUMES MASCULINOS. ESCOLHI SÓ UM." Efeito "tum" quando o vencedor sai. Narração neutra, igual à dele. Ela quer o chaveamento "igual ao dele, bem criativo, como campeonato mesmo".
- Os frascos estão em `output/frascos-torneio/final/` (16, Fragrantica dark, passaram no José). Na base do Stronger Intensely havia um furo de vidro, preenchido com a foto de fundo branco pelo vão de linha do alfa. O Absolu Aventus usado é o 84112.
- Voz: `output/v112-torneio-16-masculinos/` (roteiro_voz com as pronúncias DELA: Dílan Blu, Nichané, Absolü, Lê Bô, Ultra Mál, Strónguer, Pur Óm, Blê, Tófi, Avêntus, Críd; a 1ª versão, Nixanê/Absolú/Crid, foi reprovada: "pronúncias todas erradas"). Mandada em 1,75x e 1,5x pra ela aprovar.
- **01/12:** ela pediu uma mudança de plano: a copy passou a ter conectivos de campeonato e eliminatória (oitavas, quartas, semi, final ditos na fala), com a voz lenta a 1,5x. Na voz, Nishane = "Ninshãne" (não Nichané). Copy em `v112-torneio-16-masculinos/COPY v112 TORNEIO COM CONECTIVOS.md`.
- **Pronúncias FINAIS dela (01/12, 2ª correção):** Dílan Blu, Ninshãne, Absolú, Lê Bô, Últra Mêil, Strônguer, Strônguer Uíf Iú, Pur Óm, Blê, Blê de Shanél, Tófi, Avêntus, Absolú Avêntus, Críd. As minhas, que ela não corrigiu: Sôváj, Sílver Máuntein Uóter, Iv Sã Lo Rã, Maissélf, Jã Pól Goltiê, Lê Mál Elíksir, Bêntli, Versátchi, Dê Uãn. Usar essa tabela em todo vídeo novo.
- **01/12:** VOZ APROVADA ("show, agora sim aprovado"): `v112-torneio-16-masculinos/narracao_150.wav` (1min40s, 1,5x, ao vivo no presente, ponte "pode chamar o VAR"). As pronúncias aprovadas estão em [[pronuncias-perfumes]].
- **01/12, quadros pra aprovar:** `v112-torneio-16-masculinos/quadros/quadro.html?q=1..5`, render com scratchpad quadros.js. Escolhas dela: estilo Champions (petróleo e dourado) e taça desenhada em dourado fino; confete dourado incluído por mim. Mesa: `quadros/base/mesa.png`, madeira recolorida a partir do canal G do quadro vazio (f10), em largura total 1566 px com vinheta de foco. Mão: `mao4.png` (chroma gd<25, sem o frasco dela e sem o spray). Escala da cena S=.82, TX=200, base dos frascos na fonte ~1112–1135. ELIMINADO em bege (vermelho está fora da paleta), CLASSIFICADO em amarelo.

**Entregue 01/12/2026:** `squad-editor/output/v112-torneio-16-masculinos/REELS v112 TORNEIO 16 MASCULINOS 150.mp4` (1:55). Disco lotou no passo B (alpha .mov ~520 MB) → renderizar B com `--workers 1` (sem cópia de concat). Take D: a mão sai pela direita no meio do ar → frasco acelera e some em 3 quadros (make_mao.js, campo `op`).
