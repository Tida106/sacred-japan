import json, os, html, csv, io
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/sacred-japan'
T=open(R+'/anime/golden-kamuy/index.html',encoding='utf-8').read()
SLUG='yomi-no-tsugai'
URL=f'https://sacred-japan.net/anime/{SLUG}/'
TITLE='Daemons of the Shadow Realm: The Japanese Myths Behind the Daemons'
DESC="A licensed guide explains the Japanese myths and folklore behind the names in Daemons of the Shadow Realm (Yomi no Tsugai): komainu, Oshirasama, Namahage, Magatsuhi and more, with places to visit."
DATE='2026-12-14'
def esc(s): return html.escape(s,quote=True)
FAQ=[
("What does Yomi no Tsugai mean?","Yomi is the land of the dead in Japanese myth, and tsugai means a pair, especially a mated pair. The English title is Daemons of the Shadow Realm."),
("Do the daemons come from real Japanese folklore?","Some share their names with gods, creatures of folklore or folk customs, such as Oshirasama, Tenaga-Ashinaga and Magatsuhi. Others come from idioms or are the author's own designs. The characters in the series are fiction and differ from the traditions."),
("Are Left and Right komainu?","They begin as a pair of stone statues guarding the village entrance, and they are widely described as komainu. Their open and closed mouth idea also recalls the a-un pairs at Japanese shrines and temples."),
("Where can I see the folklore behind the series?","Tono in Iwate is a good place for Oshirasama and zashiki-warashi, and the Namahage Museum in Oga, Akita, introduces the Namahage. These are not official locations of the series."),
("Does this guide contain spoilers?","It mentions the daemons' names, their masters and the basic premise, but it avoids plot twists and the fates of characters."),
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
head=head.replace('"name": "Golden Kamuy"','"name": "Daemons of the Shadow Realm"')
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
done=False
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',head,re.S):
    if '"FAQPage"' in m.group(1):
        head=head[:m.start(1)]+'\n'+json.dumps(ld,indent=2,ensure_ascii=False)+'\n'+head[m.end(1):]; done=True; break
assert done
nav=T[T.index('<body'):T.index('<!-- ── HERO')]
hero='''<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-bg-kanji">黄泉</div>
  <div class="hero-content">
    <div class="hero-label">SACRED JAPAN ANIME ／ アニメと神話</div>
    <h1>Daemons of the Shadow Realm: The <em>Japanese Myths</em> Behind the Daemons</h1>
    <div class="hero-jp">黄泉のツガイ　神話と昔話の元ネタ</div>
    <p class="hero-subtitle">Guardian statues, a horse god from Tono, the Namahage of Oga and a kami born from the land of the dead</p>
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
  Daemons of the Shadow Realm
</div>
'''
FIG={ # key: src, w,h alt, caption html, maxw
 'komainu':('/images/sacred-animals-komainu.jpg','A stone komainu guardian at Tabata Hachiman Shrine in Tokyo',
   'A komainu at Tabata Hachiman Shrine, Tokyo. Photo: Asanagi, public domain, via Wikimedia Commons.',
   'This is the kind of stone guardian to keep in mind when you meet Left and Right. It is not their model, as far as I know, but you will find pairs like it at shrines all over Japan.',520),
 'izanagi':('/culture/japanese-mythology/images/sukenobu-izanagi-izanami.jpg','Ukiyo-e print of the god Izanagi and goddess Izanami',
   'Izanagi and Izanami by Nishikawa Sukenobu, The Metropolitan Museum of Art, public domain, via Wikimedia Commons.',
   'The couple at the start of the story of Yomi, the first great pair in Japanese myth.',520),
 'fox':('/images/sacred-animals-inari-fox.jpg','Stone fox messenger with a key in its mouth at Fushimi Inari Taisha',
   'Photo: Tomi M&auml;kitalo, <a class="inline-link" href="https://commons.wikimedia.org/wiki/File:Kitsune_holding_a_Key_at_Fushimi-Inari_Taisha.jpg" target="_blank" rel="noopener">CC BY-SA 3.0</a>, via Wikimedia Commons.',
   'A fox at Fushimi Inari Taisha. Inari foxes are shrine messengers, which is a different thing from the shape-shifting fox of folk tales.',420),
 'namahage':('/anime/yomi-no-tsugai/images/namahage-statue-2007.jpg','Two giant statues of Namahage, one with a red mask and a mop-like tool and one with a blue mask, a knife and a wooden bucket, standing on a lawn',
   'Photo: Aomorikuma, <a class="inline-link" href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, 3 November 2007, via Wikimedia Commons (resized).',
   'Giant Namahage statues on the Oga Peninsula, Akita, as the Commons description says, photographed in 2007. The red and blue masks and the straw coats are the look that people know. The bucket carries the words Oga Peninsula Namahage. This is a statue, not the winter visit itself.',420),
}
def fig(k,hero=False):
    src,alt,credit,note,mw=FIG[k]
    w,h=Image.open(R+src).size
    webp=src.rsplit('.',1)[0]+'.webp'
    s=f'<source srcset="{webp}" type="image/webp">' if os.path.exists(R+webp) else ''
    st='width:100%;height:auto;' if not hero else 'width:100%;height:auto;max-height:420px;object-fit:cover;'
    ld_='eager' if hero else 'lazy'
    box='margin:0 0 48px;' if hero else f'margin:28px auto;max-width:{mw}px;'
    return f'''<figure style="{box}">
  <picture>{s}<img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{ld_}" style="{st}border-radius:6px;display:block;"></picture>
  <figcaption style="font-size:14px;color:var(--enshu);margin-top:8px;">{credit}</figcaption>
  <p style="margin-top:10px;">{note}</p>
</figure>
'''
TD='padding:10px 12px;border:1px solid #d9c9cd;vertical-align:top;'
TH='padding:10px 12px;border:1px solid #d9c9cd;background:#f6e3e8;text-align:left;'
def more(a,t): return f' <a class="inline-link" href="#{a}">{t}</a>'
GLOSS=[
('Gods and guardians',[
 ('Left and Right','左右様 (Sayu-sama)','Sayu is simply "left and right". They start as stone guardians like the komainu at a shrine gate.'+more('guardians','More on komainu')),
 ('Oshirasama','オシラサマ','A household god of northern Japan, born from the sad tale of a girl and her horse.'+more('oshira','Read the legend')),
 ('Magatsuhi','マガツヒ','Kami of misfortune in the Kojiki, born when Izanagi washed off the dirt of the underworld.'+more('magatsuhi','Read the myth')),
 ('Mountain God (Yamanokami)','ヤマノカミ, "god of the mountain"','In farming villages the mountain god was often said to come down in spring to watch over the rice fields, then go back up in autumn.'),
 ('Zashiki-warashi','ザシキワラシ, "child of the tatami room"','A child spirit of northern Japan. A house it lives in prospers, and one it leaves declines.'),
 ('Fujin and Raijin','風神雷神, "wind god, thunder god"','The pair with a bag of winds and a ring of drums. You can meet them at the Kaminarimon gate of <a class="inline-link" href="/guides/sensoji/">Senso-ji</a> in Tokyo.'),
 ('Gozu and Mezu','牛頭馬頭, "ox-head, horse-head"','Jailers of the Buddhist hells, one with the head of an ox and one with the head of a horse.'),
]),
('Folk tales and creatures',[
 ('Namomihagi','なもみはぎ','The idea behind the Namahage: visitors who peel away laziness at New Year.'+more('namahage','Meet the Namahage')),
 ('Tenaga-Ashinaga','手長足長, "long arms, long legs"','A pair who combine one reach with the other.'+more('yokai','Read the legend')),
 ('Kori Henge','狐狸変化, "shape-shifting fox and tanuki"','Folk tales make the fox and the tanuki Japan\'s great tricksters. A saying gives the fox seven disguises and the tanuki eight.'),
 ('Monster Parade (Hyakki Yagyo)','百鬼夜行, "night parade of a hundred demons"','Medieval tales warn of demons marching through the streets of Kyoto at night. Picture scrolls made the parade famous.'),
]),
('Fables, sayings and ideas',[
 ('Tortoise and Hare (Usagi to Kame)','兎と亀, "the rabbit and the turtle"','This one is Aesop\'s fable of the hare and the tortoise, not a Japanese tale. Japanese children know it well from a song.'),
 ('Zenko Koro','前虎後狼, "tiger in front, wolf behind"','A saying of Chinese origin: you chase the tiger from the front gate, and a wolf comes in at the back. It means one trouble after another.'),
 ('Kin\'u Gyokuto','金烏玉兎, "golden crow, jade rabbit"','Old poetic names for the sun and the moon, from the Chinese idea of a crow living in the sun and a rabbit in the moon.'),
 ("Yin and Yang (In'yo)",'陰陽, "yin and yang"','The Chinese idea of dark and light as two halves of one whole. In Japan it grew into Onmyodo, the art of court diviners such as <a class="inline-link" href="/shrines/seimei-shrine/">Abe no Seimei</a>.'),
 ('Blacklist (Enma-cho)','閻魔帳, "King Enma\'s ledger"','Enma, judge of the dead, records each life in a book. In everyday Japanese the word can also mean a teacher\'s notebook of marks.'),
 ('Kairo Doketsu','偕老同穴, "grow old together, share one grave"','A wish for a lasting marriage taken from an ancient Chinese poetry classic. It is also the Japanese name of a glass sponge in which a pair of shrimp live.'),
]),
]
table=''
MASTERS={'Left and Right': 'Yuru, the hero', 'Oshirasama': "an elderly farm woman near Yuru's village", 'Magatsuhi': 'Ivan Yosano', 'Mountain God (Yamanokami)': 'Akio Kuroya, one of the Kuroya siblings, who serve the Kagemori family', 'Zashiki-warashi': 'Kyoka', 'Fujin and Raijin': 'Hayato Shingo', 'Gozu and Mezu': 'not named; they join the attack on the Kagemori house', 'Namomihagi': 'Natsuki Kuroya, one of the Kuroya siblings, who serve the Kagemori family', 'Tenaga-Ashinaga': 'Ken Tadera', 'Kori Henge': 'Makoto Tachikawa', 'Monster Parade (Hyakki Yagyo)': 'Gonzo Kagemori, head of the Kagemori family', 'Tortoise and Hare (Usagi to Kame)': 'Haruo Kuroya, one of the Kuroya siblings, who serve the Kagemori family', 'Zenko Koro': 'Hana Danno, who travels with Yuru', "Kin'u Gyokuto": 'Asuma Kagemori', "Yin and Yang (In'yo)": "Asa, Yuru's twin sister", 'Blacklist (Enma-cho)': 'Fuyuki Kuroya, one of the Kuroya siblings, who serve the Kagemori family', 'Kairo Doketsu': 'Sakurazawa'}
for g,items in GLOSS:
    table+=f'    <h3>{g}</h3>\n    <ul>\n'+''.join(f'      <li style="margin-bottom:14px;"><strong>{n}</strong> <span lang="ja">{j}</span><br><strong style="color:var(--beni);">Master: {MASTERS[n]}</strong><br>{t}</li>\n' for n,j,t in items)+'    </ul>\n'
def card(href,label,title,desc):
    return f'''        <a class="related-card" href="{href}">
          <div class="related-card-label">{label}</div>
          <div class="related-card-title">{title}</div>
          <div class="related-card-desc">{desc}</div>
        </a>
'''
toc=[('opening','Introduction'),('tsugai','What "Tsugai" Means'),('yomi','Yomi: The Land in the Title'),('list','The Daemons and Their Names'),('guardians','Left and Right'),('oshira','Oshirasama and Tono'),('namahage','Namomihagi and the Namahage'),('magatsuhi','Magatsuhi'),('yokai','Tenaga-Ashinaga and Other Folklore Creatures'),('visit','Places to Visit'),('faq','FAQ')]
main=f'''<!-- ── MAIN ── -->
<main>
{fig('komainu',True)}
  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
{''.join(f'      <li><a href="#{i}">{t}</a></li>'+chr(10) for i,t in toc)}    </ol>
  </aside>
  <article>
    <section id="opening">
      <p class="opening">In <em>Daemons of the Shadow Realm</em> (<em>Yomi no Tsugai</em>), a village boy wakes the two stone guardians at the village entrance, and they stand up to fight for him. As a guide, that is where I lean forward, because many names in Hiromu Arakawa's story come straight from things you can still meet in Japan. The manga has run in Monthly Shonen Gangan since December 2021, and the anime by Bones Film began in April 2026.</p>
    </section>
    <div class="key-callout">
      <p><strong>💡 Before You Read</strong></p>
      <ul>
        <li><strong>Spoilers:</strong> Only names, masters and the basic premise, no plot twists.</li>
        <li><strong>What this is:</strong> My guide to the traditions behind the names. It is not an official explanation from the author.</li>
        <li><strong>Daemons (<em>tsugai</em>):</strong> <em>Tsugai</em> means a pair. In the series, these are supernatural beings that come in twos.</li>
      </ul>
    </div>

    <h2 id="tsugai">What Does "Tsugai" Mean?</h2>
    <p><em>Tsugai</em> (<span lang="ja">番</span>) means a pair that belongs together, most often a male and female animal, such as a pair of birds. The same word is used for a joint where two parts meet, and it survives in <em>chotsugai</em> (<span lang="ja">蝶番</span>), a hinge, literally a "butterfly joint". So <em>Yomi no Tsugai</em> is something like "pairs of the underworld". In the story, the supernatural beings called <em>tsugai</em> each come in twos. The English edition calls them <em>daemons</em>, which gives the series its English title, <em>Daemons of the Shadow Realm</em>.</p>

    <h2 id="yomi">Yomi: The Land in the Title</h2>
    <p>In the oldest Japanese chronicles, <em>Yomi</em> is the land of the dead. The goddess Izanami dies after giving birth to the fire god, and her husband Izanagi goes down to bring her back. He breaks his promise not to look, flees from what he sees, and seals the slope between the two worlds with a great rock. It is a story about a pair that is split apart, which is worth remembering when you watch a series about pairs and a brother and sister kept apart. That link is my own reading.</p>
{fig('izanagi')}    <p>For the full story, see my <a class="inline-link" href="/culture/japanese-mythology/">Japanese mythology guide</a>.</p>

    <h2 id="list">The Daemons and Their Names</h2>
    <p>Here is whose daemons they are and where the names come from, in short. In the series, a daemon&#39;s partner is often called its master. Masters can change as the story goes on. These explain the tradition behind each name; the daemons in the series can look and behave very differently. Not every one is Japanese in origin, and names such as Gabriel come from outside these traditions altogether.</p>
{table}

    <h2 id="guardians">Left and Right: The Guardians at the Entrance</h2>
    <p>Komainu are the pairs of lion-dogs that guard the approach to a shrine. Often one has its mouth open and the other closed, saying "a" and "un", the first and last sounds. Temple gates use the same idea with the two Nio guardians. Japanese commentators point to both when they discuss Left and Right. One thing to notice on your trip: in many pairs, one animal also wears a single horn, and Left is drawn with one horn and Right with two.</p>
    <p>Read more in my <a class="inline-link" href="/culture/sacred-animals/">guide to sacred animals</a> and <a class="inline-link" href="/culture/shrine-vs-temple/">shrine vs temple</a>.</p>

    <h2 id="oshira">Oshirasama and the Town of Tono</h2>
    <p>Oshirasama is a household deity of northern Japan, usually a pair of mulberry-wood sticks, one with the head of a girl and one with the head of a horse, dressed in layers of cloth. The legend recorded in <em>The Legends of Tono</em> (1910) by Kunio Yanagita is a sad one: a farmer's daughter loves their horse, her father kills it, and she rises to heaven with it. People have honored Oshirasama for silkworms, farming and horses.</p>
    <p>In Tono, Iwate, you can stand in the Oshira Hall at <em>Denshoen</em>, a folk museum of old farm buildings, where close to a thousand of these figures line the walls. The same book also tells of <em>zashiki-warashi</em>, a child spirit whose presence brings a household good fortune, and of <em>mayoiga</em>, a mysterious house in the mountains. Both names turn up in the series too.</p>

    <h2 id="namahage">Namomihagi and the Namahage of Oga</h2>
    <p>On New Year's Eve in the Oga Peninsula of Akita, masked Namahage go from house to house, scolding the lazy and wishing families a good year. The word comes from <em>namomi</em>, the local word for the heat rash you get from sitting too long by the fire, and <em>hagi</em>, to peel off. In other words, it names someone who comes to peel away laziness. Namahage are regarded as visiting deities of the mountains, not simply ogres, and the custom joined UNESCO's Intangible Cultural Heritage list in 2018 as part of a group of visiting deities.</p>
    <p>The Namahage Museum in Oga shows masks from around the peninsula. From JR Akita Station it takes about an hour to Oga Station, then about 30 minutes by shuttle bus. Check the official timetable before you go.</p>
{fig('namahage')}

    <h2 id="magatsuhi">Magatsuhi: Born from Washing Away the Underworld</h2>
    <p>After escaping Yomi, Izanagi washes himself in a river to remove the pollution of death. From that dirt come the Magatsuhi deities, spirits of misfortune, and the Kojiki names two of them: Yaso-magatsuhi and O-magatsuhi. Right after them come deities who set the misfortune right. So the name carries you from the title of the series back to the same myth.</p>

    <h2 id="yokai">Tenaga-Ashinaga and Other Folklore Creatures</h2>
    <p><em>Tenaga</em> means long arms and <em>Ashinaga</em> long legs. An Edo-period encyclopedia describes them as two peoples of far lands who fish as a team, the long-armed one riding on the long-legged one. In the north, a legend of Mount Chokai tells of a Tenaga-Ashinaga that preyed on people until it was subdued.</p>
    <p>Other daemons borrow the fox and the tanuki, the great shape-shifters of folk tales. Shikoku is famous for its tanuki stories.</p>
{fig('fox')}    <p>Japanese fan media also read the names of the Yamanokami pair, Yamakaze and Tanikaze, as a nod to two sumo wrestlers of the Edo period. See my <a class="inline-link" href="/culture/sumo/">sumo guide</a> for the sport's shrine roots.</p>

    <h2 id="visit">Places to Visit</h2>
    <p>None of these is an official location of the series. They are places where you can meet the traditions behind the names.</p>
    <ul>
      <li><strong>Tono, Iwate:</strong> Oshirasama, zashiki-warashi and <em>The Legends of Tono</em>.</li>
      <li><strong>Oga, Akita:</strong> the Namahage Museum.</li>
      <li><strong>Matsue area, Shimane:</strong> Yomotsu Hirasaka, a site traditionally linked with the slope into Yomi, within reach of <a class="inline-link" href="/guides/izumo-taisha/">Izumo Taisha</a>.</li>
      <li><strong>Any shrine near you:</strong> look for the pair of komainu and check their mouths.</li>
    </ul>
    <div style="background:#fff;border-left:4px solid var(--beni);border-radius:4px;padding:18px 22px;margin:28px 0;box-shadow:0 1px 6px rgba(0,0,0,.06);">
      <p style="margin:0 0 6px;"><strong>Planning a folklore trip?</strong><br>Tono and Oga are both in Tohoku.</p>
      <a href="https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DTono%252C%2BIwate%252C%2BJapan&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_anime_yomi_tsugai_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#ff6b6b;">Find Stays in Tono</a>
      <a href="https://www.viator.com/search/Akita?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_anime_yomi_tsugai_local')" style="display:inline-block;padding:10px 18px;border-radius:6px;color:#fff;font-weight:600;text-decoration:none;margin:6px 8px 0 0;background:#c0392b;">Search Akita Tours</a>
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
      <p>The battles are fiction, but the guardians at the gate are real stone. Next time you pass between a pair of them, say hello to both.</p>
    </div>
    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
{card('/culture/japanese-mythology/','SACRED JAPAN ／ GUIDE','⛩️ Japanese Mythology Guide','Yomi, Amaterasu and the shrines where the myths are told.')}{card('/culture/sacred-animals/','SACRED JAPAN ／ GUIDE','🦊 Sacred Animals','Foxes, deer and the guardians of the gate.')}{card('/anime/golden-kamuy/','SACRED JAPAN ／ GUIDE','🎬 Golden Kamuy Pilgrimage','Hokkaido places behind another much-loved series.')}{card('/anime/','SACRED JAPAN ／ HUB','🎬 Anime Pilgrimage Guides','Real places behind your favorite anime.')}      </div>
    </section>
  </article>
</main>

'''
tail=T[T.index('<!-- ── AI IMAGERY NOTE'):].replace('golden_kamuy','yomi_no_tsugai')
os.makedirs(R+'/anime/'+SLUG,exist_ok=True)
open(R+f'/anime/{SLUG}/index.html','w',encoding='utf-8').write(head+nav+hero+'\n'+main+tail)

# OGP
im=Image.open(R+'/images/og/og-anime-golden-kamuy.jpg').convert('RGB')
d=ImageDraw.Draw(im); d.rectangle([40,150,1170,460],fill=(252,240,242))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',48)
j=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',30)
for i,t in enumerate(['Daemons of the Shadow Realm:','The Japanese Myths','Behind the Daemons']):
    d.text((66,170+i*68),t,font=f,fill=(40,30,35))
d.text((66,390),'黄泉のツガイ　神話と昔話',font=j,fill=(176,48,60))
im.save(R+f'/images/og/og-anime-{SLUG}.jpg',quality=88)
