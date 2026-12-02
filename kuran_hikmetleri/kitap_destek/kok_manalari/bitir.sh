#!/bin/bash
cd /home/user/Mucit-ai/kuran_hikmetleri/kitap_destek/kok_manalari
python3 kok_sayfasi_denetle.py "$@" || exit 1
cd /home/user/Mucit-ai
for k in "$@"; do git add "kuran_hikmetleri/kitap_destek/kok_manalari/suallesmis/$k.json" "kuran_hikmetleri/kitap_destek/kok_manalari/suallesmis/$k.html" "kuran_hikmetleri/kitap_destek/kok_manalari/suallesmis/taslak/$k.json"; done
git commit -qm "Kök sayfası (Claude payı): $* (F 3-I 422)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Wissfu7E6eQzc5csB6tuKm" && git push -q origin HEAD 2>&1 | tail -1
