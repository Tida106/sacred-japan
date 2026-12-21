import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='sound-euphonium'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Sound! Euphonium Uji Locations: Uji Bridge, Byodoin and Ujigami Shrine'
DESC="Where are the real places in Sound! Euphonium (Hibike! Euphonium)? A licensed guide covers Uji Bridge, Byodoin, Ujigami Shrine and the tea town, with access from Kyoto and a respectful visit."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Where is Sound! Euphonium set?","The series is set in Uji, a tea town just south of Kyoto, and fans follow it along the Uji River, around Uji Bridge, Byodoin Temple and Ujigami Shrine."),
("How do I get to Uji from Kyoto?","Take the Keihan line to Chushojima and change to the Uji Line for Keihan Uji Station, or take the JR Nara Line from Kyoto Station to JR Uji. Keihan Uji is closer to the main sights."),
("Which shrines and temples are on the route?","Byodoin Temple and Ujigami Shrine face each other across the Uji River, and both are World Heritage Sites. Uji Shrine stands next to Ujigami Shrine."),
("Are there guided tours of the anime locations?","Yes. A bike tour of Uji with Sound! Euphonium locations is listed on Viator for about 19,800 yen. I have not tried it, so check the details yourself."),
("Does this guide contain spoilers?","No. It names places only."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Sound! Euphonium"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">宇治</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Sound! Euphonium Uji Locations: <em>Uji Bridge, Byodoin</em> and Ujigami Shrine</h1>
    <div class="hero-jp">響け！ユーフォニアム　宇治聖地巡礼</div>
    <p class="hero-subtitle">Uji Bridge, Byodoin, Ujigami Shrine and a spoiler-free walk beside the river</p>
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
  Sound! Euphonium
</div>
'''



def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''

toc=[('opening','Introduction'),('route','The Walk at a Glance'),('bridge','Uji Bridge and the River'),('temple','Byodoin and Ujigami Shrine'),('visit','How to Visit'),('respect','Visiting with Respect'),('faq','FAQ')]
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
      <p class="opening"><em>Sound! Euphonium</em> (<em>Hibike! Euphonium</em>) is a series about a high-school brass band, made by Kyoto Animation, and it is set in Uji, the old tea town just south of Kyoto. As a guide, I find this one a pleasure, because the real places are also some of the finest historic sites in the Kyoto area: a World Heritage temple, the oldest standing shrine in Japan and one of the oldest bridges in the country. This guide follows a short walk by the river and keeps it free of spoilers.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Uji, Kyoto Prefecture, about 20 minutes by train from Kyoto.</li>
        <li><strong>Route:</strong> Keihan Uji Station, Uji Bridge, the river, Byodoin Temple and Ujigami Shrine.</li>
        <li><strong>Time needed:</strong> Half a day.</li>
        <li><strong>Spoilers:</strong> None. Places only.</li>
      </ul>
    </div>

    <h2 id="route">The Walk at a Glance</h2>
    <ol>
      <li><strong>Keihan Uji Station:</strong> the end of the Keihan Uji Line, right beside Uji Bridge.</li>
      <li><strong>Uji Bridge and the Uji River:</strong> a historic bridge and the river the series is known for.</li>
      <li><strong>Byodoin Temple:</strong> about 10 minutes on foot.</li>
      <li><strong>Ujigami Shrine and Uji Shrine:</strong> across the river from Byodoin.</li>
    </ol>
    <p>The series is also tied to the town itself. In 2024 Kyoto Animation released a promotional video on Uji&rsquo;s sights, including the Tale of Genji Museum, Ujigami Shrine and tea fields, according to Anime News Network. In 2025, a blog reports a 10th-anniversary collaboration in which a Keihan station was renamed for a character, a short-term event that you should not count on.</p>

    <h2 id="bridge">Uji Bridge and the River</h2>
    <p>The first major sight you meet as you leave Keihan Uji Station is Uji Bridge. A sign nearby says that it is one of the oldest bridges in Japan, which is partly true, as a wooden bridge was first built here in 646, according to Inside Kyoto. The current bridge was rebuilt in March 1996. The bridge and the river make a good start to the walk, and another bridge, Asagiri Bridge, is also part of the town&rsquo;s scenery.</p>

    <h2 id="temple">Byodoin and Ujigami Shrine</h2>
    <p>Byodoin Temple and Ujigami Shrine face each other across the Uji River, and both are UNESCO World Heritage Sites. Ujigami Shrine looks modest, but it is registered as the oldest shrine in Japan that still stands, as Keihan describes it. It is free to enter, according to guides. Uji Shrine stands next to it. Both are about 10 minutes on foot from Keihan Uji Station. For the temple, see my <a class="inline-link" href="/guides/byodoin/">Byodoin guide</a>.</p>

    <h2 id="visit">How to Visit</h2>
    <ul class="practical-list">
      <li><strong>From Kyoto:</strong> Take the Keihan line to Chushojima and change to the Uji Line for Keihan Uji Station. The JR Nara Line from Kyoto Station to JR Uji is another way. Keihan Uji is a little closer to the main sights.</li>
      <li><strong>Byodoin:</strong> One older guide gives 400 yen and 9:00 to 16:00 in winter. Check the official site for current prices and hours.</li>
      <li><strong>Ujigami Shrine:</strong> Free. Guides give a closing time of about 16:20 to 16:30, so go earlier in the day.</li>
      <li><strong>Maps and tours:</strong> A Euphonium area map with anime comparisons is mentioned in guides, and a bike tour of the anime locations is listed on Viator for about 19,800 yen. I have not tried either.</li>
    </ul>

    <h2 id="respect">Visiting with Respect</h2>
    <ul>
      <li>Byodoin and Ujigami Shrine are places of worship and World Heritage Sites. Keep quiet and follow the signs.</li>
      <li>Uji is a home town for its residents. Do not block narrow streets or private land when taking photos.</li>
      <li>Check opening times, prices and any collaboration events on the day.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Kyoto stay?</strong><br>Uji is an easy half-day trip from Kyoto.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DKyoto%252C%2BKyoto%2BPrefecture%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_euphonium_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Kyoto</a>
      <a href="https://www.viator.com/search/Uji?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_euphonium_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Uji Tours</a>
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
      <p>Come for the anime, stay for the oldest shrine in Japan, and leave with a cup of Uji tea.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/guides/byodoin/','SACRED JAPAN ／ GUIDE','🏯 Byodoin','The Phoenix Hall across the river from Ujigami Shrine.')}{card('/guides/fushimi-inari-taisha/','SACRED JAPAN ／ GUIDE','⛩️ Fushimi Inari Taisha','Another Kyoto-area shrine on the anime trail.')}{card('/anime/hyouka/','SACRED JAPAN ／ GUIDE','🎬 Hyouka in Takayama','Another series made by Kyoto Animation.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','sound_euphonium')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Sound! Euphonium Uji','Locations: Uji Bridge,','Byodoin, Ujigami Shrine']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'響け！ユーフォニアム　宇治聖地巡礼',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
