# One-time: pull releases and shows out of the old page into data.json
import re,json,sys,html
src,out=sys.argv[1],sys.argv[2]
h=open(src).read()
rels=[]
for b in re.findall(r'<div class="release">(.*?)\n        </div>',h,flags=re.S):
    g=lambda pat:(re.search(pat,b,re.S) or [None,None])[1]
    links=re.findall(r'<a class="store-btn" href="([^"]+)"[^>]*>([^<]+)</a>',b)
    rels.append(dict(title=html.unescape(g(r'release-title">(.*?)</div>')),cover=g(r'images/covers/([^".]+)\.jpg'),
        meta=html.unescape(g(r'release-meta">(.*?)</div>')),desc=html.unescape(g(r'release-desc">(.*?)</div>') or ''),
        links=[dict(name=n,url=u) for u,n in links]))
shows=[]
seg=h[h.index('id="shows"'):]
up=re.search(r'class="upcoming-show" data-date="([^"]+)"',seg)
year=None
for m in re.finditer(r'>(20\d\d)</p>|<div class="upcoming-show"|<div style="display:flex; gap:16px; padding:10px 0;[^"]*">\s*<div style="width:56px[^>]*>([^<]+)</div>\s*<div><div style="font-size:16px;">(.*?)</div>(?:<div style="font-size:14px[^>]*>(.*?)</div>)?</div>\s*(?:<a href="images/flyers/([^"]+)")?',seg,flags=re.S):
    if m.group(1): year=m.group(1); continue
    if m.group(0).startswith('<div class="upcoming-show"'): continue
    t=m.group(3); a=re.search(r'href="([^"]+)"',t); title=html.unescape(re.sub('<[^>]+>','',t))
    shows.append(dict(year=year,date=m.group(2),title=title,venue=html.unescape(m.group(4) or ''),link=a.group(1) if a else '',flyer=m.group(5) or ''))
# upcoming block parsed separately
u=re.search(r'class="upcoming-show" data-date="([^"]+)".*?width:56px[^>]*>([^<]+)</div>.*?href="([^"]+)"[^>]*>(.*?)</a>.*?font-size:14px[^>]*>(.*?)</div>.*?images/flyers/([^"]+)"',seg,re.S)
upcoming=[dict(dateISO=u[1],date=u[2],link=u[3],title=html.unescape(u[4]),venue=html.unescape(u[5]),flyer=u[6])]
json.dump(dict(releases=rels,upcoming=upcoming,shows=shows),open(out,'w'),indent=1,ensure_ascii=False)
print(len(rels),'releases',len(shows),'past shows',upcoming)
