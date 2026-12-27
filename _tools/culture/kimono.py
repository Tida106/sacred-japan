import sys, os
sys.path.insert(0, '/home/claude/sacred-japan/_tools/culture')
from shinobi_common import *

S = 'kimono'
U = '/mnt/user-data/uploads/'
# photo bodies (800x532 originals, not enlarged): key -> source (skipped if source is gone, existing images are kept)
PH = {'blue-bow': 'ba5f3952-image.jpg', 'pink-sash': '6532afb8-image.jpg', 'cream-embroidery': '82bc8a4d-image.jpg',
      'furisode-crowd': 'c1051943-image.jpg', 'gold-obi': '3f14a93b-image.jpg'}
# NOTE: confirmed by file size + thumbnail against the Commons screenshots (see CLAUDE.md)
PH = {'blue-bow': '3f14a93b-image.jpg', 'pink-sash': '6532afb8-image.jpg', 'cream-embroidery': '82bc8a4d-image.jpg',
      'furisode-crowd': 'c1051943-image.jpg', 'gold-obi': 'ba5f3952-image.jpg'}
avail = {k: U + v for k, v in PH.items() if os.path.exists(U + v)}
if avail: copy_photos(S, avail, maxw=800)

WK = 'https://en.wikipedia.org/wiki/Kimono'
GA1 = 'https://artsandculture.google.com/story/fAUh_b5tmtiXKw'
GA2 = 'https://artsandculture.google.com/exhibit/4gKCOL4nVSotIw'
KW = 'https://web-japan.org/kidsweb/virtual/kimono/kimono03.html'
TW = 'https://www.tokyoweekender.com/art_and_culture/fashion/complete-guide-to-japanese-kimono/'
SK = 'https://sakura.co/blog/womens-kimono-everything-you-need-to-know'
AA = 'https://allabout-japan.com/en/article/4990'
JS = 'https://daily.jstor.org/the-surprising-history-of-the-kimono/'
GOV = 'https://gov-online.go.jp/eng/publicity/book/hlj/html/202009/202009_01_en.html'
EMB = 'https://www.az.emb-japan.go.jp/files/000180824.pdf'
WIKI_CAD = 'https://en.wikipedia.com/wiki/Genbuku'
LJ_SJ = 'https://livejapan.com/th/in-tokyo/in-pref-tokyo/in-shinjuku/article-a0000771'
KP = 'https://www.kanpai-japan.com/lifestyle/seijin-no-hi'
TWC = 'https://www.tokyoweekender.com/art_and_culture/history/coming-of-age-day-celebrating-the-big-2-0-in-japan/'
WAR = 'https://waraku-kimono.jp/en/?p=39092'
YUME = 'https://www.en-kyoto.yumeyakata.com/?p=170'
LJ_R = 'https://livejapan.com/th/in-kansai/in-pref-kyoto/in-gion_kawaramachi_kiyomizu-dera-temple/article-a2000499/'
EWR = 'https://ewha-yifu.com/en/shops/kyoto-area/kyoto-how'
EWT = 'https://ewha-yifu.com/en/after-rental'
EWB = 'https://ewha-yifu.com/en/blog/kyoto-info/2205/'
OKA = 'https://www.okamoto-kimono.com/column_en/6158'
VEL = 'https://www.veltra.com/en/asia/japan/kyoto/a/121066'
JPL = 'https://japlanease.com/can-foreigners-wear-kimono-japan/'
KLK = 'https://www.klook.com/blog/best-kimono-experiences-japan'
TW2 = 'https://www.tokyoweekender.com/?p=266693'
VI_R = viator('Kyoto+kimono+rental')
VI_T = viator('Kyoto+tea+ceremony')
EX = 'https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DKyoto&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8'

CAPST = 'font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;'
BYSA2L = ext("https://creativecommons.org/licenses/by-sa/2.0/", "CC BY-SA 2.0", "kimono_lic")
CMQ = ext("https://commons.wikimedia.org/w/index.php?search=Color+and+pattern+printed+on+a+kimono+January+2009&title=Special:MediaSearch&type=image", "Wikimedia Commons", "kimono_src_commons")
def cred(flickr): return f'<a href="https://www.flickr.com/photos/34179009@N07/{flickr}/" target="_blank" rel="noopener">musumemiyuki</a> (Flickr), 18 January 2009, {BYSA2L}, via {CMQ} (resized)'
def pfig(src, alt, desc, flickr, mw=800, hero=False):
    st = f'margin:0 auto 48px;max-width:{mw}px;' if hero else f'margin:36px auto;max-width:{mw}px;'
    ld = 'eager' if hero else 'lazy'
    return (f'<figure style="{st}">\n      <picture><source srcset="/culture/{S}/images/{src}.webp" type="image/webp"><img src="/culture/{S}/images/{src}.jpg" alt="{alt}" loading="{ld}" width="800" height="532" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>\n      <figcaption style="{CAPST}">{desc}<br>{cred(flickr)}</figcaption>\n    </figure>')

