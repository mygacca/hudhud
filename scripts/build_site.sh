#!/usr/bin/env bash
# Builds the GitHub Pages site (engine 3.4, build.js --site):
#   index.html (the engine, no course inside), courses/<id>.<hash>.json (one file per course),
#   courses/index.json (the list the engine reads), sw.js (keeps the game on the device, offline).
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
# accounts (engine 3.5): site/cloud.json = {"apiKey": "...", "projectId": "..."} from the Firebase console; absent = no accounts
cloud=()
[ -f "$REPO/site/cloud.json" ] && cloud=(--cloud "$REPO/site/cloud.json")
node "$REPO/engine/tools/build.js" --site "$OUT" --packs "$REPO/engine/packs-none" --no-samples "${extra[@]}" "${cloud[@]}"
