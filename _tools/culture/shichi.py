import sys, os
sys.path.insert(0, '/home/claude/sacred-japan/_tools/culture')
from shinobi_common import *

S = 'shichi-go-san'
SRC = '/mnt/user-data/uploads/da1344e0-image.jpg'
SRC2 = '/mnt/user-data/uploads/e4d6b411-image.jpg'
_ph = {}
if os.path.exists(SRC): _ph['girl-back'] = SRC
if os.path.exists(SRC2): _ph['chitose-ame'] = SRC2
if _ph: copy_photos(S, _ph, maxw=1200)

NP1 = 'https://www.nippon.com/en/articles/-/19483'
NP2 = 'https://www.nippon.com/en/features/jg00043/shichi-go-san.html'
WP = 'https://en.wikipedia.org/wiki/Shichi-Go-San'
JE = 'https://japan-experience.com/plan-your-trip/to-know/understanding-japan/shichi-go-san'
KWJ = 'https://web-japan.org/Kidsweb/explore/calendar/november/shichigosan.html'
GOV = 'https://gov-online.go.jp/eng/publicity/book/hlj/html/201311/201311_08_en.html'
KPJ = 'https://kanpai-japan.com/japan-lifestyle/shichi-go-san'
MTK = 'https://morethantokyo.com/?p=6608'
JA = 'https://japanactivity.com/shichi-go-san-guide'
DK = 'https://www.deepkyoto.com/shichi-go-san-a-special-ritual-for-child-health-and-longevity/'
TK = 'https://toukyo.substack.com/p/what-happens-inside-a-shinto-prayer?r=5kayng'
SG = 'https://www.shimogamo-jinja.or.jp/en/prayers/753'
JPE = 'https://www.jeepe.jp/en/articles/shichigosan-guide-1625'
SGE = 'https://www.sg.emb-japan.go.jp/JCC/E-Magazine-Nov-2021-Shichigosan.html'
TWK = 'https://www.tokyoweekender.com/art_and_culture/history/the-story-behind-the-japanese-custom-of-shichi-go-san-seven-five-three/'
BRI = 'https://www.britannica.com/topic/Shinto/Ritual-practices-and-institutions'
VI_R = viator('Kyoto+kimono+rental')
EX = 'https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DTokyo&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8'

CAPST = 'font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;'
BY2L = ext("https://creativecommons.org/licenses/by/2.0/", "CC BY 2.0", "ssg_lic")
CMQ = ext("https://commons.wikimedia.org/w/index.php?search=A+Japanese+girl+wearing+kimono+for+Shichi-go-san+September+2015&title=Special:MediaSearch&type=image", "Wikimedia Commons", "ssg_src_commons")
f_hero = f'''<figure style="margin:0 auto 48px;max-width:900px;">
      <picture><source srcset="/culture/{S}/images/girl-back.webp" type="image/webp"><img src="/culture/{S}/images/girl-back.jpg" alt="A young girl seen from behind in a magenta kimono with a red hair ornament and a large white obi bow patterned in red and purple stars, tied with a green and white tassel cord and a red sash, standing on gravel in front of a wooden shrine gate and tall trees" loading="eager" width="1200" height="674" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>
      <figcaption style="{CAPST}">A girl in a magenta kimono, seen from behind, in front of a wooden gate and tall trees (Commons file title: <em>A Japanese girl wearing kimono for Shichi-go-san, September 2015</em>). Look at the large padded obi bow, the tassel cord and the red sash: this is full festival dress, and the child is the whole point of the day.<br><a href="https://www.flickr.com/photos/7940758@N07/22578252683" target="_blank" rel="noopener">MIKI Yoshihito (#mikiyoshihito)</a> (Flickr), {BY2L}, via {CMQ} (resized)</figcaption>
    </figure>'''

