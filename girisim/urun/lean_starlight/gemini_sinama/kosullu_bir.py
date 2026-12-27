import sys,json
from kosullu import *
sinir,bas,hed,g=json.loads(sys.argv[1])
v,st,sn,sek,nc=kosullu(sinir,bas,hed,g)
print(json.dumps([None if v is None else v,sn]))
