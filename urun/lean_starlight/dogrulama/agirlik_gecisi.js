const SINIR = +process.argv[2] || 200, W = +process.argv[3] || 6, PAY = +process.argv[4] || 1, TAVAN = +process.argv[5] || 60;
const S = (process.argv[6]||"1").split(",").map(Number);
function altKume(a, b) { let i = 0, j = 0; if (a.length > b.length) return false; while (i < a.length && j < b.length) { if (a[i] === b[j]) { i++; j++; } else if (a[i] > b[j]) j++; else return false; } return i === a.length; }
function birles(a, b, v) { const s = new Set(a); b.forEach(x => s.add(x)); s.add(v); return [...s].sort((x, y) => x - y); }
function kapilar(v) { const o = []; for (let a = 1; a <= v - a; a++) o.push([a, v - a]); for (let b = 1; v + b <= SINIR; b++) o.push([v + b, b]); for (let a = 1; a * a <= v; a++) if (v % a === 0) o.push([a, v / a]); for (let b = 1; v * b <= SINIR; b++) o.push([v * b, b]); return o; }
const kap = []; for (let v = 1; v <= SINIR; v++) kap[v] = kapilar(v);
const P = []; for (let v = 1; v <= SINIR; v++) P[v] = null;
S.forEach(s => P[s] = [[]]);
const en = new Array(SINIR + 1).fill(-1); S.forEach(s => en[s] = 0);
const t0 = Date.now();
for (let w = 1; w <= W; w++) {
  const eklenecek = [];
  for (let v = 1; v <= SINIR; v++) {
    if (S.includes(v)) continue;
    const bu = [];
    for (const [a, b] of kap[v]) {
      const pa = P[a], pb = P[b]; if (!pa || !pb) continue;
      for (const m1 of pa) { if (m1.length > w - 1) continue; for (const m2 of pb) { if (m2.length > w - 1) continue; const M = birles(m1, m2, v); if (M.length === w) bu.push(M); } }
    }
    eklenecek.push([v, bu]);
  }
  for (const [v, bu] of eklenecek) {
    for (const M of bu) {
      if (en[v] >= 0 && M.length > en[v] + PAY) continue;
      P[v] = P[v] || [];
      if (P[v].some(x => altKume(x, M))) continue;
      P[v] = P[v].filter(x => !altKume(M, x)); P[v].push(M);
      if (en[v] < 0) en[v] = M.length;
    }
    if (P[v] && P[v].length > TAVAN) P[v] = P[v].slice(0, TAVAN);
  }
  console.error('agirlik', w, 'bulunan', en.filter(x => x >= 0).length, 'ms', Date.now() - t0);
}
require("fs").writeFileSync(process.argv[7]||"P.json", JSON.stringify(P));
