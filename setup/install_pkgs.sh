#!/bin/bash
# Runs by itself at the start of every cloud session (.claude/settings.json, SessionStart hook).
# Python Playwright: check.py plays every lesson in a real browser (the session's own Chrome at $CHROME_PATH).
# poppler-utils: pdfinfo, pdftotext and pdftoppm for transcription (tools/src_pages.py).
# Each install is skipped when the tool is already there.
if [ "$CLAUDE_CODE_REMOTE" != "true" ]; then
  exit 0
fi
python3 -c "import playwright" 2>/dev/null || pip install --quiet --break-system-packages playwright || true
command -v pdftoppm >/dev/null 2>&1 || (apt-get update -qq && apt-get install -y -qq poppler-utils) >/dev/null 2>&1 || true
exit 0
