import sys, json, subprocess, time
from grobner import kur
from dogruluk import en_az
def calis(bas,hed,sure,oda,sinir,zaman=250):
    P,vs=kur(bas,hed,sure,oda,sinir)
    ad=",".join(str(v) for v in vs)
    metin=f'ring r=32003,({ad}),dp;\noption(redSB);\nideal i='+",\n".join(str(p).replace("**","^") for p in P)+';\nideal g=std(i);\nprint(size(g));\nif (g[1]==1) {print("BIR");} else {print("COZUM_VAR");}\nquit;\n'
    open("sing.txt","w").write(metin)
    t0=time.time()
    try:
        o=subprocess.run(["Singular","-q","sing.txt"],capture_output=True,text=True,timeout=zaman)
        cik=o.stdout.strip().replace("\n"," ")
    except subprocess.TimeoutExpired:
        cik="ZAMAN_ASIMI"
    print("baz",bas,"hedef",hed,"sure",sure,"oda",oda,"sinir",sinir,"degisken",len(vs),"denklem",len(P),"->",cik,"sn",round(time.time()-t0,1),"gercek",en_az(sinir,bas,hed,8),flush=True)
if __name__=="__main__":
    a=json.loads(sys.argv[1]); calis(*a)
