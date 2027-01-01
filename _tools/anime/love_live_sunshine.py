import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='love-live-sunshine'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Love Live! Sunshine!! Pilgrimage: Numazu, Uchiura and the Stamp Rally'
DESC="Where is Love Live! Sunshine!! set? A licensed guide to real Numazu in Shizuoka: Uchiura, Mito Beach, Awashima, the stamp rally running to 28 February 2027, and the local etiquette fans are asked to follow."
DATE='2027-01-01'
def esc(s): return html.escape(s,quote=True)
OFF='https://shizuoka-anime.com/stamprally2026'
FAQ=[
("Where is Love Live! Sunshine!! set?","The series is set in Numazu, a port city in eastern Shizuoka Prefecture, and most of its sites are around the Uchiura and Mito areas on the bay."),
("Is there a stamp rally now?","Shizuoka Prefecture is running an anime model-location stamp rally, with Love Live! Sunshine!! as one of four works, in an official smartphone app. A prefecture release gives 6 November 2026 to 28 February 2027. Check the event page, because the page itself does not state the dates."),
("Can I visit the private house in Uchiura linked to the series?","No. A visitor notice quoted by a travel site asks fans not to enter or photograph the Okawa family gatehouse in Uchiura, a private home, including its exterior. Please keep away from it."),
("Can I enter the school that inspired Uranohoshi?","No. The same notice asks fans not to enter schools or photograph students. One fan guide says a junior high school in Nagaisaki is the model, but it is a working school, so view the area from public places only."),
("How do I get around Uchiura?","Local buses and bicycles are the usual ways. One guide says bikes can be rented for 1,000 yen a day at the Sannoura information centre, but that guide is undated, so confirm hours and prices before you go."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Love Live! Sunshine!!"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]

hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">沼</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Love Live! Sunshine!! Pilgrimage: <em>Numazu</em>, Shizuoka</h1>
    <div class="hero-jp">ラブライブ！サンシャイン!!　静岡県沼津市</div>
    <p class="hero-subtitle">The bay, the island and the stamp rally, and how to visit a fan town well</p>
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
  Love Live! Sunshine!!
</div>
'''
def ext(u,t,ev): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{ev}\')">{t}</a>'
FIG={
 'hotel':('awashima-hotel-aerial','An aerial view of a steep green island with a pink-and-white hotel with pale green roofs on a lawn-covered point, a small red-and-white lighthouse at the tip, and calm blue water with a few boats around it',
   'Photo: Awashima Hotel (uploaded by the rights holder), <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, uploaded 30 October 2024, via Wikimedia Commons (resized)',
   'Awashima seen from the air, with the hotel on its point. The Commons file was uploaded by the hotel itself, and the page does not give the shooting date. Walker Plus names this hotel as the model for the fictional Hotel Ohara.',760),
 'island':('awashima-island','A rounded green island rising from calm water with a few patches of red and yellow autumn leaves, rock outcrops at the right end, and low mountains and buildings on the far shore',
   'Photo: Batholith, public domain (released by the author), 18 May 2010, via Wikimedia Commons (resized)',
   'Awashima Island seen from the south-east, as the Commons description puts it, in May 2010. The island is a hill of forest rising straight from the bay, and the hotel and marine park sit on its shore. The autumn-coloured patches are as the file shows them, so colours vary by season.',760),
}
def fig(k):
    n,alt,credit,note,mw=FIG[k]; src=f'/anime/{SLUG}/images/{n}.jpg'; w,h=Image.open(R+src).size
    return f'''<figure style="margin:28px auto;max-width:{mw}px;">
  <picture><source srcset="/anime/{SLUG}/images/{n}.webp" type="image/webp"><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" style="width:100%;height:auto;border-radius:6px;display:block;"></picture>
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
toc=[('opening','Introduction'),('uchiura','Uchiura and Awashima'),('mito','Mito Beach and the Aquarium'),('centre','Central Numazu'),('rally','The 2026-27 Stamp Rally'),('care','Visiting with Respect'),('reach','Getting There'),('faq','FAQ')]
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
      <p class="opening"><em>Love Live! Sunshine!!</em> is the second series of the Love Live! school-idol franchise. Its heroine is a girl from a seaside town who forms an idol group, Aqours, with classmates, and the town is Numazu in Shizuoka. Fans have been visiting since 2016, and the city now treats the series as part of its own story. This guide covers the main areas, what is on now, and the etiquette fans are asked to follow. The series is a fan pilgrimage in the best sense: the locals put up with a lot, and the visit works when you keep that in mind.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Numazu, Shizuoka. Most sites are in the Uchiura and Mito areas, on the bay.</li>
        <li><strong>Now on:</strong> a prefecture stamp rally includes two Numazu spots. {ext('https://shizuoka-anime.com/stamprally2026','See the event page','anime_lls_to_stamprally')} (Japanese).</li>
        <li><strong>Official listing:</strong> the series is No. 101 on the {ext('https://animetourism88.com/en/places/love-live-sunshine-2/','Anime Tourism 88 list','anime_lls_to_at88')}, which links Numazu&rsquo;s tourist guide.</li>
        <li><strong>Care:</strong> a private home and schools are off limits. See the etiquette section.</li>
      </ul>
    </div>

    <h2 id="uchiura">Uchiura and Awashima</h2>
    <p>Uchiura is the quiet fishing district that the series uses as its heart. The Anime Tourism 88 page names two places here: Awashima Hotel, described as the inspiration for a character&rsquo;s home, and the Frog Museum at Awashima Marine Park, the inspiration for another. Awashima is an island park in the bay, and from its shore you look back over the water to the mainland. I have not checked current hours or the ferry, so confirm both before you go.</p>
{fig('hotel')}{fig('island')}
    <p>One 2016 blog says the inn used for the heroine&rsquo;s family home is Yasuda-ya, a traditional ryokan that also has a link to the writer Osamu Dazai. That is one blogger&rsquo;s account, so treat it as the fan view rather than an official statement, and check whether the inn takes day visitors before you turn up.</p>
    <p>The Sannoura information centre is the fan hub. A local newspaper&rsquo;s writer describes it as selling stamp books and series goods, with a display of the local stamp badges that have been made, and a parking area where a food truck sometimes stands. It is also a stop in the prefecture&rsquo;s stamp rally, open 9:00 to 17:00 and closed from 29 December to 3 January, according to the event page.</p>

    <h2 id="mito">Mito Beach and the Aquarium</h2>
    <p>Mito Beach and Izu Mito Sea Paradise are the other names on the official list. The aquarium sits by the water, and the beach faces the bay with Mount Fuji behind it on a clear day, which is the postcard view the franchise uses. Fuji is often hidden, so do not plan the day around it. I did not confirm opening times or entry prices, and they change, so check the aquarium&rsquo;s own site.</p>

    <h2 id="centre">Central Numazu</h2>
    <p>The centre of the city is where most visits begin. The Numazu Tourist Information Center, on the second floor of the Antore building by the station, is open 10:00 to 18:00 and is the prize-exchange point for the current stamp rally. Walking the arcades near the station, you will see the series in shop windows, and the city has its own series manhole covers, which a fan reporter collected in 2019.</p>
    <p>Two fan events come up in local news: the birthday party for the character Yohane every 13 July, which drew about 450 people in 2026, and an annual flow of new tie-ups with local firms. The city is clearly used to visitors.</p>

    <h2 id="rally">The 2026-27 Stamp Rally</h2>
    <p>Shizuoka Prefecture is running a digital stamp rally across four anime set in the prefecture: Love Live! Sunshine!!, Shin Evangelion, Yuru Camp and Chibi Maruko-chan. It has 16 spots. A prefecture notice dated 27 October 2026 gives the run as 6 November 2026 to 28 February 2027, and the event page itself does not repeat the dates, so check the page before you plan around the last week.</p>
    <ul>
      <li><strong>How:</strong> install the prefecture&rsquo;s tourism app TIPS, choose the rally, and scan the QR code at each spot with a smartphone. Keep to one browser and do not clear its cache, or your stamps can be lost.</li>
      <li><strong>Numazu spots:</strong> the Numazu Tourist Information Center and the Sannoura information centre. The other Love Live! spots on the list are outside Numazu.</li>
      <li><strong>Rewards:</strong> each spot gives an AR item. The notice lists a sticker for three stamps and a can badge for all 16, plus prize draws (an accommodation voucher and local-product vouchers).</li>
    </ul>
    <p>It links naturally with our {'<a class="inline-link" href="/anime/evangelion/">Evangelion</a>'} guide, because the other half of the stamp rally is Hamamatsu&rsquo;s Evangelion sites, and the same trip can cover both.</p>

    <h2 id="care">Visiting with Respect</h2>
    <p>The franchise&rsquo;s own notice, quoted on a travel site, asks visitors not to enter schools or private land, and not to photograph students or residents without permission, because it can lead to legal trouble. It names one private home in Uchiura, the Okawa family gatehouse, and asks for no entry and no photographs of it, including its outside.</p>
    <ul>
      <li>Do not enter the school that some guides link to the series, and do not photograph students.</li>
      <li>Stay off private land, and keep clear of the gatehouse above.</li>
      <li>Fishing and farm work are daily life here. Keep voices low and do not block roads or harbours.</li>
      <li>Buy something where you can: a coffee, a meal or a stamp book keeps the goodwill going.</li>
    </ul>

    <h2 id="reach">Getting There</h2>
    <p>Numazu is on the JR Tokaido Main Line, and the expressway gets you there by car. Central Numazu is walkable from the station. Uchiura and Mito are further along the bay, and the usual options are local buses or bicycles. One undated guide lists bike rental at 1,000 yen a day at the Sannoura centre and at a city cycle station, but please confirm with the centres before you rely on it.</p>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Staying nearby?</strong><br>Numazu works as a base for a Shizuoka trip.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DNumazu%252C%2BShizuoka%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" class="btn-expedia" onclick="trackEvent('click','affiliate','expedia_numazu')">Find Hotels</a>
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
      <p>Go gently, spend a little locally, and the town will keep welcoming fans.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/love-live/','SACRED JAPAN ／ GUIDE','🎬 Love Live!','The first series, set at Kanda Myojin in Tokyo.')}{card('/anime/evangelion/','SACRED JAPAN ／ GUIDE','🎬 Evangelion','The other Shizuoka stamp-rally work, in Hamamatsu.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 All Anime Guides','More real places behind the stories.')}
      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','love_live_sunshine')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Love Live! Sunshine!! Pilgrimage:','Numazu, Uchiura and','the Stamp Rally']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'ラブライブ！サンシャイン!!　静岡県沼津市',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
# hub tile
tile=Image.new('RGB',(360,240),(252,228,236)); dd=ImageDraw.Draw(tile)
ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',26)
jj=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',34)
dd.text((24,60),'Love Live!',font=ff,fill=(40,30,35)); dd.text((24,98),'Sunshine!!',font=ff,fill=(40,30,35)); dd.text((24,160),'沼津',font=jj,fill=(176,48,60))
tile.save(R+'/images/anime-hub/love-live-sunshine.webp',quality=82)
