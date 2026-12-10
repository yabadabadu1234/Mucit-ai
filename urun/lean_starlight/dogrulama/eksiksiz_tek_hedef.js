const SINIR = +process.argv[2] || 200, DERIN = +process.argv[3] || 6;
let durumlar = new Map();
const baslangic = [1];
durumlar.set(baslangic.join(','), baslangic);
const en = new Array(SINIR + 1).fill(-1); en[1] = 0;
const ornek = new Array(SINIR + 1).fill(null);
for (let d = 1; d <= DERIN; d++) {
  const yeni = new Map();
  for (const [k, S] of durumlar) {
    const uret = new Set();
    for (let i = 0; i < S.length; i++) for (let j = i; j < S.length; j++) {
      const a = S[i], b = S[j];
      const z = [a + b, a * b, Math.abs(a - b)];
      if (a % b === 0) z.push(a / b);
      if (b % a === 0) z.push(b / a);
      for (const v of z) if (v >= 1 && v <= SINIR && !S.includes(v)) uret.add(v);
    }
    for (const v of uret) {
      if (en[v] < 0) { en[v] = d; ornek[v] = S.concat([v]); }
      const T = S.concat([v]).sort((x, y) => x - y);
      const kk = T.join(',');
      if (!yeni.has(kk)) yeni.set(kk, T);
    }
  }
  durumlar = yeni;
  console.error('derinlik', d, 'durum', durumlar.size, 'bulunan', en.filter(x => x >= 0).length);
  if (durumlar.size > 6e6) break;
}
const sayac = {};
for (let v = 1; v <= SINIR; v++) { const x = en[v]; sayac[x] = (sayac[x] || 0) + 1; }
console.log(JSON.stringify(sayac));
const tablo = [];
for (let v = 1; v <= SINIR; v++) tablo.push(v + ':' + en[v]);
console.log(tablo.join(' '));
