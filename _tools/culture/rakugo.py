import re, os, json
R='/home/claude/sacred-japan'
S='rakugo'
OUT=f'{R}/culture/{S}'
os.makedirs(OUT,exist_ok=True)

def link(href,txt,lab): return f'<a href="{href}" class="inline-link" onclick="trackEvent(\'click\',\'internal\',\'{lab}\')">{txt}</a>'
def ext(href,txt,lab): return f'<a href="{href}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{lab}\')">{txt}</a>'
VI='https://www.viator.com/search/rakugo?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan'
EX_TK='https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DTokyo&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8'

# sources (all opened or seen in search results on 2026-12-31 to 2027-01-02)
WIKI='https://en.wikipedia.org/wiki/Rakugo'
WJUG='https://en.wikipedia.org/wiki/Jugemu'
KYO='https://kyoto.travel/en/travel-inspiration/rakugo-storytelling/'
FUN='https://www.fun-japan.jp/en/articles/14631'
IBA='https://www.ibasen.co.jp/en/pages/2305_rakugo_beginner'
TMG='https://www.english.metro.tokyo.lg.jp/documents/d/english/about_tokyo_documents_tmg_spr_sum_2018_p25-26-pdf'
NIP='https://www.nippon.com/en/features/jg00045/'
TUP='https://www.tokyoupdates.metro.tokyo.lg.jp/en/post-1454/'
LOL='https://www.rakugo.lol/tokyo'
JT='https://japantimes.co.jp/culture/2008/11/02/books/book-reviews/nothing-funnier-than-a-comedian-in-a-kimono'
TOJ='https://www.timeout.jp/tokyo/ja/stage/rakugobasics'
IJW='https://intojapanwaraku.com/rock/culture-rock/206111/'
KOTO='https://kotobank.jp/word/%E4%B8%89%E7%AC%91%E4%BA%AD%E5%8F%AF%E6%A5%BD'
TOSHIN='https://www.toshin.com/mirai/joblab/job/465/'
ALLA='https://allabout.co.jp/gm/gc/207013/'
STARK='https://journals.univie.ac.at/index.php/aaj/article/download/5845/7309/18354'
EXC='https://www.excite.co.jp/news/article/BestTimes_9207/'
JPR='https://www.jprime.jp/articles/print/33354'
NKG='https://www.nikkan-gendai.com/articles/view/geino/299403'
ATJ='https://muse.jhu.edu/article/813492'
TABI='https://tabi-mag.jp/tk1161/'
MAP='https://www.mapple.net/region/a0303010000_g04020105/spot/'
SANT='https://san-tatsu.jp/collects/122287/'
SAK='https://sakura.co/blog/rakugo-traditional-comedy-from-japan'
METRO='https://metropolisjapan.com/rakugo-in-english/'
EMB='https://www.np.emb-japan.go.jp/pdf/rakugo%20leaflet.pdf'
HLJ='https://gov-online.go.jp/eng/publicity/book/hlj/html/201508/201508_10_en.html'
AKW='https://akane-banashi.fandom.com/wiki/Introduction_to_Rakugo'
HONC='https://honcierge.jp/articles/shelf_story/9645'
ASK='https://www.asakusaengei.com/ticket'
SUE='http://suehirotei.com/'
SUZ='https://rakugo.or.jp/'
IKE='https://www.ike-en.com/'

