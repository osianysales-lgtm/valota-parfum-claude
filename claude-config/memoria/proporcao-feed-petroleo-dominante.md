---
name: proporcao-feed-petroleo-dominante
description: "26/11 ela reafirmou: no perfil, PETRÓLEO é a cor dominante, 50% dos posts; CREME 30%; ÂMBAR 5% (1 a cada 20). Volta a valer, acima do 'substitui 50/30/15/5'"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6db5e491-ca78-4a89-9294-6ff83f4a318b
  modified: 2026-11-26T19:55:55.405Z
---

Em 26/11/2026 a Osiany disse: "para você não esquecer: 50% é azul petróleo, ele é o dominante no meu perfil. Creme é 30%. E âmbar 5% (a cada 20, uma âmbar)."

Proporção de fundo dos posts no feed:
- **Petróleo #0F2E33: 50%**, a cor dominante do perfil
- **Creme Pergaminho #F2E8D8: 30%**
- **Âmbar #D49A4E: 5%**, ou seja, 1 post âmbar a cada 20
- os 15% restantes ficam com foto editorial / família, como no DIRECAO-DE-ARTE.md (ela não falou desses agora)

**Why:** ela notou que o perfil estava se afastando do petróleo como cor principal. Em 11/11 eu tinha anotado que o sistema por formato "substitui o 50/30/15/5 e o âmbar 1 a cada 20". Isso ficou errado: a proporção volta a valer.

**How to apply:** antes de escolher o fundo de qualquer post novo (vídeo, carrossel, capa), contar os últimos 20 posts do feed (instagram.com/valotaparfum no Playwright, sem o fixado):
- se o petróleo estiver abaixo de 10 em 20, o post vai em petróleo, mesmo que o anterior também tenha sido petróleo
- creme só entra se ainda couber nos 6 de 20
- **26/11, depois:** "o creme é o que menos tem que aparecer". Ela confirmou que os 30% são o TETO do creme, nunca a meta. Na dúvida entre creme e petróleo, vai petróleo. Nunca escolher creme só porque o post anterior foi escuro.
- âmbar só entra se não houver nenhum âmbar nos últimos 20

Os templates de cada formato ([[sistema-templates-por-formato]]) e a alternância claro × escuro continuam valendo como desempate, mas não podem derrubar o petróleo dos 50%. Dizer a ela a contagem e a cor escolhida antes de fazer a peça. Junto com [[paleta-50-50-cores-familia]] e [[valota-instagram-direcao-de-arte]].

**26/11, estado do perfil:** ela disse "olha o meu perfil, tem vários creme e não é assim". O perfil está com creme demais. Os próximos posts vão em PETRÓLEO até o creme ficar em 6 ou menos dos últimos 20. O feed-log.csv está desatualizado (parou no v78, 23/11): contar pelo Instagram real.
