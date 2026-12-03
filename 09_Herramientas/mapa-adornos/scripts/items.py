import json
D=json.load(open('/home/claude/mapa/site/data.json')); SH=D['shapes']
old={o['n']:o for o in json.load(open('/home/claude/mapa/oldmap.json'))}
items=[]; seed={}
def it(id,shape,label,fam,col,var=None):
    items.append(dict(id=id,shape=shape,label=label,fam=fam,col=col,var=var or list(SH[shape]['art'].keys())[0]))
def place(id,n,dx=0):
    o=old[n]; h=SH[[i for i in items if i['id']==id][0]['shape']]['h']
    seed[id]=[o['m'],o['f'],int(round((o['xc']+dx)/5)*5),max(40,int(round((o['yc']-h/2)/5)*5))]
# íconos (informe de pintura: blanco salvo Sierras y Choripán amarillo, Fernet negro)
IC=[('Kempes','Estadio Kempes','blanco',32),('Rueda','Rueda','blanco',26),('Centro Civico','Centro Cívico (Panal)','blanco',4),('Faro','Faro del Bicentenario','blanco',11),('Catedral','Catedral','blanco',24),('AMO CBA','AMO CBA','blanco',17),('Arco','Arco de Córdoba','blanco',27),('Cabildo','Cabildo','blanco',44),('Cordoba Capital','Córdoba Capital','blanco',49),('Bandoneon','Bandoneón','blanco',57),('Bandera','Bandera de Córdoba','blanco',55),('Sierras','Sierras de Córdoba','amarillo',60),('Choripan','Choripán','amarillo',37),('Fernet','Fernet con coca','negro',52)]
for sh,lab,c,n in IC:
    iid='ic-'+sh.lower().replace(' ',''); it(iid,sh,lab,'icono',c); place(iid,n)
it('ic-municipalidad-1','Municipalidad','Municipalidad 1','icono','blanco'); place('ic-municipalidad-1',59)
it('ic-municipalidad-2','Municipalidad','Municipalidad 2','icono','blanco')
# regalos
for i,(n,v) in enumerate([(5,'cinta roja'),(10,'cinta roja'),(15,'cinta roja'),(43,'cinta roja'),(34,'cinta verde'),(45,'cinta verde')]):
    iid=f'regalo586-{i+1:02d}'; it(iid,'Regalo 586',f'Regalo blanco 586 · {i+1}','regalo','blanco',v); place(iid,n)
for i,n in enumerate([3,58]):
    iid=f'regalo502-{i+1:02d}'; it(iid,'Regalo 502',f'Regalo rojo 502 · {i+1}','regalo','rojo'); place(iid,n)
for i,n in enumerate([16,66]):
    iid=f'regalo419-{i+1:02d}'; it(iid,'Regalo 419',f'Regalo amarillo 419 · {i+1}','regalo','amarillo'); place(iid,n)
for sh,lab,ns in [('Campana 709','Campana 709',[8,20,67,71]),('Campana 608','Campana 608',[29,36,70]),('Campana 506','Campana 506',[47,53])]:
    for i,n in enumerate(ns):
        iid=sh.lower().replace(' ','')+f'-{i+1:02d}'; it(iid,sh,f'{lab} · {i+1}','campana','amarillo'); place(iid,n)
# esferas: 8 rojas en lugares de esfera con copo; 7 amarillas en zigzag + banda
for i,n in enumerate([6,14,23,28,46,51,64,74]):
    iid=f'esfera-roja-{i+1:02d}'; it(iid,'Esfera 635',f'Esfera roja · {i+1}','esfera','rojo','roja con banda' if i%2==0 else 'roja con moños'); place(iid,n)
for i,n in enumerate([13,38,41,54,2,31,72]):
    iid=f'esfera-amarilla-{i+1:02d}'; it(iid,'Esfera 635',f'Esfera amarilla · {i+1}','esfera','amarillo','amarilla con banda' if i%2==0 else 'amarilla con moños'); place(iid,n)
for i,n in enumerate([7,22,25,40,61,68]):
    iid=f'pino-{i+1:02d}'; it(iid,'Pino 472',f'Pino · {i+1}','pino','verde'); place(iid,n)
for i,(n,v) in enumerate([(1,'rayas rojas'),(9,'rayas rojas'),(18,'rayas rojas'),(21,'rayas rojas'),(33,'rayas verdes'),(39,'rayas verdes')]):
    iid=f'baston-{i+1:02d}'; it(iid,'Bastón 800',f'Bastón · {i+1}','baston','blanco',v); place(iid,n)
ys=[12,30,65,69,73,19]
for i in range(6):
    iid=f'estrella735-{i+1:02d}'; it(iid,'Estrella 735',f'Estrella amarilla 735 · {i+1}','estrella','amarillo'); place(iid,ys[i])
for i in range(6):
    iid=f'estrella630-{i+1:02d}'; it(iid,'Estrella 630',f'Estrella verde 630 · {i+1}','estrella','verde')
    if i<2: place(iid,[35,50][i])
for i in range(3):
    iid=f'estrella525-{i+1:02d}'; it(iid,'Estrella 525',f'Estrella roja 525 · {i+1}','estrella','rojo')
    if i<1: place(iid,48)
print(len(items),len(seed))
from collections import Counter
print(Counter(i['col'] for i in items))
D['items']=items; D['seed']=seed
json.dump(D,open('/home/claude/mapa/site/data.json','w'),separators=(',',':'))
