---
name: molde-cada-um-na-sua-hora
description: "Molde CADA UM NA SUA HORA (v103, 29/11/2026): família de perfumes por horário, letreiro de aeroporto + linha do tempo + 6 cenários ilustrados em SVG na paleta, frascos oficiais da marca"
metadata:
  type: project
---

Em 29/11/2026 ela mandou o reel @pulso.perfumeria Df7qQwMCAMo (família 9 PM da Afnan, cada um num horário, em espanhol) e pediu: "igual, em português, com nossa paleta, mais sofisticado e mais bonito". Escolheu a versão A do squad ("hora errada"), a ponte da padaria ("…qual irmão levar"), o CTA do grupo do WhatsApp e o "9 PM" falado em inglês ("Náin piêm" no roteiro_voz). Aprovou a voz com "manda bala".

Molde: `squad-editor/moldes/narracao-horarios-petroleo/` (gen.py, template.html, LEIA.md). Vídeo: `output/v103-familia-9pm-horarios/REELS v103 FAMILIA 9 PM 175.mp4` (53 s). Banco de frascos e notas: `output/frascos-9pm/`.

**Why:** o "mais sofisticado" saiu de três coisas: cenários desenhados só com a paleta, fotos oficiais da marca em vez de ilustração, e notas em medalhão com foto real.

**How to apply:**
- Frasco: a loja oficial afnan.com é Shopify (`/products/<handle>.json`) e tem fotos de frente, no mesmo ângulo.
- IDs das notas: abrir a página da Fragrantica no Playwright e dar `fetch` nas outras páginas de dentro do navegador.
- Nota que não se lê no círculo (o couro da Fragrantica parece pano) vira foto de objeto: um cinto de couro em close.
- A mesma maçã não serve pra dois perfumes: a do 9 PM original virou maçã vermelha.
- Frasco escuro em cena escura (Night Out na balada) precisa de foco de luz atrás.
- Ver [[aprovar-voz-antes-do-video]], [[recortes-lupa-revisao]], [[capa-legivel-no-feed]] e [[video-estilo-limpo-formal]].
