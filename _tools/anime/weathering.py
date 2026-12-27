import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='weathering-with-you'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Weathering With You Locations: Tokyo\'s Weather Shrine in Koenji and More'
DESC="Where are the real places in Weathering With You (Tenki no Ko)? A licensed guide covers Kisho Shrine at Koenji Hikawa Shrine, the rooftop shrine that inspired the film, and other Tokyo spots, with access tips."
DATE='2026-12-21'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Is the weather shrine in Weathering With You real?","Yes. The geta-shaped ema in the film come from Kisho Shrine, a small shrine inside Koenji Hikawa Shrine in Suginami, Tokyo. It is usually described as Japan's only shrine dedicated to the weather."),
("How do I get to Kisho Shrine?","It is a short walk from the south exit of JR Koenji Station. Guides give 2 to 5 minutes, so follow the signs. The address is 4-44-19 Koenji-Minami, Suginami-ku."),
("Is the rooftop shrine from the film real?","The rooftop shrine in the film stood on the Yoyogi Kaikan building, which has been reported demolished. Guides say it was inspired by Asahi Inari Shrine in Ginza, a small shrine with a rooftop hall."),
("Can I buy a geta ema?","Yes, the shrine is known for its geta-shaped ema. One guide gives the price as 1,000 yen, but prices change, so check on site."),
("Does this guide contain spoilers?","It names places and a few scenes in general terms, and avoids the plot twists."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Weathering With You"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">天気</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Weathering With You Locations: <em>Tokyo&rsquo;s Weather Shrine</em> in Koenji and More</h1>
    <div class="hero-jp">天気の子　聖地巡礼ガイド</div>
    <p class="hero-subtitle">Kisho Shrine, the rooftop torii, Kabukicho and a respectful way to follow the film in Tokyo</p>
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
  Weathering With You
</div>
'''

import os as _os
FIG={
 'hero':('haiden','The main hall of Koenji Hikawa Shrine in winter, with two white lanterns reading Hikawa Shrine, stone guardian lions on either side and a sign pointing to Kisho Shrine',
   'Photo: Wei-Te Wong, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 December 2019, via Wikimedia Commons (resized)',
   'The hall of Koenji Hikawa Shrine, which stands in Suginami, Tokyo. The sign on the left, as I read it, points to Kisho Shrine, the weather shrine inside the same grounds. Commons titles the photo only &ldquo;Koenji Hikawa Shrine&rdquo;.',760),
 'ema':('ema','Wooden ema plaques at Kisho Shrine with handwritten wishes, one reading Escape from being a rain woman',
   'Photo: Wei-Te Wong, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 December 2019, via Wikimedia Commons (resized)',
   'Wishes about the weather. The plaque in front has the shrine&rsquo;s name printed on it, and the handwriting reads, as I understand it, &ldquo;escape the rain woman&rdquo;. These are house-shaped plaques, not the geta-shaped ones from the film, so ask at the office which kinds are on offer.',760),
 'teru':('teruteru','Many colourful handmade teru teru bozu dolls hanging on a wooden board under a blue roof',
   'Photo: Wei-Te Wong, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 December 2019, via Wikimedia Commons (resized)',
   'Teru teru bozu, the little cloth dolls that people hang to wish for fine weather, with paper slips attached. They are made in many colours and each has its own face.',760),
 'torii':('torii','A black torii gate with pine and bamboo decorations and blue banners, with the shrine hall seen through it',
   'Photo: Wei-Te Wong, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 December 2019, via Wikimedia Commons (resized)',
   'The black torii at the entrance, dressed for the New Year with pine and bamboo. The blue banners say, as I read them, &ldquo;bow at the torii&rdquo;. The photo is from December 2019, so decorations and signs may differ.',760),
 'small':('small-shrine','A small wooden shrine with a gold crest on its offering box, red Inari banners and a red torii beside it',
   'Photo: Wei-Te Wong, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>, 22 December 2019, via Wikimedia Commons (resized)',
   'A small shrine in the grounds with red banners that read, as I read them, Inari Daimyojin. Commons only says Koenji Hikawa Shrine, so I cannot tell you which building this is, and I do not claim it is Kisho Shrine itself.',560),
 'asahi':('asahi-inari','A small red-and-green shrine on a rooftop in Ginza, seen through a red torii with two stone lanterns, hedges and city buildings behind',
   'Photo: Kanesue, <a class="inline-link" href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, 21 October 2019, via Wikimedia Commons (resized)',
   'Asahi Inari Shrine on its rooftop in Chuo, Tokyo, in the Commons description. A red torii frames a small shrine with a green roof, with Ginza buildings behind. Red banners at the right carry the shrine&rsquo;s name. This is the real shrine that guides link to the film&rsquo;s rooftop scene.',420),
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

toc=[('opening','Introduction'),('kisho','Kisho Shrine in Koenji'),('visit','How to Visit'),('rooftop','The Rooftop Shrine'),('more','More Tokyo Spots'),('respect','Visiting with Respect'),('faq','FAQ')]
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
      <p class="opening">In <em>Weathering With You</em> (<em>Tenki no Ko</em>), the sun and the rain are almost characters. So it fits that one of the film&rsquo;s best-known places is a real shrine for the weather. Makoto Shinkai&rsquo;s 2019 film is set in Tokyo, and as a guide I find it easy to follow: most places lie along the Yamanote Line, and the one stop I would not skip is a quiet neighbourhood shrine in Koenji. This guide starts there, then covers the rooftop shrine in the film, what is left of it, and a few more Tokyo spots.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Pilgrimage Plan</strong></p>
      <ul>
        <li><strong>Must-see:</strong> Kisho Shrine inside Koenji Hikawa Shrine, Suginami, Tokyo.</li>
        <li><strong>Getting there:</strong> A short walk from the south exit of JR Koenji Station. Guides give 2 to 5 minutes.</li>
        <li><strong>Time needed:</strong> About 30 minutes at the shrine. Pair it with Shinjuku or Yoyogi.</li>
        <li><strong>Spoilers:</strong> Places and a few scenes in general terms, no plot twists.</li>
      </ul>
    </div>

    <h2 id="kisho">Kisho Shrine in Koenji</h2>
    <p>Kisho Shrine is a small shrine inside the grounds of Koenji Hikawa Shrine in Suginami, and it is usually described as Japan&rsquo;s only shrine dedicated to the weather. Tokyo Weekender says it was originally built by the Army Weather Department in 1944, and it now stands in the Hikawa grounds. The film shows the shrine&rsquo;s <em>geta</em> ema, the votive plaques shaped like wooden sandals. One travel site explains that clogs were once used to predict the weather, which is why the ema have that shape. Visitors write their own wishes about the weather, such as sunshine on a wedding day.</p>
{fig('ema')}    <p>The shrine is popular with fans, and one guide adds that it also attracts people studying for weather-forecaster exams. Alongside the ema you will see rows of teru teru bozu, the cloth dolls hung to wish for good weather.</p>
{fig('teru')}
    <h2 id="visit">How to Visit</h2>
    <ul class="practical-list">
      <li><strong>Address:</strong> 4-44-19 Koenji-Minami, Suginami-ku, Tokyo.</li>
      <li><strong>By train:</strong> A short walk from the south exit of JR Koenji Station on the Chuo and Sobu lines, about 10 minutes from Shinjuku. Sources say 2 to 5 minutes on foot. Another visitor walked about 10 minutes from Shin-Koenji Station on the Marunouchi Line.</li>
      <li><strong>Hours:</strong> One 2023 report gives 9:00 to 17:00. The closing time can differ between summer and winter, so check before you go.</li>
      <li><strong>Ema:</strong> One guide gives 1,000 yen for a geta ema. Prices change, so ask at the office.</li>
    </ul>
{fig('torii')}    <p>This is a working neighbourhood shrine, so the usual manners apply. See my <a class="inline-link" href="/culture/shrine-etiquette/">shrine etiquette guide</a> and my <a class="inline-link" href="/culture/omamori-guide/">lucky charms (omamori) guide</a> for amulets.</p>
{fig('small')}
    <h2 id="rooftop">The Rooftop Shrine</h2>
    <p>In the film the heroine finds a small shrine on the roof of a run-down building. That building is the Yoyogi Kaikan, next to the NTT Docomo Yoyogi building, according to the Japan Times. Several guides report that it has been demolished, so check before you plan a trip. The rooftop shrine itself was made up for the film. One guide says it was inspired by Asahi Inari Shrine in Ginza, a real shrine with its hall on a rooftop, about two minutes on foot from Ginza Station.</p>
{fig('asahi')}

    <h2 id="more">More Tokyo Spots</h2>
    <ul>
      <li><strong>Kabukicho, Shinjuku:</strong> The Atami Building, where the hero meets a stray cat, is a real building built in 1970. One guide says its signs have changed.</li>
      <li><strong>Tabata Station, south exit:</strong> Listed by fans as a stop on the film&rsquo;s route.</li>
      <li><strong>Roppongi Hills:</strong> The city skyline from the Tokyo City View observation deck is described in the film.</li>
    </ul>
    <p>The spots are scattered along the Yamanote Line, so you can visit them area by area. Your Name fans can combine this with the red steps of Suga Shrine in my <a class="inline-link" href="/anime/your-name/">Your Name guide</a>.</p>

    <h2 id="respect">Visiting with Respect</h2>
    <ul>
      <li>Treat the shrine as a place of worship. Bow at the torii and keep your voice down.</li>
      <li>Do not enter closed buildings or rooftops, even if they look like the film.</li>
      <li>Check opening times and access locally. Details here come from travel articles and may change.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Tokyo day?</strong><br>Koenji is a short ride from Shinjuku.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DShinjuku%252C%2BTokyo%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_weathering_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Shinjuku</a>
      <a href="https://www.viator.com/search/Tokyo?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_weathering_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Tokyo Tours</a>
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
      <p>Write a wish for good weather, then walk back out into whatever the sky gives you.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/your-name/','SACRED JAPAN ／ GUIDE','🎬 Your Name Locations','Suga Shrine, Hida and Lake Suwa from another Shinkai film.')}{card('/anime/suzume/','SACRED JAPAN ／ GUIDE','🎬 Suzume Locations','The road-movie route from Kyushu to Tohoku.')}{card('/culture/shrine-etiquette/','SACRED JAPAN ／ GUIDE','⛩️ Shrine Etiquette','How to behave at a Shinto shrine.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','weathering_with_you')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Weathering With You:','Tokyo\'s Weather Shrine','in Koenji and More']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'天気の子　聖地巡礼ガイド',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
