import json, os, html, re
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='akane-banashi'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Akane-banashi Guide: Where to Watch, the Rakugo Behind the Story and Season 2 in January 2027'
DESC="A licensed guide to the rakugo anime Akane-banashi: where to watch from overseas, what zenza, futatsume and shin'uchi mean, which details match real rakugo, the real theaters behind the story and the season 2 start."
DATE='2027-01-02'
def esc(s): return html.escape(s,quote=True)
def ext(u,t,ev): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{ev}\')">{t}</a>'
def link(u,t,ev): return f'<a class="inline-link" href="{u}" onclick="trackEvent(\'click\',\'internal\',\'{ev}\')">{t}</a>'

WIKI='https://en.wikipedia.org/wiki/Akane-banashi'
ANNPR='https://www.animenewsnetwork.com/press-release/2026-03-27/akane-banashi-tv-anime-announced-global-streaming-details-for-upcoming-april-4-2026-premiere/.235801'
ANNDUB='https://www.animenewsnetwork.com/cms/.236637'
ANNS2='https://www.animenewsnetwork.com/news/2026-11-23/akane-banashi-season-2-announces-january-9-debut/.244109'
ORI='https://www.oricon.co.jp/news/2462681/full/'
ORIP='https://www.oricon.co.jp/anime/1410/'
NFX='https://www.netflix.com/title/82701514'
CBK='https://comicbook.com/anime/news/shonen-jumps-coolest-new-anime-shares-best-look-at-season-2-return-yet-watch/'
WON='https://www.whats-on-netflix.com/news/anime/akane-banashi-season-2-netflix-release-date/'
PX='https://pixeltwelve.com/anime/akane-banashi'
GEN='https://gendai.media/articles/-/92926'
FUN='https://www.fun-japan.jp/en/articles/14631'
VEG='https://vegcale.com/2026/05/26/akane-banashi-anime-2026-guide/'
DEN='https://dengekionline.com/article/202606/78999'
VIZB='https://viz.com/blog/posts/all-eyes-are-on-akane'
KOU='https://koubo.jp/article/72505'
AKW='https://akane-banashi.fandom.com/wiki/Introduction_to_Rakugo'
EXC='https://www.excite.co.jp/news/article/BestTimes_9207/'
NKG='https://www.nikkan-gendai.com/articles/view/geino/299403'
ANIM='https://animenew.com.br/en/akane-banashi-second-season-january-2027/'

FAQ=[
("Where can I watch Akane-banashi outside Japan?","Season 1 is on Netflix worldwide, with English dub and subtitles, according to Anime News Network. The same report says full episodes stream free on the official Akane-banashi Global YouTube channel in North and Latin America, and regional services carry it in Germany, France, Spain, Italy and parts of Asia. The catalog differs by country, so check the service in your own region."),
("Is season 2 on Netflix worldwide on the same day as Japan?","Reports differ. Anime News Network says season 2 begins on TV Asahi on 9 January 2027 and streams on Netflix and ABEMA in Japan from 10 January at midnight JST. Comicbook says the worldwide Netflix debut is also 10 January, but What's on Netflix says the Netflix date had not been confirmed, and Pixel Twelve says a US date was unannounced. Check your own Netflix."),
("Do I need to know rakugo to enjoy the anime?","No, because the story explains its own world. But a little background makes the show richer, and our rakugo guide covers the ranks, the stories and the theaters in a few minutes."),
("Are the ranks in the series real?","The three ranks, zenza, futatsume and shin'uchi, are real rakugo ranks in Tokyo. Some wording is the manga's own, and a 2022 analysis in Gendai Business said the manga's word for the shin'uchi promotion looks like the manga's own. Our ranks section sorts the two."),
("Can I see real rakugo after watching?","Yes. Tokyo has four regular yose theaters, and Katsura Sunshine gives shows in English in Asakusa. See our rakugo guide for addresses, prices and etiquette."),
]
head=T[:T.index('<body')]
a=head.index('<title>')+7; old_title=head[a:head.index('</title>')]
head=head.replace(old_title,esc(TITLE)+' | Sacred Japan')
m=re.search(r'<meta name="description" content="([^"]*)"',head); head=head.replace(m.group(1),esc(DESC))
for p in ('og:title','twitter:title'):
    for m in re.finditer(r'(?:property|name)="%s" content="([^"]*)"'%p,head):
        head=head.replace(m.group(0),m.group(0).replace(m.group(1),esc(TITLE)))
