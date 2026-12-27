import re, os, json
R='/home/claude/sacred-japan'
S='unique-omamori'
OUT=f'{R}/culture/{S}'
os.makedirs(OUT,exist_ok=True)
def link(href,txt,lab): return f'<a href="{href}" class="inline-link" onclick="trackEvent(\'click\',\'internal\',\'{lab}\')">{txt}</a>'
def ext(href,txt,lab): return f'<a href="{href}" target="_blank" rel="noopener" onclick="trackEvent(\'click\',\'external\',\'{lab}\')">{txt}</a>'
VI='https://www.viator.com/search/Japan+shrine+tour?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan'
GL=ext('https://www.gltjp.com/en/article/item/20849/','GLTJP (Go! Live Tokyo Japan)','uomamori_gltjp')
JP=ext('https://www.jeepe.jp/en/articles/shrine-temple-japanese-souvenir-1492','Jeepe','uomamori_jeepe')
TO=ext('https://www.timeout.com/tokyo/shopping/8-unique-omamori-lucky-charms-to-collect-from-tokyo-shrines-and-temples','Time Out Tokyo','uomamori_timeout')
ATT=ext('https://att-japan.net/en/tokyoshrine/','All About Tokyo (att-japan.net)','uomamori_att')
WJ=ext('https://web-japan.org/trends/11_fashion/fas170202.html','Web Japan','uomamori_webjapan')
TF=ext('https://www.tofugu.com/japan/omamori/','Tofugu','uomamori_tofugu')
SK=ext('https://sakura.co/blog/omamori-the-powerful-japanese-amulets-for-good-luck','Sakura.co','uomamori_sakura')
NI=ext('https://www.nippon.com/en/features/jg00120/','Nippon.com','uomamori_nippon')

