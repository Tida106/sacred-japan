import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='princess-mononoke'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Princess Mononoke Forest: Shiratani Unsuikyo and Yakushima Visitor Guide'
DESC="Which forest inspired Princess Mononoke? A licensed guide covers Shiratani Unsuikyo on Yakushima, how to reach the island from Kagoshima, trails, fees, and how to walk the moss forest with care."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Which forest inspired Princess Mononoke?","Shiratani Unsuikyo, a ravine forest on Yakushima in Kagoshima, is the best-known inspiration, and its moss-covered section is nicknamed the Mononoke Forest. It was an inspiration for the film, not the film's real setting."),
("How do I get to Shiratani Unsuikyo?","Reach Yakushima from Kagoshima by high-speed boat (about 2 to 3 hours), car ferry (about 4 hours) or plane (about 40 minutes). From Miyanoura Port the ravine is about 30 minutes by car or 35 minutes by bus, but buses are infrequent."),
("How long does the hike take?","Courses range from about 1 hour to 5 hours depending on the route. A short walk to the moss forest is possible in a few hours, and the longer course goes to Taiko-iwa."),
("Is there an entrance fee?","Tour pages mention a Shiratani Unsuikyo conservation fee of 500 to 800 yen and an island environmental fee of 1,000 yen. Check the current fees locally."),
("Do I need a guide?","Not for the main trails, which are marked in English and Japanese. A guide can help with transport and the longer routes. Stay on the trails and do not step on the moss."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Princess Mononoke"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">屋久</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Princess Mononoke Forest: <em>Shiratani Unsuikyo</em> and Yakushima</h1>
    <div class="hero-jp">もののけ姫　屋久島・白谷雲水峡</div>
    <p class="hero-subtitle">The moss forest of Yakushima, how to reach it and how to walk it with care</p>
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
  Princess Mononoke
</div>
'''



FIG={
 'moss':('moss-forest-2024','A forest floor and rocks completely covered in bright green moss and ferns, with twisted moss-covered trees rising behind and a canopy of light green leaves above',
   'Photo: MaedaAkihiko, <a class="inline-link" href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0 1.0</a>, 15 May 2024, via Wikimedia Commons (resized)',
   'Shiratani Unsuikyo in May 2024. Commons describes it as the moss forest, a primeval forest at about 860 m with cedar, moss and varied plants. This is the kind of scene people have in mind when they call the ravine the Mononoke Forest.',760),
 'cedar':('cedar-moss-2009','A huge, many-stemmed moss-covered tree trunk with twisting branches stands beside a root-covered path in a misty green forest',
   'Photo: KimonBerlin, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 November 2009, via Wikimedia Commons (resized)',
   'A large moss-covered tree beside the path at Shiratani Unsuikyo, photographed in November 2009. Commons titles it only as Shiratani Unsuikyo, Yakushima island, so I do not name the tree. Thick roots cross the trail, and the whole scene is damp and soft.',760),
 'stream':('stream-shiratani','A clear stream flowing between moss-covered boulders in a ravine, with trees leaning overhead and a wooden path just visible at the upper right',
   'Photo: lumoplank, <a class="inline-link" href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0 1.0</a>, before 5 November 2023, via Wikimedia Commons (resized)',
   'A rocky stream running through the ravine, with moss-covered boulders and dense forest canopy, as the Commons description puts it. A wooden stair of the trail appears at the upper right. Water is never far away on this walk.',760),
 'port':('miyanoura-port-2023','A view from the water of a small harbour town below steep green mountains, with a concrete sea wall, low buildings, a tall chimney and a radio tower at the right, and churning blue water in the foreground',
   'Photo: Raita Futo, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 2 May 2023, via Wikimedia Commons (resized)',
   'Miyanoura Port on Yakushima, as titled on Commons, seen from the sea in May 2023. Most visitors arrive here by boat from Kagoshima, and the mountains rise right behind the town.',760),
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

toc=[('opening','Introduction'),('forest','Shiratani Unsuikyo: The Mononoke Forest'),('trails','Trails and Fees'),('reach','How to Reach Yakushima'),('more','Other Places Linked to the Film'),('care','Walking the Forest with Care'),('faq','FAQ')]
main=f'''<!-- ── MAIN ── -->
<main>
{fig('moss',True)}  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
{''.join(f'      <li><a href="#{i}">{t}</a></li>'+chr(10) for i,t in toc)}    </ol>
  </aside>
  <article>
    <section id="opening">
      <p class="opening"><em>Princess Mononoke</em> (<em>Mononoke Hime</em>, 1997) is set in an ancient Japan where forest gods and humans are at war, and its most memorable setting is a deep green forest where everything is covered in moss. That forest has a real model: Shiratani Unsuikyo, a ravine on Yakushima, an island off the south coast of Kyushu. As a guide, I should be clear on one point at the start. This is not a film location in the usual sense. It is a place the filmmakers visited for inspiration. That makes it a pilgrimage of atmosphere rather than of matching scenes, and the right way to visit is to walk slowly and say little.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Shiratani Unsuikyo, Yakushima, Kagoshima Prefecture. Yakushima is a UNESCO World Natural Heritage site.</li>
        <li><strong>Getting there:</strong> Kagoshima to Yakushima by high-speed boat (about 2 to 3 hours), car ferry (about 4 hours) or plane (about 40 minutes). Then about 30 minutes by car from Miyanoura Port.</li>
        <li><strong>Walking time:</strong> From about 1 hour to 5 hours, depending on the course.</li>
        <li><strong>Care:</strong> Stay on the trails. Do not step on the moss.</li>
      </ul>
    </div>

    <h2 id="forest">Shiratani Unsuikyo: The Mononoke Forest</h2>
    <p>Shiratani Unsuikyo is a ravine forest with ancient cedars, moss-covered rocks and clear streams. According to Japan Guide, part of the forest served as the inspiration for the film. Another travel site adds that the film&rsquo;s director and lead artists visited the ravine and its moss forest. The nickname &ldquo;Mononoke Forest&rdquo; is used for a moss-covered section of the trail. Atlas Obscura notes that the film is about the tension between humans and nature spirits, which is a good idea to carry with you into the forest.</p>
{fig('cedar')}
    <p>The forest is one of Yakushima&rsquo;s more accessible nature parks. Some trails date from the Edo period, and the walk takes you past old cedars, such as the Yayoi Sugi, to a rock lookout called Taiko-iwa. Yakushima gets a great deal of rain, which is why the moss grows so thickly. Rain gear is part of the experience.</p>
{fig('stream')}

    <h2 id="trails">Trails and Fees</h2>
    <ul class="practical-list">
      <li><strong>Courses:</strong> The shortest takes about an hour, and longer routes take 4 to 5 hours or more. The trails are marked in English and Japanese, but they are mostly unpaved, so wear proper walking shoes.</li>
      <li><strong>From the car park:</strong> The ravine entrance is a 2-minute walk from the parking lot.</li>
      <li><strong>Fees:</strong> Tour pages mention a conservation fee of 500 yen, with 800 yen on another page, and an island environmental fee of 1,000 yen. These are not official figures, so check on site.</li>
      <li><strong>Moss forest by guide:</strong> Half-day guided treks to the Mononoke Forest are listed. Some are in Japanese only, so check before you book.</li>
    </ul>

    <h2 id="reach">How to Reach Yakushima</h2>
    <p>Almost everyone goes through Kagoshima. Jetfoil boats run daily from Kagoshima Port to Miyanoura or Anbo Port, every one to three hours, with fewer in winter. A slower car ferry takes about four hours. A flight from Kagoshima takes about 40 minutes, and there are direct flights from Osaka and Fukuoka. Boats can be cancelled in bad weather, so keep a spare day in your plan.</p>
    <p>From Miyanoura Port, Shiratani Unsuikyo is about 30 minutes by car, or 35 minutes by bus. Buses are infrequent, with figures ranging from one every two to three hours to six a day, so check the timetable. A rental car or a sightseeing taxi makes the island much easier.</p>
{fig('port')}

    <h2 id="more">Other Places Linked to the Film</h2>
    <ul>
      <li><strong>Yakusugi Land:</strong> Another of the island&rsquo;s best-known nature parks, with old cedars.</li>
      <li><strong>Jomon Sugi:</strong> The island&rsquo;s most famous cedar, reached by a long hike from the Arakawa trailhead. Check route times and conditions in advance, because this is a full-day mountain walk.</li>
      <li><strong>Shirakami Mountains, Aomori:</strong> A World Heritage beech forest that is said to have been a model for the village where the hero lives, according to FUN! JAPAN.</li>
    </ul>

    <h2 id="care">Walking the Forest with Care</h2>
    <ul>
      <li>Keep to the marked trails and do not step on moss on rocks or fallen trunks. It is very hard to repair.</li>
      <li>Do not touch or feed the deer and monkeys.</li>
      <li>Check weather and boat and bus times on the day. Rain can change plans.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Yakushima trip?</strong><br>Plan at least two nights so that bad weather does not cost you the forest.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DYakushima%252C%2BKagoshima%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_mononoke_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Yakushima</a>
      <a href="https://www.viator.com/search/Yakushima?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_mononoke_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Yakushima Tours</a>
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
      <p>The forest was here long before the film, and it will be here long after. Walk it as a guest.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/spirited-away/','SACRED JAPAN ／ GUIDE','🎬 Spirited Away','Another Ghibli film with a real place behind it.')}{card('/guides/kumano-kodo/','SACRED JAPAN ／ GUIDE','🥾 Kumano Kodo','Japan\'s sacred forest pilgrimage trails.')}{card('/guides/kirishima-jingu/','SACRED JAPAN ／ GUIDE','⛩️ Kirishima Jingu','A shrine in the same prefecture, Kagoshima.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','princess_mononoke')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Princess Mononoke Forest:','Shiratani Unsuikyo and','Yakushima Visitor Guide']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'もののけ姫　屋久島・白谷雲水峡',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
