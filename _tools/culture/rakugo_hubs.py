import re, os
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
def rd(p): return open(f'{R}/{p}',encoding='utf-8').read()
def wr(p,s): open(f'{R}/{p}','w',encoding='utf-8').write(s)
TODAY='2027-01-02'
# ---- images
if not os.path.exists(f'{R}/images/hub/rakugo.jpg'):
    tile=Image.new('RGB',(640,400),(255,243,222)); d=ImageDraw.Draw(tile)
    k=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',150)
    e=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',44)
    d.rectangle([14,14,626,386],outline=(227,200,120),width=6)
    d.text((320,150),'落語',font=k,fill=(176,48,60),anchor='mm')
    d.text((320,300),'Rakugo Guide',font=e,fill=(40,30,35),anchor='mm')
    tile.save(f'{R}/images/hub/rakugo.jpg',quality=86); tile.save(f'{R}/images/hub/rakugo.webp',quality=82)
if not os.path.exists(f'{R}/images/og/og-culture-rakugo.jpg'):
    im=Image.open(f'{R}/images/og/og-culture-kabuki.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    d.rectangle([40,150,1170,460],fill=(252,240,242))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46)
    j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
    lines=["Rakugo Guide: Japan's","Comic Storytelling, Yose","Theaters and English Shows"]
    for i,t in enumerate(lines):
        assert d.textlength(t,font=f)<1090,t
        d.text((66,170+i*68),t,font=f,fill=(40,30,35))
    d.text((66,390),'落語ガイド　寄席と英語落語',font=j,fill=(176,48,60))
    im.save(f'{R}/images/og/og-culture-rakugo.jpg',quality=88)
DESC_C="Why one storyteller with a fan and a hand towel can play every role, how a performer rises from zenza to shin'uchi, Tokyo's yose theaters and what a ticket costs."
# ---- culture hub
s=rd('culture/index.html')
if '/culture/rakugo/' not in s:
    i=s.index('<a class="hub-card has-ph" href="/culture/noh/"'); j=s.index('</a>',i)+4
    card=f'''

    <a class="hub-card has-ph" href="/culture/rakugo/" onclick="trackEvent('click','internal','culture_hub_to_rakugo')" style="border-top:3px solid var(--kin);"><div class="hc-ph"><picture><source srcset="/images/hub/rakugo.webp" type="image/webp"><img src="/images/hub/rakugo.jpg" alt="" loading="lazy" width="640" height="400"></picture></div><div class="hc-body"><div class="hub-card-label" style="color:var(--kin);">GUIDE 36 ／ 落語</div>
      <div class="hub-card-title">🎤 Rakugo Guide →</div>
      <div class="hub-card-desc">{DESC_C}</div></div></a>'''
    s=s[:j]+card+s[j:]
    m=re.search(r'(<a class="cj-card" href="#arts".*?<div class="n">)(\d+)( guides</div>)',s,re.S)
    s=s[:m.start(2)]+str(int(m.group(2))+1)+s[m.end(2):]
    nav="    <li><a href=\"/culture/noh/\" class=\"mobile-sub\" onclick=\"trackEvent('click','internal','nav_mobile_to_noh')\">— Noh</a></li>"
    assert nav in s
    s=s.replace(nav,nav+"\n    <li><a href=\"/culture/rakugo/\" class=\"mobile-sub\" onclick=\"trackEvent('click','internal','nav_mobile_to_rakugo')\">— Rakugo</a></li>",1)
    k='<li><a href="/culture/kabuki/">Kabuki Guide</a></li>'
    assert k in s
    s=s.replace(k,k+'\n    <li><a href="/culture/rakugo/">Rakugo Guide</a></li>',1)
    wr('culture/index.html',s)
# ---- guides hub
s=rd('guides/index.html')
if '/culture/rakugo/' not in s:
    j=s.index('</a>',s.index('href="/culture/kabuki/"',s.index('guides_hub_to_kabuki')-200))+4
    card=f'''

    <a class="hub-card has-ph" data-cat="Culture" data-reg="" data-kw="rakugo storytelling comedy yose akane-banashi anime tokyo" href="/culture/rakugo/" onclick="trackEvent('click','internal','guides_hub_to_rakugo')" style="border-top:3px solid var(--kin);"><div class="hc-ph"><picture><source srcset="/images/hub/rakugo.webp" type="image/webp"><img src="/images/hub/rakugo.jpg" alt="" loading="lazy" width="640" height="400"></picture></div><div class="hc-body"><div class="hub-card-label" style="color:var(--kin);">GUIDE 142 ／ 落語</div>
      <div class="hub-card-title">🎤 Rakugo Guide →</div>
      <div class="hub-card-desc">{DESC_C}</div></div></a>'''
    s=s[:j]+card+s[j:]
    last=re.findall(r'      \{"@type":"ListItem","position":141,.*?\}\n',s)[0]
    new=last.rstrip('\n').rstrip(',')+',\n' if not last.rstrip().endswith(',') else last
    # last item has no trailing comma: add one, then append new item
    s=s.replace(last,last.rstrip('\n')+',\n      {"@type":"ListItem","position":142,"url":"https://sacred-japan.net/culture/rakugo/","name":"Rakugo Guide: Japan\'s One-Man Comic Storytelling, Yose Theaters and How to Watch Your First Show"}\n',1)
    nav="    <li><a href=\"/culture/kabuki/\" class=\"mobile-sub\" onclick=\"trackEvent('click','internal','nav_mobile_to_kabuki')\">— Kabuki</a></li>"
    assert nav in s
    s=s.replace(nav,nav+"\n    <li><a href=\"/culture/rakugo/\" class=\"mobile-sub\" onclick=\"trackEvent('click','internal','nav_mobile_to_rakugo')\">— Rakugo</a></li>",1)
    wr('guides/index.html',s)
# ---- sitemap
s=rd('sitemap.xml')
if '/culture/rakugo/' not in s:
    k='  <url>\n    <loc>https://sacred-japan.net/culture/noh/</loc>'
    assert k in s
    add=f'  <url>\n    <loc>https://sacred-japan.net/culture/rakugo/</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n'
    s=s.replace(k,add+k,1); wr('sitemap.xml',s)
# ---- home counts
s=rd('index.html')
if 'rakugo_home_counted' not in s:
    a='line-height:1.1;">142</span><span style="font-size:11px;letter-spacing:1.5px;color:#444;text-transform:uppercase;">Guides</span>'
    b='line-height:1.1;">37</span><span style="font-size:11px;letter-spacing:1.5px;color:#444;text-transform:uppercase;">Culture &amp; Food</span>'
    assert a in s and b in s
    s=s.replace(a,a.replace('>142<','>143<')).replace(b,b.replace('>37<','>38<'))
    s=s.replace('<div class="ab-stats"','<!-- rakugo_home_counted --><div class="ab-stats"',1)
    wr('index.html',s)
print('hubs ok')
