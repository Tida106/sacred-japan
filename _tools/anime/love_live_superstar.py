import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='love-live-superstar'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Love Live! Superstar!! Pilgrimage: Ushiku Station, Chateau and the Great Buddha'
DESC="Where is Love Live! Superstar!! set in Ushiku? A licensed guide to the Ibaraki spots: Ushiku Station, Ushiku Chateau, Nanbu Coffee, the 120 m Great Buddha and Kashiwada Shrine, with etiquette and access."
DATE='2027-01-01'
def esc(s): return html.escape(s,quote=True)
OFF='https://www.pref.ibaraki.jp/eigyo/eiki/kikaku/lovelive-map.html'
FAQ=[
("Where is Love Live! Superstar!! set in Ushiku?","Ibaraki Prefecture lists five Ushiku spots from the series: Ushiku Station, Ushiku Chateau, Nanbu Coffee, the Ushiku Daibutsu (Great Buddha) and Kashiwada Shrine. The prefecture ties the tour to season 3, episode 4."),
("How do I get to Ushiku from Tokyo?","The prefecture says it takes about one hour by train from Tokyo Station to Ushiku Station. I did not confirm how to reach the other spots from the station, so check bus and taxi options."),
("Who are Natsumi and Tomari?","They are the sisters Natsumi and Tomari Onitsuka, characters who were revealed in season 3 to be residents of Ushiku. The city made them its first Ushiku public-relations ambassadors in 2025."),
("Is there anything to see inside the Great Buddha?","The city describes a sutra-copying area, about 3,400 small gilded Buddhas and an exhibition corner inside, and an observation deck at 85 m. Check hours and prices with the site before you go."),
("Can I see all five spots in one day?","The prefecture's tour route covers all five, but I have not timed it or checked transport between them, so plan a full day and check buses."),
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
  <div class="hero-bg-kanji">牛</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Love Live! Superstar!! Pilgrimage: <em>Ushiku</em>, Ibaraki</h1>
    <div class="hero-jp">ラブライブ！スーパースター!!　茨城県牛久市</div>
    <p class="hero-subtitle">A station, a winery and the world\'s tallest bronze Buddha, five spots in one day</p>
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
  Love Live! Superstar!!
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
toc=[('opening','Introduction'),('station','Ushiku Station'),('chateau','Ushiku Chateau'),('coffee','Nanbu Coffee'),('buddha','The Great Buddha'),('shrine','Kashiwada Shrine'),('care','Visiting with Respect'),('reach','Getting There'),('faq','FAQ')]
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
      <p class="opening"><em>Love Live! Superstar!!</em> is the third series of the Love Live! franchise. Its heroine group, Liella!, is based in Tokyo, but in season 3 two of its characters, the sisters Natsumi and Tomari Onitsuka, were revealed to live in Ushiku, Ibaraki. The city has since named them its first public-relations ambassadors, and fans have been arriving ever since. Ushiku is an ordinary commuter town an hour from Tokyo with a winery, a 120 m bronze Buddha and a few shrines, so the visit is as much about the town as about the series.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Where:</strong> Ushiku, Ibaraki, about one hour from Tokyo Station by train, according to the prefecture.</li>
        <li><strong>Five spots:</strong> Ushiku Station, Ushiku Chateau, Nanbu Coffee, the Ushiku Daibutsu and Kashiwada Shrine. {ext('https://www.pref.ibaraki.jp/eigyo/eiki/kikaku/lovelive-map.html','Ibaraki Prefecture&rsquo;s official page','anime_lss_to_ibaraki')} (Japanese) walks through them, and dates from August 2025.</li>
        <li><strong>Official status:</strong> the series is on the 2026 Anime Tourism 88 list, where Ushiku is one of the new entries.</li>
        <li><strong>Care:</strong> Ushiku is a working town. See the etiquette section.</li>
      </ul>
    </div>

    <h2 id="station">Ushiku Station</h2>
    <p>The prefecture&rsquo;s tour starts here. In the episode, the Liella! members begin their trip at Ushiku Station, and Natsumi and Tomari use it on their daily commute. The station is on the JR Joban Line, and the prefecture gives a train time of about an hour from Tokyo Station. I have not checked current timetables.</p>
{fig('station')}

    <h2 id="chateau">Ushiku Chateau</h2>
    <p>Ushiku Chateau is where Tomari is called out and Natsumi declares her resolve, and where the four second-year members sing at the fountain. It was built as Japan&rsquo;s first full-scale winery, founded in 1903 by Denbei Kamiya, and has been a Japan Heritage site since 2020. The prefecture adds that the gift shop holds signatures from the two voice actresses. A visitor centre inside the site has an augmented-reality poster set up with the series, and the city says it opened in September 2025. Hours and prices change, so check the Chateau&rsquo;s own pages.</p>
{fig('chateau')}

    <h2 id="coffee">Nanbu Coffee</h2>
    <p>The lunch stop. The prefecture describes a hamburger lunch plate and a purple sweet-potato smoothie with a coaster, and a collaboration coffee blend that the city sold at a June 2025 event. It also says fans write messages in a notebook kept in the shop. A small shop like this is a good place to practise the etiquette below: order something, and keep the visit short at busy times.</p>

    <h2 id="buddha">The Great Buddha</h2>
    <p>At the Ushiku Daibutsu, the nine members other than Natsumi and Tomari take a group photo. The statue is 120 m including its pedestal, and the prefecture says it holds the Guinness record for the largest bronze Buddha, set in 1995. The city describes a sutra-copying area, about 3,400 small gilded Buddhas and an exhibition corner inside, and an observation deck at 85 m from which, in good weather, you can see Tokyo Skytree and Mount Fuji. Hours and prices are not on the pages I read, so check the site.</p>
{fig('buddha1')}{fig('buddha2')}
    <p>For the wider background, our {'<a class="inline-link" href="/culture/what-is-buddhism/">Buddhism guide</a>'} explains what an Amida Buddha is.</p>

    <h2 id="shrine">Kashiwada Shrine</h2>
    <p>The last stop is Kashiwada Shrine, where Natsumi and Tomari go for the New Year. The prefecture calls it a quiet shrine with a torii gate in dappled sunlight, and advises insect repellent in summer. It is a neighbourhood shrine, so go quietly and follow our {'<a class="inline-link" href="/culture/shrine-etiquette/">shrine etiquette guide</a>'}.</p>

    <h2 id="care">Visiting with Respect</h2>
    <ul>
      <li>Ushiku is a commuter town. Keep to pavements, and do not block shop entrances or the station.</li>
      <li>At the shrine, bow at the gate, stay out of the way of worshippers and do not photograph people praying.</li>
      <li>In shops, buy something, and keep voices low at busy times.</li>
      <li>I found no official code of conduct on the prefecture&rsquo;s page, so follow the signs at each site.</li>
    </ul>

    <h2 id="reach">Getting There</h2>
    <p>Ushiku is on the JR Joban Line, about an hour from Tokyo Station by train, according to the prefecture. The station is the base. I did not confirm distances or bus times to the other four spots, so ask at the station or check the official pages.</p>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Staying nearby?</strong><br>Tokyo and Tsukuba are both within easy reach.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DTokyo%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" class="btn-expedia" onclick="trackEvent('click','affiliate','expedia_tokyo_ushiku')">Find Hotels</a>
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
      <p>A small town with a very large Buddha. Go slowly and it rewards the walk.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/love-live/','SACRED JAPAN ／ GUIDE','🎬 Love Live!','The first series, set at Kanda Myojin in Tokyo.')}{card('/anime/love-live-sunshine/','SACRED JAPAN ／ GUIDE','🎬 Love Live! Sunshine!!','The second series, set in Numazu.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 All Anime Guides','More real places behind the stories.')}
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
for i,t in enumerate(['Love Live! Superstar!! Pilgrimage:','Ushiku Station, Chateau','and the Great Buddha']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'ラブライブ！スーパースター!!　茨城県牛久市',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
# hub tile
tile=Image.new('RGB',(360,240),(252,228,236)); dd=ImageDraw.Draw(tile)
ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',26)
jj=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',34)
dd.text((24,60),'Love Live!',font=ff,fill=(40,30,35)); dd.text((24,98),'Superstar!!',font=ff,fill=(40,30,35)); dd.text((24,160),'牛久',font=jj,fill=(176,48,60))
tile.save(R+'/images/anime-hub/love-live-superstar.webp',quality=82)
