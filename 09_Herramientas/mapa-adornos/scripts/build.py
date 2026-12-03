import json, re
PT=72/25.4
icS=json.load(open('ic_sil.json')); ttS=json.load(open('tt_sil.json'))
icA=json.load(open('ic_art.json')); ttA=json.load(open('tt_art.json'))
from shapely.geometry import Polygon
def simp(q,eps=1.0):
    try:
        P=Polygon(q)
        if not P.is_valid: P=P.buffer(0)
        S=P.simplify(eps,preserve_topology=True)
        G=[S] if S.geom_type=='Polygon' else list(S.geoms)
        G=max(G,key=lambda g:g.area)
        return [[round(x),round(y)] for x,y in list(G.exterior.coords)[:-1]]
    except Exception: return [[round(x),round(y)] for x,y in q]
def sil(o,k=1.0):
    s=k/PT
    return dict(w=round(o['w']*s),h=round(o['h']*s),polys=[simp([[x*s,y*s] for x,y in q]) for q in o['polys']])
num=re.compile(r'-?\d+\.?\d*')
def art(a,silo,k=1.0,recolor=None):
    # art coords normalized: max dim=1000 -> pt: *maxdim/1000 ; -> mm: /PT
    maxd=max(a['rect'][2]-a['rect'][0],a['rect'][3]-a['rect'][1])
    s=maxd/1000/PT*k
    out=[]
    for f,st,sw,d,eo in a['paths']:
        dd=num.sub(lambda m: '%.0f'%(float(m.group())*s),d)
        if recolor and f in recolor: f=recolor[f]
        if recolor and st in recolor: st=recolor[st]
        out.append([f,st,round(sw*s,1),dd,1 if eo else 0])
    return out
SH={}
def add(name,so,ai=None,k=1.0,recolor=None,variants=None):
    S=sil(so,k); S['art']={}
    if variants:
        for vn,(a,rc) in variants.items(): S['art'][vn]=art(a,so,k,rc)
    SH[name]=S
I=icS; A=icA
for name,si,ai in [('Kempes',0,0),('Rueda',2,1),('Centro Civico',3,2),('Faro',4,3),('Catedral',5,4),('AMO CBA',6,5),('Arco',7,7),('Fernet',8,8),('Choripan',9,9),('Cabildo',11,11),('Bandera',13,13),('Cordoba Capital',14,14),('Sierras',15,15),('Bandoneon',16,16)]:
    add(name,I[si],variants={'diseño':(A[ai],None)})
add('Municipalidad',I[10],k=0.872,variants={'diseño':(A[10],None)})
T=ttS; B=ttA
RED='#e04e55'
add('Regalo 586',T[0],variants={'cinta roja':(B[0],None),'cinta verde':(B[1],None)})
add('Regalo 502',T[1],variants={'diseño':(B[2],None)})
add('Regalo 419',T[2],variants={'diseño':(B[3],None)})
add('Campana 709',T[3],variants={'diseño':(B[4],None)})
add('Campana 608',T[4],variants={'diseño':(B[5],None)})
add('Campana 506',T[5],variants={'diseño':(B[7],None)})
add('Esfera 635',T[6],variants={'amarilla con banda':(B[9],None),'amarilla con moños':(B[10],None),'roja con banda':(B[8],None),'roja con moños':(B[11],None)})
add('Pino 472',T[11],variants={'diseño':(B[6],None)})
yel=sorted({p[0] for p in B[13]['paths'] if p[0] and p[0]!='#ffffff'})
print('star colors',yel)
add('Bastón 800',T[12],variants={'rayas rojas':(B[15],None),'rayas verdes':(B[18],None)})
add('Estrella 735',T[13],variants={'diseño':(B[13],None)})
add('Estrella 630',T[14],variants={'diseño':(B[16],None)})
add('Estrella 525',T[15],variants={'diseño':(B[13],{c:RED for c in yel})})
for k,v in SH.items(): print(k,v['w'],v['h'],sum(len(q) for q in v['polys']),{a:len(b) for a,b in v['art'].items()})
base=json.load(open('/home/claude/mapa/data_base.json'))
data=dict(faces=base['faces'],shapes=SH)
json.dump(data,open('/home/claude/mapa/site/data.json','w'),separators=(',',':'))
import os; print('bytes',os.path.getsize('/home/claude/mapa/site/data.json'))
