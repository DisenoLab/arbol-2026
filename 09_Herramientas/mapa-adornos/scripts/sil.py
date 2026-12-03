import pymupdf as fitz, json, sys, math
src,tag,tol=sys.argv[1],sys.argv[2],float(sys.argv[3])
brown=(0.44,0.34,0.17)
d=fitz.open(src); p=d[0]; dr=p.get_drawings()
col=lambda c: None if c is None else tuple(round(v,2) for v in c)
B=[x for x in dr if col(x.get('fill'))==brown]
def bez(a,b,c,e,n=10):
    return [((1-t)**3*a.x+3*(1-t)**2*t*b.x+3*(1-t)*t*t*c.x+t**3*e.x,(1-t)**3*a.y+3*(1-t)**2*t*b.y+3*(1-t)*t*t*c.y+t**3*e.y) for t in [i/n for i in range(1,n+1)]]
def polys(x):
    out=[];cur=[]
    for it in x['items']:
        k=it[0]
        if k=='l':
            a,b=it[1],it[2]
            if not cur or math.dist(cur[-1],(a.x,a.y))>0.5:
                if len(cur)>2: out.append(cur)
                cur=[(a.x,a.y)]
            cur.append((b.x,b.y))
        elif k=='c':
            a=it[1]
            if not cur or math.dist(cur[-1],(a.x,a.y))>0.5:
                if len(cur)>2: out.append(cur)
                cur=[(a.x,a.y)]
            cur+=bez(*it[1:5])
        elif k=='re':
            r=it[1]; out.append([(r.x0,r.y0),(r.x1,r.y0),(r.x1,r.y1),(r.x0,r.y1)])
    if len(cur)>2: out.append(cur)
    return out
R=[x['rect'] for x in B]; n=len(B); par=list(range(n))
def fd(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
for i in range(n):
    for j in range(i+1,n):
        a,b=R[i],R[j]
        if a.x0<=b.x1+tol and b.x0<=a.x1+tol and a.y0<=b.y1+tol and b.y0<=a.y1+tol: par[fd(i)]=fd(j)
G={}
for i in range(n): G.setdefault(fd(i),[]).append(i)
cl=[]
for g in G.values():
    rr=[R[i] for i in g]; A=fitz.Rect(min(r.x0 for r in rr),min(r.y0 for r in rr),max(r.x1 for r in rr),max(r.y1 for r in rr))
    if A.width<150 and A.height<150: continue
    P=[q for i in g for q in polys(B[i])]
    cl.append(dict(rect=list(A),w=A.width,h=A.height,polys=[[[px-(A.x0+A.x1)/2,A.y1-py] for px,py in q] for q in P]))
cl.sort(key=lambda o:(round(o['rect'][1]/600),o['rect'][0]))
json.dump(cl,open(f'{tag}_sil.json','w'))
parts=[]
for k,o in enumerate(cl):
    s=1000/max(o['w'],o['h']); cx=(k%8)*1150+575; cy=(k//8)*1250+1150
    dd=''.join('M'+'L'.join(f'{x*s:.0f} {-y*s:.0f}' for x,y in q)+'Z' for q in o['polys'])
    parts.append(f'<path transform="translate({cx} {cy})" d="{dd}" fill="#715a2c" fill-rule="nonzero"/><text x="{cx-560}" y="{cy-1060}" font-size="90" font-family="sans-serif">{k} {o["w"]:.0f}x{o["h"]:.0f}</text>')
rows=(len(cl)+7)//8
open(f'/tmp/{tag}_sil.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9200 {rows*1250+100}" width="1380" height="{(rows*1250+100)*0.15:.0f}" style="background:#eee">{"".join(parts)}</svg>')
print(len(cl),[(k,round(o['w']),round(o['h']),len(o['polys'])) for k,o in enumerate(cl)])
