import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='silent-voice'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='A Silent Voice Locations: Ogaki Station, Suimon River and Cherry Trees'
DESC="Where is A Silent Voice set? A licensed guide walks the real Ogaki, Gifu: the station, the Shin-Ohashi bridge, Kakumachi street, the Suimon River and Ogaki Park, with a map-free walking plan."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
OFF='https://www.ogakikanko.jp/koenokatati/movie/'
FAQ=[
("Where is A Silent Voice set?","The film is set in Ogaki, a city in Gifu Prefecture, and many of its scenes are drawn from real places around JR Ogaki Station, the Suimon River and Ogaki Park."),
("Which bridge is the confession scene based on?","One guide to the sites says the Shin-Ohashi bridge over the Suimon River, a few minutes on foot from JR Ogaki Station, is the model for the bridge in the confession scene. Check the Ogaki Tourism Association page for its own list."),
("Can I see the main places in one walk?","Yes. A 2016 app campaign described seven spots within about 500 m of the station, and the other sites around Ogaki Park and the Suimon River are also walkable. Plan a half day, which is my estimate."),
("Is Ogaki Castle in the film?","The castle is next to Ogaki Park, which a travel site lists among the film's spots, so it is an easy add-on. I could not confirm a castle scene, so I treat it as a side trip."),
("Do I need to be quiet at the sign language centre?","Yes. The Ogaki City General Welfare Hall is a working public building. Visit as you would any public building and follow its rules."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "A Silent Voice"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">聲</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>A Silent Voice Locations: <em>Ogaki</em>, Gifu</h1>
    <div class="hero-jp">聲の形　岐阜県大垣市</div>
    <p class="hero-subtitle">The station, the river and the park behind the film, and how to walk them in a half day</p>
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
  A Silent Voice
</div>
'''

FIG={
 'sakura':('suimon-sakura-2020','Cherry trees in full bloom hang over a calm river, with a small stone arched bridge, a boat with a red roof, a gazebo and a metal footbridge in the background',
   'Photo: tk, via owl7.com (Fukunana free material F0147), published 7 April 2020 (a sign on a building at the upper left was blurred)',
   'The source site titles this photo as cherry blossoms and the Suimon River seen from Mimeguri Bridge, with a listed location in Nishisotogawa-cho, Ogaki. The river runs through the centre of the city, and this stretch is the kind of scene visitors come for in early April. I do not claim that this exact view appears in the film.',760),
 'boat':('suimon-boat-2010','A calm river with a red-roofed boat covered in green sheeting in the foreground, a stone arch bridge at the right, a concrete riverside terrace at the left and autumn-coloured trees along both banks',
   'Photo: At by At, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 31 October 2010, via Wikimedia Commons (resized)',
   'The Suimon River in the centre of Ogaki, as the Japanese Commons description puts it, photographed in October 2010. A moored boat with a red roof sits in the foreground and a stone arch bridge stands at the right. I do not claim that this exact view appears in the film.',760),
 'park':('ogaki-park-2016','A wide lawn in a sunny park with a green-and-blue notice board at the left, tall trees, a paved path at the right and a playground in the distance',
   'Photo: &#20870;&#21608;&#29575;&#65299;&#12497;&#12540;&#12475;&#12531;&#12488;, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 18 June 2016, via Wikimedia Commons (resized)',
   'Ogaki Park seen from the south entrance, according to the Commons description, in June 2016. The notice board reads Ogaki Park, and the wide lawn and the path make it easy to walk through. A playground can be seen in the distance.',760),
 'castle1':('castle-kichiverde-2009','A white castle keep with layered grey-tiled roofs seen from below against a blue sky, with a black banner showing a gold crest on the left and a yellow banner with large black characters on the right',
   'Photo: Kichiverde, public domain (released by the author), 12 October 2009, via Wikimedia Commons (resized)',
   'The main keep of Ogaki Castle, as the Commons description says, photographed in October 2009. The white walls and the layered roofs are shown from a low angle, between two banners. The photo is old, so the surroundings may differ now.',760),
 'castle2':('castle-hdsr-2025','A white castle keep with several grey-tiled roofs and a smaller white turret at the left, seen across an open gravel square with trees in front and a bronze statue of a mounted figure at the right',
   'Photo: Hyppolyte de Saint-Rambert, <a class="inline-link" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, 29 May 2025, via Wikimedia Commons (resized)',
   'Ogaki Castle in May 2025, titled only as the castle of Ogaki on Commons. The keep stands with a smaller turret beside it, and a statue of a mounted figure stands at the right. The Commons page does not name the figure, so I do not either.',760),
 'falls':('yoro-falls-2010','A tall, narrow waterfall drops down a dark rock face into a rocky stream, surrounded by fresh green trees, ferns and mossy boulders',
   'Photo: Kikuhiko Mizusaki, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 8 May 2010, via Wikimedia Commons (resized)',
   'Yoro Falls in Yoro Town, Gifu, as the Commons description says, photographed in May 2010. It is a side trip from Ogaki and I do not claim it appears in the film.',760),
 'rail':('yoro-railway-2015','A red two-car train passes behind a field of bright yellow rapeseed flowers, with bare cherry trees and a blooming peach tree along the embankment under a clear blue sky',
   'Photo: Hiroaki Kaneko, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 22 March 2015, via Wikimedia Commons (resized; a watermark in the corner is part of the original)',
   'Rapeseed blossoms with the Yoro Railway, as the Commons description says, in late March 2015. The red train runs through farmland and along an embankment of cherry trees, which are still bare in the photo. Colours and timing change by year, so treat it as a seasonal example.',760),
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

toc=[('opening','Introduction'),('station','Ogaki Station and Shin-Ohashi'),('town','Kakumachi Street and Ogaki Park'),('river','The Suimon River and Shikinohiroba'),('castle','Ogaki Castle'),('yoro','A Side Trip to Yoro'),('reach','Getting There'),('care','Visiting with Respect'),('faq','FAQ')]
main=f'''<!-- ── MAIN ── -->
<main>
{fig('sakura',True)}  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
{''.join(f'      <li><a href="#{i}">{t}</a></li>'+chr(10) for i,t in toc)}    </ol>
  </aside>
  <article>
    <section id="opening">
      <p class="opening"><em>A Silent Voice</em> (<em>Koe no Katachi</em>, 2016) is a film from Kyoto Animation, directed by Naoko Yamada and based on Yoshitoki Oima&rsquo;s manga. It follows a boy and a deaf girl, and it is set in Ogaki, a river city in Gifu Prefecture. Many of its everyday scenes were drawn from real streets, bridges and buildings around the station, and almost all of them can be walked in a few hours. This guide is spoiler-free. The locations come from tourism and fan sources, not from the studio, and I say so where a source stands alone.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Ogaki, Gifu Prefecture, around JR Ogaki Station.</li>
        <li><strong>Walking:</strong> A 2016 app campaign described seven spots within about 500 m of the station. Plan a half day with stops, which is my estimate.</li>
        <li><strong>Official list:</strong> The Ogaki Tourism Association has a page on the film. <a class="inline-link" href="https://www.ogakikanko.jp/koenokatati/movie/" target="_blank" rel="noopener">See its location page</a> (Japanese).</li>
        <li><strong>Care:</strong> Streets, shops and public buildings are in daily use. Please be quiet and do not block them.</li>
      </ul>
    </div>

    <h2 id="station">Ogaki Station and Shin-Ohashi</h2>
    <p>The walk starts at JR Ogaki Station, which has a single ticket gate. According to one local guide, the ticket-machine corner is drawn from this exact angle in the scene where the boys go looking for Sahara, and the coffee shop opposite the machines also appears. It is easy to compare the two.</p>
    <p>From the station, a short walk takes you to Shin-Ohashi, a bridge over the Suimon River. One guide to the film&rsquo;s sites says it is the model for the bridge in the confession scene, and it gives a walk of about three minutes from the station. Since this is a single source, check the tourism association&rsquo;s list before you rely on it.</p>

    <h2 id="town">Kakumachi Street and Ogaki Park</h2>
    <p>South of Shin-Ohashi is Kakumachi shopping street, also called OKB Street after the bank of that name. The film uses this street, and the crossing in Kakumachi is drawn closely. The bank&rsquo;s name was changed in the film, from OKB to SKB, which is a small detail worth looking for.</p>
    <p>Ogaki Park is next along, a green area around the castle site. A travel site lists it among the film&rsquo;s spots, and its address is Kakumachi 2-53.</p>
{fig('park')}

    <h2 id="river">The Suimon River and Shikinohiroba</h2>
    <p>The Suimon River runs through the middle of the city and the film returns to it again and again. Near Mimeguri Bridge you find Shikinohiroba, a small plaza that a local reporter lists as a model for several spots, including a waterfall tunnel and a bridge with sound-making keys called the Rainbow Bridge (Harpian).</p>
{fig('boat')}
    <p>Beside the plaza stands the Ogaki City General Welfare Hall, which the film shows as the venue of the sign language class. The same reporter says the inside is very close to the film. It is a working public building, so go quietly.</p>

    <h2 id="castle">Ogaki Castle</h2>
    <p>Ogaki Castle stands beside Ogaki Park. One travel site gives its hours as 9:00 to 17:00, a keep fee of 200 yen for adults and a walk of about seven minutes from the station. It is a single source, so check the official page before you go. I could not confirm a castle scene in the film, so I treat it as a side trip. I do not yet have a separate guide for the castle.</p>
{fig('castle1')}{fig('castle2')}

    <h2 id="yoro">A Side Trip to Yoro</h2>
    <p>A 2017 city notice about a stamp campaign for the film lists two places in Yoro, to the south-west of Ogaki: Yoro Station on the Yoro Railway and the ticket office of Yoro Tenmei Reversible Destiny, an art park. The railway runs from Ogaki Station, and one guide says the station sold film-themed tickets for the Ogaki&ndash;Yoro section when the film opened. Check the current line and any goods locally.</p>
{fig('rail')}
    <p>Yoro is also known for Yoro Falls, a tall waterfall in the hills. I could not confirm that the falls appear in the film, so treat them as a scenic add-on.</p>
{fig('falls')}
    <h2 id="reach">Getting There</h2>
    <p>Ogaki is on the JR Tokaido Main Line. Most of the sites are within walking distance of Ogaki Station, so you do not need a car. The tourism association page above has the official list and map.</p>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Staying nearby?</strong><br>Ogaki is easy to combine with Gifu and Nagoya.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DOgaki%252C%2BGifu%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_silent_voice')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#6a2fb5;">Search Hotels in Ogaki</a>
    </div>

    <h2 id="care">Visiting with Respect</h2>
    <ul>
      <li>The film is about a deaf girl, and the sign language centre serves real people. Do not photograph the inside without permission.</li>
      <li>Do not take photos of residents or schoolchildren, and keep clear of homes and shops.</li>
      <li>Check opening times and any events on the official page before you go.</li>
    </ul>

    <h2 id="faq">Frequently Asked Questions</h2>
    <div class="faq-stack">
{''.join(f"""    <details class="faq-item">
      <summary>{esc(q)}</summary>
      <div class="faq-answer">{esc(a)}</div>
    </details>
""" for q,a in FAQ)}    </div>
    <div class="closing-block">
      <span class="torii">⛩️</span>
      <p>The city is a quiet one. Walk it slowly, and it will look like the film.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/your-name/','SACRED JAPAN ／ GUIDE','🎬 Your Name','Another film set in Gifu: Hida-Furukawa.')}{card('/anime/sound-euphonium/','SACRED JAPAN ／ GUIDE','🎬 Sound! Euphonium','Another Kyoto Animation work, set in Uji.')}{card('/castles/','SACRED JAPAN ／ HUB','🏯 Castles of Japan','See the castle guides.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','silent_voice')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['A Silent Voice Locations:','Ogaki Station, Rivers','and Cherry Trees']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'聲の形　岐阜県大垣市',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
