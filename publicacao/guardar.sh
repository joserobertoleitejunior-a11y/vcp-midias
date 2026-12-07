#!/usr/bin/env bash
# Sobe cada vídeo pronto num Release (pub-<id>), apaga as partes base64 do repositório
# e grava estado.json, quadros.jpg e a agenda na ponte.
set -uo pipefail
REPO="${GITHUB_REPOSITORY:-joserobertoleitejunior-a11y/vcp-midias}"
RAMO="${GITHUB_REF_NAME:-ccr-ee62a013-ujidq8}"
while IFS=$'\t' read -r ID PASTA; do
  [ -z "$ID" ] && continue
  TAG="pub-$ID"
  gh release view "$TAG" -R "$REPO" > /dev/null 2>&1 || \
    gh release create "$TAG" -R "$REPO" --target "$GITHUB_SHA" --title "Post: $ID" \
      --notes "Vídeo pronto para o @vibecodingprocess (publicação automática)." > /dev/null
  if gh release upload "$TAG" "saida/$ID.mp4" -R "$REPO" --clobber; then
    echo "guardado: $ID"
  else
    python3 publicacao/preparar.py falhou "$ID" "não consegui guardar o vídeo no Release; a ponte tenta de novo no próximo envio"
  fi
  # o vídeo fica no Release: as partes pesadas saem do repositório
  rm -f "$PASTA"/video.mp4.b64.* "$PASTA"/video.mp4
done < saida/prontos.txt
# erros também limpam o vídeo montado (só as partes originais ficam, para a Muse corrigir)
find muse/publicar -name video.mp4 -delete 2>/dev/null || true

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -A muse/publicar
git diff --cached --quiet && { echo "nada mudou"; exit 0; }
PRONTOS=$(cut -f1 saida/prontos.txt | tr '\n' ' ')
git commit -q -m "Publicar: ${PRONTOS:-conferência} na agenda"
for i in 1 2 3 4; do
  git push -q origin "HEAD:$RAMO" && exit 0
  sleep $((i * 5)); git pull -q --rebase origin "$RAMO"
done
echo "não consegui gravar na ponte"; exit 1
