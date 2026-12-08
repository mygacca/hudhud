#!/usr/bin/env bash
# Lessons need no setup: python3 scripts/check.py <lesson.hud>  (Node + Python Playwright with Chrome).
#   bash scripts/setup.sh --engine   only when engine/src changed: installs jsdom in engine/tools for the full suite
#                                    (test_harness.js, test_import.js). node_modules is git-ignored.
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
if [ "$1" != "--engine" ]; then
  echo "✅ nothing to set up for a lesson: python3 $REPO/scripts/check.py lessons/<course>-<unit>.hud"
  exit 0
fi
cd "$REPO/engine/tools"
if [ ! -d node_modules/jsdom ]; then
  npm install --silent --no-audit --no-fund >/dev/null 2>&1 || npm install --no-audit --no-fund jsdom@24.1.3
fi
node -e "require('./node_modules/jsdom')" && echo "✅ engine tools ready: $REPO/engine/tools"