f_hero = pfig('blue-bow', "Back view of a young woman in a turquoise furisode with white flowers and large pink, yellow and orange round blossoms, a white ribbon tied in a bow across the back and a wide obi folded behind her, with a crowd of other kimono around her",
  "The back of a turquoise furisode in a crowd, with a white ribbon tied in a bow and large round flowers on the sleeves. You rarely see the back of a kimono on a museum wall, but the back is where much of the work is.", '3209667728', hero=True)
f_crowd = pfig('furisode-crowd', "Young women seen from behind in a crowd, wearing a cream kimono with pink chrysanthemum-like flowers, a red kimono with white and purple cherry blossoms and gold touches, a magenta kimono and a mustard kimono, one with a purple gradient hakama",
  "A crowd of young women in kimono: cream with large pink flowers, red with cherry blossoms and a trail of gold, deep magenta, mustard yellow, and a purple gradient skirt that looks like a hakama. Every back is a different color story.", '3206245208')
f_pink = pfig('pink-sash', "Close-up of a pink kimono with white and pink flowers, green leaves and gold flecks, a white bow, a cream obi printed with cherry blossoms and a band of lavender petals, against a red background",
  "A close-up of a pink kimono: white and pink flowers with green leaves, a band of lavender petals, cherry blossoms on a cream obi and a white bow, with specks of gold scattered over the silk. I read the gold as printed or foil detail, but I cannot tell the technique from a photograph.", '3215550580')
f_cream = pfig('cream-embroidery', "Close-up of an ivory kimono with a woven diamond pattern, embroidered red leaves with a dotted band, pink chrysanthemum-like flowers and a pale blue leaf, with a white band across the shoulder",
  "An ivory kimono with a woven diamond pattern in the cloth itself, then embroidery on top: red leaves, a dotted panel, pink chrysanthemum-like flowers, a pale blue leaf and gold-colored outlining. A white band crosses the shoulder; I do not know its name.", '3225655728')
f_gold = pfig('gold-obi', "Close-up of a gold obi with a scalloped panel holding red and purple chrysanthemums, a blue and orange bird or butterfly and a pale pink flower, folded over a cream-yellow kimono",
  "A gold obi with a scalloped panel inside it: red and purple chrysanthemum-like flowers, a blue and orange motif at the top that I read as a bird or butterfly, and soft pink and violet leaves. The cloth looks woven with metallic gold thread, though I cannot confirm that from a photo.", '3205949480')

faqs = [
("What is the difference between a kimono and a yukata?",
 "A yukata is the casual, thin cotton version, worn to summer festivals and hot-spring towns; the name is usually explained as &ldquo;bath clothing.&rdquo; A kimono is made of heavier fabric, often silk, and covers a range of formality. If you rent in summer, you may be offered a yukata instead."),
("Which way do you close a kimono?",
 "Left side over right, as you look down at yourself. Right over left is how the dead are dressed for a funeral, and several sources call it the one mistake to avoid. A quick check: the collar should make a &ldquo;Y&rdquo; shape at your chest."),
("Can foreigners wear a kimono in Japan?",
 "Yes. Rental shops in Kyoto and Tokyo are built around tourists, and a Japlanease article that asked six people found all six comfortable with it. The respectful approach is to wear it correctly, treat the clothes carefully and follow the manners of the place you visit."),
("How much does a kimono rental in Kyoto cost?",
 "Prices I found listed ran from about &yen;3,000 to &yen;4,000 for a standard plan, including dressing, with hair styling sometimes extra. A shop's own 2026 price page lists &yen;3,278 to &yen;4,048 including tax, and a furisode from about &yen;32,780. Check what is included and the return time on the shop's page."),
("What is a furisode?",
 "A long-sleeved formal kimono for unmarried women. It is the classic outfit for Coming of Age Day, when it appears in crowds across Japan."),
("When is Coming of Age Day?",
 "The second Monday of January. In 2026 it fell on 12 January; by the same rule, 2027 is 11 January. Many people wear furisode to the ceremony, so if you are in Japan then, expect to see them."),
("Can I wear a kimono to a shrine or temple?",
 "Yes, and many rental shops are placed near Kyoto's best-known ones. Kimono suits the setting, but its tight wrap makes steps and slopes slower, so walk in small steps and allow extra time."),
]
faq_html, faq_ld = faq_blocks(faqs)

