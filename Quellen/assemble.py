t=open('app.template.html',encoding='utf-8').read()
css=open('/tmp/lf/node_modules/leaflet/dist/leaflet.css',encoding='utf-8').read()
js=open('/tmp/lf/node_modules/leaflet/dist/leaflet.js',encoding='utf-8').read().replace('//# sourceMappingURL=leaflet.js.map','')
data=open('data.json',encoding='utf-8').read()
import base64,json
relief='data:image/jpeg;base64,'+base64.b64encode(open('relief_merc.jpg','rb').read()).decode()
t=t.replace('/*RELIEF*/',json.dumps(relief)).replace('/*LEAFLET_CSS*/',css).replace('/*LEAFLET_JS*/',js.replace('</script>','<\\/script>')).replace('/*DATA*/',data)
open('/home/claude/out/index.html','w',encoding='utf-8').write(t)
print(len(t)//1024,'KB')
