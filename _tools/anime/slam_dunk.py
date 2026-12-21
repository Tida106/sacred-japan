import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='slam-dunk'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Slam Dunk Kamakura Crossing: How to Get There & Photo Etiquette'
DESC="Where is the Slam Dunk railway crossing? A licensed guide explains how to reach Kamakura Koko-mae by Enoden, the best time to go, the photo rules and the shrines and temples nearby."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Where is the Slam Dunk crossing?","It is the level crossing on the Enoden line next to Kamakura Koko-mae Station in Kamakura, Kanagawa. It is a short walk from the station, with the sea and Enoshima island behind the tracks."),
("How do I get to Kamakura Koko-mae Station?","Take the Enoden from Kamakura Station (about 18 minutes, 260 yen) or from Fujisawa Station (about 16 minutes, 260 yen). From Tokyo, allow roughly 60 to 90 minutes in total."),
("Can I take photos at the crossing?","Yes, but it is a working railway crossing in a residential area. Stay off the road, do not block the crossing, and use the designated photo area the city has set up nearby if it is open."),
("When is the best time to visit?","Early morning, roughly 6:00 to 9:00, and sunset are said to give the best light and fewer people. Midday and holidays can be very crowded."),
("Is it worth the trip?","For fans, yes, because the view is instantly recognizable. It is usually a short stop, so I suggest pairing it with Enoshima or the shrines and temples of Kamakura."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Slam Dunk"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">鎌倉</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Slam Dunk Kamakura Crossing: <em>How to Get There</em> &amp; Photo Etiquette</h1>
    <div class="hero-jp">鎌倉のツガイ　神話と昔話の元ネタ</div>
    <p class="hero-subtitle">The railway crossing, the Enoden ride, the photo rules and the shrines and temples nearby</p>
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
  Slam Dunk
</div>
'''
import os as _os
FIG={
 'hero':('crossing-2019','The Enoden level crossing at Kamakura Koko-mae with a bright blue sea behind it, a car and a cyclist crossing and a group of visitors waiting on the left corner',
   'Photo: Kurofune, <a class="inline-link" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, 26 June 2019, via Wikimedia Commons (resized)',
   'This is the view fans come for: the crossing, the open sea and, on the left corner, visitors waiting with their cameras. It was taken in June 2019, before the city added its photo area and staff, so the scene may look different today. Commons titles it &ldquo;Kamakura Koko-mae No. 1 Crossing&rdquo;.',760),
 'old':('crossing-2016','The same level crossing seen from the slope above, with crossing gates, the sea and a few visitors on the pavement',
   'Photo: Quercus acuta, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 18 May 2016, via Wikimedia Commons (resized)',
   'The crossing from the road above it, in May 2016. Commons describes it as the crossing at Kamakura Koko-mae on the Enoden. Notice how few people there are compared with the later photo.',760),
 'road':('enoden-road-2019','A green Enoden train at the platform beside a coastal road, with Enoshima island on the left horizon',
   'Photo: Kurofune, <a class="inline-link" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, 26 June 2019, via Wikimedia Commons (resized)',
   'A green Enoden train waits at the station, with the coast road beside it and Enoshima island on the left. This is the landscape the line runs through. Commons titles the file as the station, Kamakura Koko-mae.',760),
 'station':('station-entrance','The entrance to Kamakura Koko-mae Station, with a green sign in Japanese and English and a few visitors on the steps',
   'Photo: Dick Thomas Johnson, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 22 July 2023, via Wikimedia Commons (resized)',
   'The small station entrance. The sign reads Kamakura Koko-mae in Japanese and English. Gravestones are visible beyond the stairs, so please keep your voice down as you pass.',760),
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

TD=''
def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''
toc=[('opening','Introduction'),('where','Where the Crossing Is'),('access','How to Get There'),('rules','Rules and Etiquette'),('time','Best Time to Go'),('nearby','Nearby: Shrines, Temples and the Enoden'),('faq','FAQ')]
main=f'''<!-- ── MAIN ── -->
<main>
{fig('hero',True)}  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
{''.join(f'      <li><a href="#{i}">{t}</a></li>'+chr(10) for i,t in toc)}    </ol>
  </aside>
  <article>
    <section id="opening">
      <p class="opening">A small railway crossing, the sea behind it and a green Enoden train sliding past: if you have seen the opening of the <em>Slam Dunk</em> anime, you know the picture before you arrive. The story comes from Takehiko Inoue's basketball manga, and the film <em>The First Slam Dunk</em> (2022) brought a new wave of fans to the spot. As a guide, I like it for a simple reason: it shows how a few seconds of animation can turn an ordinary street corner into a destination. It also shows what happens when too many people come at once, so this guide spends as much time on manners as on the route.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> The level crossing beside Kamakura Koko-mae Station on the Enoden line, Kamakura, Kanagawa.</li>
        <li><strong>Getting there:</strong> Enoden from Kamakura (about 18 minutes, 260 yen) or from Fujisawa (about 16 minutes, 260 yen). Walk 1 to 2 minutes from the station.</li>
        <li><strong>Time needed:</strong> Usually a short stop. Combine it with Enoshima or Kamakura.</li>
        <li><strong>Please note:</strong> It is a working crossing in a residential area. Check the notices on site and follow the staff.</li>
      </ul>
    </div>

    <h2 id="where">Where the Crossing Is</h2>
    <p>The spot is the level crossing right next to Kamakura Koko-mae Station, a small seaside station on the Enoshima Electric Railway, known as the Enoden. The tracks run along a narrow shelf between the hill and the beach, so when you stand at the crossing you see the Enoden, the road and the Pacific, with Enoshima island on the horizon on a clear day. The station name means &ldquo;in front of Kamakura High School&rdquo;, and the school itself is a real school, so please keep your voice down near it.</p>
{fig('old')}
    <p>Several guides give the crossing's distance from the station in different ways, from 100 metres to a short walk in either direction, so rely on the signs and the crowd. You cannot miss it.</p>

    <h2 id="access">How to Get There</h2>
    <ul class="practical-list">
      <li><strong>From Kamakura Station:</strong> Take the Enoden toward Fujisawa. Kamakura Koko-mae is the 7th station, about 18 minutes and 260 yen.</li>
      <li><strong>From Fujisawa Station:</strong> About 16 minutes and 260 yen on the Enoden toward Kamakura.</li>
      <li><strong>From Tokyo:</strong> Allow about 60 to 90 minutes in total, depending on where you start and how you connect.</li>
      <li><strong>Frequency:</strong> Trains come about every 12 minutes in each direction, so you will not wait long for the shot.</li>
      <li><strong>Day pass:</strong> One guide reports an Enoden one-day pass for 800 yen. Fares change, so check the official Enoden site.</li>
    </ul>
    <p>Fares and travel times differ a little between sources, so treat them as a guide and confirm on the day.</p>
{fig('road')}{fig('station')}

    <h2 id="rules">Rules and Etiquette</h2>
    <p>This is the part I most want you to read. The crossing is part of a normal neighbourhood, and crowds, mostly from overseas, have been a problem for years. Reports in 2025 describe the city setting up a photo area in a park west of the crossing, clearing it and adding handrails, and placing staff to guide visitors and encourage good manners. Some visitors had been stepping into the road to take pictures.</p>
    <ul>
      <li>Do not stand on the road or block the crossing or the pavement.</li>
      <li>Use the designated photo area if it is open, and follow the staff.</li>
      <li>One guide lists no tripods, drones or flash. Look for the signs on site, because the rules can change.</li>
      <li>Keep quiet and tidy: people live and go to school here.</li>
      <li>Be ready to wait your turn. As many as 200 people have been reported gathering at busy times.</li>
    </ul>

    <h2 id="time">Best Time to Go</h2>
    <p>Early morning, around 6:00 to 9:00, and sunset are said to give the best light and fewer people. Weekday mornings are the calmest. Holidays and the peak overseas travel weeks, such as the early October holidays, are crowded.</p>

    <h2 id="nearby">Nearby: Shrines, Temples and the Enoden</h2>
    <p>The Enoden is worth the ride in itself, and it passes some places that fit this site well.</p>
    <ul>
      <li><strong>Gokurakuji:</strong> A Buddhist temple founded in 1259 by Hojo Shigetoki, with a small old station that appears in several other anime and films.</li>
      <li><strong>Goryo Shrine:</strong> A shrine known for hydrangeas, with a small crossing in front of the main entrance. From inside the grounds you can photograph the torii, the hydrangeas and a passing train. It is not a Slam Dunk location, but the view is lovely.</li>
      <li><strong>Akibadai Cultural Gymnasium, Fujisawa:</strong> Described as the futuristic arena that appears in the story where Shohoku plays Kainan.</li>
      <li><strong>Tsurugaoka Hachimangu and Enoshima:</strong> See my guides to <a class="inline-link" href="/guides/tsurugaoka-hachimangu/">Tsurugaoka Hachimangu</a> and <a class="inline-link" href="/guides/enoshima-jinja/">Enoshima Shrine</a>.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Kamakura day?</strong><br>Kamakura is an easy day trip from Tokyo.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DKamakura%252C%2BKanagawa%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_slam_dunk_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Kamakura</a>
      <a href="https://www.viator.com/search/Kamakura?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_slam_dunk_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Kamakura Tours</a>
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
      <p>The crossing is only a few metres of tarmac, but it belongs to the people who live there. Take your photo, thank the neighbourhood and ride on.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/guides/tsurugaoka-hachimangu/','SACRED JAPAN ／ GUIDE','⛩️ Tsurugaoka Hachimangu','Kamakura\'s great shrine, a short ride from the Enoden.')}{card('/guides/enoshima-jinja/','SACRED JAPAN ／ GUIDE','⛩️ Enoshima Shrine','Three shrines on the island at the end of the line.')}{card('/anime/your-name/','SACRED JAPAN ／ GUIDE','🎬 Your Name Locations','Another famous crossing of anime and real life.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','slam_dunk')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Slam Dunk Kamakura Crossing:','How to Get There','& Photo Etiquette']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'スラムダンク　鎌倉高校前の踏切',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
