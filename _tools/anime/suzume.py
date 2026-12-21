import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='suzume'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Suzume Real-Life Locations: A Route from Kyushu to Tohoku'
DESC="Where are the real places in Suzume (Suzume no Tojimari)? A licensed guide follows the film from Miyazaki and Oita to Ehime, Kobe, Tokyo and Tohoku, with access tips and respectful-visit notes."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Where are the real locations of Suzume?","The film follows a route from Kyushu through Ehime, Kobe and Tokyo to Tohoku. Fans visit places such as the former Bungo-Mori Roundhouse in Oita, Yawatahama and Iyo-Ozu in Ehime, Kobe Otogi-no-Kuni and Shin-Kobe Station, Ochanomizu Station in Tokyo and Orikasa Station in Iwate."),
("Can I visit all the locations on one trip?","It is not practical. One guide counts more than 25 spots across seven prefectures, so most fans choose one region, such as Ehime and Kobe, and plan around it."),
("Is there a shrine or temple in the film's locations?","The best-known Suzume locations are stations, ports, ruins and landscapes rather than shrines. For the Tokyo shrine from a Makoto Shinkai film, see my Your Name guide."),
("Are the abandoned places open to visitors?","Do not assume so. Some places in the film are modelled on ruins or former facilities, and access can change. Check current information, do not enter fenced or closed areas, and respect the people who live nearby."),
("Does this guide contain spoilers?","It names places and the broad route of the journey, and avoids plot twists."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Suzume"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">戸締</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Suzume Real-Life Locations: <em>A Route from Kyushu to Tohoku</em></h1>
    <div class="hero-jp">すずめの戸締まり　聖地巡礼ルート</div>
    <p class="hero-subtitle">Roundhouse ruins, ferry ports, stations and a respectful way to follow the film's road trip</p>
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
  Suzume
</div>
'''
import os as _os
FIG={
 'a':('bungomori-2007','The curved concrete roundhouse at Bungo-Mori with many broken windows, a rusted turntable pit and a small rusty cabin in tall green grass',
   'Photo: misijp, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 28 July 2007, via Wikimedia Commons (resized)',
   'The roundhouse and turntable at Bungo-Mori in July 2007, in the Commons description &ldquo;the abandoned turntable and train depot of Bungo-Mori Station in Kusu, Oita&rdquo;. The large windows are broken and the grass has taken over.',760),
 'b':('bungomori-2018','The Bungo-Mori roundhouse seen across the rusty turntable bridge on a clear spring day, with a blue sky behind the curved building',
   'Photo: Soramimi, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 31 March 2018, via Wikimedia Commons (resized)',
   'The same site in March 2018, with the turntable bridge in the foreground and the curved roundhouse behind it. Commons titles it as the Bungo-Mori roundhouse and turntable. The grass is trimmed here, so conditions differ from year to year.',760),
 'c':('iyoozu-platform-2011','The platform at Iyo-Ozu Station with a large V-shaped canopy, an older station building on the left and a blue and white diesel train waiting on the right',
   'Photo: Rsa, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 7 September 2011, via Wikimedia Commons (resized)',
   'The platform at Iyo-Ozu Station in September 2011, titled &ldquo;Iyo-Ozu Station platform&rdquo; on Commons. The V-shaped canopy over the platform is the most distinctive feature. The photo is old, so the train and some surroundings will have changed.',760),
 'd':('iyoozu-entrance-2025','The entrance of Iyo-Ozu Station with a wooden canopy, a white building, a red postbox and a wooden sign reading Iyo-Ozu Station in Japanese and English',
   'Photo: MaedaAkihiko, <a class="inline-link" href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0</a>, 1 January 2025, via Wikimedia Commons',
   'The station entrance on 1 January 2025, described on Commons as the entrance to JR Shikoku Iyo-Ozu Station. A notice by the door appears to mention the Ozu city tourist information office and coin lockers, though I cannot read it all, so check at the station.',760),
 'e':('yawatahama-port-2007','A calm harbour at Yawatahama seen from above, with terraced green hills behind, fishing boats on the left and a long quay with parked cars on the right',
   'Photo: Nagono, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 17 August 2007 (originally on Panoramio), via Wikimedia Commons (resized)',
   'Yawatahama Port in August 2007, titled simply &ldquo;Yawatahama Port&rdquo; on Commons. The harbour sits in a bay ringed by steep hills, which are terraced with orchards. It is an old photo, so the quay and buildings will have changed.',760),
 'f':('shin-kobe-2020','The long white and brown building of Shin-Kobe Station below a steep green hillside, with the station name in large letters on the roof and a road in the foreground',
   'Photo: KishujiRapid, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, 25 April 2020, via Wikimedia Commons (resized)',
   'JR Shin-Kobe Station from the road in front, in April 2020, with its name in letters on the roof and the hill rising behind. This is the outside of the station, not the second-floor rotary and ticket-gate area that guides link to the film&rsquo;s farewell scene.',760),
 'g':('ochanomizu-2023','The Kanda River at Ochanomizu with Marunouchi Line tracks crossing it on a white bridge, a tunnel mouth beside an orange Chuo Line train, a green arch bridge in the distance and cherry blossoms on the left',
   'Photo: Kotsu Aki (2), <a class="inline-link" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, 30 March 2023, via Wikimedia Commons (resized)',
   'The view near Ochanomizu Station in March 2023. Commons describes the Marunouchi Line tunnel here as appearing in the film Suzume. You can see the Marunouchi Line crossing the Kanda River, a Chuo Line train at the right and cherry blossoms at the left.',760),
 'h':('orikasa-2019','The small arched station building at Orikasa Station in Iwate, with the station name in Japanese and English on its dark curved front, a platform beside it and green hills behind',
   'Photo: Yasu, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 1 June 2019, via Wikimedia Commons (resized)',
   'Orikasa Station on the Sanriku Railway in Yamada, Iwate, in June 2019. Commons describes it in these words. The station building has a curved roof, and the station stands on higher ground than the original. Please be quiet here: it is a small local station in a town that rebuilt after the disaster.',760),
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
toc=[('opening','Introduction'),('route','The Route at a Glance'),('kyushu','Kyushu: Miyazaki and Oita'),('shikoku','Shikoku: Ehime'),('kobe','Kobe and the Akashi Strait'),('tokyo','Tokyo'),('tohoku','Tohoku'),('respect','Visiting with Respect'),('faq','FAQ')]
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
      <p class="opening"><em>Suzume</em> (<em>Suzume no Tojimari</em>) is a road movie. A high-school girl in Kyushu sets out across Japan, and the film follows her by ferry, train and car to Ehime, Kobe, Tokyo and finally Tohoku. Makoto Shinkai released it on 11 November 2022, and fans have been following the same route since. As a guide, I like this one because the journey itself is the attraction: you do not visit one famous spot, you travel from place to place, and the stations, ports and old ruins along the way become the story. This guide follows the route in order and says plainly which places are well known, which are only &ldquo;said to be&rdquo; the model, and how to visit with respect.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Before You Go</strong></p>
      <ul>
        <li><strong>Spoilers:</strong> Place names and the broad route only, no plot twists.</li>
        <li><strong>Be realistic:</strong> One guide counts more than 25 spots across seven prefectures. Choose one region, for example Ehime and Kobe.</li>
        <li><strong>Models, not official sets:</strong> Many places are described as the likely models. Details can differ from the film.</li>
        <li><strong>Respect:</strong> The film is about grief and loss, and some places are ruins or private. Do not enter closed areas.</li>
      </ul>
    </div>

    <h2 id="route">The Route at a Glance</h2>
    <p>The story begins on Kyushu, in Miyazaki, and moves north through Oita to Ehime in Shikoku, on to Kobe, then Tokyo, and ends in Tohoku. In the film, the heroine&rsquo;s journey is a chase, so the places are linked by roads, ferries and trains. You can mirror that by rail and ferry, but most fans pick the stretch that suits them.</p>
    <ul>
      <li><strong>Kyushu:</strong> Nichinan in Miyazaki, and the former Bungo-Mori Roundhouse in Oita.</li>
      <li><strong>Shikoku:</strong> Yawatahama Port and Station and Iyo-Ozu Station in Ehime, and Otani Pond.</li>
      <li><strong>Kobe:</strong> Kobe Otogi-no-Kuni, JR Shin-Kobe Station and the Akashi Kaikyo Bridge area.</li>
      <li><strong>Tokyo:</strong> The area around Ochanomizu Station.</li>
      <li><strong>Tohoku:</strong> Orikasa Station on the Sanriku Railway in Iwate.</li>
    </ul>

    <h2 id="kyushu">Kyushu: Miyazaki and Oita</h2>
    <p>The journey starts in the south. In Nichinan, Miyazaki, the roadside station Michi-no-Eki Nango has a replica &ldquo;back door&rdquo; and a three-legged chair set up by local architects and a high-school art club, and it looks out over Sotoura Port, which is said to be the model for the film&rsquo;s harbour. Check the station&rsquo;s own information before you go.</p>
    <p>In Oita, the former Bungo-Mori Roundhouse in Kusu is thought to be the model for the abandoned building with an iron dome. It is the only railway roundhouse left in Kyushu, and it was registered as a nationally designated tangible cultural property in 2012, according to ANA. It is a heritage site, so please follow any rules and signs on site.</p>
{fig('a')}{fig('b')}

    <h2 id="shikoku">Shikoku: Ehime</h2>
    <p>Ehime is the heart of many pilgrimages. Yawatahama Port, a port that links Shikoku and Kyushu, appears as the place where the heroine and her companion board the ferry, and Yawatahama Station is where they wait for a train. Iyo-Ozu Station is described as an especially faithful depiction and is popular with fans. Otani Pond is another stop on the Ehime route.</p>
{fig('e')}
{fig('c')}{fig('d')}

    <h2 id="kobe">Kobe and the Akashi Strait</h2>
    <p>In Kobe, Kobe Otogi-no-Kuni is the abandoned amusement park linked to the film. Access to such places can change, so do not enter fenced or closed areas. JR Shin-Kobe Station is easier: its second-floor rotary with the Shinkansen ticket gates is shown almost exactly as in real life in the farewell scene before the heroine heads to Tokyo. The Akashi Kaikyo Bridge, between Hyogo and Awaji, is also part of the Kobe stretch.</p>
{fig('f')}

    <h2 id="tokyo">Tokyo</h2>
    <p>Tokyo is where the film becomes an urban story. The area around Ochanomizu Station is the most memorable, and Hijiri-bashi Bridge is a well-known viewpoint over the station. Shinkai&rsquo;s earlier film <em>Your Name</em> is also set in Tokyo, and you can see the red steps of Suga Shrine in my <a class="inline-link" href="/anime/your-name/">Your Name guide</a>.</p>
{fig('g')}

    <h2 id="tohoku">Tohoku</h2>
    <p>The journey ends in Tohoku. Orikasa Station on the Sanriku Railway Rias Line in Iwate is the station where the heroine and her companion part ways. The station in the film is the current one, which was moved to higher ground. The film deals with real memories of disasters, so please take your photos quietly.</p>
{fig('h')}

    <h2 id="respect">Visiting with Respect</h2>
    <ul>
      <li>Treat every stop as someone&rsquo;s neighbourhood, not a set. Keep your voice down and take your rubbish home.</li>
      <li>Do not enter ruins, fenced areas or private land, even if they look like the film.</li>
      <li>Check opening times, access and rules locally. The details in this guide are from travel articles and may have changed.</li>
      <li>The film touches on grief and disaster, so keep photos tactful, especially in Tohoku.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Kobe stop?</strong><br>Kobe is an easy base for the Hyogo part of the route.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DKobe%252C%2BHyogo%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_suzume_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Kobe</a>
      <a href="https://www.viator.com/search/Kobe?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_suzume_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Kobe Tours</a>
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
      <p>The best way to follow this film is slowly: one station, one harbour, one quiet moment at a time.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/your-name/','SACRED JAPAN ／ GUIDE','🎬 Your Name Locations','Suga Shrine, Hida and Lake Suwa from another Shinkai film.')}{card('/anime/slam-dunk/','SACRED JAPAN ／ GUIDE','🎬 Slam Dunk Kamakura Crossing','Another famous crossing of anime and real life.')}{card('/guides/japan-travel-planning/','SACRED JAPAN ／ GUIDE','🧳 Japan Travel Planning','Rail passes, money and logistics for a multi-stop trip.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','suzume')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Suzume Real-Life Locations:','A Route from','Kyushu to Tohoku']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'すずめの戸締まり　聖地巡礼ルート',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
