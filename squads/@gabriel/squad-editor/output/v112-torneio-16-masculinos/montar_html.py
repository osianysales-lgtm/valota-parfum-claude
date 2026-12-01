import json
D=json.load(open('dados.json')); tpl=open('template.html').read()
for p in 'AB':
    open(f'index_{p}.html','w').write(tpl.replace('/*DADOS*/', 'window.D='+json.dumps(D,ensure_ascii=False)+';window.PASS="'+p+'";'))
print('ok', D['DUR'])