faqs=[
("Do I need to understand Japanese to enjoy rakugo?","For a regular yose show, it helps a great deal, because the stories are told in spoken Japanese and the humor is in the words. The Japan Times once wrote that few non-Japanese go to Tokyo's yose and that most Japanese also find the art hard to grasp, although that article is from 2008. The practical answer is the English-language shows: Katsura Sunshine, a Canadian-born performer, does full shows in English in Asakusa, and Sakura's guide says some shows carry English subtitles or explanations."),
("How much does a yose ticket cost?","It depends on the theater, the time and whether the program is special. The official Asakusa Engei Hall ticket page lists an adult fee of &yen;3,500 for a regular show, &yen;2,500 from 18:00 and &yen;2,000 from 19:00, and &yen;4,000 for a special program. Older guides quote about &yen;2,000 to &yen;3,000, so those figures are out of date. Suzumoto Engeijo's site notes a fee revision in June 2025, but I could not read the new amounts. Check the theater's own page."),
("Can I come and go during a show?","Yes, with limits. Tokyo's government guide says you can enter at any time and stay as long as you like, and the Asakusa page confirms that there is no seat turnover, so you may stay until the end. But the same page says re-entry is not allowed, and the Ibasen guide advises moving between performers, not during one."),
("Can I take photos or eat during the show?","No photos or recordings: FUN! JAPAN says photography and recording are prohibited. Food is another matter: FUN! JAPAN and Ibasen both say you can eat a bento or have a drink at many yose, but avoid strong-smelling food and do not overdrink."),
("Is rakugo only for older people?","No. A Time Out Tokyo guide says the audience includes many young people and families, and that young women often come alone. It is still easy to feel that you are a beginner, and that is fine: the seats are mostly unassigned and the mood is relaxed."),
("What is the difference between Tokyo and Osaka rakugo?","They are two traditions, Edo (Tokyo) and Kamigata (Kyoto and Osaka). Kyoto Travel says many of the stories told in Tokyo were first imported from Osaka. The rank system also differs: the Tokyo ranks zenza, futatsume and shin'uchi exist, but Kamigata rakugo has a training period and no shin'uchi rank, according to career guides."),
("Are there women rakugo performers?","Yes. Japan's first professional female rakugo performer, Tsuyu no Miyako, joined in 1974 in the Kamigata tradition, according to J-Prime. In Tokyo, one article says there were once only two women, but Nikkan Gendai reports that two of the four new shin'uchi promoted by the Rakugo Association in spring 2022 were women."),
("Is the world in the anime Akane-banashi realistic?","Partly. The ranks and the yose setting come from real rakugo, but some terms are the manga's own. Our Akane-banashi guide sorts out which is which, with the season 2 start on 9 January 2027.")
]
faq_html=''.join(f"""      <details class="faq-item">
        <summary>{q}</summary>
        <div class="faq-answer">{a}</div>
      </details>

""" for q,a in faqs)
faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a).replace('&yen;','\u00a5')}} for q,a in faqs]},ensure_ascii=False,indent=2)

TITLE="Rakugo Guide: Japan's One-Man Comic Storytelling, Yose Theaters and How to Watch Your First Show"
DESC="A licensed guide's English introduction to rakugo: how one storyteller with a fan and a hand towel plays every role, the ranks from zenza to shin'uchi, Tokyo's yose theaters, ticket prices and English-language shows."
URL=f"https://sacred-japan.net/culture/{S}/"
OG="https://sacred-japan.net/images/og/og-culture-rakugo.jpg"
CALL='<div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">'

LA='style="color:var(--enshu);"'
def lkc(t,u): return f'<a href="{u}" target="_blank" rel="noopener" {LA}>{t}</a>'
def csearch(q): return 'https://commons.wikimedia.org/w/index.php?search='+q+'&title=Special:MediaSearch&type=image'
def fg(k,alt,note,credit,hero=False,mw=760):
    st='margin:0 0 48px;' if hero else f'margin:36px auto;max-width:{mw}px;'
    ist='width:100%;max-height:420px;object-fit:cover;border-radius:4px;display:block;' if hero else 'width:100%;height:auto;border-radius:4px;display:block;'
    ld='eager' if hero else 'lazy'
    return (f'<figure style="{st}">\n      <picture><source srcset="/culture/rakugo/images/{k}.webp" type="image/webp"><img src="/culture/rakugo/images/{k}.jpg" alt="{alt}" loading="{ld}" style="{ist}"></picture>\n'
            f'      <figcaption style="font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;">{credit}</figcaption>\n      <p style="margin-top:10px;">{note}</p>\n    </figure>')
BS3=lkc('CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0/'); BS4=lkc('CC BY-SA 4.0','https://creativecommons.org/licenses/by-sa/4.0/'); B2=lkc('CC BY 2.0','https://creativecommons.org/licenses/by/2.0/')
def cm(q): return lkc('Wikimedia Commons',csearch(q))
f_hero=fg('suehirotei-evening-2012','Two-storey green-tiled wooden theater at dusk with rows of lit white paper lanterns under the eaves, a wall of black-lettered wooden name boards above the entrance, hanging lantern signs and a small crowd waiting at the door',
 'Shinjuku Suehirotei on the evening of 31 October 2012. The Japanese Commons description says the lights had just come on after a two-man show by 柳亭市馬 and 柳家三三, and that the evening program that day was a solo show by 柳家小満ん. The lanterns, the wooden name boards listing the day&rsquo;s performers and the queue at the door are what a yose looks like from the street. A note for your own visit: the 31st of a month is the day after the three ten-day programs, and Suehirotei&rsquo;s site lists the late-month special (<em>yoichikai</em>) among its special performances.',
 f'Photo: Ogiyoshisan, {BS3}, 31 October 2012 (GFDL also offered; BY-SA 3.0 used), via {cm("Shinjuku+Suehirotei")} (resized)',hero=True)
