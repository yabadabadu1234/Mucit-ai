import random,subprocess,json
from dogruluk import en_az
random.seed(11)
say=0;bos=0;asim=0
for _ in range(60):
    sinir=random.choice([30,40])
    bas=random.sample(range(1,6),random.choice([1,2]))
    hed=random.sample(range(2,sinir+1),random.choice([1,2,3]))
    g=en_az(sinir,bas,hed,7)
    if g is None or g==0: continue
    try:
        o=subprocess.run(["python3","kosullu_bir.py",json.dumps([sinir,bas,hed,g])],capture_output=True,text=True,timeout=300)
        v,sn=json.loads(o.stdout.strip().splitlines()[-1])
        d="BOSLUK" if v is None or g-v>1e-6 else "kapali"
        bos+= d=="BOSLUK"
        print(sinir,bas,hed,"gercek",g,"deger",None if v is None else round(v,4),"sn",round(sn,1),d,flush=True)
    except subprocess.TimeoutExpired:
        asim+=1; print(sinir,bas,hed,"gercek",g,"ZAMAN ASIMI 300 sn",flush=True)
    say+=1
print("toplam",say,"boslukVar",bos,"zamanAsimi",asim)
