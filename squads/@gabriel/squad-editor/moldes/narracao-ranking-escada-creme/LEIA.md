# Molde NARRAÇÃO RANKING EM ESCADA · CREME (1º uso: v118 "Ranking de inspirados no Hacivat", 02/12/2026)
Ref.: reel DeUX2hZMpK9 (talking head, ranking em 3 rodadas). Pedido dela: "coloca exatamente o que estava escrito no dele".
Tela: título fixo "Ranking de / inspirados" + card branco da grife (y 262+) · rodada em Anton verde itálico com contorno (SIMILARIDADE /
FIXAÇÃO / CUSTO BENEFÍCIO) · escada 1º (topo) → 4º à esquerda, enche do 4º ao 1º, 1º com borda amarela · palco à direita: frasco da vez
+ círculo da posição + nome/marca · selo MEU PREFERIDO ❤️ · CTA do grupo no meio (print + LINK NA BIO + slogan) · placar final das rodadas com 🏆.
Fluxo: roteiro.txt + roteiro_voz.txt → node tools/voz.js → aprovar voz → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/
→ filtro do ronco (narracao_175_limpa.wav, ver memória narracao-ronco) → frascos/ (biblioteca-frascos primeiro) + José → fontes/ + grupo-whatsapp.png
→ VEL=1.75 python3 moldes/narracao-ranking-escada-creme/gen.py output/vN/ → daphne --quadros → plano.json (preparar/aprovar) → daphne com audio_map_175.json.
Cuidado nas âncoras A(): palavra repetida pega a 1ª ocorrência ("levou" do fim virou o "não levou o ouro" → A('levou','perdeu')).
SFX medidos ≤ −12 dB da voz: whoosh_suave .05, whoosh_rapido .08, pop_leve .14, plim .10.