f_sh1=fg('shitaya-main-hall','Wooden shrine hall with a curved green copper roof and gold fittings, a red Japanese paper umbrella in front of the steps, tall red banners at each side, stone lion-dog statues and a golden ginkgo tree at the left',
 'The main hall of Shitaya Shrine in Ueno, photographed on 20 November 2020. The red banners read &ldquo;celebrating 7-5-3 shrine visits&rdquo; (as I read them), the season when children are taken to shrines, and a ginkgo tree turns gold at the left. A red paper umbrella stands at the steps.',
 f'Photo: しんぎんぐきゃっと, {BS4}, 20 November 2020, via {cm("Shitaya+Shrine+Ueno")} (resized)',mw=760)
f_sh2=fg('shitaya-torii','Stone torii gate on a street corner with a shrine hall behind it, stone lanterns at each side, a blue banner at the left and a stone marker at the right, under autumn trees and power lines',
 'The approach and stone torii of the same shrine, labelled &ldquo;exterior&rdquo; in the Japanese Commons description, with a ginkgo in autumn color behind. The stone marker at the right appears to read Shitaya Shrine. I could not spot the monument for the birthplace of the yose in either photo, so ask at the shrine or look for it inside the grounds.',
 f'Photo: しんぎんぐきゃっと, {BS4}, 20 November 2020, via {cm("Shitaya+Shrine")} (resized)',mw=760)
f_suz=fg('suzumoto-entrance','Theater entrance with a large white paper-screen sign bearing the name in bold black characters, a row of paper lanterns with crests under the canopy, a big drum on a ledge at the right, a stone lion-dog statue with a sacred rope and a visitor entering through glass doors',
 'The entrance of Suzumoto Engeijo in Ueno on 21 August 2021. The sign reads the theater&rsquo;s name in bold black characters, a row of lanterns with crests hangs under the canopy a drum sits on the ledge at the right, and a stone lion-dog wearing a sacred rope and paper streamers guards the corner. Pandemic-era notices are still on the wall, so the scene is a little different today.',
 f'Photo: Bject, {BS4}, 21 August 2021, via {cm("Suzumoto+Engeijo")} (resized)')
f_asa=fg('asakusa-engei-hall','Colorful theater front at dusk with tall flags on bamboo poles, two red panels with large white crests, glowing square lanterns spelling the theater name, red paper lanterns and green leaf decorations under the eaves, a lineup board and two people in kimono and coat walking past',
 'Asakusa Engei Hall on 19 May 2012. Flags on bamboo poles, red panels with white crests and lanterns under the eaves make it the most festive of the four. Some of the lanterns appear to read Sanja Festival, the May festival of Asakusa, which fits the date. The board near the door shows the day&rsquo;s lineup. This photo is from 2012, so signs and banners differ today.',
 f'Photo: Kakidai, {BS3}, 19 May 2012, via {cm("Asakusa+Engei+Hall")} (resized)')
f_sue17=fg('suehirotei-front-2017','Front of a wooden-fronted theater with a row of white lanterns with crests above a red railing, rows of black-lettered wooden name boards, tall name banners at both ends and a fee and hours board beside the ticket window',
 'The front of Suehirotei on 10 June 2017. Next to the small ticket window (labelled as a ticket office, as I read it) is a fee board with four amounts, from &yen;3,000 down to &yen;2,200; the labels are too small for me to read, and prices have risen since. A second board gives the opening at 11:40, the day show from 12:00 and the evening show 17:00 to 21:00, whereas the official site today lists the evening show at 16:45 to 20:30, so times change too.',
 f'Photo: Nori Norisa (Norisa1), {B2}, 10 June 2017, originally on Flickr, reviewed for the license on Commons, via {cm("Shinjuku+Suehirotei+2017")} (resized)')

