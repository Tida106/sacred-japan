import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='shingeki-hita'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE="Attack on Titan in Hita: Isayama's Hometown, the Oyama Dam Statues and a Day Plan"
DESC="Visit Hita in Oita, hometown of Attack on Titan creator Hajime Isayama: the Levi statue at Hita Station, the Eren, Mikasa and Armin statues at Oyama Dam, the free museum, access by bus and taxi, and what to check before you go."
DATE='2026-12-30'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("Where is the Attack on Titan pilgrimage site?","The main one is Hita in Oita Prefecture, Kyushu, the hometown of creator Hajime Isayama. The Levi statue stands at JR Hita Station, and the statues of young Eren, Mikasa and Armin are at Oyama Dam, with a free museum nearby."),
("Is Oyama Dam the real Wall?","Not officially. The statues are staged to look up at the dam like the children looking at the Wall, and one news report says Isayama got the idea there. But another source only says the mountain-ringed hometown shaped the story. I treat the dam as a staged Wall, not a confirmed model."),
("Is the Attack on Titan in HITA Museum free?","Yes, according to Anime News Network and Japanese travel sites. Hours and closing days vary, so check before you go."),
("How do I get from Hita Station to Oyama Dam?","The official site gives a Hita Bus Tsuetate-line bus to the Nakagawara stop (about 30 minutes, 460 yen) and then about 20 minutes on foot, or a taxi of 20 to 30 minutes at roughly 3,000 to 4,500 yen. Buses are infrequent, so check the return time before you leave."),
("Can I visit Hita without a car?","Yes, but plan it. You can use the bus, taxi or a rental bicycle from the tourist information centre. Hita Station has the Levi statue, and the rest is 20 to 30 minutes away."),
("Is Nördlingen in Germany really the model for the Wall?","It is a popular fan theory, and German tourism sites repeat it. But a German outlet notes that the author has not confirmed it, so treat it as a look-alike, not an official set."),
("Does this guide contain spoilers?","No. It names places and statues and says nothing about the plot."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Attack on Titan"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">日田</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ聖地</div>
    <h1>Attack on Titan in Hita: <em>Isayama's Hometown, Oyama Dam and a Day Plan</em></h1>
    <div class="hero-jp">進撃の巨人　日田　聖地巡礼ガイド</div>
    <p class="hero-subtitle">The Levi statue, the child trio at the dam, a free museum and how to reach them</p>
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
  Attack on Titan in Hita
</div>
'''
def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''


import os as _os
_UP='/mnt/user-data/uploads/'
_SRC={'hita-station-2016':'7b36e83b-image.jpg','nordlingen-aerial-2012':'aad8f927-image.jpg','nordlingen-daniel-view-2025':'66f9baa5-image.jpg','nordlingen-aerial-2016':'8992d2c6-image.jpg','oyama-dam':'a2620ed0-image.jpg'}
_os.makedirs(R+f'/anime/{SLUG}/images',exist_ok=True)
for _n,_f in _SRC.items():
    _d=R+f'/anime/{SLUG}/images/{_n}'
    if not _os.path.exists(_d+'.jpg') and _os.path.exists(_UP+_f):
        _im=Image.open(_UP+_f).convert('RGB')
        if _im.width>1200: _im=_im.resize((1200,round(_im.height*1200/_im.width)),Image.LANCZOS)
        _im.save(_d+'.jpg',quality=84); _im.save(_d+'.webp',quality=80)
def _lic(u,t): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener">{t}</a>'
FIG={
 'a':('hita-station-2016','The two-storey dark grey building of JR Hita Station under a clear blue sky, with large white letters HITA on a wavy white base in front of the entrance, banners on poles at left and a taxi at right',
   'Photo: Soramimi, '+_lic('https://creativecommons.org/licenses/by-sa/4.0/','CC BY-SA 4.0')+', 31 December 2016, via '+_lic('https://commons.wikimedia.org/wiki/File:Hita_Station_20161231.jpg','Wikimedia Commons')+' (resized)',
   'JR Hita Station on 31 December 2016, titled &ldquo;Hita station building&rdquo; on Commons. It is a dark, low building with timber slats, and white letters spelling HITA stand in front of the entrance. The banners at left appear to celebrate a local festival (my reading; I cannot read all the text). This is from before the Levi statue was installed in 2021, and I cannot tell which side of the station it shows.',760),
 'b':('nordlingen-aerial-2016','An aerial view of the circular old town of Nordlingen, a dense mass of red roofs inside a ring of wall and trees, with a tall church tower near the centre and green and golden fields around it',
   'Photo: Wolkenkratzer, '+_lic('https://creativecommons.org/licenses/by-sa/4.0/','CC BY-SA 4.0')+', 10 July 2016, via Wikimedia Commons (resized)',
   'Nördlingen from the air in July 2016, titled &ldquo;Nördlingen, aerial photo (2016)&rdquo; on Commons. The old town is almost a perfect circle of red roofs, with the tall tower of the church in the middle and the wall and trees forming the ring. This is the view that fans compare with the walled city in the story.',760),
 'c':('nordlingen-aerial-2012','A vertical aerial photograph of Nordlingen showing a round old town packed with red roofs, ringed by green, with fields on the left and a railway line along the right edge',
   'Photo: Bayerische Vermessungsverwaltung (Bavarian Surveying Administration), '+_lic('https://creativecommons.org/licenses/by-sa/3.0/','CC BY-SA 3.0')+', 2012, via '+_lic('https://commons.wikimedia.org/wiki/File:N%C3%B6rdlingen_Altstadt_Aerial.jpg','Wikimedia Commons')+' (original size)',
   'A straight-down aerial image of the old town from 2012, supplied by the Bavarian surveying office (www.geodaten.bayern.de). Seen from directly above, the circle is even clearer. The railway line at the right edge runs just outside the old town. The file is small, so I show it at its original size.',837),
 'd':('nordlingen-daniel-view-2025','A view from a church tower over the red roofs of Nordlingen, with a street curving through the foreground, a long town wall and a gate tower in the middle distance and green countryside beyond',
   'Photo: Jakub Hałun, '+_lic('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+', 1 May 2025, via '+_lic('https://commons.wikimedia.org/wiki/File:View_from_the_Daniel_tower_of_St._George%27s_Church_in_N%C3%B6rdlingen,_20250501_1242_8359.jpg','Wikimedia Commons')+' (resized)',
   'The view from the Daniel tower of St. George&rsquo;s Church, as titled on Commons, on 1 May 2025. Red roofs fill the foreground, and in the distance a long stretch of town wall curves round the edge of the old town (my reading, with what looks like a gate tower in it). The tower is open to visitors, and this is the viewpoint most guides mention.',760),
 'e':('oyama-dam','A tall grey concrete dam wall under an overcast sky, with a narrow chute of white water pouring down the centre into a stone-lined channel, and stepped lawns and young trees on the slope at left',
   'Photo: &#27827;&#24029;&#19968;&#31561;&#20853; (Kasen Ittohei), '+_lic('https://creativecommons.org/licenses/by-sa/4.0/','CC BY-SA 4.0')+', 27 April 2014, via Wikimedia Commons (resized)',
   'Oyama Dam seen from below, described on Commons as the dam in Oita Prefecture managed by the Japan Water Agency (Commons gives the river as the Akaishi). The whole wall is a huge sheet of concrete, with a narrow stream of white water running down its centre into a stone-lined channel, and young trees and lawn steps on the slope beside it. This is the scale the child statues are placed against. The photo was taken in April 2014, six years before the statues were unveiled in 2020, so none are visible, and the park may look different now.',900),
}
def fig(k,hero=False):
    n,alt,credit,note,mw=FIG[k]; src=f'/anime/{SLUG}/images/{n}.jpg'; w,h=Image.open(R+src).size
    return f'''<figure style="margin:28px auto;max-width:{mw}px;">
  <picture><source srcset="/anime/{SLUG}/images/{n}.webp" type="image/webp"><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" style="width:100%;height:auto;border-radius:6px;display:block;"></picture>
  <figcaption style="font-size:14px;color:var(--enshu);margin-top:8px;">{credit}</figcaption>
  <p style="margin-top:10px;">{note}</p>
</figure>
'''

def ext(u,t): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener">{t}</a>'
toc=[('opening','Introduction'),('why','Why Hita?'),('station','Hita Station and the Levi Statue'),('dam','Oyama Dam: The Child Trio'),('museum','The Free Museum'),('more','Other Spots in Oyama'),('plan','A Practical Day Plan'),('eat','What to Eat'),('nordlingen','Beyond Japan: Nördlingen, Germany'),('respect','Visiting Well'),('faq','FAQ')]
OFF=ext('https://shingeki-hita.com/','the official project site')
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
      <p class="opening">Most anime pilgrimages are about where a story is set. This one is about where the storyteller grew up. <em>Attack on Titan</em> was drawn by Hajime Isayama, who comes from Oyama in Hita, a mountain city in Oita, Kyushu. The manga has sold over 120 million copies worldwide, according to a travel magazine, and the city has turned its pride into a trail of bronze statues, a free museum and a few cafes. As a licensed guide, I like it because it is a small, honest place: you are not visiting a set, you are visiting someone&rsquo;s hometown. This guide has no plot spoilers, and I mark every detail that sources disagree on.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Before You Go</strong></p>
      <ul>
        <li><strong>Two bases:</strong> Hita Station (Levi statue, city centre) and Oyama (dam statues and museum), about 20 to 30 minutes apart by road.</li>
        <li><strong>Buses are few:</strong> check the return time before you go out to Oyama.</li>
        <li><strong>Prices and hours:</strong> not stated on the official pages I could read. Check them locally.</li>
        <li><strong>Official source:</strong> {OFF} lists the spots, buses and the app.</li>
      </ul>
    </div>

    <h2 id="why">Why Hita?</h2>
    <p>Isayama is from Oyama-machi in Hita, and a Kyushu regional-bureau page says the hometown landscape, with its mountains all around, greatly shaped the manga&rsquo;s world of people living inside walls. In 2014 he became a tourism friendship ambassador for the city, according to Anime News Network. For the tenth anniversary of the manga&rsquo;s serialisation, local volunteers started the &ldquo;Attack on Titan in HITA&rdquo; project, and the first statues were paid for by crowdfunding.</p>
    <p>One caution. Some reports say the dam inspired the Wall, while another source says only that the surrounding countryside shaped the story. I treat the dam as a staged Wall, not a confirmed model.</p>

    <h2 id="station">Hita Station and the Levi Statue</h2>
    <p>The trail starts at JR Hita Station. In the South Plaza, at Motomachi 11-1, a life-size bronze of Captain Levi stands in front of the station. It was unveiled in March 2021 and paid for by fans through crowdfunding. Anime News Network gives its size as 1.52 m and 200 kg, which suits a character known for being short. It is the easiest stop on the whole trail and the busiest with fans.</p>
{fig('a')}
    <p>The official site says the Attack on Titan Cafe has moved. It is now at Chuo 1-1-16, on the ground floor, near the Chuo-dori bus stop, so older articles that mention the Patria Hita building are out of date. The tourist information centre at the station rents bicycles, and the official pages give prices from 700 yen for three hours.</p>

    <h2 id="dam">Oyama Dam: The Child Trio</h2>
    <p>The best-known spot is at the foot of Oyama Dam. Three bronze statues of the young Eren, Mikasa and Armin stand looking up at the dam wall, recreating the moment in the first chapter when they see the Colossal Titan. They were unveiled in 2020, and Isayama himself attended the ceremony. An augmented-reality app lets you see the Colossal Titan behind the dam through your phone.</p>
    {fig('e')}
    <p>Sources disagree on the dam&rsquo;s height: the Japan National Tourism Organization and a travel site say 94 m, Anime News Network says 72 m. In either case it is a very large wall, and standing under it is the point. Anime News Network also says that Isayama played by the water near the dam almost every day as a child.</p>
    <p><strong>Getting there.</strong> The official page gives two routes. By bus, take the Hita Bus Tsuetate line from the Hita Bus Terminal to the Nakagawara stop (about 30 minutes, 460 yen one way), then walk about 20 minutes. By taxi, it takes 20 to 30 minutes and costs roughly 3,000 to 4,500 yen. The page warns that the last bus from Nakagawara has no later return, so confirm the timetable. A rental e-bike from the Oku-Hita information centre is another option.</p>

    <h2 id="museum">The Free Museum</h2>
    <p>The Attack on Titan in HITA Museum is inside the roadside station Mizube-no-Sato Oyama (Nishioyama 4106, Oyama-machi). It opened in March 2021 and admission is free, according to Anime News Network and a Japanese travel site, which also says photography is allowed. Anime News Network describes the desk Isayama used at his debut, storyboards and unused images, plus an augmented-reality Female Titan. Signs are in Japanese, but an interview video has English subtitles.</p>
    <p>For hours, a JAL travel page lists 9:30 to 16:00 on weekdays and 9:30 to 17:00 on weekends and holidays, with irregular closing days, following the roadside station. That page is undated, so please check. By bus from Hita Station, the official site says to get off at Mizube-no-Sato Oyama-mae (about 30 minutes, 560 yen). It also mentions a shared ticket for two museums in Hita, without giving a price. A travel magazine reports an annex at the Sapporo Beer Kyushu Hita factory, but I could not confirm its details.</p>

    <h2 id="more">Other Spots in Oyama</h2>
    <ul>
      <li><strong>Oku-Hita Onsen Umehibiki:</strong> a hot-spring inn with a free gallery of reproduction manuscripts and a recreated workroom, and plum wine made locally, according to the Kyushu regional bureau (an older page).</li>
      <li><strong>Tagiharara Beautiful Forest Park:</strong> the official site lists it as a memorial-tree spot. Tour listings call it the &ldquo;Eren tree&rdquo;, but the official page does not use that name.</li>
      <li><strong>Mameda-machi:</strong> a historic white-walled district that the official site says was Isayama&rsquo;s route to high school.</li>
      <li><strong>Local shops:</strong> the official site lists a yakisoba restaurant, a cafe and others that display signed cards from the author. Visit as a customer and keep it quiet.</li>
    </ul>

    <h2 id="plan">A Practical Day Plan</h2>
    <p>This is my suggestion, not an official route. Arrive at Hita Station in the morning, see the Levi statue, then go to Oyama by taxi or bus. Visit the dam statues first, then the museum, and eat nearby. Return by a bus you have checked, or book the taxi to wait. Allow most of a day.</p>
    <p>An official page also mentions a shuttle taxi tour of the sites. A listing for it ran until 31 March 2026 and excluded 29 December to 3 January, so ask the Hita tourist information centre whether it is running this season. The official site also lists a stamp rally and rental bicycles, which I have not tried.</p>
    <p>To get to Hita, a special express from Hakata takes about 1 hour 15 minutes, and a highway bus from Fukuoka Airport about 1 hour, according to the Japan National Tourism Organization.</p>

    <h2 id="eat">What to Eat</h2>
    <p>A TV Tokyo programme from March 2025 featured two themed dishes: a udon shop&rsquo;s cheese-and-butter dish with three cheese &ldquo;titans&rdquo;, and a pasta shop near the station with a pizza-dough &ldquo;wall&rdquo;. Menus change, so treat these as ideas. The cafe also sells gelato, and Hita is known for its yakisoba.</p>

    <h2 id="nordlingen">Beyond Japan: Nördlingen, Germany</h2>
    <p>Fans also point to a town in Bavaria. Nördlingen&rsquo;s old town is a ring of red roofs closed in by a complete medieval wall, and it looks remarkably like the walled city of the story. Please treat it as a fan pilgrimage rather than an official one. A German outlet notes that Isayama has never confirmed it, and a Japanese travel magazine says the model has not been officially announced. The Bavarian tourist board&rsquo;s site, on the other hand, says he used the town as a model for Shiganshina. I treat it as a look-alike you can visit, not an official set.</p>
{fig('b')}{fig('c')}
    <p>Nördlingen lies inside the Ries crater, which formed about 15 million years ago, according to a Japanese travel site and a travel magazine. The same magazine says it is one of only three places in Germany with intact town walls, though I found that in one source only. A German games site says the whole circuit can be walked along the wall&rsquo;s walkway.</p>
    <p>The town&rsquo;s tourism head told a German streaming site that anime fans visit the same places as everyone else: the wall, the Daniel tower of St. George&rsquo;s Church and the half-timbered houses. He thinks these were probably the models for the author, which is his guess and not a confirmed fact. He also said that the tower keeper&rsquo;s room has a special guestbook where Attack on Titan fans leave small drawings and messages.</p>
{fig('d')}
    <p><strong>Getting there.</strong> I have not checked train times or ticket prices for this trip, so use a German rail timetable and the town&rsquo;s tourist office. It is a side trip for a Europe holiday, not part of the Hita day plan.</p>

    <h2 id="respect">Visiting Well</h2>
    <ul>
      <li>Oyama is a residential area. Keep voices low and do not block roads or driveways.</li>
      <li>Take photos of the statues and sites, and do not photograph people who are not part of your group.</li>
      <li>Parking, hours and buses can change. Use {OFF} for the latest notices.</li>
      <li><em>Attack on Titan</em> is &copy; Hajime Isayama / Kodansha. This is an unofficial fan guide.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a Kyushu trip?</strong><br>Fukuoka is the easiest base for Hita.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DFukuoka%252C%2BFukuoka%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_hita_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Fukuoka</a>
      <a href="https://www.viator.com/search/Fukuoka?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_hita_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Fukuoka Tours</a>
    </div>

    <h2 id="faq">Frequently Asked Questions</h2>
    <div class="faq-stack">
{''.join(f"""    <details class="faq-item">
      <summary>{esc(q)}</summary>
      <div class="faq-answer">{esc(a)}</div>
    </details>
""" for q,a in FAQ)}    </div>
    <p style="font-size:15px;">Sources checked on 30 December 2026: {ext('https://shingeki-hita.com/','Attack on Titan in HITA (official)')}, {ext('https://www.japan.travel/en/japans-local-treasures/attack-on-titan-sites-in-hita-city-ita/','Japan National Tourism Organization')}, {ext('https://cdn02.animenewsnetwork.com/feature/2023-04-14/the-real-wall-maria-surveying-hajime-isayama-hometown-for-the-attack-on-hita-tourism-project/.196671','Anime News Network (2023)')}, {ext('https://www.qsr.mlit.go.jp/suishin/story2019/english/07_4.html','Kyushu Regional Development Bureau')}, {ext('https://ontrip.jal.co.jp/kyushu/17621644','JAL')}, {ext('https://www.arukikata.co.jp/tokuhain/259788/','Arukikata (2024)')}, {ext('https://www.tv-tokyo.co.jp/adomachi/backnumber/20250308/145768.html','TV Tokyo')}; for Nördlingen: {ext('https://www.joyn.de/bts/serien/attack-on-titan/kulisse-in-deutschland-wie-fans-noerdlingen-entdecken-koennen-4101','Joyn')}, {ext('https://bavaria.travel/stories/noerdlingen/','Bavaria Tourism')}, {ext('https://www.gamepro.de/artikel/attack-on-titan-inspiration-deutsche-stadt,3428389.html','GamePro')}, {ext('https://skyticket.jp/guide/467627/','skyticket')}, {ext('https://www.outlooktraveller.com/experiences/heritage/this-german-village-is-the-inspiration-behind-a-top-rated-anime','Outlook Traveller')}, {ext('https://jw-webmagazine.com/?p=248794','JW Web Magazine')}.</p>
    <div class="closing-block">
      <span class="torii">⛩️</span>
      <p>A pilgrimage to a hometown is quieter than one to a battlefield, and I think it is the better trip.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/anime/golden-kamuy/','SACRED JAPAN ／ GUIDE','🎬 Golden Kamuy Pilgrimage','Hokkaido places and Ainu culture behind another hit manga.')}{card('/anime/suzume/','SACRED JAPAN ／ GUIDE','🎬 Suzume Locations','A road-movie route from Kyushu to Tohoku.')}{card('/guides/dazaifu-tenmangu/','SACRED JAPAN ／ GUIDE','⛩ Dazaifu Tenmangu','A Fukuoka shrine that pairs well with a Kyushu trip.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','shingeki-hita')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Attack on Titan in Hita:','Isayama\'s Hometown,','Oyama Dam and a Day Plan']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'進撃の巨人　日田　聖地巡礼ガイド',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