BY4L = ext("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0", "ssg_lic4")
CMQ2 = ext("https://commons.wikimedia.org/w/index.php?search=Chitose-ame+2018+11+23&title=Special:MediaSearch&type=image", "Wikimedia Commons", "ssg_src_commons2")
f_candy = f'''<figure style="margin:36px auto;max-width:420px;">
      <picture><source srcset="/culture/{S}/images/chitose-ame.webp" type="image/webp"><img src="/culture/{S}/images/chitose-ame.jpg" alt="Close-up of a girl in a pink floral kimono and pink platform sandals with white tabi socks, holding a long red and white chitose ame bag printed with the characters for thousand-year candy, a rainbow and pine, bamboo and plum motifs" loading="lazy" width="1200" height="1360" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>
      <figcaption style="{CAPST}">A girl holding her chitose ame bag on a November path. The bag reads 千歳飴 (&ldquo;thousand-year candy&rdquo;) and is printed with pine, bamboo, plum and a rainbow; the corner seems to carry a photo studio's name, which I read as &ldquo;Studio Alice.&rdquo; Her pink kimono has large roses and daisies, with a frilled hem, white <em>tabi</em> socks and platform sandals. The Commons description places it on the approach to a temple in Matsudo, 23 November 2018.<br><a href="https://commons.wikimedia.org/w/index.php?search=Nesnad+Chitose-ame&amp;title=Special:MediaSearch&amp;type=image" target="_blank" rel="noopener">Nesnad</a>, 23 November 2018, {BY4L}, via {CMQ2} (resized)</figcaption>
    </figure>'''

faqs = [
("What does Shichi-Go-San mean?",
 "It means &ldquo;seven-five-three,&rdquo; the ages of the children celebrated. It is a rite of passage held on 15 November to give thanks for a child's growth and pray for health, as explained by {NP2}."),
("Which children take part?",
 "Sources agree on three-year-old girls, five-year-old boys and seven-year-old girls. Some sources add that three-year-old boys also take part, and in practice families decide for themselves."),
("When is Shichi-Go-San?",
 "Traditionally 15 November. Because it is not a public holiday, most families go on a weekend or holiday in November. By my count, 15 November 2027 is a Monday, so expect the weekends of 13&ndash;14 and 20&ndash;21 November to be the busy ones."),
("What is chitose ame?",
 "&ldquo;Thousand-year candy&rdquo;: long, thin red and white sticks given in a bag decorated with a crane and a turtle, both symbols of long life. Children usually receive it after the shrine visit."),
("Do children have to wear kimono?",
 "No. Western-style suits and dresses have become more common, and some families only take photos, though many still choose kimono and hakama."),
("Can visitors see Shichi-Go-San?",
 "Yes. In November the grounds of big shrines such as Meiji Jingu in Tokyo or Heian and Shimogamo in Kyoto are full of families in formal dress. Watch, enjoy and keep your distance; the children are there for a family rite, not as a photo subject."),
("How much does a prayer at the shrine cost?",
 "One source says the prayer fee generally ranges from &yen;5,000 to &yen;10,000, handed over in a decorated envelope, but it varies by shrine, so check the shrine's own page."),
]
faqs = [(q, a.replace('{NP2}', ext(NP2, 'Nippon.com', 'ssg_faq_nippon'))) for q, a in faqs]
faq_html, faq_ld = faq_blocks(faqs)

