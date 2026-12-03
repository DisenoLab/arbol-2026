import pymupdf as fitz, re, json, math
d=fitz.open('/mnt/user-data/uploads/8a5adfd7-Adornos_Arbol_EMEC.pdf'); p=d[3]
dr=p.get_drawings()
def close(a,b,t=0.015): return a is not None and all(abs(x-y)<t for x,y in zip(a,b))
faces=[x for x in dr if close(x.get('fill'),(0.9,0.81,0.65)) and len(x['items'])==4]
print('faces',len(faces))
words=p.get_text('words')
REAL={1:(5900,4520),2:(4490,3320),3:(3300,2230),4:(2240,1320),5:(1300,460)}
F=[]
for x in faces:
    pts=[]
    for it in x['items']: pts+=[(it[1].x,it[1].y),(it[2].x,it[2].y)]
    ybot=max(y for _,y in pts); ytop=min(y for _,y in pts)
    bot=[px for px,py in pts if abs(py-ybot)<0.3]; top=[px for px,py in pts if abs(py-ytop)<0.3]
    r=x['rect']
    # title: word "M1" above + "cara" + letter
    tl=[w for w in words if re.match(r'^M\d$',w[4]) and abs(w[1]-(r.y0-10))<8 and r.x0-5<w[0]<r.x1]
    lw=[w for w in words if w[4] in 'ABCD' and len(w[4])==1 and abs(w[1]-tl[0][1])<2 and w[0]>tl[0][0]]
    m=int(tl[0][4][1]); f=sorted(lw,key=lambda w:w[0])[0][4]
    b,t=REAL[m]; k=b/(max(bot)-min(bot)); cx=(max(bot)+min(bot))/2
    F.append(dict(m=m,f=f,rect=r,k=k,cx=cx,ybot=ybot,ytop=ytop,topw=(max(top)-min(top))*k))
for f in sorted(F,key=lambda f:(f['m'],f['f'])): print(f['m'],f['f'],round(f['k'],1),'topw',round(f['topw']))
# art items: outlined shapes or colored fills inside faces, not the face/ola/board fills
ART_STROKE=(0.23,0.23,0.2)
items=[]
for x in dr:
    r=x['rect']
    if x in faces: continue
    if r.width>60: continue
    fc=x.get('fill'); sc=x.get('color')
    if close(sc,ART_STROKE) or (fc and any(close(fc,c) for c in [(0.78,0.16,0.13),(0.96,0.95,0.92),(0.84,0.65,0.19),(0.18,0.49,0.29),(0.17,0.15,0.14),(0.42,0.67,0.89),(0.92,0.85,0.72),(0.0,0.0,0.0)])):
        # exclude badges dark green
        items.append(r)
# group by face
nums=[w for w in words if re.match(r'^\d{1,2}$',w[4]) and w[1]>70]
out=[]
for f in F:
    R=f['rect']
    its=[r for r in items if R.x0-2<=(r.x0+r.x1)/2<=R.x1+2 and R.y0-6<=(r.y0+r.y1)/2<=R.y1+2]
    # union-find clusters
    par=list(range(len(its)))
    def fd(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    for i in range(len(its)):
        for j in range(i+1,len(its)):
            a,b=its[i],its[j]
            if a.x0<=b.x1+0.4 and b.x0<=a.x1+0.4 and a.y0<=b.y1+0.4 and b.y0<=a.y1+0.4: par[fd(i)]=fd(j)
    groups={}
    for i,r in enumerate(its): groups.setdefault(fd(i),[]).append(r)
    G=[fitz.Rect(min(r.x0 for r in g),min(r.y0 for r in g),max(r.x1 for r in g),max(r.y1 for r in g)) for g in groups.values()]
    G=[g for g in G if g.width>2 and g.height>2]
    ns=[w for w in nums if R.x0-4<=w[0]<=R.x1+4 and R.y0-8<=w[1]<=R.y1+2]
    for w in ns:
        c=((w[0]+w[2])/2,(w[1]+w[3])/2)
        def dist(g):
            dx=max(g.x0-c[0],0,c[0]-g.x1); dy=max(g.y0-c[1],0,c[1]-g.y1); return math.hypot(dx,dy)
        g=min(G,key=dist)
        gc=((g.x0+g.x1)/2,(g.y0+g.y1)/2)
        out.append(dict(n=int(w[4]),m=f['m'],f=f['f'],xc=round((gc[0]-f['cx'])*f['k']),yc=round((f['ybot']-gc[1])*f['k']),w=round(g.width*f['k']),h=round(g.height*f['k']),d=round(dist(g),1)))
out.sort(key=lambda o:o['n'])
print(len(out),sorted(set(range(1,75))-{o['n'] for o in out}))
for o in out: print(o)
json.dump(out,open('oldmap.json','w'))
