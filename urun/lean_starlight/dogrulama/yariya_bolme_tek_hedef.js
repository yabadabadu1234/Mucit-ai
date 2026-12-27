const SINIR=200,R=+process.argv[2]||2;
const truth=require('fs').readFileSync('tam7.txt','utf8').trim().split(' ').map(x=>+x.split(':')[1]);
function kapilar(v){const o=[];for(let a=1;a<=v-a;a++)o.push([a,v-a]);for(let b=1;v+b<=SINIR;b++)o.push([v+b,b]);for(let a=1;a*a<=v;a++)if(v%a===0)o.push([a,v/a]);for(let b=1;v*b<=SINIR;b++)o.push([v*b,b]);return o;}
const kap=[];for(let v=1;v<=SINIR;v++)kap[v]=kapilar(v);
function alt(a,b){let i=0,j=0;if(a.length>b.length)return false;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;}else if(a[i]>b[j])j++;else return false;}return i===a.length;}
function bir(a,b,v){const s=new Set(a);b.forEach(x=>s.add(x));if(v)s.add(v);return[...s].sort((x,y)=>x-y);}
function ekle(L,M){for(const x of L)if(alt(x,M))return;for(let i=L.length-1;i>=0;i--)if(alt(M,L[i]))L.splice(i,1);L.push(M);}
function agirlikTablosu(S,W){const P=[];S.forEach(s=>P[s]=[[]]);const en=new Array(SINIR+1).fill(-1);S.forEach(s=>en[s]=0);
 for(let w=1;w<=W;w++){const ek=[];for(let v=1;v<=SINIR;v++){if(S.includes(v))continue;const bu=[];for(const[a,b]of kap[v]){if(!P[a]||!P[b])continue;for(const x of P[a]){if(x.length>w-1)continue;for(const y of P[b]){if(y.length>w-1)continue;const M=bir(x,y,v);if(M.length===w)bu.push(M);}}}if(bu.length)ek.push([v,bu]);}
  for(const[v,bu]of ek){P[v]=P[v]||[];bu.forEach(M=>ekle(P[v],M));if(en[v]<0)en[v]=w;}}
 return{P,en};}
const base=agirlikTablosu([1],4);
const Rdeg=[];for(let v=1;v<=SINIR;v++)if(base.en[v]>=0)Rdeg.push(v);
function w1(I){let cur=[[]];for(const v of I){const nx=[];for(const a of cur)for(const b of base.P[v])ekle(nx,bir(a,b));cur=nx;}return Math.min(...cur.map(x=>x.length));}
const onbellek=new Map();
function ikinci(I,h,s){const key=I.join(',');let t=onbellek.get(key);if(!t){t=agirlikTablosu([1,...I.filter(x=>x!==1)],3).en;onbellek.set(key,t);}return t[h]>=0&&t[h]<=s;}
function varMi(h,W){const k=Math.ceil(W/2),s=Math.floor(W/2);
  const adaylar=[[]];
  for(const a of Rdeg)adaylar.push([a]);
  if(R>=2)for(let i=0;i<Rdeg.length;i++)for(let j=i+1;j<Rdeg.length;j++)adaylar.push([Rdeg[i],Rdeg[j]]);
  for(const I of adaylar){ if(I.length&&w1(I)>k)continue; if(ikinci(I,h,s))return true;}
  return false;}
let esit=0,fark=[],t0=Date.now();
const hedefler=[];for(let v=1;v<=SINIR;v++)if(truth[v-1]>=5)hedefler.push(v);
for(const h of hedefler){let W=1,bulunan=-1;for(W=1;W<=8;W++)if(varMi(h,W)){bulunan=W;break;}
  if(bulunan===truth[h-1])esit++;else fark.push(h+':yariya '+bulunan+' tam '+truth[h-1]);}
console.log('r',R,'hedef',hedefler.length,'esit',esit,'fark',fark.length,fark.slice(0,10).join(' | '),'ms',Date.now()-t0);
