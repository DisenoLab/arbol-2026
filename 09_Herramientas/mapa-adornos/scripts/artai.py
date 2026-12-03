import pymupdf as fitz, json, sys, math
sys.path.insert(0,'/home/claude/mapa')
src,tag,xmin,ymax,tol=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
brown=(0.44,0.34,0.17)
d=fitz.open(src); p=d[0]; dr=p.get_drawings()
def col(c): return None if c is None else tuple(round(v,2) for v in c)
def hexc(c): return None if c is None else '#%02x%02x%02x'%tuple(round(v*255) for v in c)
def pathd(x,T):
    s=[];cur=None
    for it in x['items']:
        k=it[0]
        if k=='l':
            a,b=T(it[1]),T(it[2])
            if cur is None or math.dist(cur,a)>0.5: s.append('M%.0f %.0f'%a)
            s.append('L%.0f %.0f'%b); cur=b
        elif k=='c':
            a,c1,c2,b=[T(q) for q in it[1:5]]
            if cur is None or math.dist(cur,a)>0.5: s.append('M%.0f %.0f'%a)
            s.append('C%.0f %.0f %.0f %.0f %.0f %.0f'%(c1+c2+b)); cur=b
        elif k=='re':
            r=it[1]; a=T(fitz.Point(r.x0,r.y0)); b=T(fitz.Point(r.x1,r.y1))
            s.append('M%.0f %.0fH%.0fV%.0fH%.0fZ'%(a[0],a[1],b[0],b[1],a[0])); cur=None
        elif k=='qu':
            q=it[1]; P=[T(q.ul),T(q.ur),T(q.lr),T(q.ll)]
            s.append('M%.0f %.0fL%.0f %.0fL%.0f %.0fL%.0f %.0fZ'%(P[0]+P[1]+P[2]+P[3])); cur=None
    if x.get('closePath'): s.append('Z')
    return ''.join(s)
idx=[i for i,x in enumerate(dr) if x['rect'].width<4000 and x['rect'].x0>=xmin and x['rect'].y1<=ymax and col(x.get('fill'))!=brown and (x.get('fill') is not None or x.get('color') is not None)]
R=[dr[i]['rect'] for i in idx]; n=len(idx); par=list(range(n))
def fd(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
for i in range(n):
    for j in range(i+1,n):
        a,b=R[i],R[j]
        if a.x0<=b.x1+tol and b.x0<=a.x1+tol and a.y0<=b.y1+tol and b.y0<=a.y1+tol: par[fd(i)]=fd(j)
G={}
for k in range(n): G.setdefault(fd(k),[]).append(k)
out=[]
for g in G.values():
    rr=[R[k] for k in g]; A=fitz.Rect(min(r.x0 for r in rr),min(r.y0 for r in rr),max(r.x1 for r in rr),max(r.y1 for r in rr))
    if A.width<150 and A.height<150: continue
    S=1000/max(A.width,A.height)
    T=lambda P,A=A,S=S:((P.x-(A.x0+A.x1)/2)*S,(P.y-A.y1)*S)
    paths=[]
    for k in sorted(g):
        x=dr[idx[k]]; dd=pathd(x,T)
        if dd: paths.append([hexc(x.get('fill')),hexc(x.get('color')) if x.get('color') else None,round((x.get('width') or 0)*S,1),dd,x.get('even_odd',False)])
    out.append(dict(rect=list(A),w=round(A.width*S),h=round(A.height*S),paths=paths))
out.sort(key=lambda o:(round(o['rect'][1]/600),o['rect'][0]))
json.dump(out,open(f'{tag}_art.json','w'))
parts=[];X=0;Y=0
for k,o in enumerate(out):
    g=''.join(f'<path d="{d}" fill="{f or "none"}" fill-rule="{"evenodd" if eo else "nonzero"}" stroke="{s or "none"}" stroke-width="{w}"/>' for f,s,w,d,eo in o['paths'])
    cx=(k%8)*1150+575; cy=(k//8)*1250+1150
    parts.append(f'<g transform="translate({cx} {cy})">{g}</g><text x="{cx-560}" y="{cy-1060}" font-size="90" font-family="sans-serif">{k}</text>')
rows=(len(out)+7)//8
open(f'/tmp/{tag}_art.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9200 {rows*1250+100}" width="1380" height="{(rows*1250+100)*0.15:.0f}" style="background:#999">{"".join(parts)}</svg>')
print(len(out),[ (k,o['w'],o['h'],len(o['paths'])) for k,o in enumerate(out)])