main = f'''<main>

  {f_hero}

  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#what">What a Kimono Is, and a Short History</a></li>
      <li><a href="#types">Types of Kimono by Formality</a></li>
      <li><a href="#furisode">Furisode and Coming of Age Day</a></li>
      <li><a href="#children">Children's Kimono: 7-5-3 Festival (Shichi-Go-San)</a></li>
      <li><a href="#patterns">Reading the Patterns and the Obi</a></li>
      <li><a href="#wear">How a Kimono Is Worn</a></li>
      <li><a href="#rent">Renting a Kimono in Kyoto</a></li>
      <li><a href="#tips">Tips for a Day in Kimono</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">Stand in any crowd on the second Monday of January and the kimono will not look like clothes. They look like a field of flowers that happens to be walking: pink, red, turquoise, mustard, each back a different design, each sleeve long enough to swing as the wearer turns. The first time I saw it as a child I thought it was a festival. It was only a Monday.</p>
      <p>As a licensed guide, I am asked about kimono almost as often as about shrines: what are the types, which side closes over which, can a visitor wear one, and what should it cost? This guide answers those questions, shows how to read the patterns in five photographs, and ends with practical tips for renting one in Kyoto.</p>
    </section>

    <h2 id="what">What a Kimono Is, and a Short History<span class="h2-jp">着物とは</span></h2>
    <p>The word kimono means roughly &ldquo;wearing thing,&rdquo; and, as {ext(JS,'a JSTOR Daily article','kimono_src_jstor')} points out, the garment was not always called that: it took the name only from the Meiji period (1868&ndash;1912) onwards. The {ext(WK,'Wikipedia article on kimono','kimono_src_wiki')} describes it as a wrapped-front garment with square sleeves and a rectangular body, worn left side over right and traditionally held with a broad sash called an <strong>obi</strong>. Before the Edo period, garments that resembled the modern kimono were called <em>kosode</em>, &ldquo;small sleeves.&rdquo;</p>
    <p>A few turning points, from the sources I checked:</p>
    <ul>
      <li><strong>Heian period (794&ndash;1185):</strong> court dress grew wider and layered, ending in the twelve-layered <em>junihitoe</em> ({ext(GA2,'Google Arts &amp; Culture','kimono_src_gaculture2')}).</li>
      <li><strong>Edo period (1603&ndash;1867):</strong> kimono fashion bloomed on the base of the kosode, as the professor interviewed by {ext(GOV,'the government of Japan','kimono_src_govonline')} puts it, with women&rsquo;s obi becoming wider and more decorative ({ext(EMB,'Embassy of Japan PDF','kimono_src_emb')}).</li>
      <li><strong>Meiji period onward:</strong> Western clothing spread with modernization and the chances to wear kimono shrank, though the same interview says that in the last decade or so more young people find it interesting again.</li>
    </ul>
    <p>That last point is why you will see kimono both at traditional ceremonies and on fashionable young people, who sometimes wear them over Western clothes.</p>

    <h2 id="types">Types of Kimono by Formality<span class="h2-jp">着物の種類</span></h2>
    <p>Kimono are ranked by occasion, and the differences are in the cut of the sleeves, the placement of the pattern and the number of family crests (<em>mon</em>). Here are the types you will meet most, drawn from {ext(GA1,'Google Arts &amp; Culture','kimono_src_gaculture1')}, {ext(KW,'Kids Web Japan','kimono_src_kidsweb')}, {ext(TW,'Tokyo Weekender','kimono_src_tw')} and {ext(SK,'Sakura','kimono_src_sakura')}.</p>
    <ul>
      <li><strong>Yukata:</strong> the casual cotton kimono for summer festivals and baths. The lowest rank.</li>
      <li><strong>Komon (&ldquo;fine pattern&rdquo;):</strong> casual everyday silk with a small pattern repeated across the whole cloth, with no strict layout rules.</li>
      <li><strong>Houmongi (&ldquo;visiting wear&rdquo;):</strong> semi-formal. Its design runs continuously over the chest, shoulder, sleeves and skirt, and it carries one or three family crests.</li>
      <li><strong>Tomesode:</strong> the most formal kimono of married women, with shorter sleeves, five family crests and a pattern only on the lower half. It comes in black (<em>kuro</em>) and colored (<em>iro</em>) versions.</li>
      <li><strong>Furisode:</strong> the long-sleeved formal kimono for unmarried women, described below.</li>
      <li><strong>Children's festival dress:</strong> hifu, hakama and children's kimono for Shichi-Go-San; see {link('/culture/shichi-go-san/','our guide','kimono_to_ssg3')}.</li>
      <li><strong>Shiromuku:</strong> the pure white kimono of a bride, whose color signifies the start of a journey ({ext(KW,'Kids Web Japan','kimono_src_kidsweb2')}).</li>
    </ul>
    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>The quick rule:</strong> the longer the sleeve and the more elaborate the pattern, the more it says &ldquo;celebration.&rdquo; The more crests, the more formal.
    </div>

    <h2 id="furisode">Furisode and Coming of Age Day<span class="h2-jp">振袖と成人の日</span></h2>
    <p>The photographs on this page show this garment. A <strong>furisode</strong> has long hanging sleeves: Sakura gives roughly 80 cm for the short <em>kofurisode</em>, and sleeves that nearly reach the floor for the full <em>ofurisode</em>. Live Japan explains that the long sleeve signals the wearer is single and an adult, which is why it is the usual garment for Coming of Age Day.</p>
    <p><strong>Coming of Age Day</strong> (成人の日, <em>Seijin no Hi</em>) is held on the second Monday of January. {ext(WIKI_CAD,'Wikipedia','kimono_src_wiki_cad')} gives 12 January for 2026, so by the same rule it is 11 January 2027. Ceremonies (<em>seijin-shiki</em>) are held in city and prefectural offices; {ext(KP,'Kanpai Japan','kimono_src_kanpai')} says they last under an hour, and that the furisode has become the symbol of the day. Age is a point on which sources disagree: the legal age of majority was lowered to 18 in 2022, as {ext(TWC,'Tokyo Weekender','kimono_src_twcad')} notes, while {ext(LJ_SJ,'Live Japan','kimono_src_ljsj')} and others still describe invitations to those who turn twenty in a given year. Which age a town invites varies, so I would ask the local office if it matters to you.</p>

    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>About the photos on this page:</strong> all five were taken on 18 January 2009 by the Flickr photographer musumemiyuki. Their Commons descriptions say only &ldquo;color and pattern printed on a kimono,&rdquo; so I describe what is visible and do not name the event.
    </div>

    {f_crowd}

    <p>This crowd shows the range: the long-sleeved red with a trail of cherry blossoms, the cream with large pink flowers, and, I think, a purple gradient hakama at the right edge. A hakama is the pleated divided skirt more often seen at graduations than at coming-of-age ceremonies, so I will not guess at the occasion.</p>

    {f_pink}

    <h2 id="children">Children's Kimono: 7-5-3 Festival (Shichi-Go-San)<span class="h2-jp">七五三</span></h2>
    <p>Kimono is not only for adults. Every November, children of three, five and seven put on their first formal kimono or hakama for <strong>Shichi-Go-San</strong> (七五三), a festival of thanks and prayer for a child's growth held on 15 November. Three-year-old girls often wear a padded vest over the kimono; seven-year-old girls tie a full obi for the first time. It is the one time of year when you can see small children in full formal dress filling shrine grounds. Our {link('/culture/shichi-go-san/','Shichi-Go-San guide','kimono_to_ssg')} explains the ages, the history, the thousand-year candy and where to watch respectfully.</p>

    <h2 id="patterns">Reading the Patterns and the Obi<span class="h2-jp">柄と帯</span></h2>
    <p>Kimono patterns are not decoration alone; most motifs carry a season or a meaning. Cherry blossoms are spring, and chrysanthemums are autumn, though both appear on formal kimono because the flower is auspicious. I will not give you a dictionary of meanings from a single photo, but I can point to what to look for.</p>
    <p><strong>The weave itself.</strong> In the ivory kimono below, the cloth carries a woven diamond pattern before any embroidery is added. Kyoto's Nishijin district is the weaving center behind many kimono and obi; {ext(GA2,'Google Arts &amp; Culture','kimono_src_gaculture3')} lists gold brocade, damask, figured satin and velvet among its styles. You can learn the district itself in our {link('/crafts/','traditional crafts guide','kimono_to_crafts')}.</p>

    {f_cream}

    <p><strong>The obi.</strong> The sash is where a kimono shows off. It was once simply a belt, on which warriors hung swords; it grew wide and decorative over the Edo period. In the photograph below, the gold obi holds a scalloped panel of flowers, which is a typical way of framing a pattern.</p>

    {f_gold}

    <h2 id="wear">How a Kimono Is Worn<span class="h2-jp">着方の基本</span></h2>
    <p>A kimono is dressed in layers, with a long under-kimono (<em>nagajuban</em>) first, then the kimono, then ties, then the obi. You do not need to learn the sequence to rent one, because staff dress you, but a few rules are worth knowing:</p>
    <ul>
      <li><strong>Left over right.</strong> Both the under-kimono and the kimono close with the left side over the right. {ext(WK,'Wikipedia','kimono_src_wiki2')} says right over left is for the deceased. A trick from {ext(TW2,'Tokyo Weekender','kimono_src_tw2')} is to check that the collar makes a &ldquo;Y.&rdquo;</li>
      <li><strong>The obi knot goes at the back.</strong> {ext(KLK,'Klook','kimono_src_klook')} lists this with wearing the under-kimono first and wearing white socks (<em>tabi</em>), not bare feet.</li>
      <li><strong>Footwear.</strong> Rentals come with <em>zori</em> sandals and a small bag.</li>
    </ul>

    <h2 id="rent">Renting a Kimono in Kyoto<span class="h2-jp">京都で着物をレンタル</span></h2>
    <p>Kyoto has dozens of rental shops; one rental site says plans start from about &yen;1,980, and {ext(LJ_R,'Live Japan','kimono_src_ljr')} lists a standard plan at about &yen;3,000 including tax. I have not rented from these, so treat the following as examples of what is listed, and check each page.</p>
    <ul>
      <li><strong>Waraku</strong> lists on {ext(WAR,'its price page (July 2026)','kimono_src_waraku')}: student and group plans &yen;3,278, full set and men&rsquo;s plans &yen;4,048, couples &yen;7,150 (all including tax), with dressing and women&rsquo;s hair styling in every plan, and a furisode from &yen;32,780 at the Gion shop.</li>
      <li><strong>Yumeyakata (Gojo shop)</strong> lists a standard plan at &yen;5,280, shown at a campaign price of &yen;4,180 for 9am&ndash;4pm bookings until 30 December 2025, free size only (height 150&ndash;167 cm, hip under 95 cm) and a return by 5:30pm (see {ext(YUME,'its page','kimono_src_yume')}). This is old, so check the current plan.</li>
    </ul>
    <p>What is usually included: kimono, obi, under-garments, tabi, zori, a bag and dressing; hair accessories or hair styling are sometimes extra ({ext(EWR,'a Kyoto rental shop','kimono_src_ewr')} says accessories often cost &yen;300&ndash;500 extra). Stains or damage can cost extra: one shop lists &yen;3,240&ndash;12,960 on {ext(VEL,'Veltra','kimono_src_veltra')}. Shops fill up in cherry blossom season (March) and in the autumn foliage season (November), so book early.</p>
    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>Book ahead:</strong> {aff(VI_R,'Compare Kyoto kimono rentals on Viator','kimono_cta_rent')}. Check what is included, the return time and the size range. Staying in Kyoto? {aff(EX,'Search Kyoto hotels on Expedia','kimono_expedia_kyoto')}.
    </div>

    <h2 id="tips">Tips for a Day in Kimono<span class="h2-jp">着物で歩くコツ</span></h2>
    <ul>
      <li><strong>Take small steps.</strong> A kimono wraps your legs, and a Kyoto rental shop says small strides stop it from coming apart ({ext(EWT,'source','kimono_src_ewt')}).</li>
      <li><strong>Ask about the restroom before you leave.</strong> It is the most frequently asked question; the shop will show you the method, and {ext(EWB,'a guide from that shop','kimono_src_ewb')} explains it.</li>
      <li><strong>Eating:</strong> put a handkerchief over your lap so food does not stain the silk.</li>
      <li><strong>Shrines and temples:</strong> choose calm patterns and move gently; {ext(OKA,'Okamoto Kimono','kimono_src_okamoto')} has a Q&amp;A on movement and manners.</li>
      <li><strong>Is it respectful?</strong> {ext(JPL,'Japlanease','kimono_src_japlanease')} asked six people and all were happy to see visitors in kimono, as long as it is worn properly.</li>
    </ul>
    <p>A good first outing is {link('/guides/kiyomizu-dera/','Kiyomizu-dera','kimono_to_kiyomizu')} and the lanes of Higashiyama, where many shops are close by. Pair it with a {aff(VI_T,'tea ceremony','kimono_viator_tea')}, where kimono is at home.</p>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくあるご質問</span></h2>

    <div class="faq-stack">

{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">むすびに</span></h2>
    <p>If you remember one thing, remember the closing: left over right. Everything else, the sleeve, the sash, the season, follows from taking the garment seriously and wearing it gently.</p>
    <p>For more of the world that kimono belongs to, see our {link('/culture/maiko/','maiko and geiko guide','kimono_to_maiko')}, the {link('/culture/tea-ceremony/','tea ceremony guide','kimono_to_tea')} and the {link('/culture/ikebana/','ikebana guide','kimono_to_ikebana')}; for children in kimono, see {link('/culture/shichi-go-san/','Shichi-Go-San','kimono_to_ssg2')}.</p>

    <div class="closing-block">
      <span class="torii">&#127754;</span>
      <p>A white ribbon at the back, and a field of flowers walking away.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/culture/maiko/" onclick="trackEvent('click','internal','related_kimono_to_maiko')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128143; Maiko &amp; Geiko (Kyoto Geisha) Guide →</div>
          <div class="related-card-desc">The kimono worn as a profession, and how to meet a maiko.</div>
        </a>
        <a class="related-card" href="/culture/tea-ceremony/" onclick="trackEvent('click','internal','related_kimono_to_tea')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127861; Tea Ceremony Guide →</div>
          <div class="related-card-desc">Where kimono is still the natural dress.</div>
        </a>
        <a class="related-card" href="/culture/shichi-go-san/" onclick="trackEvent('click','internal','related_kimono_to_ssg')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127884; 7-5-3 Festival (Shichi-Go-San) Guide →</div>
          <div class="related-card-desc">The children's kimono festival of 15 November.</div>
        </a>
        <a class="related-card" href="/culture/ikebana/" onclick="trackEvent('click','internal','related_kimono_to_ikebana')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127800; Ikebana Guide →</div>
          <div class="related-card-desc">Japanese flower arranging, and its schools.</div>
        </a>
        <a class="related-card" href="/crafts/" onclick="trackEvent('click','internal','related_kimono_to_crafts')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127982; Traditional Crafts →</div>
          <div class="related-card-desc">The weaving and dyeing behind the cloth.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {ext(WK,'Wikipedia: Kimono','kimono_s1')}; {ext(JS,'JSTOR Daily','kimono_s2')}; {ext(GA1,'Google Arts &amp; Culture: types','kimono_s3')} and {ext(GA2,'history','kimono_s4')}; {ext(KW,'Kids Web Japan','kimono_s5')}; {ext(TW,'Tokyo Weekender','kimono_s6')}; {ext(SK,'Sakura','kimono_s7')}; {ext(GOV,'gov-online.go.jp','kimono_s8')}; {ext(WIKI_CAD,'Wikipedia: Coming of Age Day','kimono_s9')}; {ext(KP,'Kanpai Japan','kimono_s10')}; {ext(LJ_SJ,'Live Japan','kimono_s11')}; {ext(WAR,'Waraku','kimono_s12')}; {ext(EWR,'Ewha-yifu','kimono_s13')}; {ext(JPL,'Japlanease','kimono_s14')}. Photographs: musumemiyuki on Flickr via Wikimedia Commons, CC BY-SA 2.0. Rental prices are as listed when I checked, so confirm them with each shop.</p>

  </article>

</main>'''

TITLE = 'Kimono Guide: Types, Furisode, How to Wear One and Where to Rent in Kyoto'
DESC = "A licensed guide's English guide to the Japanese kimono: types from yukata to tomesode, the furisode and Coming of Age Day, how to read patterns and the obi, left over right, and how to rent one in Kyoto."
KEYWORDS = 'kimono, Japanese kimono, kimono types, furisode, yukata, tomesode, houmongi, komon, obi, Coming of Age Day, kimono rental Kyoto, how to wear a kimono, left over right'
url = finish(S, TITLE, DESC, KEYWORDS, '着物', '<em>Kimono</em> Guide', '着物ガイド',
             'Types, Furisode, How to Wear One and Where to Rent in Kyoto', 'Kimono Guide', 'guide_kimono',
             'Kyoto+kimono+rental', main, faq_ld, published='2026-12-06')
print(url)
