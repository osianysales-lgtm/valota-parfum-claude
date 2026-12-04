---
name: backup-github
description: Backup no GitHub (osianysales-lgtm/valota-parfum-claude) via ~/Downloads/ClaudCode/salvar-no-github.sh — salva as 3 memórias + controle de conteúdo
metadata:
  node_type: memory
  type: reference
  originSessionId: 9f5749f3-7679-453c-9a62-cbd220a8c017
  modified: 2026-11-30T00:10:35.818Z
---

Backup em github.com/osianysales-lgtm/valota-parfum-claude (repo PÚBLICO em 29/11/2026), pasta local ~/Downloads/ClaudCode.
- Rodar `./salvar-no-github.sh` lá dentro quando ela pedir "sobe/salva no GitHub".
- Desde 29/11/2026 o script salva 3 memórias: claude-config/memoria (projeto ClaudCode), memoria-home (esta, ~/.claude/projects/-Users-osianysales), memoria-arquivos; + skills + controle-conteudo/ (cópia de Documents/Controle de Conteúdo Valota Parfum).
- Usa `git add --ignore-removal`: o que ela apaga do Mac pra liberar espaço (outputs, referências) continua no GitHub. Vídeos/PNG/MP3 de output e .env não sobem (.gitignore).

**How to apply:** antes de ela apagar pastas por falta de espaço, rodar o backup. Ver [[moldes-video-pasta-propria]].

**01/12/2026:** a pasta ClaudCode ficou vazia quando EU rodei o script (com bash, de fora da pasta). Ela NÃO apagou; achei que tinha sido ela por um mal-entendido. Restaurei do GitHub no mesmo lugar (~/Downloads/ClaudCode). Ver [[nunca-apagar-nada]].
