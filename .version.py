# Ejecutar antes de cada publicación: deja la misma versión en index.html y version.json
import json,re,time
V=time.strftime('%Y%m%d%H%M%S')
s=open('index.html').read();s=re.sub(r"const VERSION='\d+';","const VERSION='%s';"%V,s,1);open('index.html','w').write(s)
json.dump({'v':V},open('version.json','w'))
print(V)
