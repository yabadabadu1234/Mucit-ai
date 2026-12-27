#!/bin/bash
cd "$(dirname "$0")"
python3 kok_sayfasi_denetle.py "$@" || exit 1
cd ../../..
for k in "$@"; do git add "kuran_hikmetleri/eser/kok_maddeleri/$k.json" "kuran_hikmetleri/eser/kok_maddeleri/$k.html" "kuran_hikmetleri/eser/kok_maddeleri/taslak/$k.json"; done
git commit -qm "Kök sayfası (Claude payı): $* (F 3-I 422)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Wissfu7E6eQzc5csB6tuKm" && git push -q origin HEAD 2>&1 | tail -1
