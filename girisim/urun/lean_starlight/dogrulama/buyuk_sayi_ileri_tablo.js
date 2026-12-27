const L=Number(process.argv[2]||1e12), K=+process.argv[3]||4;
// ileri tablo: deger -> en kucuk yol kumeleri (agirlik<=K), baslangic {1}
const P=new Map();P.set(1,[[]]);
const key=a=>a.join(',');
function bir(a,b,v){const s=new Set(a);b.forEach(x=>s.add(x));if(v!==undefined)s.add(v);return [...s].sort((x,y)=>x-y);}
let t0=Date.now();
for(let w=1;w<=K;w++){
  const yeni=new Map();
  const ent=[...P.entries()];
  for(const [a,pa] of ent)for(const [b,pb] of ent){
    const sonuc=[a+b,a-b,a*b];if(a%b===0)sonuc.push(a/b);
    for(const v of sonuc){ if(v<1||v>L||P.has(v)&&P.get(v)[0].length<w)continue;
      for(const x of pa){for(const y of pb){const M=bir(x,y,v);if(M.length!==w)continue;
        if(!yeni.has(v))yeni.set(v,new Map());yeni.get(v).set(key(M),M);}}}
  }
  for(const [v,m] of yeni){ if(!P.has(v))P.set(v,[...m.values()]);}
}
console.log('tablo',P.size,'ms',Date.now()-t0);
function ara(h){const t=Date.now();let best=1e9,n=0;
  for(const [a,pa] of P){
    const aday=[h-a,a-h,a+h];if(a!==0&&h%a===0)aday.push(h/a);if(h!==0&&a%h===0)aday.push(a/h);
    for(const b of aday){const pb=P.get(b);if(!pb)continue;
      for(const x of pa)for(const y of pb){const M=bir(x,y,h);n++;if(M.length<best)best=M.length;}}}
  return [best,Date.now()-t];}
for(const h of [67,500,997,123456,98765432,999999937,Number(L)-1,3141592653])console.log(h,ara(h));
