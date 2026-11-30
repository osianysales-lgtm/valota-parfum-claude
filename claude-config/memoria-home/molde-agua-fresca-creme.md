---
name: molde-agua-fresca-creme
description: "v109 (30/11) 5 árabes frescos assinatura até R$ 300 — molde novo narracao-agua-fresca-creme: água petróleo no creme, notas em bolhas, LEMBRA O em vidro, troca por onda"
metadata:
  type: project
---

**v109 "5 árabes frescos pra assinatura até R$ 300"** (30/11/2026), versão A do squad. Ela pediu um vídeo cômico, rápido e "um pouco comigo".
- Lista: Hawas, Urban Elixir, Fakhar Black, 9am Dive e Jean Lowe Immortal, que fica guardado e lembra o L'Immensité.
- O Asad Zanzibar foi REPROVADO: "tira pelo amor de zeus, tem perfumes que dá pro dia a dia".
- Pasta: `squad-editor/output/v109-arabes-frescos-assinatura/`.

**Molde novo:** `squad-editor/moldes/narracao-agua-fresca-creme/` (gen.py e template.html).
- Fundo creme com água petróleo embaixo, desenhada em canvas a cada quadro: onda, raios de luz e bolhas.
- O frasco fica na água, com reflexo e o pé "molhado".
- As notas sobem como bolhas de vidro.
- "LEMBRA O" fica num card de vidro fosco.
- Na troca de perfume, a água sobe, cobre a tela e desce. Tem splash, borbulha e tilintar de vidro.
- O `data-fit` só mede elementos visíveis, porque cena com display:none mede 0. Por isso o ajuste roda a cada quadro.

**Frascos:** dark-mode da Fragrantica (IDs no gen.py, banco em `frascos/png`), com José OK.
- Notas: `output/frascos-club-de-nuit/notas640`.

**Partes dela:** gancho e ponte gravados ficaram pendentes. A ponte é a "abaixo-assinado" ou outra das 3.

Ver [[videos-diferentes-entre-si]], [[gancho-com-valor]] e [[jose-verifica-todo-recorte]].

**REPROVADO o visual creme com água desenhada (30/11):** ela disse "muito amador, parece desenhado, cara de ia, quero algo elegante, nada bobinho".
- O molde foi renomeado para `moldes/narracao-editorial-agua/`.
- O que mudou:
  - fundo com FOTO REAL de água (luz de piscina, Commons, CC BY), escurecida no petróleo e em deriva lenta, com vinheta e luz de estúdio;
  - piso com fio âmbar e reflexo curto;
  - número fino (Montserrat 100) em âmbar, nome em Gotham creme e marca espaçada em âmbar;
  - coluna "lembra o" editorial à direita;
  - notas numa linha fina;
  - brilho passando só dentro do vidro (mask-image = o próprio PNG);
  - troca de cena por escurecida curta + entrada com desfoque;
  - nº 1 em silhueta com brilho âmbar;
  - SFX discretos.
- O que saiu: bolhas, onda de canvas, pílulas, caixas de legenda e "?" de desenho.
- **Regra:** elementos "desenhados" (onda, bolha, ícone, "?") = cara de IA. Preferir foto real + tipografia editorial.
