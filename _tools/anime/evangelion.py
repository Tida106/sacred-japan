import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='evangelion'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Evangelion Hakone Locations: Tokyo-3 on Lake Ashi, Gora and Owakudani'
DESC="Hakone is Tokyo-3 in Neon Genesis Evangelion. A licensed guide covers Hakone-Yumoto, Gora, Togendai, Lake Ashi and Owakudani, how to get there, and a visit with Hakone Shrine."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Is Tokyo-3 in Evangelion a real place?","Tokyo-3 is fictional, but it is modelled on Hakone in Kanagawa. In the story it is a fortified city on the northern shore of Lake Ashi."),
("Which Hakone places appear in Evangelion?","Fans visit Hakone-Yumoto Station, Gora, Togendai (the inspiration for Togendai Central Station), Lake Ashi, Owakudani and the ropeway. Guides also name Sengokuhara as the model for the junior high school."),
("How do I get to Hakone from Tokyo?","Take the Odakyu Romancecar from Shinjuku to Hakone-Yumoto, or the Shinkansen to Odawara and then the Hakone Tozan Line. The Hakone Free Pass covers local transport. Check current fares and timetables."),
("Is there an official Evangelion shop in Hakone?","Yes. EVA-Ya is described as the official Evangelion store in Hakone, with goods that are only sold there. Check its current opening hours."),
("Is Hakone Shrine part of the Evangelion route?","Not as a named location, but it stands on the shore of Lake Ashi, which is the backdrop to the series. See my Hakone Shrine guide for the torii in the water."),
]
# head
head=T[:T.index('<body')]
a=head.index('<title>')+7; old_title=head[a:head.index('</title>')]
import re
head=head.replace(old_title,esc(TITLE)+' | Sacred Japan')
m=re.search(r'<meta name="description" content="([^"]*)"',head); head=head.replace(m.group(1),esc(DESC))
for p in ('og:title','twitter:title'):
    for m in re.finditer(r'(?:property|name)="%s" content="([^"]*)"'%p,head):
        head=head.replace(m.group(0),m.group(0).replace(m.group(1),esc(TITLE)))
