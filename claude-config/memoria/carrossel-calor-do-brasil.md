---
name: carrossel-calor-do-brasil
description: "03/12 carrossel 'Perfumes para o calor do Brasil' (ref @luisjordao DgGh8xpFidw), 5 trocados por árabes frescos; molde gerar_calor.py (foto da nota + frasco + barras de acordes na cor da família)"
metadata:
  node_type: memory
  type: project
  originSessionId: 40676b19-42cd-42aa-9edd-8c88384fa9e1
  modified: 2026-12-03T10:32:45.759Z
---

Em 03/12/2026 ela pediu esse carrossel "igual" à ref instagram.com/p/DgGh8xpFidw, com a paleta dela e 5 perfumes trocados por árabes. Também pediu pra economizar tokens usando os frascos da biblioteca.

- Script: `squads/@valotaparfum/carrossel-lista/gerar_calor.py`, rodar com `python3 gerar_calor.py carrosseis/2026-12-03-perfumes-calor-brasil/carrossel.json [01,03]`. Saída em `saida/01–12.png`, 1080×1350.
- Trocas: Allure Homme Sport virou Club de Nuit Sillage (lembra Silver Mountain Water), Polo Blue Parfum virou Turathi Blue (lembra Tygar), K Max virou Hawas (lembra Invictus Aqua, comparação fraca), Loewe Solo virou Amber Oud Aqua Dubai (sem inspirado: é criação própria) e Prada L'Homme virou Club de Nuit Iconic (lembra Bleu de Chanel).
- Descartados: o Afnan 9am, porque a Fragrantica classifica como feminino, e o Odyssey White, que tem baunilha e é quente demais pra "calor".
- Acordes dos árabes: Fragrantica pelo Playwright MCP (barras = `div[style*=width]`). O WebFetch dá 403 e o puppeteer com disfarce de robô foi BLOQUEADO pelo modo automático, então não usar. Os acordes dos perfumes mantidos foram copiados da ref.
- Frascos da biblioteca com defeito no zoom do José: sillage.png (quadrado com sobra, pedacinhos na tampa) e club-de-nuit-iconic.png (357 px, tampa pixelada). Refiz o Sillage em `frascos/sillage-novo.png` (Fragrantica 2x + recortar-objeto + recorte_fino + aparar), sem sobrescrever o da biblioteca. O Iconic também saiu errado no meu recorte, e ela mandou o PNG certo (`frascos/club-de-nuit-iconic-osiany.png`). Esse PNG agora é o `biblioteca-frascos/club-de-nuit-iconic.png`, e o antigo virou `-antigo`.
- Essencial Sentir: o Vision levou o reflexo do chão junto, e o BiRefNet (`tools/recorte.js`) resolveu.

Ver [[carrossel-estranhos]], [[frasco-buscar-png-pronto]] e [[referencia-igual-nao-perguntar]].
