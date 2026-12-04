---
name: carrossel-homem-liso-rico-milionario
description: "03/12 carrossel 'Quer ter cheiro de… HOMEM LISO / RICO / MILIONÁRIO' (ref @leperfumaria.br DgdrDRqmAEE), 5 lâminas, molde gerar_rico.py; trocas dela e apelidos falados (House Black = Hawas Black, quid = Creed)"
metadata:
  node_type: memory
  type: project
  originSessionId: e9066237-9a94-4569-9624-a4c1b5a2d67b
  modified: 2026-12-03T10:50:43.557Z
---

Em 03/12/2026 ela pediu um carrossel "igual" à ref instagram.com/p/DgdrDRqmAEE. A ref tem 5 lâminas: liso, "Ou", rico, "Ou" e milionário, com 7 ou 8 frascos em volta do rótulo e a selfie da criadora no espelho como fundo.

- Script: `squads/@valotaparfum/carrossel-lista/gerar_rico.py carrosseis/2026-12-03-cheiro-de-homem-rico/carrossel.json [05]`. Fundo petróleo com luz no centro (no lugar da selfie), Montserrat e emoji Apple. A cor do rótulo sobe junto com o nível: creme, depois âmbar, depois dourado.
- Trocas dela: Vibrato virou **Regent Maison Asrar** (o "dupe da Maison Asrar"), Creed Himalaya virou **Gris da Bidaya Parfums** (Fragrantica 135644), Boadicea azul virou **Hawas Black** e Gris Charnel virou **Bleu de Chanel Parfum** (ela disse "Blanc").
- Os nomes chegam por ditado: "House Black" = Hawas Black, "quid" = Creed, "Budseia" = Boadicea, "Bidaia" = Bidaya.
- Frascos da ref que identifiquei ampliando: Elite VIP é da Aurora Scents, o Aromatix verde-água é o **Sun Kissed** e o Dynasty é da Lattafa.
- Os IDs da Fragrantica saem pela busca dela no Playwright (`/search/?query=`, 1º link). Já o suggest.json da intenseoud e da arabicparfums deu bloqueio no curl.
- Amber Empire: a tampa é vazada e o recorte deixou o miolo branco. Resolvi com flood fill do branco a partir do centro do vão e depois limpei a franja.
- 18 frascos novos foram pra biblioteca-frascos/ em 03/12.

**03/12 (fundo):** ela mandou 2 fotos e pediu "sem aparecer muito". A de terno ficou na lâmina do rico (`fundos/rico-terno.png`, foto_op 0,6, porque a foto já é escura) e a do Porsche com o pôr do sol na do milionário (`fundos/milionario-porsche.png`, foto_op 0,45). As duas ficam com blur de 2 px e véu petróleo por cima. No gerar_rico.py são os campos `foto`, `foto_op` e `foto_pos`. Com 0,32 a foto do terno sumia.

Falta a aprovação dela. Ver [[referencia-igual-nao-perguntar]], [[frasco-buscar-png-pronto]] e [[carrossel-calor-do-brasil]].
