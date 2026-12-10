const SINIR=+process.argv[2],S=process.argv[3].split(',').map(Number),H=process.argv[4].split(',').map(Number),W=+process.argv[5];
function kapilar(v){const o=[];for(let a=1;a<=v-a;a++)o.push([a,v-a]);for(let b=1;v+b<=SINIR;b++)o.push([v+b,b]);for(let a=1;a*a<=v;a++)if(v%a===0)o.push([a,v/a]);for(let b=1;v*b<=SINIR;b++)o.push([v*b,b]);return o;}
const kap=[];for(let v=1;v<=SINIR;v++)kap[v]=kapilar(v);
function alt(a,b){let i=0,j=0;if(a.length>b.length)return false;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;}else if(a[i]>b[j])j++;else return false;}return i===a.length;}
function bir(a,b,v){const s=new Set(a);b.forEach(x=>s.add(x));if(v)s.add(v);return[...s].sort((x,y)=>x-y);}
function ekle(L,M){for(const x of L)if(alt(x,M))return;for(let i=L.length-1;i>=0;i--)if(alt(M,L[i]))L.splice(i,1);L.push(M);}
const P=[];S.forEach(s=>P[s]=[[]]);
let J=-1;
function ortak(){let cur=[[]];for(const h of H){if(!P[h])return[];const nx=[];for(const a of cur)for(const b of P[h])ekle(nx,bir(a,b));cur=nx;}return cur;}
for(let w=1;w<=W;w++){const ek=[];for(let v=1;v<=SINIR;v++){if(S.includes(v))continue;const bu=[];for(const[a,b]of kap[v]){if(!P[a]||!P[b])continue;for(const x of P[a])for(const y of P[b]){const M=bir(x,y,v);if(M.length===w)bu.push(M);}}if(bu.length)ek.push([v,bu]);}for(const[v,bu]of ek){P[v]=P[v]||[];bu.forEach(M=>ekle(P[v],M));}const o=ortak();if(o.length){J=Math.min(...o.map(x=>x.length));break;}}
const progs=ortak().filter(m=>m.length===J);
function sirala(M){const elde=new Set(S),kalan=M.slice(),gir=[];while(kalan.length){let ilerledi=false;for(let i=0;i<kalan.length;i++){const v=kalan[i];const g=kap[v].find(([a,b])=>elde.has(a)&&elde.has(b));if(g){elde.add(v);gir.push([v,g[0],g[1]]);kalan.splice(i,1);i--;ilerledi=true;}}if(!ilerledi)return null;}return gir;}
const dag=new Map();
const hist={};
for(const M of progs){
  const st=sirala(M);if(!st)continue;
  const n=st.length,k=Math.ceil(n/2);
  // arayuz: ilk k adimdaki degerlerden (S haric) ikinci yariyi besleyenlerin sayisi, tum topolojik onekler denemesi yok: kat sirasi
  const on=new Set(st.slice(0,k).map(x=>x[0]));
  const kul=new Set();for(const [v,a,b] of st.slice(k)){if(on.has(a))kul.add(a);if(on.has(b))kul.add(b);}
  const key=kul.size;hist[key]=(hist[key]||0)+1;
}
console.log('J',J,'program',progs.length,'arayuz dagilimi (ilk yari->ikinci yari kullanilan deger sayisi):',JSON.stringify(hist));
