# Controle de Conteúdo · Valota Parfum

Pasta: **Documentos › Controle de Conteúdo Valota Parfum** (sincroniza com o iCloud, então também tem cópia na nuvem).
Os roteiros e a direção de arte continuam em Downloads › ClaudCode › squads › @valotaparfum.

Meta: **6 posts por dia** no Instagram e no TikTok (o mesmo conteúdo vai para os dois).
Plano atual: de 10/11/2026 a 09/12/2026, com 180 posts.

## Abrir
Abra o app **Controle Valota Parfum**: pela busca do Mac (Cmd + Espaço e digite "Controle"), pelo atalho na Mesa ou pelo Dock (arraste o app pra lá). Ele abre o Chrome em **http://valotaparfum.localhost:8765**.
O controle fica ligado em segundo plano até você desligar o Mac (usa cerca de 13 MB de memória). Depois de reiniciar, é só abrir o app de novo.
Se aparecer uma faixa vermelha no topo, o controle está desligado: abra o app e aperte Cmd + R.

**Onde ficam os dados:** tudo é salvo na hora em `dados/plano.json`, nesta pasta. A cada alteração vai uma cópia para `dados/backups/` (as últimas 40 alterações, mais 1 cópia por dia guardada por 90 dias).

> Na 1ª vez, o macOS pode perguntar se o app pode acessar a pasta Downloads. Responda Permitir.

## Marcar o que já foi feito
Cada post tem a caixinha **"Marcar como feito"**. Marque quando o post estiver no ar. Na Semana e na Produção também tem um quadradinho ao lado de cada post.
O painel no topo mostra **Dia / Semana / Mês**: quantos foram feitos de quantos, quantos faltam, a porcentagem e quantos dias você já gabaritou (6 de 6). Dia gabaritado ganha 🏆 e borda amarela no calendário.
Se marcar errado, é só desmarcar: o post volta para a etapa em que estava.

## CTAs e séries
- Cada post traz um **CTA ligado ao conteúdo**: cita o perfume, a ocasião ou o benefício de seguir o perfil. No card, 🔄 troca o CTA e 📋 copia. Os carrosséis trazem também o texto do **último slide**.
- **Séries Parte 1 → Parte 2:** a Parte 1 termina com "te conto no próximo vídeo" e a Parte 2 já está agendada para o dia seguinte. No card aparecem a série, a legenda pronta e a frase de abertura da Parte 2.
- A biblioteca inteira fica na aba **CTAs e séries**. Para mudar ou acrescentar CTAs, edite `ctas.py` e rode `python3 atualizar_ctas.py --so-md`. Isso também atualiza o `copy-viral-perfumes/conhecimento/ctas.md`, que a squad usa nos roteiros.

## As telas
| Tela | Pra que serve |
|---|---|
| **Hoje** | Os 6 posts do dia. Clique na etapa (Ideia → Roteiro → Produzido → Agendado → Postado) para avançar. Também mostra os alertas de atraso e a rotina do dia. |
| **Semana** | A grade de 7 dias, o que falta produzir (com estimativa de horas) e as gravações em que você aparece. |
| **Mês** | O calendário inteiro, com status e pilares de cada dia, mais o mix de pilares (comparado com a meta) e de formatos. |
| **Produção** | A fila em colunas. O ideal é ter sempre **42 posts prontos** para os 7 dias seguintes. |
| **Banco de ideias** | Ideias sem data. Serve para trocar uma pauta ou tapar um buraco. Ao agendar num horário ocupado, o post que estava lá volta para o banco. |
| **Resultados** | Média de views por pilar, formato e horário, e o ranking dos posts. Já vem com os 10 posts do seu TikTok. |
| **Rotina** | A rotina da semana e as regras de ouro. |

## Como o plano foi montado
- **Horários para agendar:** 08h carrossel · 11h narração · 13h avatar · 17h carrossel · 19h narração (horário de pico) · 21h avatar ou humanizado.
- **Humanizado (você gravando):** 3 por semana, postados na quarta, na sexta e no domingo. A gravação é na véspera (terça, quinta e sábado).
- **Pilares:** Nicho x Árabe 33% (o principal) · Indicação por ocasião 22% · Curiosidades 17% · Ranking 13% · Comédia 11% · Notícias 6%.
- **Por que a indicação fica às 19h:** no seu TikTok, os posts de ocasião (academia e date) tiveram média de 1.176 views, contra 486 dos comparativos. Por isso a indicação ocupa o horário de pico. Os comparativos ficam com o maior volume, como você pediu.
- **Primeiros dias:** usam conteúdo que já existe (vídeos e carrosséis do TikTok com capa nova e roteiros prontos da squad), para dar fôlego enquanto a produção em lote começa.
- **Datas especiais:** posts antigos refeitos na paleta (19 a 21/11), Black Friday (23 a 28/11, com a estreia do Plantão em 27/11), melhores do mês (30/11 e 01/12), melhores do ano (05 e 08/12) e presentes de Natal a partir de 01/12.
- **Capa:** cada post vem com uma capa sugerida, seguindo a cadência Petróleo & Âmbar. Confirme com o `proxima-capa.py` antes de postar. Quando o post for marcado como Postado, use o botão "Registrar no feed-log" dentro dele.

## Regras
- Nome sempre **Valota Parfum**.
- **[PREENCHER]** = um número que você precisa medir ou conferir (preço, fixação, borrifadas). Nunca inventar.
- Comparativo: o árabe "lembra" ou tem o "mesmo DNA". Nunca é "igual". Antes de roteirizar, conferir o par na Fragrantica.
- Para roteirizar, rode a squad **copy-viral-perfumes** no modo pacote com as pautas da semana.

## Gerar o próximo mês
```
python3 gerar_plano.py --inicio 2026-12-10 --dias 30 --anexar
```
