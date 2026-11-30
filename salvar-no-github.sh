#!/bin/zsh
# Junta as novidades do GitHub, copia memórias + skills + controle de conteúdo pra dentro do projeto e envia tudo.
# Uso: ./salvar-no-github.sh   (ou peça ao Claude: "salva no GitHub")
# O que for apagado do Mac pra liberar espaço (outputs, referências) CONTINUA no GitHub.
set -e; export PATH="$HOME/.local/bin:$PATH"
cd "$(dirname "$0")"
P="$HOME/.claude/projects"
MEM="$P/$(pwd | sed 's/[^a-zA-Z0-9]/-/g')/memory"        # memória do projeto ClaudCode
MEM_HOME="$P/$(echo "$HOME" | sed 's/[^a-zA-Z0-9]/-/g')/memory"  # memória da pasta pessoal (onde o Claude abre por padrão)
MEM_ARQ="$P/$(echo "$HOME/Downloads/Arquivos" | sed 's/[^a-zA-Z0-9]/-/g')/memory"
CONTROLE="$HOME/Documents/Controle de Conteúdo Valota Parfum"
DEST=claude-config
mkdir -p "$MEM" "$MEM_HOME" "$HOME/.claude/skills" "$DEST/memoria" "$DEST/memoria-home" "$DEST/memoria-arquivos" controle-conteudo
EXC=(--exclude node_modules --exclude '.env*' --exclude .DS_Store --exclude __pycache__)

# 1. puxa o que a outra pessoa salvou e traz memórias/skills novas pra cá
git pull -q --rebase --autostash origin main || { echo "⚠️  Conflito ao puxar do GitHub, peça ajuda ao Claude."; exit 1; }
rsync -a --update $EXC "$DEST/memoria/" "$MEM/"
rsync -a --update $EXC "$DEST/memoria-home/" "$MEM_HOME/"
rsync -a --update $EXC "$DEST/skills/" "$HOME/.claude/skills/"

# 2. manda as memórias/skills/controle deste computador pro projeto
rsync -a --delete $EXC "$MEM/" "$DEST/memoria/"
rsync -a --delete $EXC "$MEM_HOME/" "$DEST/memoria-home/"
[ -d "$MEM_ARQ" ] && rsync -a --delete $EXC "$MEM_ARQ/" "$DEST/memoria-arquivos/"
rsync -a --delete $EXC "$HOME/.claude/skills/" "$DEST/skills/"
[ -d "$CONTROLE" ] && rsync -a --delete $EXC "$CONTROLE/" controle-conteudo/

# 3. adiciona tudo, mas NÃO apaga do GitHub o que foi apagado do Mac (só memórias/skills/controle seguem o Mac)
git add --ignore-removal .
git add -A "$DEST" controle-conteudo
git commit -q -m "Backup $(date '+%d/%m/%Y %H:%M') ($(whoami))" || echo "Nada novo pra salvar."
git push -q origin main && echo "✅ Salvo no GitHub."