head=head.replace('anime/golden-kamuy/',f'anime/{SLUG}/').replace('og-anime-golden-kamuy.jpg',f'og-anime-{SLUG}.jpg')
head=head.replace('"datePublished": "2026-11-13"',f'"datePublished": "{DATE}"')
head=re.sub(r'"dateModified": "[0-9-]+"',f'"dateModified": "{DATE}"',head)
head=re.sub(r'"headline": "[^"]*"','"headline": '+json.dumps(TITLE),head)
head=head.replace('"name": "Golden Kamuy"','"name": "Akane-banashi"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]

hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">噺</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメ</div>
    <h1>Akane-banashi: The <em>Rakugo</em> Anime Guide</h1>
    <div class="hero-jp">あかね噺　落語の世界</div>
    <p class="hero-subtitle">Where to watch, what the ranks mean and the real theaters behind the story</p>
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
  Akane-banashi
</div>
'''
def _lk(t,u): return f'<a class="inline-link" href="{u}" target="_blank" rel="noopener">{t}</a>'
def fgA(k,alt,note,credit):
    return (f'<figure style="margin:28px auto;max-width:760px;">\n  <picture><source srcset="/anime/{SLUG}/images/{k}.webp" type="image/webp"><img src="/anime/{SLUG}/images/{k}.jpg" alt="{esc(alt)}" width="1200" loading="lazy" style="width:100%;height:auto;border-radius:6px;display:block;"></picture>\n'
            f'  <figcaption style="font-size:14px;color:var(--enshu);margin-top:8px;">{credit}</figcaption>\n  <p style="margin-top:10px;">{note}</p>\n</figure>')
F_ASA=fgA('asakusa-engei-hall','Colorful theater front at dusk with tall flags on bamboo poles, red panels with large white crests, glowing square lanterns and red paper lanterns under the eaves and two people in kimono and coat walking past',
 'Asakusa Engei Hall on 19 May 2012, the theater FUN! JAPAN links to the series through the rakugo supervisor. The lanterns, flags and lineup board are typical of a Tokyo yose, and this photo is from 2012, so details differ today.',
 'Photo: Kakidai, '+_lk('CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0/')+', 19 May 2012, via '+_lk('Wikimedia Commons','https://commons.wikimedia.org/w/index.php?search=Asakusa+Engei+Hall&title=Special:MediaSearch&type=image')+' (resized)')
F_SUE=fgA('suehirotei-front-2017','Front of a wooden-fronted theater with a row of white crest lanterns above a red railing, rows of black-lettered wooden name boards, tall name banners at both ends and a fee and hours board beside the ticket window',
 'Shinjuku Suehirotei on 10 June 2017, the yose that one fan guide says inspired the series&rsquo; Yaeitei. That match is a fan reading, not confirmed, but the wooden name boards and lanterns are what a real Tokyo yose looks like.',
 'Photo: Nori Norisa (Norisa1), '+_lk('CC BY 2.0','https://creativecommons.org/licenses/by/2.0/')+', 10 June 2017, originally on Flickr, via '+_lk('Wikimedia Commons','https://commons.wikimedia.org/w/index.php?search=Shinjuku+Suehirotei+2017&title=Special:MediaSearch&type=image')+' (resized)')

def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''
toc=[('opening','Introduction'),('facts','Quick Facts'),('watch','Where to Watch'),('ranks','The Ranks: Series and Real Life'),('stories','The Stories in Season 1'),('theaters','The Theaters Behind the Story'),('season2','Season 2: The Apprentice Training Arc'),('visit','Visit the Real Thing'),('official-links','Official Links'),('faq','Frequently Asked Questions')]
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
      <p class="opening"><em>Akane-banashi</em> is an anime about a high-school girl who wants to become a rakugo master, and rakugo is Japan&rsquo;s comic storytelling, told by one person on a cushion with a fan and a hand towel. It is not a pilgrimage story tied to one town. The places that matter are the real <em>yose</em> theaters of Tokyo, and the best way to enjoy the series is to know a little about the art behind it.</p>
      <p>That is why I split this into two guides. Start with {link('/culture/rakugo/','our rakugo guide','akane_to_rakugo_opening')} to learn the ranks, the stories and the theaters, then come back here for where to watch, and which parts of the series are real. I have not watched the anime myself, so I keep to what the premise, the cast and the sources say, and I label the rest.</p>
    </section>

    <h2 id="facts">Quick Facts</h2>
    <div class="key-callout">
      <p><strong>💡 At a glance</strong></p>
      <ul>
        <li><strong>Premise:</strong> Akane Osaki, a high-school girl, wants to reach the top rank, <em>shin&rsquo;uchi</em>, in the Arakawa school. Her father was expelled during his promotion test six years earlier, and she has been secretly trained by his former master, according to Wikipedia.</li>
        <li><strong>Manga:</strong> Yūki Suenaga (story) and Takamasa Moue (art), in Weekly Shōnen Jump since 14 February 2022. Wikipedia lists 25 volumes as of December 2026 and says it placed second at the 16th Manga Taishō.</li>
        <li><strong>Anime season 1:</strong> studio Zexcs, directed by Ayumu Watanabe, 12 episodes, aired 4 April to 20 June 2026.</li>
        <li><strong>Rakugo supervision:</strong> Kikuhiko Hayashiya, a real performer, says Wikipedia. Koubo reports that the voice cast trained in rakugo for about a year.</li>
        <li><strong>Season 2:</strong> starts in Japan on 9 January 2027 at 11:30 p.m. on TV Asahi, subtitled the &ldquo;Apprentice Training Arc&rdquo; (<em>Zenza Shugyō-hen</em>).</li>
      </ul>
    </div>

    <h2 id="watch">Where to Watch</h2>
    <p>Anime News Network&rsquo;s report on the official announcement gives the global plan for season 1: {ext(NFX,'Netflix','anime_akane_to_netflix')} worldwide, with English dub and subtitles, and free full episodes on the official Akane-banashi Global YouTube channel in North and Latin America. Regional services carry it elsewhere: aniverse in Germany, Austria and Switzerland, ADN in France and neighboring countries, Anime Box in Spain, Anime Generation in Italy and Ani-One on YouTube in Asia-Pacific (not Korea or China).</p>
    <p>Netflix&rsquo;s own page, as I saw it, lists audio in German, English, Spanish (Latin America), French and Japanese, and subtitles in English, Spanish, French, Japanese and Traditional Chinese. What you see depends on your country.</p>
    <p><strong>Season 2 overseas.</strong> In Japan, Anime News Network says the new season streams on Netflix and ABEMA from 10 January at midnight. For the rest of the world the reports differ: Comicbook says Netflix starts worldwide on 10 January, What&rsquo;s on Netflix says the date had not been confirmed, and Pixel Twelve says a US date was unannounced. I would watch Netflix and the official Global YouTube channel.</p>

    <h2 id="ranks">The Ranks: Series and Real Life</h2>
    <p>In the series, the Arakawa school has three ranks. Wikipedia lists <em>zenza</em> as the starting rank, <em>futatsume</em> as the second and <em>shin&rsquo;uchi</em> as the highest. Those are the real ranks of Tokyo rakugo, and the rest of the story is a fiction built on them. {link('/culture/rakugo/#ranks','Our rakugo guide','akane_to_rakugo_ranks')} explains what each rank does in a real yose.</p>
    <ul>
      <li><strong>The promotion test:</strong> a 2022 Gendai Business analysis, written after the first chapters, says the manga calls it a shin&rsquo;uchi <em>shōdan</em> test, while the usual real-world word for the step is <em>shōshin</em> (promotion), so the wording looks like the manga&rsquo;s own. In real Tokyo, a study of rakugo naming says the association&rsquo;s executives decide when a futatsume is promoted.</li>
      <li><strong>Where the exam idea comes from:</strong> Wikipedia says the Arakawa school is clearly modeled on the real Tatekawa school. A Tatekawa performer writes that his school sets fixed standards, 50 classic stories for futatsume and 100 for shin&rsquo;uchi, and that it left the Rakugo Association over a dispute about promotion standards.</li>
      <li><strong>A woman at the top:</strong> in real life, Nikkan Gendai says two of the four new shin&rsquo;uchi of spring 2022 in Tokyo were women. So the premise is a challenge, not a fantasy.</li>
    </ul>

    <h2 id="stories">The Stories in Season 1</h2>
    <p>The series performs real classics. Wikipedia&rsquo;s episode list names &ldquo;Scared of Manju&rdquo; in episode 2 (<em>Manju Kowai</em>) and &ldquo;Jugemu&rdquo; in episodes 6 and 10. I am not going to retell scenes, because I have not seen them, but I can tell you what the real stories are.</p>
    <ul>
      <li><strong>Jugemu (<span class="jp">寿限無</span>):</strong> a father gives his baby every auspicious name the priest suggests, so the name is comically long. Wikipedia says it is often used in training for rakugo performers, which is why a long tongue-twister suits a contest. VIZ&rsquo;s blog describes it as a story famous for its long, repetitive tongue twister.</li>
      <li><strong>Manju Kowai (<span class="jp">饅頭こわい</span>):</strong> in Wikipedia&rsquo;s summary, a group of boys try to scare off a boaster. The punchline turns on a cup of hot tea, according to the fan wiki. The anime&rsquo;s ending theme is called &ldquo;Akane on My Mind: Manjū Kowai.&rdquo;</li>
    </ul>

    <h2 id="theaters">The Theaters Behind the Story</h2>
    <p>Wikipedia says the theaters in the series are based on real venues. One Japanese fan guide (Vegcale) says the yose where Akane&rsquo;s apprentice years take place, <em>Yaeitei</em>, is modeled on Shinjuku Suehirotei. That is a single fan source, so I treat it as a reading, not a fact. The real connections are easier to verify:</p>
    <ul>
      <li><strong>Asakusa Engei Hall:</strong> FUN! JAPAN says the rakugo supervisor Hayashiya Kikuhiko often performs there and that the hall holds events with the production staff.</li>
      <li><strong>Shinjuku Suehirotei:</strong> Dengeki Online announced in June 2026 a late-night show there on 9 August with the lead voice actor Anna Nagase and Kikuhiko Hayashiya. I have not confirmed that it took place.</li>
    </ul>
    {F_ASA}
    {F_SUE}
    <p>Both are in our rakugo guide&rsquo;s {link('/culture/rakugo/#yose','list of Tokyo&rsquo;s yose','akane_to_rakugo_yose')}, with hours and tickets.</p>

    <h2 id="season2">Season 2: The Apprentice Training Arc</h2>
    <p>Oricon says season 2 covers the arc in which Akane, having finished high school, is formally accepted as a disciple of Shiguma Arakawa and starts her path as a rakugo performer under the name Arakawa Akane. Six new cast members joined, including Yoshitada Ōtsuka, Ryōtarō Okiayu and Tomokazu Seki. Season 1 ended with the Karaku Cup arc, says AnimeNew.</p>

    <h2 id="visit">Visit the Real Thing</h2>
    <div class="key-callout">
      <p><strong>🎤 See rakugo after the anime</strong></p>
      <ul>
        <li>Walk in to one of Tokyo&rsquo;s four regular yose and stay as long as you like.</li>
        <li>For English, see Katsura Sunshine&rsquo;s shows in Asakusa.</li>
        <li>Read the ticket rules first: {link('/culture/rakugo/#tickets','prices and manners','akane_to_rakugo_tickets')}.</li>
      </ul>
    </div>

    <h2 id="official-links">Official Links</h2>
    <p>These are the official or near-official pages I checked.</p>
    <ul>
      <li>{ext(NFX,'Netflix: Akane-banashi','anime_akane_ol_netflix')} (season 1; audio and subtitles by region).</li>
      <li>{ext(ANNPR,'Anime News Network: the global streaming announcement (press release)','anime_akane_ol_annpr')} (English, March 2026).</li>
      <li>{ext(ANNS2,'Anime News Network: season 2 debut','anime_akane_ol_anns2')} (English, November 2026).</li>
      <li>{ext(ORIP,'Oricon: season 2 information page','anime_akane_ol_oricon')} (Japanese).</li>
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
      <p>A fan and a hand towel can hold a whole world. The real one is a short walk from a station in Tokyo.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/culture/rakugo/','SACRED JAPAN ／ GUIDE','🎤 Rakugo Guide','Ranks, stories, the yose theaters and English shows.')}{card('/culture/manga-anime-history/','SACRED JAPAN ／ GUIDE','📖 Manga &amp; Anime History','Where Japan&rsquo;s picture-story tradition began.')}{card('/culture/kabuki/','SACRED JAPAN ／ GUIDE','🎭 Kabuki Guide','Another Edo stage art, with painted faces.')}
      </div>
    </section>
    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {ext(WIKI,'Wikipedia','anime_akane_src_wiki')}; {ext(ANNPR,'Anime News Network','anime_akane_src_ann')}; {ext(ANNDUB,'ANN: Netflix dub','anime_akane_src_anndub')}; {ext(ANNS2,'ANN: season 2','anime_akane_src_anns2')}; {ext(ORI,'Oricon (Japanese)','anime_akane_src_oricon')}; {ext(CBK,'Comicbook','anime_akane_src_comicbook')}; {ext(WON,'What&rsquo;s on Netflix','anime_akane_src_won')}; {ext(PX,'Pixel Twelve','anime_akane_src_px')}; {ext(ANIM,'AnimeNew','anime_akane_src_animenew')}; {ext(GEN,'Gendai Business (Japanese)','anime_akane_src_gendai')}; {ext(NKG,'Nikkan Gendai (Japanese)','anime_akane_src_nikkan')}; {ext(EXC,'Excite News (Japanese)','anime_akane_src_excite')}; {ext(FUN,'FUN! JAPAN','anime_akane_src_fun')}; {ext(VEG,'Vegcale (Japanese)','anime_akane_src_vegcale')}; {ext(DEN,'Dengeki Online (Japanese)','anime_akane_src_dengeki')}; {ext(VIZB,'VIZ blog','anime_akane_src_viz')}; {ext(KOU,'Koubo (Japanese)','anime_akane_src_koubo')}; {ext(AKW,'Akane-banashi fan wiki','anime_akane_src_fandom')}. Streaming and schedule details were read in late December 2026 and early January 2027 and can change.</p>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','akane_banashi')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\n'+main+tail)
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Akane-banashi Guide:','Rakugo Ranks, Real Yose','and Where to Watch']):
    assert d.textlength(t,font=f)<1090
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'あかね噺　落語アニメガイド',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
# hub card image is made from an article photo (images/anime-hub/akane-banashi.webp); do not overwrite here
print('built')
