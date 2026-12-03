import pymupdf as fitz, json, math
d=fitz.open('/home/claude/arbol-emec-2026/04_Ola/Kit_ola_operarios_Arbol_EMEC.pdf')
REAL={1:(5900,4520,2400),2:(4490,3320,2160),3:(3300,2230,1860),4:(2240,1320,1610),5:(1300,460,1460)}
def close(a,b,t=0.02): return all(abs(x-y)<t for x,y in zip(a,b))
def path_pts(x):
    pts=[]
    for it in x['items']:
        if it[0]=='l':
            if not pts: pts.append((it[1].x,it[1].y))
            pts.append((it[2].x,it[2].y))
        elif it[0]=='re':
            r=it[1]; pts+= [(r.x0,r.y0),(r.x1,r.y0),(r.x1,r.y1),(r.x0,r.y1)]
        elif it[0]=='qu':
            q=it[1]; pts+=[(q.ul.x,q.ul.y),(q.ur.x,q.ur.y),(q.lr.x,q.lr.y),(q.ll.x,q.ll.y)]
        elif it[0]=='c':
            if not pts: pts.append((it[1].x,it[1].y))
            pts.append((it[4].x,it[4].y))
    # dedupe consecutive
    out=[]
    for p in pts:
        if not out or math.dist(p,out[-1])>1e-3: out.append(p)
    if len(out)>2 and math.dist(out[0],out[-1])<1e-3: out.pop()
    return out
faces={}
for mi,pg in enumerate((1,5,8,11,14),start=1):
    p=d[pg]; dr=p.get_drawings()
    quad=[x for x in dr if x.get('fill') and close(x['fill'],(0.9569,0.9451,0.9176)) and len(x['items'])==4][0]
    Q=path_pts(quad); ys=sorted(set(round(y,2) for x,y in Q))
    ybot=max(y for x,y in Q); ytop=min(y for x,y in Q)
    bot=[x for x,y in Q if abs(y-ybot)<0.5]; top=[x for x,y in Q if abs(y-ytop)<0.5]
    b,t,h=REAL[mi]; k=b/(max(bot)-min(bot)); cx=(max(bot)+min(bot))/2
    tr=lambda pts: [[round((x-cx)*k,1),round((ybot-y)*k,1)] for x,y in pts]
    ola=[x for x in dr if len(x['items'])==243 and x.get('fill')][0]
    boards=[path_pts(x) for x in dr if x.get('fill') and close(x['fill'],(0.92,0.85,0.72),0.01) and x['type']=='f']
    s_real=math.sqrt(h*h+((b-t)/2)**2)
    faces[mi]=dict(b=b,t=t,h=h,slant=round(s_real),
        drawn_top=round((max(top)-min(top))*k), drawn_slant=round((ybot-ytop)*k),
        olaColor='#%02x%02x%02x'%tuple(int(v*255) for v in ola['fill']),
        ola=tr(path_pts(ola)), boards=[tr(bp) for bp in boards])
    f=faces[mi]; print(mi,'t real',t,'drawn',f['drawn_top'],'slant real',f['slant'],'drawn',f['drawn_slant'],'boards',len(boards),'ola pts',len(f['ola']),f['olaColor'])
json.dump(faces,open('faces.json','w'))
