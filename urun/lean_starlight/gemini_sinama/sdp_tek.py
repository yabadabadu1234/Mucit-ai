import sys
from sdp import *
ornek={"a":(40,[2,1],[13],4),"b":(30,[4],[11],4),"c":(30,[1,2],[5,17,26],6),"d":(30,[3],[19,24],5)}
sinir,bas,hed,T=ornek[sys.argv[1]]
g=en_az(sinir,bas,hed,8)
v,st,sn,dim=sdp(sinir,bas,hed,T)
print(bas,hed,"gercek",g,"T",T,"sdp",None if v is None else round(v,4),st,"sn",round(sn,1),"boyut",dim,flush=True)
