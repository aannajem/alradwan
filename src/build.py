import base64, json, glob, os
a={}
for f in sorted(glob.glob('src/assets/*.png')):
    a[os.path.basename(f)[:-4]]='data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
src=open('src/index.src.html',encoding='utf-8').read()
out=src.replace('"__ASSETS__"', json.dumps(a))
open('index.html','w',encoding='utf-8').write(out)
print(len(out), len(a))
