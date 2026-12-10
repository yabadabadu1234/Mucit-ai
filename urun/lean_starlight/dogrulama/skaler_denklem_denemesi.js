const SINIR = 200, tam = require('fs').readFileSync('tam.txt','utf8').trim().split(' ').map(x=>+x.split(':')[1]);
function kapilar(v){const o=[];for(let a=1;a<=v-a;a++)o.push([a,v-a]);for(let b=1;v+b<=SINIR;b++)o.push([v+b,b]);for(let a=1;a*a<=v;a++)if(v%a===0)o.push([a,v/a]);for(let b=1;v*b<=SINIR;b++)o.push([v*b,b]);return o;}
const kap=[];for(let v=1;v<=SINIR;v++)kap[v]=kapilar(v);
function coz(ortak){
  const d=new Array(SINIR+1).fill(Infinity);d[1]=0;
  for(let tur=0;tur<60;tur++){let ch=false;
    for(let v=2;v<=SINIR;v++)for(const [a,b] of kap[v]){
      if(d[a]===Infinity||d[b]===Infinity)continue;
      let c = a===b ? d[a]+1 : d[a]+d[b]+1 - ortak(a,b,d);
      if(c<d[v]){d[v]=c;ch=true;}
    }
    if(!ch)break;}
  return d;
}
function say(d,ad){let esit=0,az=0,cok=0,ex=[];for(let v=1;v<=SINIR;v++){const t=tam[v-1]<0?Infinity:tam[v-1];if(t>6)continue;if(d[v]===t)esit++;else if(d[v]<t){az++;ex.push(v+':'+d[v]+'<'+t);}else cok++;}
  console.log(ad,'esit',esit,'olmasi gerekenden az (yanlis)',az,'fazla',cok,ex.slice(0,6).join(' '));}
say(coz(()=>0),'agac (paylasimsiz, a=b ozel)');
say(coz((a,b,d)=>Math.min(d[a],d[b])),'tam ortusme varsay (ust sinir kisa)');
say(coz((a,b,d)=>0),'agac');
const alt=coz((a,b,d)=>Math.min(d[a],d[b])), ust=coz(()=>0);
let kesin=0,acik=0,tamdogru=0;
for(let v=1;v<=SINIR;v++){const t=tam[v-1]; if(t<0||t>6)continue; if(alt[v]===ust[v]){kesin++; if(alt[v]===t)tamdogru++;} else acik++;}
console.log('alt=ust (skaler denklem tek basina kesin):',kesin,'(dogru:',tamdogru,') arada bosluk kalan:',acik);
