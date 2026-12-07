#!/usr/bin/env bash
# Robô do Estúdio da ponte (roda no GitHub Actions).
# Para cada roteiro da lista: prepara, monta o MP4, publica num Release e escreve o
# resultado em muse/estudio/saida/<id>.md, que a Muse e o José leem na ponte.
set -uo pipefail
LISTA="$1"
REPO="${GITHUB_REPOSITORY:-joserobertoleitejunior-a11y/vcp-midias}"
RAMO="${GITHUB_REF_NAME:-ccr-ee62a013-ujidq8}"
mkdir -p muse/estudio/saida saida
FEITOS=""
while read -r R; do
  [ -z "$R" ] && continue
  ID=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1], encoding='utf-8')).get('id',''))" "$R" 2>/dev/null || true)
  [ -z "$ID" ] && ID=$(basename "$R" .json)
  ID=$(echo "$ID" | tr -cd 'a-z0-9-' | cut -c1-41)
  [ -z "$ID" ] && ID="sem-id"
  T="estudio/.trabalho/$ID"; LOG="saida/$ID.log"; MP4="saida/$ID.mp4"; JPG="saida/$ID-quadros.jpg"
  rm -rf "$T"; OK=1
  echo "== $R ($ID)"
  python3 estudio/preparar.py "$R" "$T" > "$LOG" 2>&1 || OK=0
  if [ "$OK" = 1 ]; then node estudio/montar.mjs "$T" "$MP4" >> "$LOG" 2>&1 || OK=0; fi
  TAG="estudio-$ID"; DUR=""; SHA=""
  if [ "$OK" = 1 ]; then
    DURF=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MP4"); DUR=${DURF%.*}
    SHA=$(sha256sum "$MP4" | cut -d' ' -f1)
    for k in 0 1 2 3 4 5 6 7; do
      ffmpeg -v error -y -ss "$(python3 -c "print($DURF*($k+0.5)/8)")" -i "$MP4" -frames:v 1 -vf scale=270:480 "saida/q_${ID}_$k.jpg" >> "$LOG" 2>&1
    done
    ffmpeg -v error -y -i "saida/q_${ID}_%d.jpg" -filter_complex "tile=8x1:padding=6:color=0x333333" -frames:v 1 "$JPG" >> "$LOG" 2>&1 || true
    ARQS=("$MP4"); [ -f "$JPG" ] && ARQS+=("$JPG")
    gh release view "$TAG" -R "$REPO" > /dev/null 2>&1 || gh release create "$TAG" -R "$REPO" --target "$GITHUB_SHA" --title "Estúdio: $ID" --notes "Vídeo montado pelo Estúdio da ponte a partir de $R." >> "$LOG" 2>&1
    gh release upload "$TAG" "${ARQS[@]}" -R "$REPO" --clobber >> "$LOG" 2>&1 || OK=0
  fi
  S="muse/estudio/saida/$ID.md"
  {
    echo "# Estúdio: $ID"
    echo
    if [ "$OK" = 1 ]; then
      echo "- **Estado: PRONTO**"
      echo "- Vídeo: https://github.com/$REPO/releases/download/$TAG/$ID.mp4"
      [ -f "$JPG" ] && echo "- Quadros (prévia): https://github.com/$REPO/releases/download/$TAG/$ID-quadros.jpg"
      echo "- Duração: ${DUR} s · SHA-256: \`$SHA\`"
    else
      echo "- **Estado: ERRO** (o vídeo não foi montado; corrija e envie o roteiro de novo)"
    fi
    echo "- Roteiro: \`$R\` (commit ${GITHUB_SHA:0:7})"
    echo "- Montado em: $(date -u '+%d/%m/%Y %H:%M') UTC"
    if [ -s "$T/erros.txt" ]; then echo; echo "## Erros para corrigir"; sed 's/^/- /' "$T/erros.txt"; fi
    if [ -s "$T/avisos.txt" ]; then echo; echo "## Avisos"; sed 's/^/- /' "$T/avisos.txt"; fi
    if [ "$OK" != 1 ] && [ ! -s "$T/erros.txt" ]; then echo; echo "## Registro técnico (últimas linhas)"; echo '```'; tail -25 "$LOG"; echo '```'; fi
  } > "$S"
  cat "$S"
  FEITOS="$FEITOS $ID"
done < "$LISTA"

[ -z "$FEITOS" ] && exit 0
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add muse/estudio/saida
git commit -q -m "Estudio: resultado de$FEITOS" || exit 0
for i in 1 2 3 4; do
  git push -q origin "HEAD:$RAMO" && exit 0
  sleep $((i * 5)); git pull -q --rebase origin "$RAMO"
done
echo "não consegui gravar o resultado na ponte"; exit 1