main=f"""<main>
{f_hero}

  <!-- TABLE OF CONTENTS -->
  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#what">What Is Rakugo?</a></li>
      <li><a href="#history">From a Shrine Yard to the Yose</a></li>
      <li><a href="#ranks">Zenza, Futatsume, Shin'uchi: The Ranks</a></li>
      <li><a href="#stories">The Stories</a></li>
      <li><a href="#yose">The Yose Theaters</a></li>
      <li><a href="#tickets">Tickets and Manners</a></li>
      <li><a href="#english">Rakugo in English</a></li>
      <li><a href="#anime">Meet the World Through Anime</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">A man in a kimono kneels on a cushion. He has a folding fan and a hand towel, and nothing else. He turns his head to the left and becomes a grumpy landlord, turns to the right and becomes the tenant, and within a minute the room is laughing at a story that may be centuries old. That is rakugo (<span class="jp">落語</span>), Japan's art of comic storytelling, and it is the opposite of the big, painted spectacle of kabuki.</p>
      <p>As a licensed guide, I would call it the easiest Japanese performing art to try, because you only have to sit down, and one of the hardest to explain. The Japan Times once called it one of the most impenetrable Japanese arts for foreigners and added that most Japanese find it mystifying too. So this guide is a map: what rakugo is, how a performer rises through the ranks, which theaters to visit in Tokyo, and how to watch a first show. If you have met the art through the anime <em>Akane-banashi</em>, {link('/anime/akane-banashi/','our Akane-banashi guide','rakugo_to_akane_opening')} picks up where this one ends.</p>
    </section>

    <h2 id="what">What Is Rakugo?<span class="h2-jp">落語とは</span></h2>
    <p>The word means, roughly, a story with a fall: Wikipedia glosses <em>rakugo</em> as &ldquo;story with a fall,&rdquo; the fall being the punchline. One performer sits on a raised stage called the <em>kōza</em> and never stands. The same source says he uses only a paper fan (<em>sensu</em>) and a small cloth (<em>tenugui</em>) as props, and tells a long, complicated story, comic or sometimes sentimental, playing every character himself.</p>
    <ul>
      <li><strong>The fan:</strong> Kyoto Travel says it stands in for an oar or a pipe when folded and a big sake cup when opened. FUN! JAPAN adds chopsticks, a writing brush and a sword, and says performers call the fan <em>kaze</em>.</li>
      <li><strong>The towel:</strong> Kyoto Travel lists a wallet, a letter and a book, and says each performer has his or her own designed <em>tenugui</em>. FUN! JAPAN says it is called <em>mandara</em> on stage.</li>
      <li><strong>Many roles, one voice:</strong> FUN! JAPAN explains <em>kamishimo</em>, the turn of the head to one side or the other that tells the audience who is speaking.</li>
      <li><strong>Three parts:</strong> an academic article on rakugo prologues describes the structure as <em>makura</em> (the prologue, literally &ldquo;pillow&rdquo;), <em>hondai</em> (the story proper) and <em>ochi</em> (the punchline). Katsura Sunshine says the first part is a lot like stand-up, his own material and a self-introduction.</li>
    </ul>
    <p>The punchline comes in several kinds. Wikipedia lists, among others, a pun, an ending that returns to the beginning of the story, and a deliberately silly ending. Part of the skill, in the words of one guide, is the way the performer makes the imaginary objects look entirely natural.</p>
    <p>Its age depends on whom you ask. The Japanese embassy leaflet calls it a 400-year-old art, Kyoto Travel says over 300 years, and FUN! JAPAN says more than 400 years, going back to the Azuchi-Momoyama period. I would say three to four centuries.</p>

    <h2 id="history">From a Shrine Yard to the Yose<span class="h2-jp">寄席のはじまり</span></h2>
    <p>Wikipedia traces the direct ancestor of rakugo to humorous tales told by the <em>otogishū</em>, attendants who entertained lords in the Sengoku period (1467-1615). FUN! JAPAN suggests that these storytellers may have kept night-watch soldiers awake. The professional storyteller and the paid theater came later.</p>
    <p>This is where the story touches Sacred Japan. Into Japan Waraku says there is a record of a storyteller, later known as the first Sanshōtei Karaku, taking admission fees to tell comic stories at Shitaya Inari Shrine in Ueno, today's Shitaya Shrine, and that this is regarded as the start of the <em>yose</em>. A stone monument marking the birthplace of the yose stands at the shrine. The Japanese dictionary Nihon Kokugo Daijiten, quoted by Kotobank, calls the first Karaku (1777-1833), a former comb maker, the founder of the Edo yose. The year usually given is 1798, and I take it from the Japanese-language sources above.</p>

    {f_sh1}
    {f_sh2}
    <p>In the Meiji era, Sanyūtei Enchō refined the art; Into Japan Waraku says he lifted popular entertainment into an art form. By then there were two traditions: Edo (Tokyo) and Kamigata (Kyoto and Osaka), which differ in props and routines. Kyoto Travel notes that many stories told in Tokyo were first imported from Osaka.</p>
    <p>If the shrine link interests you, sumo and kabuki also have shrine roots: see our {link('/culture/sumo/','sumo guide','rakugo_to_sumo_a')} and {link('/culture/kabuki/','kabuki guide','rakugo_to_kabuki_a')}.</p>

    <h2 id="ranks">Zenza, Futatsume, Shin'uchi: The Ranks<span class="h2-jp">前座・二ツ目・真打</span></h2>
    <p>Tokyo rakugo has three ranks, and knowing them makes the anime much easier.</p>
    <ul>
      <li><strong>Zenza (<span class="jp">前座</span>):</strong> the apprentice. Toshin's career guide says a zenza looks after the master, arranges the cushions at the yose and plays the performers' entrance music. FUN! JAPAN says the zenza opens the show.</li>
      <li><strong>Futatsume (<span class="jp">二ツ目</span>):</strong> the middle rank. All About says a futatsume is allowed to wear the formal crested jacket and is freed from the zenza's chores, and calls it perhaps the hardest period financially, because there is little work.</li>
      <li><strong>Shin'uchi (<span class="jp">真打</span>):</strong> the top rank. A study of naming in Tokyo rakugo says that when the executives of the Rakugo Association decide it is time, a futatsume is promoted, and that a shin'uchi may headline the yose show and train his own disciples.</li>
    </ul>
    <p>How long does it take? A career guide says roughly four years as a zenza and about ten as a futatsume. Treat that as a rule of thumb, since promotion depends on each master and association.</p>
    <p>There are differences worth knowing. In Kamigata rakugo there is a training period but no shin'uchi rank, according to Toshin. In the Tatekawa school, a member writes, promotion has fixed standards: 50 classic stories plus song and dance for futatsume, and 100 for shin'uchi, and he says his school left the Rakugo Association after a dispute over shin'uchi standards.</p>
    <p>Women are part of this now. J-Prime says Japan's first female rakugo performer, Tsuyu no Miyako, joined in March 1974 in the Kamigata tradition. In Tokyo, one article says there were once just two women, and Nikkan Gendai reports that of the four new shin'uchi of spring 2022, two were women.</p>

    <h2 id="stories">The Stories<span class="h2-jp">古典落語の名作</span></h2>
    <p>The Japanese embassy's leaflet says there is a canon of several hundred traditional stories still performed today, some of them 400 years old. The same story sounds different with each teller. A few that you will meet:</p>
    <ul>
      <li><strong>Jugemu (<span class="jp">寿限無</span>):</strong> a father cannot choose a name for his baby and gives him every auspicious name the priest offered, so the boy's name is absurdly long. In one version, a playmate's bump heals before anyone has finished reciting it. Wikipedia says the story is often used to train rakugo performers.</li>
      <li><strong>Manju Kowai (<span class="jp">饅頭こわい</span>, &ldquo;Scared of Manju&rdquo;):</strong> Wikipedia describes a group of young men trying to scare off a boaster. The punchline, as told in the well-known version, turns on a cup of hot tea, according to the Akane-banashi fan wiki.</li>
      <li><strong>Meguro no Sanma:</strong> a naive lord discovers the pleasure of a commoners' dish, a grilled fish, per Wikipedia.</li>
      <li><strong>Botan Dōrō:</strong> a ghost story, which shows that rakugo is not only comedy.</li>
    </ul>
    <p>A Wikipedia-derived reference sorts stories into comic (<em>otoshi-banashi</em>), human-interest (<em>ninjō-banashi</em>) and theatrical tales including ghost stories. Because the art is oral, the same story can be tightened or softened by each performer, which is why people go back to hear a favorite story from different voices.</p>

    <h2 id="yose">The Yose Theaters<span class="h2-jp">寄席</span></h2>
    <p>A <em>yose</em> (<span class="jp">寄席</span>) is the theater where rakugo and related acts are staged, and the word comes from a place where people gather, per the Ibasen guide. Programs run in three 10-day blocks each month, and each block has its own lineup. Between the rakugo performers come <em>iromono</em>, variety acts such as manzai comedy, magic, juggling and paper-cutting, and Ibasen says the order runs from the opening rakugo through variety acts to the headliner, a shin'uchi. You can, in the words of the Tokyo Metropolitan Government's guide, come at any time and stay as long as you like.</p>
    <p>Tokyo has four regular yose, and Osaka has Tenma Tenjin Hanjōtei, according to Nippon.com.</p>
    <ul>
      <li><strong>Suzumoto Engeijō, Ueno:</strong> founded 1857, says FUN! JAPAN, at 2-7-12 Ueno, Taito, about a one-minute walk from Ueno-hirokōji Station (San-tatsu) or about ten minutes from Ueno Station (FUN! JAPAN). Tabi-mag says that, with few exceptions, only performers of the Rakugo Association appear here. {ext(SUZ,'Official site (Japanese)','rakugo_official_suzumoto')}</li>
      <li><strong>Shinjuku Suehirotei:</strong> 3-6-12 Shinjuku, a four-minute walk from Shinjuku-sanchōme Station. San-tatsu says it opened in 1946, is the only wooden regular yose in Tokyo, and in 2011 became the first local cultural property of Shinjuku ward. The official page lists day shows from 12:00 to 16:15 and evening shows from 16:45 to 20:30. {ext(SUE,'Official site (Japanese)','rakugo_official_suehirotei')}</li>
      <li><strong>Asakusa Engei Hall:</strong> 1-43-12 Asakusa. Mapple says two rakugo associations perform here in turn, and FUN! JAPAN adds that manzai, paper-cutting and magic share the bill. The official ticket page gives 11:40 to 16:30 and 16:40 to 21:00. {ext(ASK,'Official ticket page (Japanese)','rakugo_official_asakusa')}</li>
      <li><strong>Ikebukuro Engeijō:</strong> in the El Cruze building, 1-23-1 Nishi-Ikebukuro, a three-minute walk from Ikebukuro Station. Hours change with the ten-day block. {ext(IKE,'Site (Japanese)','rakugo_official_ikebukuro')}</li>
    </ul>
    {f_suz}
    {f_asa}
    <p>Times and fees are reported differently across sources, so open the official page before you go. The ones I checked are in Japanese only.</p>
    {CALL}
      <strong>Plan your rakugo trip.</strong> Tickets are sold at each theater's window, so I do not link them. For the rest of the trip: <a href="{VI}" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_rakugo_local')">browse rakugo and Edo-culture experiences on Viator</a> (I have not tried these, so check the details), or <a href="{EX_TK}" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','expedia_rakugo_tokyo')">find a hotel in Tokyo</a>.
    </div>

    <h2 id="tickets">Tickets and Manners<span class="h2-jp">料金とマナー</span></h2>
    <p>Older guides say a yose ticket costs about &yen;2,000 to &yen;3,000, but prices have risen, so use the theater's own page. The official Asakusa Engei Hall ticket page lists, for a regular program, an adult fee of &yen;3,500, &yen;2,500 from 18:00 and &yen;2,000 from 19:00; students &yen;2,500, &yen;2,000 and &yen;1,500; children &yen;1,500; and &yen;4,000 for an adult at a special program. Suzumoto Engeijō's site notes a fee revision in June 2025. On Suehirotei's page, special programs such as the New Year run cost &yen;4,000 with no evening discount, and on ordinary days it lists evening discounts of &yen;3,000 from about 18:00 and &yen;2,000 after the intermission; I could not find its regular adult fee on the page I read.</p>

    {f_sue17}
    <ul>
      <li><strong>Buying:</strong> at the window on the day. Asakusa says advance reservations are only for groups of 10 or more, and evening-discount tickets are sold on the day only. Seats are usually unassigned, as Ibasen says.</li>
      <li><strong>Staying:</strong> Asakusa has no seat turnover, so you may stay until the end, but re-entry is not allowed.</li>
      <li><strong>Phones and photos:</strong> silence your phone. Photography and recording are prohibited (FUN! JAPAN).</li>
      <li><strong>Food:</strong> many yose allow a bento and a drink; avoid strong smells and do not overdo the alcohol (Ibasen).</li>
      <li><strong>Moving around:</strong> if you must leave or arrive, do it between performers, not during one (Ibasen).</li>
    </ul>

    <h2 id="english">Rakugo in English<span class="h2-jp">英語落語</span></h2>
    <p>If you do not speak Japanese, start here. Katsura Sunshine, who trained under Katsura Bunshi VI, is the first Western performer of Kamigata rakugo. The Japanese government's magazine says he became the first foreign-born professional rakugo performer in nearly a century, and the embassy leaflet says only the second in the history of Japan. Metropolis describes his shows as given entirely in English, and Tokyo Updates quotes him saying that he performs every month.</p>
    <p>His Tokyo venue is Asakusa Mokubatei, 2-7-5 Asakusa, which his site describes as about a minute's walk from Sensō-ji. The page I saw showed one date, a Sunday evening show in February, with no year, and a one-hour length; I could not see ticket prices. Check {ext(LOL,'his official page','rakugo_english_sunshine')} for the current schedule. Sakura's guide adds that some shows offer English subtitles or explanations, and that an English Rakugo Association holds regular shows in Tokyo.</p>

    <h2 id="anime">Meet the World Through Anime<span class="h2-jp">アニメで知る落語</span></h2>
    <p>The easiest way into the rakugo world may be a story. <em>Akane-banashi</em> follows a high-school girl who aims for the highest rank, and the anime brought many new viewers to the art. Season 1 ran in the spring of 2026 and season 2 starts in Japan on 9 January 2027. Every term you have just read, from <em>zenza</em> to <em>shin'uchi</em>, appears in it, and the series performs real classic stories. {link('/anime/akane-banashi/','Read the Akane-banashi guide','rakugo_to_akane_anime')} for where to watch, which details are real, and which are the manga's own.</p>
    <p>FUN! JAPAN also names <em>Shōwa Genroku Rakugo Shinjū</em> (an anime about two contrasting performers), <em>Joshiraku</em> (a comedy about five female performers) and <em>My Master Has No Tail</em> (a manga about Kamigata rakugo) as other gateways.</p>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくあるご質問</span></h2>

    <div class="faq-stack">

{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">むすびに</span></h2>
    <p>If you remember one thing, remember that you do not need a ticket plan. The yose is a place you can walk into, sit down in and leave an hour later, and the whole art fits in a fan and a towel. Pick a theater, check its page, and go on a weekday evening when the discounted tickets are on sale.</p>
    <p>For more on Japan's stage arts, see our {link('/culture/kabuki/','kabuki guide','rakugo_to_kabuki_b')} and {link('/culture/noh/','noh guide','rakugo_to_noh_b')}.</p>

    <div class="closing-block">
      <span class="torii">&#127754;</span>
      <p>A cushion, a fan, a hand towel, and a world that appears when he turns his head.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/anime/akane-banashi/" onclick="trackEvent('click','internal','related_rakugo_to_akane')">
          <div class="related-card-label">SACRED JAPAN ／ ANIME</div>
          <div class="related-card-title">&#127916; Akane-banashi Guide →</div>
          <div class="related-card-desc">The anime that brings the rakugo world to life, with season 2 from January 2027.</div>
        </a>
        <a class="related-card" href="/culture/kabuki/" onclick="trackEvent('click','internal','related_rakugo_to_kabuki')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127917; Kabuki Guide →</div>
          <div class="related-card-desc">The painted, spectacular sibling in Edo's theater world.</div>
        </a>
        <a class="related-card" href="/culture/noh/" onclick="trackEvent('click','internal','related_rakugo_to_noh')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127917; Noh Guide →</div>
          <div class="related-card-desc">The slower, older stage art of masks and ghosts.</div>
        </a>
        <a class="related-card" href="/culture/sumo/" onclick="trackEvent('click','internal','related_rakugo_to_sumo')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#129474; Sumo Guide →</div>
          <div class="related-card-desc">Another Edo crowd-pleaser with Shinto at its core.</div>
        </a>
        <a class="related-card" href="/culture/manga-anime-history/" onclick="trackEvent('click','internal','related_rakugo_to_manga')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128214; Manga &amp; Anime History →</div>
          <div class="related-card-desc">Where Japan's picture-story tradition began.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {ext(WIKI,'Wikipedia: Rakugo','rakugo_src_wiki')} and {ext(WJUG,'Jugemu','rakugo_src_jugemu')}; {ext(KYO,'Kyoto Travel','rakugo_src_kyoto')}; {ext(FUN,'FUN! JAPAN','rakugo_src_fun')}; {ext(IBA,'Ibasen','rakugo_src_ibasen')}; {ext(TMG,'Tokyo Metropolitan Government','rakugo_src_tmg')}; {ext(NIP,'Nippon.com','rakugo_src_nippon')}; {ext(TUP,'Tokyo Updates','rakugo_src_tokyoupdates')}; {ext(LOL,'Katsura Sunshine','rakugo_src_sunshine')}; {ext(JT,'Japan Times, 2008','rakugo_src_jt')}; {ext(TOJ,'Time Out Tokyo (Japanese)','rakugo_src_timeout')}; {ext(IJW,'Into Japan Waraku (Japanese)','rakugo_src_ijw')}; {ext(KOTO,'Kotobank (Japanese)','rakugo_src_kotobank')}; {ext(TOSHIN,'Toshin (Japanese)','rakugo_src_toshin')}; {ext(ALLA,'All About (Japanese)','rakugo_src_allabout')}; {ext(STARK,'Stark, naming conventions','rakugo_src_stark')}; {ext(EXC,'Excite News (Japanese)','rakugo_src_excite')}; {ext(JPR,'J-Prime (Japanese)','rakugo_src_jprime')}; {ext(NKG,'Nikkan Gendai (Japanese)','rakugo_src_nikkan')}; {ext(ATJ,'Asian Theatre Journal','rakugo_src_atj')}; {ext(TABI,'Tabi-mag (Japanese)','rakugo_src_tabimag')}; {ext(MAP,'Mapple (Japanese)','rakugo_src_mapple')}; {ext(SANT,'San-tatsu (Japanese)','rakugo_src_santatsu')}; {ext(SAK,'Sakura','rakugo_src_sakura')}; {ext(METRO,'Metropolis','rakugo_src_metropolis')}; {ext(EMB,'Embassy of Japan leaflet','rakugo_src_embassy')}; {ext(HLJ,'Highlighting Japan','rakugo_src_hlj')}; {ext(AKW,'Akane-banashi fan wiki','rakugo_src_fandom')}; {ext(HONC,'Honcierge (Japanese)','rakugo_src_honcierge')}. Fees and times were read in late December 2026 and early January 2027 and can change.</p>

  </article>

</main>"""

