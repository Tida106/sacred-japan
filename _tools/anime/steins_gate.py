import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='steins-gate'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Steins;Gate Akihabara Locations: Radio Kaikan, Yanagimori Shrine and More'
DESC="Where are the real places in Steins;Gate? A licensed guide covers Radio Kaikan, Akihabara Station, Kanda Fureai Bridge, Yanagimori Shrine and Kanda Myojin, with a short walking route and spoiler-free notes."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Where is Radio Kaikan from Steins;Gate?","Akihabara Radio Kaikan is a commercial building about a minute's walk from Akihabara Station, near the Electric Town exit. The building in the anime is based on it."),
("Is the original Radio Kaikan still there?","No. One guide says the original building was demolished in 2011, and the new Radio Kaikan opened in July 2014. The new building still draws fans of the show."),
("Which shrine is in Steins;Gate?","Yanagimori Shrine, a small shrine by the Kanda River, is the real-world location for the shrine where a character lives in the series. Kanda Myojin nearby is also connected to the franchise."),
("How do I walk from Akihabara Station to Yanagimori Shrine?","Leave by the Central South exit, cross the Kanda Fureai Bridge, turn left on the south side of the river and follow the street to the shrine entrance, as one guide describes it. Check a map on the day."),
("Does this guide contain spoilers?","It names places and avoids plot details. Some other guides contain major spoilers, so read them with care."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Steins;Gate"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">秋葉</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Steins;Gate Akihabara Locations: <em>Radio Kaikan</em>, Yanagimori Shrine and More</h1>
    <div class="hero-jp">シュタインズ・ゲート　秋葉原聖地巡礼</div>
    <p class="hero-subtitle">Radio Kaikan, the river bridge, a small shrine and a spoiler-free walking route</p>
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
  Steins;Gate
</div>
'''


import os as _os
FIG={
 'a':('radio-kaikan-2018','The tall glass front of Akihabara Radio Kaikan seen from the street, with a big yellow sign reading Radio Kaikan Akihabara above the entrance, shop signs and anime artwork on the upper floors, and a crowd on the pavement',
   'Photo: Tokumeigakarinoaoshima, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 23 November 2018, via Wikimedia Commons (resized)',
   'Akihabara Radio Kaikan in November 2018, looking up from the street. The large yellow sign over the entrance is the part fans compare with the anime. The shop signs and advertisements on the upper floors change often, so expect a different look.',420),
 'b':('kanda-river-2014','The Kanda River running straight between tall office and apartment buildings, with a pale blue arched bridge and a pink road bridge crossing it in the distance',
   'Photo: Guilhem Vellut, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 10 April 2014, via Wikimedia Commons (resized)',
   'The Kanda River in April 2014, titled simply &ldquo;Kanda River&rdquo; on Commons. I cannot tell you which bridge or which stretch of the river this is, so take it as an impression of the river that runs through this part of Tokyo, not as a pinned-down film location.',760),
 'c':('yanagimori-stone-torii','A grey stone torii at the street entrance of a small shrine, seen through a fence, with a pale cherry tree in blossom behind it and a stone tanuki statue just inside',
   'Photo: Guilhem Vellut, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 10 April 2014, via Wikimedia Commons (resized)',
   'The stone torii at the street side of Yanagimori Shrine in April 2014, with a blossoming cherry tree behind it. A notice on the gate appears to say that part of the grounds is used as a children&rsquo;s playground and to ask visitors not to smoke and to take their rubbish home. The hall at the left is behind the fence.',760),
 'd':('yanagimori-pink-torii','A pink torii with a gold sign reading Fukuju-shin, with a stone tanuki on a pedestal at the left, another stone animal statue at the right, a red fence and a cherry tree in blossom',
   'Photo: Guilhem Vellut, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 10 April 2014, via Wikimedia Commons (resized)',
   'Inside the grounds, a small pink torii with a board that reads, as I read it, Fukuju-shin. A stone tanuki stands at the left and another stone animal statue sits at the right. Commons titles these photos &ldquo;Tanuki Shrine @ Yanagimori Shrine @ Kanda&rdquo;.',760),
 'e':('yanagimori-tanuki','A stone tanuki standing upright on a pedestal with a hat on its back, in front of a red fence and a cherry tree in blossom',
   'Photo: Guilhem Vellut, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 10 April 2014, via Wikimedia Commons (resized)',
   'A close view of the stone tanuki, standing upright with a hat slung on its back. Tanuki are the shape-shifters of Japanese folk tales, and this shrine is known for them. I do not know the story behind this particular statue.',420),
 'f':('yanagimori-haiden','The wooden worship hall of Yanagimori Shrine with a rope with paper streamers, two orange barrels in front and a stone fox statue at the right, under green leaves',
   'Photo: arumu-bando (&#12450;&#12523;&#12512; &#12496;&#12531;&#12489;), <a class="inline-link" href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0</a>, 30 June 2017, via Wikimedia Commons',
   'The worship hall of Yanagimori Shrine in June 2017, described on Commons as Yanagimori Shrine. A stone fox sits at the right. Two orange barrels stand in front, marked as offerings.',760),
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

toc=[('opening','Introduction'),('route','The Walk at a Glance'),('kaikan','Radio Kaikan'),('bridge','Akihabara Station and the River'),('shrines','Yanagimori Shrine and Kanda Myojin'),('respect','Visiting with Respect'),('faq','FAQ')]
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
      <p class="opening"><em>Steins;Gate</em> is a time-travel thriller set in Akihabara, and few anime are so tied to one neighbourhood. In the first episode, a mysterious object crashes into the roof of a real building, Radio Kaikan, and from there the story moves through streets, bridges and a small shrine that you can walk in an afternoon. As a guide, I like it because the pilgrimage is easy and compact. This guide follows a short route and keeps it free of spoilers, because some of the places are tied to major plot events.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Akihabara, Chiyoda, Tokyo. The area was voted onto the Anime Tourism 88 list in 2018 and 2019, according to Anime News Network.</li>
        <li><strong>Route:</strong> Radio Kaikan, Akihabara Station, the Kanda Fureai Bridge, Yanagimori Shrine, then Kanda Myojin.</li>
        <li><strong>Time needed:</strong> A half day, and longer if you shop.</li>
        <li><strong>Spoilers:</strong> Places only. Other guides spoil a lot.</li>
      </ul>
    </div>

    <h2 id="route">The Walk at a Glance</h2>
    <ol>
      <li><strong>Radio Kaikan:</strong> a minute from the station, at the Electric Town side.</li>
      <li><strong>Akihabara Station and the Kanda Fureai Bridge:</strong> the station and the river nearby appear repeatedly in the anime.</li>
      <li><strong>Yanagimori Shrine:</strong> a small shrine by the Kanda River.</li>
      <li><strong>Kanda Myojin:</strong> a large working shrine within walking distance of Akihabara.</li>
    </ol>

    <h2 id="kaikan">Radio Kaikan</h2>
    <p>Radio Kaikan is the most recognisable spot. In the first episode, the object that proves to be a time machine crashes into the roof, and the real building stands a minute&rsquo;s walk from Akihabara Station. The original building was demolished in 2011, and the new Radio Kaikan opened in July 2014, so you are seeing the rebuilt version. Tokyo Weekender says it still looks almost identical to the one in the anime, especially the bold sign above the front door. The building is full of hobby shops, so most fans combine the pilgrimage with shopping.</p>
{fig('a')}

    <h2 id="bridge">Akihabara Station and the River</h2>
    <p>Akihabara Station appears many times in the series, and the Kanda Fureai Bridge nearby is shown several times as well. Leave by the Central South exit for the easiest approach to the bridge. A few other places are mentioned in guides, such as the Tokyo Times Tower apartment building, but I leave the details to you, since they relate to the plot.</p>
{fig('b')}

    <h2 id="shrines">Yanagimori Shrine and Kanda Myojin</h2>
    <p>Yanagimori Shrine, a small shrine by the Kanda River, is the real-world location for the shrine in the series where a character lives. One guide says to cross the Kanda Fureai Bridge, turn left on the south side and follow the street to the entrance. Guides disagree about how closely the real shrine matches the anime: one says it does not resemble the in-story shrine, only the location, while another says parts of the exterior follow the real one. Another visitor found it a little smaller than in the anime.</p>
{fig('c')}{fig('d')}{fig('e')}{fig('f')}
    <p>Kanda Myojin, a large shrine a short walk from Akihabara, is connected to the franchise too. In 2019 it held a Steins;Gate exhibition, and the shrine was selling Steins;Gate amulets and ema at the time. Check whether any are still on offer. It is also a location for <a class="inline-link" href="/anime/love-live/">Love Live!</a>, and it is an active shrine, so the usual etiquette applies. See my <a class="inline-link" href="/culture/shrine-etiquette/">shrine etiquette guide</a>.</p>

    <h2 id="respect">Visiting with Respect</h2>
    <ul>
      <li>Yanagimori Shrine is small and tucked in a neighbourhood. Keep quiet and do not block the entrance.</li>
      <li>Kanda Myojin has weddings, prayers and festivals. Do not photograph worshippers.</li>
      <li>Akihabara&rsquo;s shops have their own photo and bag rules. Follow the signs.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Tokyo stay?</strong><br>Akihabara is a short ride from most of central Tokyo.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DAkihabara%252C%2BTokyo%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_steins_gate_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Akihabara</a>
      <a href="https://www.viator.com/search/Tokyo?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_steins_gate_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Tokyo Tours</a>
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
      <p>A time machine crashed into one roof and a quiet shrine sits by the river. Akihabara holds both.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/love-live/','SACRED JAPAN ／ GUIDE','🎬 Love Live! at Kanda Myojin','The same shrine from another series.')}{card('/anime/weathering-with-you/','SACRED JAPAN ／ GUIDE','🎬 Weathering With You','Tokyo\'s weather shrine in Koenji.')}{card('/culture/shrine-etiquette/','SACRED JAPAN ／ GUIDE','⛩️ Shrine Etiquette','How to behave at a Shinto shrine.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','steins_gate')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Steins;Gate Akihabara','Locations: Radio Kaikan,','Yanagimori Shrine']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'シュタインズ・ゲート　秋葉原聖地巡礼',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
