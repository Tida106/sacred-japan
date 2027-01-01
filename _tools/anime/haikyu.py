import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='haikyu'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Haikyu!! Pilgrimage: Sendai Monuments, Manhole Covers and Karumai, the Town Fans Call Karasuno'
DESC="Where is Haikyu!! set? A licensed guide to Sendai (city-backed monuments, manhole covers, Kamei Arena closed until about March 2027) and Karumai in Iwate, the author's hometown that fans link to Karasuno. Access, etiquette and a two-day plan."
DATE='2027-01-01'
def esc(s): return html.escape(s,quote=True)
OFF='https://www.city.sendai.jp/contentsoushutsu/animation_manga/tokushi/haikyu819.html'
FAQ=[
("Where is Haikyu!! set?","The story is set mainly in Miyagi Prefecture, and Sendai is one of its key settings. The author, Haruichi Furudate, is from Karumai in Iwate, and fans see Karumai as the model for the fictional Karasuno town, though that is not an official claim."),
("Can I visit Kamei Arena in Sendai?","Not for now. The arena is closed for a major renovation from 21 May 2025, and the city plans around March 2027 for the work. The Hinata and Kageyama monument was moved to the neighbouring Tomizawa Park in the meantime."),
("Are there Haikyu!! manhole covers?","Yes. Four designs were installed along the road from Tomizawa Station to Kamei Arena on 30 April 2025: Date Tech, Aoba Johsai, Shiratorizawa and Karasuno."),
("Can I enter Karumai High School?","Not normally. One guide says the campus is closed to visitors, with a notice at the school, and that photo tours are offered only at the school festival, so please do not enter. The school is only a fan-known model, not an official one."),
("Is it easy to reach Karumai?","It is rural. One guide gives a JR bus from Ninohe station that takes about 57 minutes, costs 1,070 yen one way and takes cash only. Check the current timetable before you go."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Haikyu!!"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]

hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">排</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Haikyu!! Pilgrimage: <em>Sendai</em> and Karumai</h1>
    <div class="hero-jp">ハイキュー!!　宮城県仙台市・岩手県軽米町</div>
    <p class="hero-subtitle">City-backed monuments in Sendai, and the small Iwate town fans call the real Karasuno</p>
    <div class="hero-author">
      WRITTEN BY <strong>SACRED JAPAN</strong> ／ LICENSED NATIONAL TOUR GUIDE (ENGLISH)
    </div>
  </div>
</section>

<div role="navigation" aria-label="Breadcrumb" style="max-width:900px;margin:24px auto 0;padding:0 56px;font-size:15px;letter-spacing:0.5px;color:var(--sumi);">
  <a href="/" style="color:var(--sumi-light);text-decoration:underline;text-underline-offset:3px;">Home</a>
  <span style="margin:0 8px;color:var(--enshu);">›</span>
  <a href="/anime/" style="color:var(--sumi-light);text-decoration:underline;text-underline-offset:3px;">Anime Pilgrimage</a>
  <span style="margin:0 8px;color:var(--enshu);">›</span>
  Haikyu!!
</div>
'''
def ext(u,t,ev): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{ev}\')">{t}</a>'
FIG={
 'station':('ushiku-station-east','The east entrance of a railway station under a grey sky, with an arched white entrance and a green JR station sign, a large cream fabric canopy on dark poles, a red-brick paved square with a curved brick bench and lawn, and a tall building at the left with teal lettering',
   'Photo: &#12375;&#12435;&#12386;, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 13 July 2020, via Wikimedia Commons (resized)',
   'The east exit of Ushiku Station, as the Japanese Commons description puts it, photographed in July 2020. The sign above the arch reads Ushiku Station, East Entrance. The square in front has a canopy and a curved brick bench. The photo is from 2020, so shops and signs nearby may have changed.',760),
 'chateau':('ushiku-chateau-2010','A two-storey red-brick building with white trim, pale green roofs and a cream clock tower, with a white arched entrance reading Chateau D. Kamiya, a paved path leading to it between neat clipped shrubs, and a deep blue sky',
   'Photo: Wiiii, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 2010, via Wikimedia Commons (resized)',
   'The Kamiya Chateau in Ushiku, as the Commons description puts it, in 2010. The arch over the entrance carries the name of the founder, Denbei Kamiya, and the clock tower rises at the right. This is the front of the building, not the fountain area mentioned above, and the photo is from 2010, so the garden may look different now.',760),
 'buddha1':('ushiku-buddha-front','A huge standing bronze Buddha seen from low in front against a pale cloudy sky, with one hand raised palm out and the other lowered with the palm open, standing on a large lotus-petal base above a pale stone building and trees',
   'Photo: Raweena Perera (name taken from the file name), via <a class="inline-link" href="https://www.pexels.com/license/" target="_blank" rel="noopener">Pexels</a> (free to use under the Pexels License; resized)',
   'The Ushiku Daibutsu from the front, looking up from the base. One hand is raised and the other is held low with the palm open, standing on a lotus-petal pedestal. The scale is hard to grasp from a photo: the statue is 120 m including the base, according to the prefecture. The shooting date is not given.',420),
 'buddha2':('ushiku-buddha-park','The Great Buddha statue rising above a green park under a bright blue sky with white clouds, with a curved bed of small red flowers on the lawn, picnic tables at the right and a hedge with red-tinged leaves in the foreground',
   'Photo: Joe Peters (name taken from the file name), via <a class="inline-link" href="https://www.pexels.com/license/" target="_blank" rel="noopener">Pexels</a> (free to use under the Pexels License; resized)',
   'The statue seen across its garden grounds. Lawns, flower beds and picnic tables fill the space in front, which is why the site also works as a park. The shooting date is not given, and the flower beds change with the season.',420),
}
def fig(k):
    n,alt,credit,note,mw=FIG[k]; src=f'/anime/{SLUG}/images/{n}.jpg'; w,h=Image.open(R+src).size
    return f"""<figure style="margin:28px auto;max-width:{mw}px;">
  <picture><source srcset="/anime/{SLUG}/images/{n}.webp" type="image/webp"><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" style="width:100%;height:auto;border-radius:6px;display:block;"></picture>
  <figcaption style="font-size:14px;color:var(--enshu);margin-top:8px;">{credit}</figcaption>
  <p style="margin-top:10px;">{note}</p>
</figure>
"""

def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''
toc=[('opening','Introduction'),('sendai','Sendai: Monuments and Manhole Covers'),('arena','Kamei Arena'),('karumai','Karumai, Iwate'),('tokyo','Tokyo Gymnasium'),('plan','A Two-Day Plan'),('care','Visiting with Respect'),('faq','FAQ')]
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
      <p class="opening"><em>Haikyu!!</em> is Haruichi Furudate&rsquo;s high-school volleyball manga, and the anime follows a short boy, Hinata, who joins Karasuno High School&rsquo;s team with a rival, Kageyama. Its world is Miyagi, and the city of Sendai has adopted the series as a tourism partner. The trick for a visitor is that the &ldquo;real&rdquo; places come in two kinds. Sendai has official, city-backed monuments. Karumai, in Iwate, is the author&rsquo;s hometown, and fans treat it as the model for Karasuno. This guide covers both, and what is closed or uncertain now.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Sendai:</strong> four glass monuments and four manhole designs, all free. {ext('https://www.city.sendai.jp/contentsoushutsu/animation_manga/tokushi/haikyu819.html','See the city page','anime_haikyu_to_sendai_city')} (Japanese).</li>
        <li><strong>Closed:</strong> Kamei Arena is under renovation, with a reopening planned around March 2027.</li>
        <li><strong>Karumai, Iwate:</strong> a rural town, about an hour by bus from Ninohe. It is fan-known, not official.</li>
        <li><strong>Care:</strong> do not enter the school grounds, and keep clear of arena users. See the etiquette section.</li>
      </ul>
    </div>

    <h2 id="sendai">Sendai: Monuments and Manhole Covers</h2>
    <p>Sendai made two of the characters, Hinata and Kageyama, its tourism ambassadors in a ceremony on 19 August 2023, the fans&rsquo; &ldquo;Haikyu!! Day&rdquo;. The city said the aim was to draw visitors to the places in the story. Three more pairs of characters have since been named, and each pair has a glass monument that carries an original illustration by the author. I do not show the monument art on this page, because it is the author&rsquo;s artwork, but the places themselves are easy to find.</p>
    <ul>
      <li><strong>Tomizawa Park:</strong> the Hinata and Kageyama monument, 1.41 m wide and 2.58 m high including its base. It stood at Kamei Arena&rsquo;s south entrance and was moved to the neighbouring park during the renovation. Photos are allowed, and the city asks you not to get in the way of people using the arena or the park.</li>
      <li><strong>Aoba Arena:</strong> Oikawa and Iwaizumi, beside the main entrance of the Motoyama Seisakusho Aoba Arena (Tsutsumimachi 1-1-5). It was unveiled in August 2025. Visibility during events is not guaranteed.</li>
      <li><strong>Sendai City Museum:</strong> Tsukishima and Yamaguchi, by the main entrance, according to one guide. I have not confirmed it on an official page, so check before you go.</li>
      <li><strong>Akiu Sato Center:</strong> Aone and Futakuchi, in front of the multipurpose hall, unveiled on 10 August 2026. It may be hidden when an event is on.</li>
    </ul>
    <p>There are also four manhole cover designs along the road from Tomizawa Station to Kamei Arena, set up on 30 April 2025: Date Tech in green, Aoba Johsai in light blue, Shiratorizawa in purple and Karasuno in orange. One guide says allow 15 to 30 minutes to walk past them.</p>

    <h2 id="arena">Kamei Arena</h2>
    <p>The arena is the model for the gymnasium where the Miyagi prefectural tournament is staged in the series. It is a working sports hall near Tomizawa Station. It has been closed for a major renovation since 21 May 2025, and the city plans around March 2027 for the work. One guide gives 15 March 2027 as the planned end, with no delay announced, but that is a single source, so check the official arena page. The arena&rsquo;s car park is for sports users only. Please use the subway, as the city asks, and do not phone the arena about the monument.</p>

    <h2 id="karumai">Karumai, Iwate</h2>
    <p>Karumai is the small town where Furudate grew up, and fans read its streets into the manga. One guide says Karasuno High School is based on Karumai High School, and that the surroundings were also used as a reference. That is a fan view and not an official statement, so I treat it as &ldquo;said to be&rdquo;. The guides I read list the following places, and they are ordinary daily-life places, so keep that in mind.</p>
    <ul>
      <li><strong>Karumai High School:</strong> normally closed to visitors, and a notice is posted at the school. One guide says a photo tour is offered only on school-festival day, from outside, with permission needed to photograph people. The 2027 date is not announced.</li>
      <li><strong>Town gymnasium and riverside:</strong> fan guides connect the town gym with the first meeting of the leads, and the Yukiya riverside with another training scene. These are fan claims.</li>
      <li><strong>Shops:</strong> a supermarket that fans match to &ldquo;Shimada Mart&rdquo;, and a diner that sells a local dish. One guide names a duck soup as its signature, while others mention a Haikyu!! ramen, so ask at the door.</li>
      <li><strong>Culture centre:</strong> one guide describes a bus waiting room with a manga reading corner, including an English edition, and a bike rental at 500 yen from May to November. Hours and dates may change.</li>
    </ul>
    <p>Karumai is rural. A JR bus runs from Ninohe station, taking about 57 minutes, at 1,070 yen one way, cash only, according to one guide. The timetable has few buses, so plan the return first.</p>

    <h2 id="tokyo">Tokyo Gymnasium</h2>
    <p>Karasuno&rsquo;s national tournament, the Spring High, is played at Tokyo Metropolitan Gymnasium in Sendagaya, according to a Mapple feature on the film. The main arena has an arched roof. It is a working sports venue, so what you can see depends on the event.</p>

    <h2 id="plan">A Two-Day Plan</h2>
    <p>This is my own outline, and I have not timed it. The city&rsquo;s own tourism site suggests a two-day route, starting at Tomizawa, moving to Aoba Arena and the museum, and ending at Akiu.</p>
    <ul>
      <li><strong>Day 1:</strong> Sendai Station, the Namboku Line to Tomizawa, the manhole covers and the park monument, then the Aoba Arena monument.</li>
      <li><strong>Day 2:</strong> the City Museum, then a bus to Akiu Sato Center and an overnight at Akiu Onsen if you like.</li>
      <li><strong>Karumai:</strong> a separate trip. Start from Ninohe, and stay the night before in Ninohe or a hot-spring town nearby.</li>
    </ul>
    <p>Each August there is a Haikyu!! week at JR Sendai Station, but the 2027 dates are not announced.</p>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Staying nearby?</strong><br>Sendai is the base for the monuments, and Akiu is a hot-spring stay.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DSendai%252C%2BMiyagi%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" class="btn-expedia" onclick="trackEvent('click','affiliate','expedia_sendai_haikyu')">Find Hotels</a>
    </div>

    <h2 id="care">Visiting with Respect</h2>
    <ul>
      <li>Do not enter Karumai High School, and do not photograph students or residents.</li>
      <li>In Sendai, stay clear of arena users, use the subway and use paid private parking if you must drive.</li>
      <li>If a monument area is crowded, the city asks you to come back another time.</li>
      <li>Shops and diners have ordinary customers. Order something and keep your voice low.</li>
    </ul>

    <h2 id="official-links">Official Links</h2>
    <p>These are the official and semi-official pages I checked.</p>
    <ul>
      <li>{ext('https://www.city.sendai.jp/contentsoushutsu/animation_manga/tokushi/haikyu819.html','Sendai City: the Hinata and Kageyama monument','anime_haikyu_ol_city')} (Japanese). It gives the size, the move to Tomizawa Park and the access advice.</li>
      <li>{ext('https://discoversendai.travel/itineraries/haikyu-tour-in-sendai/','Discover Sendai: a Haikyu!! tour itinerary','anime_haikyu_ol_discover')} (English). It lists the monument spots and notes the arena closure.</li>
      <li>{ext('https://essential-japan.com/news/haikyuu-manhole-covers-to-be-installed-in-area-of-japan-that-inspired-the-series','Essential Japan: the manhole covers','anime_haikyu_ol_manhole')} (English, April 2025).</li>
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
      <p>Two different places, one story. Go gently, and keep the arena and the school in peace.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/guides/sendai-castle/','SACRED JAPAN ／ GUIDE','🏯 Sendai Castle','Masamune\'s hilltop fort, and the same city.')}{card('/anime/slam-dunk/','SACRED JAPAN ／ GUIDE','🎬 Slam Dunk','Another sports anime with a real-world crossing.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 All Anime Guides','More real places behind the stories.')}
      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('love_live_superstar','love_live_sunshine')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Haikyu!! Pilgrimage:','Sendai Monuments and','Karumai, Iwate']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'ハイキュー!!　仙台・軽米町',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
# hub card image is made from an article photo (images/anime-hub/love-live-superstar.webp); do not overwrite here

tile=Image.new('RGB',(540,360),(255,236,214)); dd=ImageDraw.Draw(tile)
ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',40)
jj=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',44)
dd.text((36,90),'Haikyu!!',font=ff,fill=(40,30,35)); dd.text((36,160),'Sendai & Karumai',font=ff,fill=(40,30,35)); dd.text((36,250),'仙台・軽米',font=jj,fill=(176,48,60))
tile.save(R+'/images/anime-hub/haikyu.webp',quality=82)
