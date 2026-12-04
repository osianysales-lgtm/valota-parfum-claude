# Molde NARRAÇÃO "3 ÁRABES QUE CHEIRAM DIFERENTE DE TUDO" · PETRÓLEO (1º uso: v115, 01/12/2026)
Ref.: reel @jeremiasperfumado DgD8BDoCsh- (talking head em espanhol, 73 s). Roteiro linha a linha em narração (51,7 s a 1,75x).
Derivado do narracao-ranking-creme (v104), virado pro petróleo, com:
- TÍTULO FIXO (#topo) a partir de y 250, 2 linhas Montserrat Black 46 px, aparece depois da capa e fica até o fim da fala.
- NOTAS NO FUNDO (#nt): 11 posições nas bordas, op. 0,5, flutuando; cada bloco (capa, perfume, grupo, final) tem as suas (NTFUNDO no gen.py).
- Capa: chamada + caixa amarela + "CHEGA DE…" com 3 batidos (frascos recortados) riscados na palavra → 3 minis borrados com "?" no "três"; anel amarelo no 3º no "último".
- Perfume: PERFUME N DE 3 (y 402) · notas em medalhão (2–4, y 500) · frasco cx 100 (725–1115) · LEMBRA O = grife em CARD BRANCO (sem recorte)
  ou selo tracejado NÃO LEMBRA NENHUMA GRIFE / AUTORAL (lembra=None + t_autoral) · nome amarelo (y 1132) + marca · pílulas (y 1268).
  O 3º é mistério (borrado com "?" até o nome) + caixa "pre" no lugar das notas até a 1ª nota.
- GRUPO no meio (entre o 2º e o 3º): ONDE ACHAR ÁRABE ORIGINAL? + print (marcas/valota-parfum/grupo-whatsapp.png → grupo.png) + O LINK TÁ NA BIO
  + selos ✓ que se substituem (fim = próximo − 0,32 s, senão sobrepõem) + SEM ÁRABE FALSO, SEM OFERTA FALSA em 2 linhas.
- FINAL sem salva/segue: FAMOSO, MAS COM CHEIRO DIFERENTE + os 3 frascos + frase em caixa amarela (2 linhas) → assinatura.
Fluxo: roteiro.txt + roteiro_voz.txt (mesmo nº de palavras) → node tools/voz.js --roteiro roteiro_voz.txt --out narracao_1x.mp3
→ VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/ → frascos (Fragrantica dark-375x500.ID.2x.webp → sharp trim;
grife = 375x500.ID.2x.jpg trim em card) → José (--fundo 0F2E33) → notas (fimgs.net/mdimg/sastojci/o.ID.jpg → 420 px quadradas; IDs pelo
fetch da página no Playwright: o HTML só traz t.ID.jpg sem nome, montar folha com o número e identificar olhando)
→ fontes/ (copiar do v104) → VEL=1.75 python3 moldes/narracao-3-diferentes-petroleo/gen.py output/vN/ → daphne --quadros (revisar a 390 px)
→ plano.json (plano.js preparar/aprovar) → node daphne.js output/vN/index_175.html END output/vN/audio_map_175.json --plano … --workers 2 --out "…mp4".
Cuidado: o card LEMBRA O não pode passar de y ~1080 (encostava no nome na 1ª versão).
