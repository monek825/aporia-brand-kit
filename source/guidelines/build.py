import re
ps=re.findall(r'd="([^"]+)"',open('mark-a.svg').read())
MARK=lambda fill,h: f'<svg viewBox="0 0 320 240" style="height:{h};width:auto;display:block" fill="{fill}"><path d="{ps[0]}"/><path d="{ps[1]}"/></svg>'
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def cmyk(h):
    r,g,b=[v/255 for v in rgb(h)]; k=1-max(r,g,b)
    if k>=1: return (0,0,0,100)
    return tuple(round(100*x) for x in ((1-r-k)/(1-k),(1-g-k)/(1-k),(1-b-k)/(1-k),k))
def lum(h):
    c=[v/255 for v in rgb(h)]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b): la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+.05)/(lb+.05)
P=[('Paper white','#F7F7F4','Ground','60%','Backgrounds, page, cards.','#1F1E1C'),
   ('Graphite','#1F1E1C','Ink','25%','Text, the logo, dark grounds.','#F7F7F4'),
   ('Signal orange','#F04E14','Working colour','10%','Figures, rules, highlights, large type. Never body text on white.','#1F1E1C'),
   ('Deep orange','#C23D0C','Text orange','as needed','Links and small orange text on white.','#F7F7F4'),
   ('Instrument grey','#C9CBCC','Support','5%','Dividers, chart gridlines, quiet panels.','#1F1E1C')]
sw=''.join(f'''<div class="sw"><div class="chip" style="background:{h};color:{t}"><span>{n}</span>{MARK(t,'14mm') if i==2 else ''}</div>
<dl><dt>HEX</dt><dd>{h}</dd><dt>RGB</dt><dd>{' '.join(map(str,rgb(h)))}</dd><dt>CMYK</dt><dd>{' '.join(map(str,cmyk(h)))}</dd><dt>Role</dt><dd>{r} · {s}</dd></dl><p>{u}</p></div>''' for i,(n,h,r,s,u,t) in enumerate(P))
pairs=[('#1F1E1C','#F7F7F4'),('#C23D0C','#F7F7F4'),('#F04E14','#F7F7F4'),('#F7F7F4','#F04E14'),('#1F1E1C','#F04E14'),('#1F1E1C','#C9CBCC')]
def verdict(x): return 'All text' if x>=4.5 else ('Large text and graphics only' if x>=3 else 'Decoration only')
ct=''.join(f'<tr><td><span class="pair" style="background:{b};color:{f}">Aa</span></td><td>{f} on {b}</td><td class="n">{cr(f,b):.1f} : 1</td><td>{verdict(cr(f,b))}</td></tr>' for f,b in pairs)
html=open('tpl.html').read().replace('{{SW}}',sw).replace('{{CT}}',ct)
html=html.replace('{{MARK_W}}',MARK('#F7F7F4','30mm')).replace('{{MARK_K}}',MARK('#1F1E1C','30mm')).replace('{{MARK_O}}',MARK('#F04E14','30mm')).replace('{{MARK_S}}',MARK('#F7F7F4','11mm')).replace('{{MARK_SK}}',MARK('#1F1E1C','7mm'))
open('guidelines.html','w').write(html)
