#!/usr/bin/env bash
# Builds the GitHub Pages site: the engine with every course file in courses/ embedded.
#   bash scripts/build_site.sh [out-dir]      (default: _site, git-ignored)
# Every course file is validated first; one failure stops the build, so a broken file never goes live.
# Only courses/<course>/<course>.hudhud.json are taken (not support/ or other subfolders).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(mkdir -p "${1:-$REPO/_site}" && cd "${1:-$REPO/_site}" && pwd)"
extra=()
for f in "$REPO"/courses/*/*.hudhud.json; do
  res="$(node "$REPO/engine/tools/validate.js" "$f")" || { echo "$res"; exit 1; }
  echo "${res%%$'\n'*}"
  extra+=(--extra "$f")
done
[ ${#extra[@]} -gt 0 ] || { echo "❌ no course files in courses/"; exit 1; }
node "$REPO/engine/tools/build.js" --packs "$REPO/engine/packs-none" --no-samples "${extra[@]}" --out "$OUT/index.html"
touch "$OUT/.nojekyll"
