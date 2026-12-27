import re, os, json, glob
from PIL import Image
R='/home/claude/sacred-japan'
U='/mnt/user-data/uploads/'
S='new-year-food'
OUT=f'{R}/culture/{S}'
os.makedirs(OUT+'/images',exist_ok=True)
photos={'ozoni-clear':('4a3c32bd',1200),'ozoni-fried':('8f2202b2',1000),'osechi':('cbdbb81c',640),'kagami-mochi':('ff1e5c4b',800),'nishin-soba':('84311eaa',1200),'ebi-soba':('f0d6165a',1000),'ozoni-white':('c916f3de',1000),'osechi-plate':('3e617d07',1000),'kazunoko':('a5f04a08',640),'kuromame':('68d45bc0',800),'kurikinton':('c1187abe',1000)}
for k,(pre,mw) in photos.items():
    p=glob.glob(U+pre+'*')
    if not p: continue
    im=Image.open(p[0]).convert('RGB');w,h=im.size
    if w>mw: im=im.resize((mw,round(h*mw/w)),Image.LANCZOS)
    im.save(f'{OUT}/images/{k}.jpg',quality=84,optimize=True); im.save(f'{OUT}/images/{k}.webp',quality=80)
# Author / license per photo. None = not yet confirmed -> page is a DRAFT and must not be pushed.
def lic(n,u): return f'<a href="{u}" target="_blank" rel="noopener" style="color:var(--enshu);">{n}</a>'
CC0=lic('CC0','https://creativecommons.org/publicdomain/zero/1.0/')
BY2=lic('CC BY 2.0','https://creativecommons.org/licenses/by/2.0/')
BY4=lic('CC BY 4.0','https://creativecommons.org/licenses/by/4.0/')
BYSA4=lic('CC BY-SA 4.0','https://creativecommons.org/licenses/by-sa/4.0/')
BYSA3=lic('CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0/')
VIA='via <a href="%s" target="_blank" rel="noopener" style="color:var(--enshu);">Wikimedia Commons</a> (resized)'
CRED={'ozoni-clear':f'Photo: Ocdp, {CC0}, 1 January 2014, '+VIA%'https://commons.wikimedia.org/wiki/File:Zoni_001.jpg',
 'ozoni-fried':f'Photo: くろふね (Kurofune), {BY4}, 3 February 2024, '+VIA%'https://commons.wikimedia.org/w/index.php?search=20240203-P1038161&title=Special:MediaSearch&type=image',
 'osechi':f'Photo: Sixgimic (author assumed by Commons from the copyright claims), {BYSA3} (also GFDL), 26 October 2006 (original upload date), '+VIA%'https://commons.wikimedia.org/wiki/File:Oseti.jpg',
 'kagami-mochi':f'Photo: midorisyu, {BY2}, 1 January 2008 (Flickr, license reviewed on Commons), '+VIA%'https://commons.wikimedia.org/wiki/File:Kagami_mochi_by_midorisyu.jpg',
 'nishin-soba':f'Photo: Raita Futo, {BY2}, 31 December 2016 (Flickr, license reviewed on Commons), '+VIA%'https://commons.wikimedia.org/wiki/File:New_years_herring_soba_25852099038.jpg',
 'ozoni-white':f'Photo: Kykk wiki, {CC0}, 14 January 2017, '+VIA%'https://commons.wikimedia.org/w/index.php?search=Shiromiso_zouni&title=Special:MediaSearch&type=image',
 'osechi-plate':f'Photo: Raita Futo, {BY2}, 1 January 2017 (Flickr, license reviewed on Commons), '+VIA%'https://commons.wikimedia.org/wiki/File:New_Year_meals_39692819922.jpg',
 'kazunoko':f'Photo: kimubert, {BY2}, 30 December 2010 (Flickr, license reviewed on Commons), '+VIA%'https://commons.wikimedia.org/wiki/File:Kazunoko_5310618428.jpg',
 'kuromame':f'Photo: A10ml, public domain (released by the author), 6 January 2007, '+VIA%'https://commons.wikimedia.org/wiki/File:Kuromame.jpg',
 'kurikinton':f'Photo: Asturio Cantabrio, {BYSA4}, October 2025, '+VIA%'https://commons.wikimedia.org/wiki/File:Ena_Kawakamiya_Kurikinton_ac.jpg',
 'ebi-soba':f'Photo: 経済特区, {BYSA4}, 31 December 2020, '+VIA%'https://commons.wikimedia.org/w/index.php?search=%E5%B9%B4%E8%B6%8A%E3%81%97%E3%81%9D%E3%81%B02020&title=Special:MediaSearch&type=image'}
