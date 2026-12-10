const SINIR = +process.argv[2], DERIN = +process.argv[3];
const baslangic = process.argv[4].split(',').map(Number).sort((a,b)=>a-b);
let durumlar = new Map(); durumlar.set(baslangic.join(','), baslangic);
const ciftler = {};
function kaydet(S, d) { for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) { const k = S[i] + ',' + S[j]; if (ciftler[k] === undefined) ciftler[k] = d; } }
for (let d = 1; d <= DERIN; d++) {
  const yeni = new Map();
  for (const [k, S] of durumlar) {
    const uret = new Set();
    for (let i = 0; i < S.length; i++) for (let j = i; j < S.length; j++) {
      const a = S[i], b = S[j]; const z = [a + b, a * b, Math.abs(a - b)];
      if (a % b === 0) z.push(a / b); if (b % a === 0) z.push(b / a);
      for (const v of z) if (v >= 1 && v <= SINIR && !S.includes(v)) uret.add(v);
    }
    for (const v of uret) { const T = S.concat([v]).sort((x, y) => x - y); const kk = T.join(','); if (!yeni.has(kk)) { yeni.set(kk, T); kaydet(T, d); } }
  }
  durumlar = yeni;
}
console.log(JSON.stringify(ciftler));
