const SINIR = 40, DERIN = 5, baslangic = [2, 3];
let durumlar = new Map(); durumlar.set(baslangic.join(','), baslangic);
const ucluler = new Map();
for (let d = 1; d <= DERIN; d++) {
  const yeni = new Map();
  for (const [k, S] of durumlar) {
    const uret = new Set();
    for (let i = 0; i < S.length; i++) for (let j = i; j < S.length; j++) {
      const a = S[i], b = S[j]; const z = [a + b, a * b, Math.abs(a - b)];
      if (a % b === 0) z.push(a / b); if (b % a === 0) z.push(b / a);
      for (const v of z) if (v >= 1 && v <= SINIR && !S.includes(v)) uret.add(v);
    }
    for (const v of uret) {
      const T = S.concat([v]).sort((x, y) => x - y); const kk = T.join(',');
      if (!yeni.has(kk)) {
        yeni.set(kk, T);
        const R = T.filter(x => x > 3);
        for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length; j++) for (let l = j + 1; l < R.length; l++) {
          const key = R[i] + ',' + R[j] + ',' + R[l];
          if (!ucluler.has(key)) ucluler.set(key, d);
        }
      }
    }
  }
  durumlar = yeni;
}
require('fs').writeFileSync('uc_tam.json', JSON.stringify([...ucluler]));
console.log('ucluler', ucluler.size);