DRAFT=False
def credit(k): return CRED[k] or '<strong>[AUTHOR / LICENSE PENDING]</strong>'
def fig(k,alt,cap,hero=False,maxw=760):
    st='margin:0 0 48px;' if hero else f'margin:36px auto;max-width:{maxw}px;'
    img_st='width:100%;max-height:420px;object-fit:cover;border-radius:4px;display:block;' if hero else 'width:100%;height:auto;border-radius:4px;display:block;'
    ld='eager' if hero else 'lazy'
    return f'''<figure style="{st}">
      <picture><source srcset="/culture/{S}/images/{k}.webp" type="image/webp"><img src="/culture/{S}/images/{k}.jpg" alt="{alt}" loading="{ld}" style="{img_st}"></picture>
      <figcaption style="font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;">{cap}<br>{credit(k)}</figcaption>
    </figure>'''
def link(href,txt,lab): return f'<a href="{href}" class="inline-link" onclick="trackEvent(\'click\',\'internal\',\'{lab}\')">{txt}</a>'
def ext(href,txt,lab): return f'<a href="{href}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{lab}\')">{txt}</a>'
JETRO=ext('https://japan-food.jetro.go.jp/en/japanesecuisine/131.html','JETRO','ny_jetro')
TW=ext('https://www.tokyoweekender.com/art_and_culture/history/meaning-osechi-ryori-japan-traditional-new-year-food/','Tokyo Weekender','ny_tokyoweekender')
NIP=ext('https://www.nippon.com/en/articles/-/18890','Nippon.com','ny_nippon')
KWJ=ext('https://web-japan.org/kidsweb/explore/calendar/january/kagamimochi.html','Kids Web Japan','ny_kidsweb')
KYO=ext('https://kyoto.travel/en/restaurants/39.html','Kyoto Travel','ny_kyotovtravel')
GLT=ext('https://gltjp.com/en/directory/item/13230','GLTJP','ny_gltjp')
FIJ=ext('https://foodinjapan.org/kansai/kyoto/nishin-soba','Food in Japan','ny_foodinjapan')
f_ozoni=fig('ozoni-clear','A grey-and-white speckled bowl of clear brown soup with a pale, softly browned rice cake on top, sprigs of trefoil-like green leaves, a slice of orange carrot and chunks of root vegetables','Ozoni from the Kanto region (eastern Japan, around Tokyo), in a clear soy-flavored soup with a rice cake and trefoil-like greens.',hero=True)
f_white=fig('ozoni-white','A black lacquer bowl with its lid propped open, holding a creamy white-yellow soup with a green square, a piece of orange and a mound of fine bonito shavings, with a small plate of kombu and chopsticks on a red-and-black lacquer tray','White miso ozoni with bonito shavings in a black lacquer bowl.',maxw=640)
f_fried=fig('ozoni-fried','A round wooden bowl of dark soup holding golden fried pieces, wild mountain vegetables including curled fern shoots, and chopped white and green scallions, on a polished wooden table','Ozoni with a dark broth, fried pieces, wild vegetables and scallions.',maxw=640)
f_osechi=fig('osechi','Two lacquered tiered boxes filled with colorful small dishes, including a large red spiny lobster, pink-and-white fish cake, rolled omelet and simmered vegetables, beside a gold folding fan and red lacquer cups on a floral cloth','A two-tier osechi set, with a spiny lobster in the front.',maxw=640)
f_kagami=fig('kagami-mochi','Two stacked round white rice cakes topped with a small orange on green leaves, tied with red-and-white cord, with fern fronds and a red-and-white folded paper under them, on a small wooden stand','Kagami mochi: two stacked rice cakes with an orange on top.',maxw=640)
f_plate=fig('osechi-plate','A speckled cream-and-brown plate with thick slices of yellow rolled omelet with scalloped edges, dark rolled kelp pieces with a pink filling, and a pile of small glazed dried fish','Datemaki, kelp rolls and small dried fish on one plate.',maxw=760)
f_kazu=fig('kazunoko','Several long pale-yellow strips of herring roe made of tiny eggs, lying in clear liquid in a white bowl with an orange swirl pattern on a dark wooden tray','Kazunoko, herring roe.',maxw=520)
f_kuro=fig('kuromame','A small pile of glossy, dark purple-black simmered soybeans in a pale pink dish','Kuromame, sweet black soybeans.',maxw=640)
f_kuri=fig('kurikinton','A soft, pale yellow mound of chestnut paste, shaped with a small peak, on a round red lacquer plate with a gold wave pattern in the corner','Chestnut kinton, a sweet made from chestnut paste.',maxw=760)
f_ebi=fig('ebi-soba','A round beige bowl seen from above, with soba noodles in clear brown broth, chopped green scallions and a large piece of shrimp tempura lying across the top, on a dark wooden table','Toshikoshi soba with shrimp tempura.',maxw=640)
f_soba=('' if CRED['nishin-soba'] is None else fig('nishin-soba','A gray-blue bowl of hot soba noodles in clear brown broth, topped with a glossy simmered fish fillet and a pile of chopped green scallions','Nishin soba: soba in hot broth, with simmered herring.',maxw=760))
faqs=[
("What do Japanese people eat for New Year?","The core dishes are osechi (a set of preserved and simmered dishes in tiered boxes, eaten January 1–3), ozoni (a mochi soup), and toshikoshi soba on New Year's Eve. Many homes also display kagami mochi and eat it in January."),
("What is the difference between ozoni in eastern and western Japan (Kanto and Kansai)?","JETRO describes the east as soy-based broth with roasted square mochi, and Kansai (western Japan, around Kyoto and Osaka) as round mochi, often in white miso soup as in Kyoto. These are tendencies, not rules, and ingredients vary house by house."),
("Why do people eat soba on New Year's Eve?","The reasons usually given are that soba is easy to cut, which stands for breaking away from the old year, and that its long shape stands for a long life. Sources differ on the details, so treat these as common explanations."),
("Should I eat toshikoshi soba exactly at midnight?","No. The usual custom is to finish it before the year turns. Live Japan notes that eating it after midnight is considered bad luck, so many people eat it in the evening."),
("Why is osechi eaten cold?","Tokyo Weekender gives two explanations for the old custom of avoiding work, cooking included, in the first days of the year: not to disturb the gods with cooking noise, or to give the cook a rest. JETRO also describes the dishes as strongly seasoned, so they keep. The tradition does not say it must be cold, but osechi is prepared ahead and eaten as it is."),
("When do you cut or break kagami mochi?","The ritual is called kagami biraki and is usually held on January 11 in most of Japan. Dates differ by region. The mochi is not cut with a knife. It is broken by hand or with a mallet, because cutting has bad associations."),
("Can tourists try these foods?","Yes. Many shops and restaurants close for part of the New Year holidays, so check opening dates in advance. Osechi sets are sold by department stores and some hotels, usually by advance order, and soba shops serve toshikoshi soba in late December."),
]
faq_html=''.join(f'''      <details class="faq-item">
        <summary>{q}</summary>
        <div class="faq-answer">{a}</div>
      </details>

''' for q,a in faqs)
faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},ensure_ascii=False,indent=2)
TITLE="Japanese New Year Food Guide: Osechi, Ozoni, Kagami Mochi and Toshikoshi Soba"
DESC="A licensed guide's English introduction to Japan's New Year foods: osechi dishes and their meanings, ozoni in eastern Japan (Kanto) and western Japan (Kansai), kagami mochi and kagami biraki, and toshikoshi soba, with photos."
URL=f"https://sacred-japan.net/culture/{S}/"
OG="https://sacred-japan.net/images/og/og-culture-new-year-food.jpg"
main=f'''<main>

  {f_ozoni}

  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#glance">The New Year Table at a Glance</a></li>
      <li><a href="#soba">Toshikoshi Soba: New Year's Eve</a></li>
      <li><a href="#kagami">Kagami Mochi: The Offering</a></li>
      <li><a href="#osechi">Osechi: The Boxes</a></li>
      <li><a href="#ozoni">Ozoni: The Mochi Soup</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">New Year is the most important holiday in Japan, and almost all of its traditions are about food. The meal starts on December 31 with a bowl of soba and ends on January 11 with the breaking of a rice cake.</p>
      <p>As a licensed guide, I find that visitors in winter see this food everywhere, in department store basements and convenience stores, without knowing what it is for. This guide goes in the order of the days. Where the sources disagree, I say so.</p>
    </section>

    <h2 id="glance">The New Year Table at a Glance<span class="h2-jp">お正月の食べ物</span></h2>
    <ul>
      <li><strong>Dec 31: Toshikoshi soba (年越しそば).</strong> Buckwheat noodles, usually eaten before the year turns.</li>
      <li><strong>From late December: Kagami mochi (鏡餅).</strong> Two stacked rice cakes offered to the New Year deities.</li>
      <li><strong>Jan 1–3: Osechi (おせち).</strong> Dishes in stacked boxes, each with a lucky meaning.</li>
      <li><strong>Jan 1 onward: Ozoni (お雑煮).</strong> Mochi soup, which differs by region and by family.</li>
      <li><strong>Jan 11 (in many places): Kagami biraki (鏡開き).</strong> The offered mochi is broken and eaten.</li>
    </ul>
    <p>For the shrine visit that goes with this food, see our {link('/guides/hatsumode/','New Year shrine visit (hatsumode) guide','ny_to_hatsumode')}.</p>

    <h2 id="soba">Toshikoshi Soba: New Year's Eve<span class="h2-jp">年越しそば</span></h2>
    <p>On December 31, many people eat soba. The name means "year-crossing soba." Reasons commonly given are that soba is easy to cut, so it stands for cutting off the troubles of the old year, and that the long noodles stand for a long life. Sources vary on these explanations, so I treat them as the usual reasons and not as proven history.</p>
    <p>The timing matters. According to Live Japan, eating it after midnight is thought to bring bad luck, so most people finish before the year turns. Many people eat it in the evening, and others have a small bowl late at night before visiting a shrine.</p>
    {f_ebi}
    <p>The bowl above is described on Wikimedia Commons as New Year's Eve soba from 2020, topped with shrimp tempura. Toppings vary by home and by shop. The custom is about the noodles and the timing, not the topping.</p>
    <h3>Nishin Soba: Soba with Herring</h3>
    {f_soba}
    <p>A New Year's Eve favorite in Kyoto is nishin soba, hot soba topped with simmered dried herring. {KYO} says that the old soba shop Matsuba, founded in 1861, invented it in 1882. {GLT} gives the same year and adds that the second owner combined dried herring with soba. Hokkaido also has nishin soba, because dried herring was a major product there. According to Magical Trip, the Hokkaido version uses a stronger soy sauce and the Kyoto one a lighter one, but that is one writer's comparison and not a rule. {FIJ} explains how migaki nishin, dried and deboned herring, was made for preservation.</p>
    <p>One more note on the name: herring is nishin, and some writers connect it to the words for "two parents" (二親). That is wordplay, and I could not find a clear old source, so I use it only as a story.</p>

    <h2 id="kagami">Kagami Mochi: The Offering<span class="h2-jp">鏡餅</span></h2>
    {f_kagami}
    <p>Kagami mochi is two round rice cakes stacked on a stand. They are offered to the New Year deities, called toshigami. The "mirror" in the name refers to the round mirror, one of the Three Sacred Treasures. {NIP} says the two cakes are said to stand for yin and yang, the moon and the sun. In the photograph, the orange on top is the traditional daidai, a bitter orange. Its name sounds like "through the generations," as a wish for a family line to continue, but mandarins are common now. The green fern leaves underneath and the folded white paper with red edges, called shihobeni, are also part of the decoration. The paper is an offering to heaven, earth and the four directions.</p>
    <p>Timing has its rules. Nippon.com says that December 28 is thought especially good because eight is lucky, and that December 29 is traditionally avoided because "nine" sounds like "suffering," though some people read 29 as lucky. December 31 is avoided because it is too rushed. Many homes put it up after Christmas.</p>
    <h3>Kagami Biraki: Breaking the Mochi</h3>
    <p>On January 11, in many places, the mochi is taken down in a ritual called kagami biraki, "opening the mirror." By then it is dry and hard. {KWJ} explains that it is broken by hand or with a hammer, never cut, because cutting has bad associations, such as cutting ties. The pieces are eaten in ozoni or in shiruko, a sweet red bean soup. The same page says that the Kodokan judo school in Tokyo has held a big kagami biraki since 1884, in which the participants share mochi in shiruko. The date varies by region, and some areas use a different day, so check locally.</p>

    <h2 id="osechi">Osechi: The Boxes<span class="h2-jp">おせち料理</span></h2>
    {f_osechi}
    <p>Osechi is the traditional New Year meal, eaten January 1–3 from stacked lacquer boxes called jubako. {JETRO} describes four tiers as traditional and two as more common today. Commons describes the set in the photograph as three-tiered, and two boxes are visible. The food is seasoned strongly so that it keeps, and the cook can rest while the deities visit. {TW} traces the custom to the Heian period (794–1185), when foods were offered to the gods on seasonal festival days, and says that by the Edo period it had grown into a full spread. It gives two reasons for the old habit of avoiding cooking in the first days of the year: not to disturb the gods with noise, or to give the cook a break.</p>
    <p>Each dish has a meaning, mostly wordplay. These are the ones you will most likely see:</p>
    <ul>
      <li><strong>Kuromame (black soybeans):</strong> health and hard work. In parts of Kansai (western Japan, around Kyoto and Osaka), tataki gobo (pounded burdock) takes its place in the basic trio (JETRO).</li>
      <li><strong>Kazunoko (herring roe):</strong> many children, because of the many eggs and the word for "number."</li>
      <li><strong>Tazukuri (small dried fish):</strong> a good harvest, because dried fish was once used to fertilize rice fields.</li>
      <li><strong>Datemaki (sweet rolled omelet):</strong> its scroll shape is linked with learning.</li>
      <li><strong>Kamaboko (fish cake):</strong> good luck, with the red and white tied to the colors of the Japanese flag (Tokyo Weekender).</li>
      <li><strong>Ebi (prawn or lobster):</strong> long life, because its kanji suggests "old man of the sea" (Tokyo Weekender). The spiny lobster in the photograph is a typical luxury item.</li>
      <li><strong>Kurikinton (sweet potato and chestnut paste):</strong> gold color, so wealth.</li>
      <li><strong>Kombu (kelp):</strong> a pun with yorokobu, "to be glad."</li>
    </ul>
    <p>Here is how a few of them look in real life. On one plate you can see the yellow slices of datemaki, rolls of kombu (kelp) with a pink filling that I cannot identify, and a small heap of glazed dried fish, the tazukuri above. Commons lists them as datemaki, tazukuri and kobumaki ("kombu roll").</p>
    {f_plate}
    <p>Kazunoko is herring roe, in long pale strips made of countless tiny eggs. In the photograph it sits in liquid, which I take to be the soaking water or a seasoning broth, but I cannot tell which. The many eggs are why it stands for many children.</p>
    {f_kazu}
    <p>Kuromame are black soybeans, simmered until they turn soft and glossy. The sheen in the photograph is typical of a good batch. As the list above says, they stand for health and hard work.</p>
    {f_kuro}
    <p>Kurikinton is the golden dish. The osechi version is usually sweet potato mashed with chestnuts. The photograph shows a related sweet, chestnut kinton from a shop in Ena, Gifu Prefecture (Commons description). It is sold as a wagashi, not as part of an osechi set, but it shows the same soft, golden, mashed texture.</p>
    {f_kuri}
    <p>Jubako are often shown with pine, bamboo and plum, and with cranes and turtles for long life (JETRO). Modern sets also add roast beef and other newer items. Many people now buy osechi ready-made instead of cooking it. If you want to try one, ask about advance orders.</p>

    <h3>Want to Make It Yourself? English Recipes</h3>
    <p>Osechi takes several days of cooking, so most home cooks make only a few dishes and buy the rest. If you want to try, these English-language sites have step-by-step recipes. I checked that each page exists; I have not cooked from them, so read the full recipe before you shop.</p>
    <ul>
      <li><a href="https://www.justonecookbook.com/traditional-osechi-ryori-recipes/" class="inline-link" target="_blank" rel="noopener">Just One Cookbook: Traditional Osechi Ryori Recipes</a>: a roundup with recipes for kuromame, datemaki, kurikinton, kazunoko, tazukuri and ozoni (Kanto and Kansai styles). A good place to start.</li>
      <li><a href="https://www.justonecookbook.com/osechi-ryori/" class="inline-link" target="_blank" rel="noopener">Just One Cookbook: Guide to Osechi Ryori</a>: what osechi is, what each dish means, and how to plan, store and reheat it.</li>
      <li><a href="https://www.justonecookbook.com/osechi-cooking-timeline/" class="inline-link" target="_blank" rel="noopener">New Year Feast (Osechi) Cooking Timeline</a> and <a href="https://www.justonecookbook.com/how-to-pack-osechi-ryori" class="inline-link" target="_blank" rel="noopener">How to Pack Osechi in 3-Tier Boxes</a>: a make-ahead schedule and a step-by-step packing guide for the jubako.</li>
      <li><a href="https://norecipes.com/kuromame-black-soybeans/" class="inline-link" target="_blank" rel="noopener">Norecipes: Kuromame (Japanese Black Soybeans)</a>: a full recipe with pressure-cooker and stovetop directions, if you want to try just one dish.</li>
      <li><a href="https://japanesecooking101.com/tag/osechi" class="inline-link" target="_blank" rel="noopener">Japanese Cooking 101: Osechi recipes</a>: single-dish recipes such as Tokyo-style and Kyoto-style ozoni, kobumaki and shrimp umani.</li>
    </ul>

    <h2 id="ozoni">Ozoni: The Mochi Soup<span class="h2-jp">お雑煮</span></h2>
    <p>Ozoni is a soup with mochi, a part of the New Year meal. It is the dish that changes the most by region, and almost every family has its own version. Two broad patterns: {JETRO} describes Kanto (eastern Japan, around Tokyo) as a soy-based clear broth with roasted square mochi, and Kansai (western Japan, around Kyoto and Osaka) as round mochi, often in a white miso soup, as in Kyoto. Stocks also differ and may use kombu, dried bonito, dried sardines or squid.</p>
    <p>The bowl in the top photograph is described on Wikimedia Commons as ozoni from the Kanto region (eastern Japan, around Tokyo). It is a clear soup with a pale, softly browned rice cake, trefoil-like greens, carrot and root vegetables, which fits the east-Japan pattern above. I cannot tell the shape of the mochi from the photograph.</p>
    {f_white}
    <p>This is the western side of the split: white miso ozoni. The Japanese description on Wikimedia Commons calls it Kyoto-style white miso zoni (京風白味噌雑煮) served near Ginkaku-ji in Kyoto. The soup is pale and creamy, and the bowl holds a green piece, a piece of orange, and fine bonito shavings on top. I cannot tell from the photograph what the green and orange pieces are, or whether there is mochi under them. Kombu (kelp) is served on the side.</p>
    {f_fried}
    <p>The next bowl shows how far ozoni can go from the textbook version. Commons describes it as ozoni from a shop called Ryuzu no Chaya (龍頭之茶屋). It has a dark broth, golden fried pieces, wild mountain vegetables such as curled fern shoots, and scallions. I do not know where the shop is, so I will not call it a regional dish. Some areas use taro or tofu instead of mochi, and some have a sweet red bean ozoni. Treat the eastern (Kanto) and western (Kansai) split as a starting point, and ask the family or the restaurant what is in their bowl.</p>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくある質問</span></h2>
    <div class="faq-list">
{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">おわりに</span></h2>
    <p>If you are in Japan at New Year, try one thing: a bowl of soba on the 31st. It is cheap, it is everywhere, and it gives you a way into the rest of the holiday. For the shrine side, read the {link('/guides/hatsumode/','New Year shrine visit (hatsumode) guide','ny_to_hatsumode2')}, and for noodle varieties, our {link('/culture/noodles/','noodles guide','ny_to_noodles')}.</p>

    <div class="closing-block">
      <span class="torii">🎍</span>
      <p>A bowl of soba to end the year, and a bowl of ozoni to begin it.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/guides/hatsumode/" onclick="trackEvent('click','internal','related_ny_to_hatsumode')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">⛩️ Hatsumode: New Year Shrine Visit →</div>
          <div class="related-card-desc">When to go, what to expect and how to pray at the first visit of the year.</div>
        </a>
        <a class="related-card" href="/culture/noodles/" onclick="trackEvent('click','internal','related_ny_to_noodles')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">🍜 Japanese Noodles Guide →</div>
          <div class="related-card-desc">Soba, udon, somen and more, with photos.</div>
        </a>
        <a class="related-card" href="/guides/seasonal-traditions/" onclick="trackEvent('click','internal','related_ny_to_seasonal')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">🌸 Seasonal Traditions →</div>
          <div class="related-card-desc">Festivals and foods through spring, summer, autumn and winter.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> osechi and ozoni from {JETRO} and {TW}; kagami mochi from {NIP} and {KWJ}; nishin soba from {KYO}, {GLT} and {FIJ}; the toshikoshi soba timing from Live Japan; regional ozoni variants such as taro or tofu in place of mochi from Wikipedia. Photograph details are what I can see in the pictures. I have not verified current restaurant hours or prices.</p>

  </article>

</main>'''
t=open(f'{R}/_tools/culture/tea.py',encoding='utf-8').read()
tail=t[t.index("s=open(f'{R}/culture/omamori-guide"):]
tail=tail.replace('<div class="hero-bg-kanji">茶道</div>','<div class="hero-bg-kanji">正月</div>')
tail=tail.replace('<h1>The Japanese <em>Tea Ceremony</em> Guide</h1>','<h1>Japanese <em>New Year</em> Food Guide</h1>')
tail=tail.replace('<div class="hero-jp">茶道ガイド</div>','<div class="hero-jp">お正月の食べ物ガイド</div>')
tail=tail.replace('What Happens, What to Do as a Guest, and Where to Try It','Osechi, Ozoni, Kagami Mochi and Toshikoshi Soba')
tail=tail.replace('Tea Ceremony Guide','New Year Food Guide')
tail=tail.replace('guide_tea','guide_newyearfood').replace('viator_guide_tea_sticky','viator_guide_newyearfood_sticky').replace('japanese+tea+ceremony','Japan+food+tour')
tail=re.sub(r'(<meta name="keywords" content=")[^"]*(")',r'\1Japanese New Year food, osechi, ozoni, kagami mochi, toshikoshi soba, nishin soba, kagami biraki, osechi meaning, Japan New Year traditions\2',tail)
exec(tail)
print('DRAFT' if DRAFT else 'FINAL')
