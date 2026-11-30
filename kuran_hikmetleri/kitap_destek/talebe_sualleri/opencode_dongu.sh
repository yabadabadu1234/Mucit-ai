#!/usr/bin/env bash
# opencode (ücretsiz model, düşük düşünme) bu cilt için sayfa sayfa çalışır. Kullanım: opencode_dongu.sh <cilt> <ilk_sayfa> <son_sayfa>
set -u
CILT="$1"; ILK="$2"; SON="$3"
KOK="$(git rev-parse --show-toplevel)"; cd "$KOK"
TD=kuran_hikmetleri/kitap_destek/talebe_sualleri
MODEL="${OPENCODE_MODEL:-opencode/deepseek-v4.1-flash-free}"
for ((s=ILK; s<=SON; s++)); do
  f="$TD/veritabani/cilt_$CILT/sayfa_$(printf %04d $s).json"
  [ -f "$f" ] && continue
  python3 $TD/sayfa_hazirla.py "$CILT" "$s" >/dev/null 2>&1
  timeout 2400 opencode run -m "$MODEL" --dir "$KOK" "$(cat $TD/AJAN_ISTEMI.md) SANA VERİLEN İŞ: yalnız cilt $CILT, sayfa $s. Bitirince $f dosyasını KAIDELER.md §6 biçiminde yaz ve ILERLEME.json'daki cilt_$CILT.son_biten_sayfa değerini $s yap." >> /tmp/opencode_c${CILT}.log 2>&1
  if [ -f "$f" ]; then
    echo "$(date +%T) cilt $CILT sayfa $s bitti" >> /tmp/opencode_dongu.log
    if (( s % 50 == 0 )); then bash $TD/commit_ve_it.sh "opencode cilt $CILT sayfa $((s-49))-$s" >> /tmp/opencode_dongu.log 2>&1; fi
  else
    echo "$(date +%T) cilt $CILT sayfa $s dosya yazılmadı; tekrar denenecek" >> /tmp/opencode_dongu.log
    s=$((s-1)); sleep 120
  fi
done