main = f'''<main>

  {f_hero}

  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#what">What the 7-5-3 Festival (Shichi-Go-San) Is</a></li>
      <li><a href="#history">Where the Custom Comes From</a></li>
      <li><a href="#dress">What the Children Wear</a></li>
      <li><a href="#day">What Happens on the Day</a></li>
      <li><a href="#candy">Chitose Ame: The Thousand-Year Candy</a></li>
      <li><a href="#see">Where to See It, and How to Do It Respectfully</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">Every November, shrine gravel fills with very small people in very large clothes. A three-year-old in a padded vest stares up at a priest. A five-year-old boy in a pleated hakama tries to stand still and fails. A seven-year-old girl holds her sleeves out so the sleeves do not touch the ground. In the middle, parents in suits and dresses hold a long red-and-white candy as if it were a flag.</p>
      <p>As a licensed guide, I always tell visitors who come to Japan in November to go to a big shrine on a weekend. You will not see this at any other time of year. This guide explains what Shichi-Go-San is, where it comes from, what the children wear, what happens at the shrine and how to watch politely.</p>
    </section>

    <h2 id="what">What the 7-5-3 Festival (Shichi-Go-San) Is<span class="h2-jp">七五三とは</span></h2>
    <p>Shichi-Go-San (七五三) literally means &ldquo;seven-five-three.&rdquo; The {ext(WP,'Wikipedia article','ssg_src_wiki')} calls it a traditional rite of passage and festival day for three- and seven-year-old girls, five-year-old boys and sometimes three-year-old boys, held every year on 15 November to celebrate the growth and well-being of young children. The {ext(KWJ,'Kids Web Japan','ssg_src_kidsweb')} page describes it simply as a day of prayer for the healthy growth of young children.</p>
    <p>It is not a national holiday, so most families go on the weekend just before or after the 15th, and {ext(NP2,'Nippon.com','ssg_src_nippon2')} adds that it is now often celebrated on weekends and holidays throughout November. {ext(TWK,'Tokyo Weekender','ssg_src_tw')} notes that families can in practice visit any time in the month, while 15 November remains the main date.</p>
    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>The quick version:</strong> girls at 3 and 7, boys at 5 (and sometimes 3). A shrine visit, a prayer, formal clothes, photographs and a long red-and-white candy.
    </div>

    <h2 id="history">Where the Custom Comes From<span class="h2-jp">由来</span></h2>
    <p>The sources I checked agree on a few points, and differ on others, so here they are with their limits:</p>
    <ul>
      <li><strong>Lucky numbers.</strong> The ages 3, 5 and 7 fit East Asian numerology, in which odd numbers are lucky ({ext(WP,'Wikipedia','ssg_h1')}).</li>
      <li><strong>Why these ages.</strong> In a time of high infant mortality, reaching 3, 5 and 7 was a reason to give thanks, according to {ext(JE,'Japan Experience','ssg_h2')}.</li>
      <li><strong>The 15th.</strong> Wikipedia says the practice was set to the 15th during the Kamakura period, and that the date is said to have become fixed after the fifth Tokugawa shogun, Tsunayoshi, held rites for his son Tokumatsu on that day. Japan Experience dates that to 15 November 1681 and says it is &ldquo;widely believed&rdquo;; I would treat it as a popular account.</li>
      <li><strong>Ordinary families.</strong> {ext(NP1,'Nippon.com','ssg_h3')} says the custom grew popular among ordinary families from the Meiji era (1868&ndash;1912), becoming today's nationwide tradition.</li>
    </ul>
    <p>The three ages are also linked to three older ceremonies among the elite. In the description given by {ext(JA,'Japan Activity','ssg_h4')}, age 7 for girls is <em>obitoki</em>, when the soft cord that tied the kimono is replaced by a proper stiff obi. One popular source adds that children in samurai families had their heads shaved until three and that boys first wore a hakama at five; I would treat those details as the common explanation and not as settled history.</p>

    <h2 id="dress">What the Children Wear<span class="h2-jp">晴れ着</span></h2>
    <p>Most children wear formal kimono, but not always. The {ext(SGE,'Japan Cultural Centre Singapore magazine','ssg_d1')} notes that Western-style suits and dresses have become more common, though most parents still choose traditional dress; {ext(NP1,'Nippon.com','ssg_d2')} notes that some families skip the shrine and take photos only, and others visit in suits and dresses.</p>
    <ul>
      <li><strong>Three-year-old girls</strong> often wear a padded vest called <em>hifu</em> over the kimono, and, according to {ext(DK,'Deep Kyoto','ssg_d3')}, it is often their first formal Japanese clothing.</li>
      <li><strong>Five-year-old boys</strong> wear kimono with hakama, sometimes with a short jacket.</li>
      <li><strong>Seven-year-old girls</strong> wear a kimono tied with a full obi, as in the photograph above, usually with a decorated hair ornament.</li>
    </ul>
    <p>If this dress interests you, our {link('/culture/kimono/','kimono guide','ssg_to_kimono')} covers the types, the closing rule (left over right) and how to rent one in Kyoto. On the clothes in the photograph, I read the white obi pattern as <em>asa-no-ha</em>, a geometric star pattern, but the Commons page does not say; the tassel cord and the red sash are what I can see for certain.</p>

    <h2 id="day">What Happens on the Day<span class="h2-jp">当日の流れ</span></h2>
    <p>{ext(JPE,'Jeepe','ssg_day1')} describes the usual pattern: the family goes to a shrine or temple together, pays respects and takes commemorative photos. Many families also visit a photo studio in the weeks before; the Japanese government's magazine {ext(GOV,'Highlighting Japan','ssg_day2')} notes that children dress up and have photographs taken in the weeks leading up to the day, and that for many it is the first time wearing formal clothing. The photo above carries the title &ldquo;September 2015,&rdquo; which fits that early-photo habit, though I do not know the occasion.</p>
    <p>The central act is the prayer (<em>kigansai</em> or <em>gokito</em>), performed by a Shinto priest. A writer on {ext(TK,'Toukyo','ssg_day3')} says the fee generally runs &yen;5,000 to &yen;10,000, given in a decorated envelope, and varies by shrine. Some large shrines also rent costumes: Kyoto's {ext(SG,'Shimogamo Shrine','ssg_day4')} lists &yen;19,800 for a three-year-old's <em>hifu</em> set with dressing, &yen;24,200 for a five-year-old boy or seven-year-old girl and &yen;29,150 for a seven-year-old girl with hair, all tax included. Its page is built around a past year's chart, so check the current one.</p>
    <p>Afterwards come gifts, a family meal and chitose ame.</p>

    <h2 id="candy">Chitose Ame: The Thousand-Year Candy<span class="h2-jp">千歳飴</span></h2>
    <p>Chitose ame is long, thin, red and white candy given in a bag decorated with a crane and a turtle, both symbols of long life. The name means &ldquo;thousand-year candy.&rdquo; Wikipedia says it symbolizes healthy growth and longevity and that it is wrapped in an edible rice-paper film. Where it began is disputed: {ext(MTK,'More Than Tokyo','ssg_c1')} says it began at Kanda Shrine in Tokyo, while {ext(KPJ,'Kanpai Japan','ssg_c2')} says it was created in the middle of the Edo period in Asakusa. The candy is the one part you can easily try yourself: shrine shops and department stores sell it in November.</p>

    {f_candy}

    <p>Bag designs vary: the one above is printed with pine, bamboo and plum, and not the crane and turtle that the older descriptions mention, so do not expect every bag to match.</p>

    <h2 id="see">Where to See It, and How to Do It Respectfully<span class="h2-jp">見学のマナー</span></h2>
    <p>Large shrines are the easiest places to see the festival, on the weekends nearest 15 November:</p>
    <ul>
      <li><strong>Tokyo:</strong> {link('/guides/meiji-jingu/','Meiji Jingu','ssg_to_meiji')} in Harajuku, where Britannica&rsquo;s kids site shows a priest blessing children, and, according to Japan Activity, Hie Shrine and Kanda Myojin (see {link('/anime/love-live/','our Kanda Myojin photos','ssg_to_kanda')}).</li>
      <li><strong>Kyoto:</strong> Deep Kyoto names Heian Shrine, Shimogamo Shrine and Kamigamo Shrine; see our {link('/guides/best-shrines-kyoto/','best shrines in Kyoto','ssg_to_kyoto')}.</li>
    </ul>
    <p>My own advice, as a guide, is simple. The prayer is a family rite, so keep a distance and do not follow children around with a camera; ask a parent before photographing a child up close; do not block the path to the offering hall; and keep your voice low. Our {link('/culture/shrine-etiquette/','shrine etiquette guide','ssg_to_etiquette')} covers the rest. The photograph here shows a child from behind for that reason.</p>
    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>Want to wear kimono yourself in November?</strong> {aff(VI_R,'Compare Kyoto kimono rentals on Viator','ssg_cta_rent')}. Staying in Tokyo? {aff(EX,'Search Tokyo hotels on Expedia','ssg_expedia_tokyo')}. November rental shops fill up in the autumn leaf season, so book early.
    </div>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくあるご質問</span></h2>

    <div class="faq-stack">

{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">むすびに</span></h2>
    <p>If you remember one thing, remember the candy: a long red-and-white stick that means &ldquo;a thousand years.&rdquo; It is the whole festival in one object, a wish for a long life, held by a very small person who would rather be running.</p>
    <p>For more of the dress, see our {link('/culture/kimono/','kimono guide','ssg_to_kimono2')}; for the setting, see {link('/culture/what-is-shinto/','what is Shinto','ssg_to_shinto')} and our {link('/culture/shrine-etiquette/','shrine etiquette guide','ssg_to_etiquette2')}.</p>

    <div class="closing-block">
      <span class="torii">&#127754;</span>
      <p>A thousand-year candy, a gravel path, and a small back walking toward the gate.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/culture/kimono/" onclick="trackEvent('click','internal','related_ssg_to_kimono')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128089; Kimono Guide →</div>
          <div class="related-card-desc">Types, furisode, how to wear one and where to rent.</div>
        </a>
        <a class="related-card" href="/culture/shrine-etiquette/" onclick="trackEvent('click','internal','related_ssg_to_etiquette')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#9961;&#65039; Shrine Etiquette →</div>
          <div class="related-card-desc">How to behave when you visit.</div>
        </a>
        <a class="related-card" href="/culture/what-is-shinto/" onclick="trackEvent('click','internal','related_ssg_to_shinto')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127884; What Is Shinto? →</div>
          <div class="related-card-desc">The faith behind the shrine visit.</div>
        </a>
        <a class="related-card" href="/guides/meiji-jingu/" onclick="trackEvent('click','internal','related_ssg_to_meiji')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127795; Meiji Jingu →</div>
          <div class="related-card-desc">Tokyo's best-known shrine, busy in November.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {ext(WP,'Wikipedia: Shichi-Go-San','ssg_s1')}; {ext(NP1,'Nippon.com (article)','ssg_s2')} and {ext(NP2,'Nippon.com (feature)','ssg_s3')}; {ext(KWJ,'Kids Web Japan','ssg_s4')}; {ext(JE,'Japan Experience','ssg_s5')}; {ext(GOV,'Highlighting Japan','ssg_s6')}; {ext(JA,'Japan Activity','ssg_s7')}; {ext(DK,'Deep Kyoto','ssg_s8')}; {ext(SG,'Shimogamo Shrine','ssg_s9')}; {ext(TK,'Toukyo','ssg_s10')}; {ext(MTK,'More Than Tokyo','ssg_s11')}; {ext(KPJ,'Kanpai Japan','ssg_s12')}. Photograph: MIKI Yoshihito on Flickr via Wikimedia Commons, CC BY 2.0. Fees and dates are as listed when I checked, so confirm them with the shrine.</p>

  </article>

</main>'''

TITLE = "Shichi-Go-San Guide: Japan's 7-5-3 Children's Festival, Kimono, Chitose Ame and Where to See It"
DESC = "A licensed guide's English guide to Shichi-Go-San (7-5-3): which children take part, why on 15 November, what they wear, the shrine prayer, chitose ame candy and where visitors can watch respectfully."
KEYWORDS = 'Shichi-Go-San, 7-5-3, shichigosan, Japan children festival, November 15, chitose ame, kimono children, hakama, shrine prayer, Meiji Jingu, Shimogamo'
url = finish(S, TITLE, DESC, KEYWORDS, '七五三', '<em>Shichi-Go-San</em> Guide', '七五三ガイド',
             "Japan's 7-5-3 Children's Festival, Kimono and Chitose Ame", '7-5-3 Festival (Shichi-Go-San) Guide', 'guide_shichigosan',
             'Kyoto+kimono+rental', main, faq_ld, published='2026-12-06')
print(url)