def card(i,k,n,jp,place,body):
    return f'''    <h3 id="{k}">{i}. {n} <span class="jp">{jp}</span></h3>
    <p><em>{place}</em></p>
    <p>{body}</p>
'''
wear=[
('asagaya','Kan-musubi bracelet','神むすび','Asagaya Shinmeigu, Suginami (2 minutes on foot from JR Asagaya Station, per '+ATT+')',
 f'A lace bracelet woven with a traditional technique. {ATT} says the regular designs are named after traditional Japanese colors, with seasonal limited editions on top. {TO} lists it as a hand-bracelet charm in 12 colors, from coral red to wisteria purple, at 1,200 yen, and points to the shrine\'s website for limited and seasonal designs. The two sources spell the name differently (Kan-musubi and Kamimusubi), so look for the bracelet itself at the counter. Because it is made to be worn, it is the easiest charm on this list to use every day.'),
('asakusa','Kannagi mizuhiki bracelet','神奈備水引守','Asakusa Shrine, close to Senso-ji (7 minutes on foot from Asakusa Station, per '+ATT+')',
 f'A bracelet made with <em>mizuhiki</em>, the decorative paper cord tied on formal gift envelopes. According to {ATT}, a new design comes out on the first day of each month, limited to 100 pieces. If you want a particular month, plan your visit around that date and confirm the details with the shrine. {ATT} gives no price for it.'),
('sakura','Cherry blossom charm','桜守','Sakura Jingu, Setagaya (2 minutes on foot from Sakura-shinmachi Station, per '+ATT+')',
 f'{TO} lists sakura-themed charms at 1,000 yen, available year-round. {ATT} describes a lace charm with a cherry blossom design, and says a hydrangea version was sold for a limited time in June 2025 and was planned again for June 2026, with two new colors due from February 2026. The two sources may be describing different items, so check what is on the counter.'),
]
quirk=[
('togo','Sanrio character charms','サンリオ守','Togo Shrine, Harajuku',
 f'{TO} reports 18 designs with characters such as Hello Kitty, Pompompurin and My Melody, at 500 yen each. It is one of the cheapest charms in this guide.'),
('ueno','Panda and little raccoon dog charms','パンダ・小狸守','Ueno Toshogu, Ueno',
 f'Charms shaped like panda and baby raccoon-dog faces at 600 yen, according to {TO}. The same article says the raccoon-dog one is meant to support academic success.'),
('ginkgo','Ginkgo-leaf charm','銀杏守','Akasaka Hikawa Shrine, Minato',
 f'A charm shaped like a ginkgo leaf, honoring a ginkgo tree on the grounds that {TO} puts at about 400 years old. It costs 800 yen in that article.'),
('kanda','IT charm and Rilakkuma charm','IT守・リラックマ守','Kanda Shrine (Kanda Myojin), near Akihabara',
 f'{TO} describes a black-and-gold charm designed to look like a semiconductor chip, which comes with two stickers for devices, and a charm featuring the Rilakkuma bear. Both are 1,000 yen there. The shrine is also covered, from another angle, in our '+link('/anime/love-live/','Love Live! pilgrimage guide','uomamori_to_lovelive')+'.'),
('myogi','Black cat charm and stained-glass-style charms','導き守','Myogi Shrine, Komagome (5 minutes on foot from Komagome Station, per '+ATT+')',
 f'{ATT} lists a <em>Michibiki-mamori</em> embroidered with a small black cat, and two charms whose designs resemble stained glass. No prices are given.'),
('takagi','Rice-ball charm','おむすび守','Takagi Shrine (5 minutes on foot from Hikifune Station, per '+ATT+')',
 f'A charm shaped like an <em>onigiri</em> rice ball. {ATT} says it is believed to support good relationships in general, not only romantic ones.'),
('hatonomori','Shogi charm','王手勝守','Hatonomori Hachiman Shrine, Sendagaya (7 minutes on foot from Sendagaya or Kitasando Station, per '+ATT+')',
 f'A small wooden case with a shogi board drawn on it, meant to help you improve at shogi and win matches, per {ATT}.'),
('key','Key-shaped charm','鍵守','Tokyo Daijingu, Iidabashi (5 minutes on foot from Iidabashi Station, per '+ATT+')',
 f'A key motif, meant to help open the heart of the person you love, according to {ATT}. Tokyo Daijingu is the shrine most associated with love charms in the city, and we have a full '+link('/guides/tokyo-daijingu/','Tokyo Daijingu guide','uomamori_to_daijingu')+'.'),
]
cards_w=''.join(card(i,k,n,jp,pl,b) for i,(k,n,jp,pl,b) in enumerate(wear,1))
cards_q=''.join(card(i,k,n,jp,pl,b) for i,(k,n,jp,pl,b) in enumerate(quirk,len(wear)+1))
faqs=[
("How much do omamori cost?","Jeepe puts most at about 500 to 1,000 yen, and the charms in this guide fall in that range where a price is known: Sanrio charms at 500 yen, panda and raccoon-dog charms at 600 yen, ginkgo charms at 800 yen and the Asagaya bracelet at 1,200 yen, all as reported by Time Out Tokyo. Prices change, so check at the shrine."),
("Where can I find wearable or unusual omamori?","Several Tokyo shrines are known for them, including Asagaya Shinmeigu and Asakusa Shrine for bracelets, and Togo Shrine, Ueno Toshogu, Akasaka Hikawa Shrine and Kanda Shrine for unusual designs. Web Japan also mentions strap-type charms at a shrine in Kawagoe and a bracelet from a shrine in Dazaifu, though that article is older. The shrines' own websites list current designs."),
("Can I order unusual omamori without visiting?","GLTJP says some popular shrines and temples offer online ordering with mail delivery. Availability depends on the shrine, so check its own website."),
("Is a character omamori a real omamori?","One issued at a shrine's counter is, by the shrine's own decision. Tofugu notes that character charms sold at ordinary souvenir shops do not come from a shrine or temple, and that some Shinto and Buddhist organisations disapprove of this. If you want one that has been through the shrine, get it at the shrine's counter."),
("Can I give an omamori to someone else?","GLTJP says there is generally no problem giving omamori to someone as a souvenir, and it suggests matching the type to the person's situation and checking first with anyone sensitive about religion. Jeepe suggests saving omamori for someone who has said they want one."),
("Do omamori expire?","GLTJP says there is no clearly defined expiration date, but the effect is generally considered to last about a year, and many people replace theirs at the New Year shrine visit or at Setsubun. Our complete lucky charms (omamori) guide explains how to return one."),
]
faq_html=''.join(f'''      <details class="faq-item">
        <summary>{q}</summary>
        <div class="faq-answer">{a}</div>
      </details>

''' for q,a in faqs)
faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'<[^>]+>','',a)}} for q,a in faqs]},ensure_ascii=False,indent=2)
TITLE="Unique Lucky Charms (Omamori) Guide: Wearable Bracelets, Cute Designs and Where to Get Them"
DESC="A licensed guide's introduction to unusual omamori: lace and mizuhiki bracelets, Sanrio, panda, ginkgo, IT-chip and shogi charms at Tokyo shrines, with prices, how to receive one and how to give one."
URL=f"https://sacred-japan.net/culture/{S}/"
OG="https://sacred-japan.net/images/og/og-culture-unique-omamori.jpg"
toc=''.join(f'<li><a href="#{k}">{n}</a></li>' for k,n,_,_,_ in wear+quirk)
main=f'''<main>

  <p style="margin:0 0 28px;padding:12px 16px;border-left:3px solid var(--kin);background:var(--washi);font-size:16px;line-height:1.7;">New to omamori? Start with our {link('/culture/omamori-guide/','complete lucky charms (omamori) guide','uomamori_to_guide')}, which covers the kanji, how to choose, and how to return one. This page is about the <strong>unusual ones</strong>.</p>

  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#wearable">Wearable Lucky Charms (Omamori): Bracelets</a></li>
      <li><a href="#designs">Unusual Designs</a></li>
      <li><a href="#receive">How to Receive One</a></li>
      <li><a href="#character">Are Character Charms Real Lucky Charms (Omamori)?</a></li>
      <li><a href="#giving">Giving One to Someone</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">The classic omamori is a small brocade pouch, but walk through the counter at a Tokyo shrine and you may find a lace bracelet, a rice ball, a black cat or a charm shaped like a computer chip.</p>
      <p>These are real shrine charms, and they are cheap enough to try. This guide introduces the ones I could confirm in published sources, mostly in Tokyo, with the price and the nearest station where a source gives them. Designs change and limited editions sell out, so treat each entry as a lead to check on the shrine's own website.</p>
    </section>

    <h2 id="wearable">Wearable Lucky Charms (Omamori): Bracelets<span class="h2-jp">身につけるお守り</span></h2>
    <p>The pouch is meant to be carried in a bag or pocket. Bracelet-style charms are meant to be worn, and several Tokyo shrines now make them. {WJ} also mentions strap-type charms sold by a shrine in Kawagoe, in Saitama Prefecture, and a bracelet from a shrine in Dazaifu, Fukuoka Prefecture, though that article is older.</p>
{cards_w}
    <h2 id="designs">Unusual Designs<span class="h2-jp">個性的なお守り</span></h2>
    <p>These shrines have built charms around a local tree, an animal, a hobby or the neighborhood. Prices are as reported by {TO} where noted, and I could not see a date on that page, so check before you go.</p>
    <figure style="margin:36px auto;max-width:760px;">
      <picture><source srcset="/images/unique-omamori-koshien.webp" type="image/webp"><img src="/images/unique-omamori-koshien.jpg" alt="Two white silk charms on cords with red beads: one shaped like a baseball home plate with an orange crest and the characters 御守, the other a round baseball with brown stitching and the same characters in purple" loading="lazy" width="1200" height="900" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>
      <figcaption style="font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;">Baseball-themed omamori from Susanoo Shrine in Koshien, Nishinomiya (Hyogo): one shaped like home plate, one like a baseball. The Commons description gives the shrine and place; the photo is from July 2006, so the designs on sale now may differ. Brightened for this page.<br>Photo: FlipTable, <a href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, via <a href="https://commons.wikimedia.org/w/index.php?search=Omamori+Koshien+Shrine&amp;title=Special:MediaSearch&amp;type=image" target="_blank" rel="noopener">Wikimedia Commons</a> (resized, brightened)</figcaption>
    </figure>
{cards_q}
    <p style="font-size:14px;color:var(--enshu);">{ATT}'s information was current as of November 2025, so limited editions may have changed.</p>

    <h2 id="receive">How to Receive One<span class="h2-jp">お守りの授かり方</span></h2>
    <ul>
      <li><strong>Go to the charm counter.</strong> {GL} says omamori are available at the dedicated counter called the <em>juyosho</em> (also <em>shamusho</em>), usually near the main hall at both shrines and temples. It is good manners to greet the deity first, and priests and shrine maidens are usually on hand to answer questions.</li>
      <li><strong>Think of it as received, not bought.</strong> {JP} says omamori are traditionally "received," and the payment is an offering called <em>hatsuho-ryo</em>, not a price. {GL} adds that they are counted in <em>tai</em>.</li>
      <li><strong>Bring cash.</strong> {JP} advises keeping 1,000-yen bills and coins ready, and notes that some shops on approach streets are cash-only.</li>
      <li><strong>Do not open the pouch.</strong> {JP} notes that visitors are generally advised not to.</li>
      <li><strong>Check for limited editions.</strong> {SK} notes that some shrines and temples have exclusive omamori available only during a set period, and the Asakusa bracelet above is limited to 100 pieces a month.</li>
    </ul>
    <div style="background:var(--washi-dark);border-left:4px solid var(--kin);padding:16px 20px;margin:24px 0;border-radius:2px;">
      <p style="margin:0;">&#9961;&#65039; <strong>See the shrines in person:</strong> A local guide can take you through the shrine routes and explain what you are looking at. <a href="{VI}" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_uomamori_shrine_tour')">Browse Japan shrine tours on Viator &rarr;</a></p>
    </div>

    <h2 id="character">Are Character Charms Real Lucky Charms (Omamori)?<span class="h2-jp">キャラクターお守りについて</span></h2>
    <p>It depends where it came from. The Sanrio, Rilakkuma and panda charms above are listed by {TO} as charms of the shrines themselves. {TF} points out a different case: character omamori that are not sold at shrines or temples, only at regular souvenir shops, and says some Shinto and Buddhist organisations disapprove of this. The practical test is simple. If it was handed to you at the shrine's own counter, the shrine issued it.</p>
    <p>Designs vary widely. {NI} notes that omamori come as pendants, wooden arrows and small figurines as well as the typical purse-like bag. Whatever the shape, a charm is made for a purpose, so even a cute one carries a wish, such as academic success or good relationships. Choose the one whose wish you actually mean.</p>

    <h2 id="giving">Giving One to Someone<span class="h2-jp">贈るときに</span></h2>
    <p>Omamori are cheap and light, so they are easy to give. {GL} says there is generally no problem giving one as a souvenir, and offers four points:</p>
    <ol>
      <li><strong>Match the charm to the person's situation,</strong> such as academic success for a student with an exam coming up.</li>
      <li><strong>Respect their religious views.</strong> Many people in Japan do not follow a particular religion, so this is often not an issue, but it is safer to check with someone who is sensitive about faith.</li>
      <li><strong>Present it with care,</strong> wrapped neatly and with a sincere note.</li>
      <li><strong>Choose the timing,</strong> so the person does not feel pressured.</li>
    </ol>
    <p>{JP} adds two ideas: save an omamori for someone who has said they want one, and when you hand it over, say it is a keepsake from your shrine visit so the person feels at ease. {TF} warns that a mismatched charm, such as a safe-childbirth omamori for your boyfriend, is not appropriate. A bracelet with no stated purpose, or one chosen for general good relationships, avoids that problem.</p>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくあるご質問</span></h2>

    <div class="faq-stack">

{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">むすびに</span></h2>
    <p>If you want to try one, a bracelet from Asagaya or Asakusa is the easiest to wear, and a Togo or Ueno charm is the cheapest. Before you go, read our {link('/culture/shrine-etiquette/','shrine etiquette guide','uomamori_to_etiquette')} and our {link('/culture/goshuin-guide/','shrine stamp (goshuin) guide','uomamori_to_goshuin')}, since the charm counter is usually next to the stamp counter.</p>

    <div class="closing-block">
      <span class="torii">⛩️</span>
      <p>A small charm, chosen for a wish you mean.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/culture/omamori-guide/" onclick="trackEvent('click','internal','related_uomamori_to_guide')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128220; The Complete Lucky Charms (Omamori) Guide →</div>
          <div class="related-card-desc">The kanji, how to choose, carry and return a charm.</div>
        </a>
        <a class="related-card" href="/guides/tokyo-daijingu/" onclick="trackEvent('click','internal','related_uomamori_to_daijingu')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128150; Tokyo Daijingu Guide →</div>
          <div class="related-card-desc">Tokyo's Ise shrine and its love charms.</div>
        </a>
        <a class="related-card" href="/culture/goshuin-guide/" onclick="trackEvent('click','internal','related_uomamori_to_goshuin')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#128209; Shrine Stamp (Goshuin) Guide →</div>
          <div class="related-card-desc">Collecting shrine and temple stamps.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {TO}; {ATT}; {GL}; {JP}; {WJ}; {TF}; {SK}; {NI}. Prices and designs come from these pages and may have changed. Shrines issue limited editions, so check the shrine's own website before you go.</p>

  </article>

</main>'''
t=open(f'{R}/_tools/culture/tea.py',encoding='utf-8').read()
tail=t[t.index("s=open(f'{R}/culture/omamori-guide"):]
tail=tail.replace('<div class="hero-bg-kanji">茶道</div>','<div class="hero-bg-kanji">守</div>')
tail=tail.replace('<h1>The Japanese <em>Tea Ceremony</em> Guide</h1>','<h1>Unique <em>Omamori</em> Guide</h1>')
tail=tail.replace('<div class="hero-jp">茶道ガイド</div>','<div class="hero-jp">個性的なお守りガイド</div>')
tail=tail.replace('What Happens, What to Do as a Guest, and Where to Try It','Wearable Bracelets, Cute Designs and Where to Get Them')
tail=tail.replace('Tea Ceremony Guide','Unique Lucky Charms (Omamori) Guide')
tail=tail.replace('guide_tea','guide_uomamori').replace('viator_guide_tea_sticky','viator_guide_uomamori_sticky').replace('japanese+tea+ceremony','Japan+shrine+tour')
tail=re.sub(r'(<meta name="keywords" content=")[^"]*(")',r'\1omamori, unique omamori, omamori bracelet, wearable omamori, cute omamori, Tokyo shrine charms, Japanese lucky charms, omamori keychain, omamori price, where to get omamori\2',tail)
exec(tail)