head=head.replace('anime/golden-kamuy/',f'anime/{SLUG}/').replace('og-anime-golden-kamuy.jpg',f'og-anime-{SLUG}.jpg')
head=head.replace('"datePublished": "2026-11-13"',f'"datePublished": "{DATE}"')
head=re.sub(r'"dateModified": "[0-9-]+"',f'"dateModified": "{DATE}"',head)
head=re.sub(r'"headline": "[^"]*"','"headline": '+json.dumps(TITLE),head)
head=head.replace('"name": "Golden Kamuy"','"name": "Neon Genesis Evangelion"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">箱根</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Evangelion Hakone Locations: <em>Tokyo-3 on Lake Ashi</em></h1>
    <div class="hero-jp">エヴァンゲリオン　箱根聖地巡礼</div>
    <p class="hero-subtitle">Hakone-Yumoto, Gora, Togendai, Lake Ashi, Owakudani and how to visit</p>
    <div class="hero-author">
      WRITTEN BY <strong>SACRED JAPAN</strong> ／ LICENSED NATIONAL TOUR GUIDE (ENGLISH)
    </div>
  </div>
</section>

<!-- ── BREADCRUMB ── -->
<div role="navigation" aria-label="Breadcrumb" style="max-width:900px;margin:24px auto 0;padding:0 56px;font-size:15px;letter-spacing:0.5px;color:var(--sumi);">
  <a href="/" style="color:var(--sumi-light);text-decoration:underline;text-underline-offset:3px;">Home</a>
  <span style="margin:0 8px;color:var(--enshu);">›</span>
  <a href="/anime/" style="color:var(--sumi-light);text-decoration:underline;text-underline-offset:3px;">Anime Pilgrimage</a>
  <span style="margin:0 8px;color:var(--enshu);">›</span>
  Evangelion
</div>
'''

import os as _os
FIG={
 'a':('yumoto-entrance-2009','The entrance of Hakone-Yumoto Station with a brown gabled front, escalators and stairs, the station name in Japanese and English, and scaffolding at the right',
   'Photo: o-kuchi-chakku (ja:User:お口チャック), <a class="inline-link" href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>, 4 June 2009, via Wikimedia Commons (resized)',
   'The entrance of Hakone-Yumoto Station in June 2009. Commons says the station building came into use on 14 March 2009. Scaffolding is still up at the right, so the surroundings will have changed since.',760),
 'b':('yumoto-platform-2016','A busy covered platform at Hakone-Yumoto with a red Hakone Tozan train on the left and a blue Odakyu Romancecar on the right, under signs for Gora and for Odawara and Shinjuku',
   'Photo: 663highland, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 22 December 2016, via Wikimedia Commons (resized)',
   'The platform at Hakone-Yumoto in December 2016. On the left is a Hakone Tozan Railway 1000 series train, and on the right an Odakyu 60000 series &ldquo;MSE&rdquo; Romancecar, as Commons describes them. The signs point one way for Gora and Sounzan and the other for Odawara and Shinjuku, as I read them.',760),
 'c':('lake-ashi-2025','Lake Ashi in autumn with orange and red trees along the shore, a red-roofed building among the trees and a bare mountain with a small building on its summit under cloud',
   'Photo: Joli Rumi, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 6 November 2025, via Wikimedia Commons (resized)',
   'Lake Ashi on 6 November 2025, titled &ldquo;A view of Lake Ashi, Hakone, Japan&rdquo; on Commons. This is the kind of calm water and ringed mountains that serve as the series&rsquo; backdrop. I do not name the building on the shore.',760),
 'd':('ropeway-2016','A red Hakone Ropeway gondola hanging from its cable above a bare hillside, with a small town in a valley on the left and a wide plain far behind',
   'Photo: 663highland, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 23 December 2016, via Wikimedia Commons (resized)',
   'A Hakone Ropeway gondola on 23 December 2016. Commons titles the photo &ldquo;Owakudani in Hakone&rdquo;. The gondola line is the feature that guides link to the anime. This view shows a hillside, not the sulphur vents themselves.',760),
}
def fig(k,hero=False):
    n,alt,credit,note,mw=FIG[k]; src=f'/anime/{SLUG}/images/{n}.jpg'; w,h=Image.open(R+src).size
    st='width:100%;height:auto;max-height:420px;object-fit:cover;' if hero else 'width:100%;height:auto;'
    box='margin:0 0 48px;' if hero else f'margin:28px auto;max-width:{mw}px;'
    return f'''<figure style="{box}">
  <picture><source srcset="/anime/{SLUG}/images/{n}.webp" type="image/webp"><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{'eager' if hero else 'lazy'}" style="{st}border-radius:6px;display:block;"></picture>
  <figcaption style="font-size:14px;color:var(--enshu);margin-top:8px;">{credit}</figcaption>
  <p style="margin-top:10px;">{note}</p>
</figure>
'''


def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''

toc=[('opening','Introduction'),('route','The Route at a Glance'),('yumoto','Hakone-Yumoto and Gora'),('togendai','Togendai, Lake Ashi and Owakudani'),('kintoki','Mount Kintoki and the School'),('visit','How to Visit'),('respect','Visiting with Respect'),('faq','FAQ')]
main=f'''<!-- ── MAIN ── -->
<main>
  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
{''.join(f'      <li><a href="#{i}">{t}</a></li>'+chr(10) for i,t in toc)}    </ol>
  </aside>
  <article>
    <section id="opening">
      <p class="opening">When <em>Neon Genesis Evangelion</em> first aired in October 1995, its fortified city of Tokyo-3 looked like pure science fiction. It is not: the city is modelled on Hakone, a hot-spring resort in Kanagawa, about an hour or two from Tokyo. As a guide, this is one of the easiest anime pilgrimages to plan, because the route is a loop that every Hakone visitor already takes, by mountain train, cable car, ropeway and boat. This guide follows that loop and shows where the series and the real places meet.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Hakone, Kanagawa. The official Anime Tourism 88 list includes Evangelion, with Hakone as one of its certified sites.</li>
        <li><strong>Route:</strong> Hakone-Yumoto, Gora, Togendai (Lake Ashi), Owakudani.</li>
        <li><strong>Time needed:</strong> A full day, or better, an overnight stay.</li>
        <li><strong>Spoilers:</strong> None. Places only.</li>
      </ul>
    </div>

    <h2 id="route">The Route at a Glance</h2>
    <p>In the story, Tokyo-3 stands on the northern shore of Lake Ashi in Hakone. The stations, the lake and the volcanic valley that fans visit today are the real places behind it. Visitors usually travel by the Hakone Tozan Railway to Gora, the cable car and the ropeway across the mountains, and a sightseeing boat on the lake. The Hakone Free Pass is the usual way to cover this local transport.</p>

    <h2 id="yumoto">Hakone-Yumoto and Gora</h2>
    <p>Hakone-Yumoto Station is where most visits begin, and it appears in the anime several times. The station has an official Evangelion store, EVA-Ya, selling merchandise. From here the Hakone Tozan Railway climbs the switchbacks to Gora. In the series, Gora is where the &ldquo;absolute defence line&rdquo; is placed, a line that protects the city&rsquo;s headquarters.</p>
{fig('a')}{fig('b')}

    <h2 id="togendai">Togendai, Lake Ashi and Owakudani</h2>
    <p>Togendai, at the northern end of Lake Ashi, is the gateway to the lake area, with the ropeway and the sightseeing-boat port. It is said to be the inspiration for Togendai Central Station in the series, and the official stamp rally called it the &ldquo;Third New Tokyo City Station&rdquo;. Lake Ashi itself is the backdrop for much of the action, and from Togendai you can see the whole width of the lake and the mountains around it.</p>
{fig('c')}
    <p>The Hakone Ropeway carries you over Owakudani, the &ldquo;boiling valley&rdquo;, where sulphur fumes rise from the ground. The line of gondolas that you see there appears in the anime. One guide notes that Owakudani no longer looks exactly as it does in the series, but it is still worth the ride. Access and the ropeway can be affected by volcanic gas and weather, so check the operator&rsquo;s notices before you go.</p>
{fig('d')}

    <h2 id="kintoki">Mount Kintoki and the School</h2>
    <p>In the second episode, Misato shows Shinji the hidden city from an observation deck on Mount Kintoki, a deck that was invented for the story, according to Japan National Tourism Organization. Fans also point to the real Sengokuhara Municipal Junior High School as the model for the series&rsquo; junior high school. It is an active school, so view it only from outside and quietly.</p>

    <h2 id="visit">How to Visit</h2>
    <ul class="practical-list">
      <li><strong>From Tokyo:</strong> The Odakyu Romancecar runs from Shinjuku to Hakone-Yumoto. Alternatively, take the Shinkansen to Odawara and change to the Hakone Tozan Line. One guide gives about 60 minutes and 3,640 yen for the Shinkansen route.</li>
      <li><strong>Local transport:</strong> The Hakone Free Pass is the usual way to cover local transport in the area.</li>
      <li><strong>Stay overnight:</strong> An overnight stay gives you more time at the spots.</li>
    </ul>
    <p>Special events such as the 2020 tie-up have ended, but the EVA-Ya shop, themed vending machines and the real locations remain, according to one guide.</p>
    <p>For a shrine on the same lake, see my <a class="inline-link" href="/guides/hakone-shrine/">Hakone Shrine guide</a>, with its torii standing in the water.</p>

    <h2 id="respect">Visiting with Respect</h2>
    <ul>
      <li>Hakone is a resort and a home town. Keep to the paths and queues and do not block roads.</li>
      <li>Do not photograph residents or the inside of schools.</li>
      <li>Check ropeway, train and ship times on the day. Weather and volcanic conditions can change them.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Hakone stay?</strong><br>An overnight stay makes the loop much easier.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DHakone%252C%2BKanagawa%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_evangelion_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Hakone</a>
      <a href="https://www.viator.com/search/Hakone?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_evangelion_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Hakone Tours</a>
    </div>

    <h2 id="faq">Frequently Asked Questions</h2>
    <div class="faq-stack">
{''.join(f"""    <details class="faq-item">
      <summary>{esc(q)}</summary>
      <div class="faq-answer">{esc(a)}</div>
    </details>
""" for q,a in FAQ)}    </div>
    <div class="closing-block">
      <span class="torii">⛩️</span>
      <p>Tokyo-3 was built to withstand an invasion. The real Hakone only asks that you queue for the ropeway.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/guides/hakone-shrine/','SACRED JAPAN ／ GUIDE','⛩️ Hakone Shrine','The torii in Lake Ashi and the cedar approach.')}{card('/anime/slam-dunk/','SACRED JAPAN ／ GUIDE','🎬 Slam Dunk Kamakura Crossing','Another Kanagawa pilgrimage, a short trip away.')}{card('/guides/japan-travel-planning/','SACRED JAPAN ／ GUIDE','🧳 Japan Travel Planning','Rail passes, money and logistics.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','evangelion')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Evangelion Hakone Locations:','Tokyo-3 on Lake Ashi,','Gora and Owakudani']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'エヴァンゲリオン　箱根聖地巡礼',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