t=open(f'{R}/_tools/culture/tea.py',encoding='utf-8').read()
tail=t[t.index("s=open(f'{R}/culture/omamori-guide"):]
tail=tail.replace('<div class="hero-bg-kanji">茶道</div>','<div class="hero-bg-kanji">落語</div>')
tail=tail.replace('<h1>The Japanese <em>Tea Ceremony</em> Guide</h1>','<h1><em>Rakugo</em>: Japan\'s Comic Storytelling Guide</h1>')
tail=tail.replace('<div class="hero-jp">茶道ガイド</div>','<div class="hero-jp">落語ガイド</div>')
tail=tail.replace('What Happens, What to Do as a Guest, and Where to Try It','One Storyteller, a Fan and a Hand Towel: Ranks, Yose Theaters and English Shows')
tail=tail.replace('Tea Ceremony Guide','Rakugo Guide')
tail=tail.replace('guide_tea','guide_rakugo').replace('viator_guide_tea_sticky','viator_guide_rakugo_sticky').replace('japanese+tea+ceremony','rakugo')
tail=re.sub(r'(<meta name="keywords" content=")[^"]*(")',r'\1rakugo, rakugo guide, yose, Tokyo yose, Suehirotei, Asakusa Engei Hall, Suzumoto Engeijo, shin\'uchi, futatsume, zenza, English rakugo, Katsura Sunshine, Akane-banashi\2',tail)
tail=tail.replace('"datePublished":"2026-11-08","dateModified":"2026-11-08"','"datePublished":"2027-01-02","dateModified":"2027-01-02"')
exec(tail)
