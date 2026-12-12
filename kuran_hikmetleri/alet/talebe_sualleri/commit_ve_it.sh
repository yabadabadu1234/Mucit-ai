#!/usr/bin/env bash
# Kullanım: commit_ve_it.sh "<mesaj>" ; yalnız kök dosyaları, serh ve veritabanı yolları eklenir.
set -u
cd "$(git rev-parse --show-toplevel)"
git add kuran_hikmetleri/defter/kelime_kaydi kuran_hikmetleri/alet/talebe_sualleri/veritabani kuran_hikmetleri/alet/talebe_sualleri/serh kuran_hikmetleri/defter/kok_esas/kisa_anlam_duzeltme.json kuran_hikmetleri/defter/kok_esas/edat_token_anlamlari.json 2>/dev/null
git reset -q -- 'kuran_hikmetleri/alet/talebe_sualleri/veritabani/*/_sayfa' 2>/dev/null
git diff --cached --quiet && { echo "eklenecek değişiklik yok"; exit 0; }
git commit -q -m "$1" || exit 1
for i in 1 2 3 4 5; do
  git pull --rebase -q origin "$(git rev-parse --abbrev-ref HEAD)" 2>/dev/null
  git push -q 2>/dev/null && { echo "gönderildi"; exit 0; }
  sleep $((i*5))
done
echo "gönderilemedi (yerelde commit duruyor)"; exit 1
