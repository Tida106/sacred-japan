import sys
sys.path.insert(0, '/home/claude/sacred-japan/_tools/culture')
from shinobi_common import *

S = 'maiko'
MO = 'https://miyako-odori.jp/english/'
WM = 'https://en.wikipedia.org/wiki/Maiko'
WG = 'https://en.wikipedia.org/wiki/Geisha'
WH = 'https://en.wikipedia.org/wiki/Maiko_Haaaan!!!'
MK = 'https://mai-ko.com/tour/geisha-makeover-experience-kyoto/'
LJ1 = 'https://livejapan.com/en/in-kansai/in-pref-kyoto/in-gion_kawaramachi_kiyomizu-dera-temple/activity-local_tours/vt21490P132'
VI_G = viator('Kyoto+geisha+maiko')
VI_M = viator('Kyoto+maiko+makeover')
VI_C = viator('Kyoto+cultural+experience')
VI_T = viator('Kyoto+tea+ceremony')
EX = 'https://expedia.com/affiliate?siteid=1&amp;landingPage=https%3A%2F%2Fwww.expedia.com%2FHotel-Search%3Fdestination%3DKyoto&amp;camref=1101l5JmFa&amp;creativeref=1011l87782&amp;adref=PZf6lQ77e8'

CAPST='font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;'
def pfig(src,alt,desc,cred,mw=760):
    return (f'<figure style="margin:36px auto;max-width:{mw}px;">\n      <picture><source srcset="/culture/maiko/images/{src}.webp" type="image/webp"><img src="/culture/maiko/images/{src}.jpg" alt="{alt}" loading="lazy" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>\n      <figcaption style="{CAPST}">{desc}<br>{cred}</figcaption>\n    </figure>')
BYSA2=ext("https://creativecommons.org/licenses/by-sa/2.0/","CC BY-SA 2.0","maiko_lic")
def cm(q): return ext("https://commons.wikimedia.org/w/index.php?search="+q+"&title=Special:MediaSearch&type=image","Wikimedia Commons","maiko_src_commons")
f_dance=pfig('two-maiko-dance','Two maiko dancing side by side in a tatami room that opens onto a green garden, the one on the left in a bright green kimono with grey pine patterns fading to white at the hem, the one on the right in a deep red kimono with water and autumn-leaf patterns, both with arms raised, flower hair ornaments and a long trailing obi','Two maiko dancing in a tatami room open to the garden (Commons file title: <em>Two young maiko in Seirai-in Temple</em>). Look at the long sleeves, the long dangling obi and the flower hair ornaments: these are the signs the list above describes.',f'Takaaki Kawai (posted on Flickr by Maiko &amp; Geiko), {BYSA2}, via {cm("Two+young+maiko+in+Seirai-in+Temple")} (resized)')

f_fan=pfig('maiko-fan-dance','Two maiko in a tatami room, the one on the left in a green and black kimono holding out a red folding fan toward the other, who wears a deep red kimono with a green obi','Another moment from the same Seirai-in Temple session: one maiko offers an open red fan to the other. Fans are a basic prop of Kyoto dance, and watching how the sleeves and the long obi move with them is part of the pleasure of a stage performance.',f'Takaaki Kawai (posted on Flickr by Maiko &amp; Geiko), {BYSA2}, via {cm("Two+young+maiko+in+Seirai-in+Temple")} (resized)')
f_hina=pfig('maiko-hina-back','A maiko seen from behind in a purple kimono with a gold obi, her hair in a high style with red and white ornaments, autumn maple leaves blurred in the background','A maiko seen from behind (Commons file title: <em>Gion Higashi maiko Hinayu in Seirai-in Temple</em>). The Commons description says her hairstyle is the <em>sakko</em>, the style worn just before a maiko becomes a geiko, with several tortoiseshell-looking ornaments, and that the nape shows three lines of bare skin. The photo is from 2018.',f'Kumi Yasukawa (posted on Flickr by Maiko &amp; Geiko), {BYSA2}, via {cm("Gion+Higashi+maiko+Hinayu+in+Seirai-in+Temple")} (resized)',mw=620)
f_walk=pfig('maiko-walking','The lower half of two maiko walking away on a stone-paved street, in green and cream kimono with gold patterns and orange hems, wearing tall wooden sandals','Two maiko walking away on a paved street, seen from the waist down (Commons file title: <em>Walking Maiko</em>). The tall wooden sandals, long obi and trailing hems are all visible here. This is the view most visitors get, and it is a good reason to keep a respectful distance and not block the way.',f'rumpleteaser (Nagoya, Japan; posted on Flickr), {BY2}, via {cm("Walking+Maiko")} (resized)',mw=620)

BYSA3=ext("https://creativecommons.org/licenses/by-sa/3.0/","CC BY-SA 3.0","maiko_lic")
BYSA4=ext("https://creativecommons.org/licenses/by-sa/4.0/","CC BY-SA 4.0","maiko_lic")
BY2L=ext("https://creativecommons.org/licenses/by/2.0/","CC BY 2.0","maiko_lic")
f_shikomi=pfig('geiko-maiko-shikomi','Two women in yellow and peach kimono at the wooden door of a teahouse in Kyoto with a red lantern, and a younger woman in a black top standing in the doorway','A geiko in a peach <em>irotomesode</em>, a maiko in a yellow <em>furisode</em> and, in the doorway, a <em>shikomi</em> in jeans and a black T-shirt (Commons file title: <em>Geisha, maiko, shikomi in Kyoto</em>; the identification follows the Commons description). It shows the stages from the list above side by side: the trainee in everyday clothes, the maiko in long sleeves, the geiko in a shorter-sleeved formal kimono. The red lantern appears to read Odamoto, which I take to be the house name.',f'Conveyor belt sushi (posted on Flickr), {BY2L}, 2010, via {cm("Geisha,+maiko,+shikomi+in+Kyoto")} (resized)',mw=520)
f_miyako=pfig('miyako-odori','A wide stage hung with a canopy of pink cherry blossoms, with dozens of performers in blue, green and orange kimono and court dress holding fans, and a painted backdrop of mountains and a pagoda-roofed hall','The stage of the Miyako Odori, with its hanging cherry blossoms and rows of dancers holding fans (Commons file title: <em>Miyako Odori</em>). The photo is from 2003, so the staging in a given year will differ.',f'Joi Ito (posted on Flickr), {BY2L}, 2003, via {cm("Miyako+Odori")} (resized)',mw=900)
f_kobu=pfig('kobu-kaburenjo','The pale brick Gion Kobu Kaburenjo theater with green tiled roofs, seen from the street under a blue sky with a long vapor trail','The Gion Kobu Kaburenjo (Commons file title: <em>Gion Kobu Kaburenjo, Kyoto</em>), the theater where the Miyako Odori is held according to the official site. It looks like a stately public building from the street, so it is easy to walk past. The photo is from 2017.',f'663highland, {BYSA4}, 2017, via {cm("Gion+Kobu+Kaburenjo+Kyoto")} (resized)')
f_minami=pfig('minamiza','The Minamiza theater in Kyoto at dusk, a cream and gold building with a gabled roof, red paper lanterns marked with the character for south and a blue and white banner above the entrance','The Minami-za in Kyoto at dusk (Commons file title: <em>Minamiza Kyoto</em>). The banner shows a date in Heisei 19, which is 2007, so the photo is old; check how the theater looks now. This is the theater of the December <em>kaomise</em> kabuki festival mentioned above.',f'Tomomarusan, {BYSA3}, 2007, via {cm("Minamiza+Kyoto")} (resized)')
f_ginight=pfig('gion-night','A wide street in Gion at night, lined with dark wooden teahouses with lit lanterns and lattice windows, with people walking and a sign with a blue arrow','A street in Gion after dark (Commons file title: <em>A view of Gion corner in Geisha district, Kyoto, Japan</em>), taken in November 2025. The paving and lamps are what you see on the public lanes; the wooden lattice fronts are the teahouses and houses where maiko and geiko work. I would keep to streets like this one, at a distance.',f'Joli Rumi, {BYSA4}, 2025, via {cm("A+view+of+Gion+corner+in+Geisha+district")} (resized)')

faqs = [
("What is the difference between a maiko and a geiko?",
 "A maiko is an apprentice and a geiko is a fully qualified professional. Sources agree on the visible signs: a maiko wears a red collar, long sleeves, a long trailing obi, tall wooden sandals and her own hair, while a geiko wears a white collar, a shorter obi, ordinary sandals and a wig. The change of collar from red to white is called <em>erikae</em>. Ages vary by source, but maiko are teenagers up to about twenty."),
("Is a geisha the same as a geiko?",
 "In Kyoto, the word for a geisha is <em>geiko</em>. Geisha is the general word, and the one you will hear in Tokyo and abroad. Outside Kyoto, apprentices are often called <em>hangyoku</em> rather than maiko. The word sometimes written as &ldquo;geiko&rdquo; in English and as &ldquo;geisha&rdquo; elsewhere is the same profession."),
("Are geisha prostitutes?",
 "No. They are trained performers in dance, music, singing and hosting. This is a very old misunderstanding, and the Wikipedia article on geisha treats it as one. If you see a woman in kimono in Gion, assume she is working."),
("Can I take photos of maiko in Gion?",
 "Not freely. Kyoto has banned photography on the private roads of Gion since 2019, with fines of up to &yen;10,000 according to Kyoto's own warnings, and the prefecture asks visitors not to stop, follow, touch or photograph maiko and geiko on the street. If you want photos, take a guided tour or an experience where a maiko poses for you."),
("Is the Miyako Odori worth seeing?",
 "I think it is the easiest way to see maiko perform without an introduction. The official site lists 1 to 30 April 2027 at the Gion Kobu Kaburenjo, three shows a day, with tickets at &yen;8,000 (with tea), &yen;7,000 and &yen;5,000, on sale from 10 am on 6 January 2027. Confirm on the official page, because prices change from year to year."),
("What is the film Maiko Haaaan!!! about?",
 "It is a 2007 comedy by director Nobuo Mizuta, starring Sadao Abe as a salaryman obsessed with maiko. It is silly on purpose and a fun way to enter the subject, but it is a comedy, not a documentary."),
("Can tourists really dine with a maiko?",
 "Yes, through tours. Several listings combine a Gion walk with a maiko or geiko at a teahouse or restaurant, with dance and traditional games. Prices on the pages I found ranged very widely, so compare the descriptions and reviews and check what is included."),
]
faq_html, faq_ld = faq_blocks(faqs)

main = f'''<main>

  <aside class="toc" aria-label="Table of contents">
    <div class="toc-label">TABLE OF CONTENTS ／ 目次</div>
    <div class="toc-title">In This Guide</div>
    <ol>
      <li><a href="#opening">Opening: A Note from the Guide</a></li>
      <li><a href="#difference">Maiko, Geiko, Geisha: What Is the Difference?</a></li>
      <li><a href="#look">How to Read the Look</a></li>
      <li><a href="#path">From Girl to Geiko</a></li>
      <li><a href="#districts">Kyoto's Five Districts</a></li>
      <li><a href="#film">Maiko Haaaan!!! The Film</a></li>
      <li><a href="#see">How to See Maiko Respectfully</a></li>
      <li><a href="#try">Experiences You Can Book</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
      <li><a href="#final">Final Thoughts</a></li>
    </ol>
  </aside>

  <article>

    <section id="opening">
      <p class="opening">At dusk in Gion, a woman in a long silk kimono steps out of a wooden doorway and walks quickly down the lane, her tall sandals clacking on the stone. Tourists raise their phones. She does not look up. She is not a model or a mascot; she is on her way to work. That is the first thing to understand about maiko.</p>
      <p>As a licensed guide, I am often asked two questions: what is the difference between a maiko and a geisha, and how can I see one without being rude? This guide answers both, introduces the comedy film <em>Maiko Haaaan!!!</em>, and lists the experiences that let you meet a maiko properly.</p>
    </section>

    <h2 id="difference">Maiko, Geiko, Geisha: What Is the Difference?<span class="h2-jp">舞妓と芸妓の違い</span></h2>
    <p>Three words are used for what looks like one thing, so here they are in plain terms. <strong>Geisha</strong> is the general word, used in Tokyo and abroad. <strong>Geiko</strong> (芸妓, also written 芸子) is the word used in Kyoto for a fully qualified geisha. <strong>Maiko</strong> (舞妓) is an apprentice, and the word belongs to Kyoto; the {ext(WM,'Wikipedia article on maiko','maiko_src_wiki_maiko')} describes them as young women training to become geiko. Outside Kyoto, apprentices are commonly called <em>hangyoku</em>.</p>
    <p>So a maiko is a geisha in training, and a geiko is a geisha in Kyoto. The word &ldquo;geisha&rdquo; literally means a person of the arts, and the training is in dance, music, song and the art of hosting guests; see also the {ext(WG,'Wikipedia article on geisha','maiko_src_wiki_geisha')}.</p>
    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>The quick test:</strong> a red collar with embroidery and a long dangling obi means maiko. A plain white collar and a shorter obi means geiko.
    </div>

    <h2 id="look">How to Read the Look<span class="h2-jp">見分け方</span></h2>
    <p>Sources such as the maiko-experience company {ext(MK,'Maikoya','maiko_src_maikoya')} and the Wikipedia article agree on the main differences. These are tendencies, and details differ by district and by the day.</p>
    <ul>
      <li><strong>Collar:</strong> maiko wear a red embroidered collar; geiko wear white. The change is called <em>erikae</em>, &ldquo;turning the collar.&rdquo;</li>
      <li><strong>Sleeves and obi:</strong> a maiko has long sleeves and a long, hanging obi; a geiko has shorter sleeves and a shorter obi.</li>
      <li><strong>Footwear:</strong> maiko wear very tall wooden sandals called <em>okobo</em>; geiko wear flatter <em>zori</em>.</li>
      <li><strong>Hair:</strong> maiko use their own hair in elaborate styles with ornaments; geiko usually wear a wig for performances.</li>
      <li><strong>Makeup:</strong> maiko wear heavier white makeup and more colorful ornaments; geiko wear it more sparingly.</li>
    </ul>
    <p>I would not try to be sure from a distance. If you want to know, ask a guide who works in Gion.</p>

    {f_dance}

    {f_fan}

    {f_hina}

    <h2 id="path">From Girl to Geiko<span class="h2-jp">修業の道</span></h2>
    <p>Sources describe a training that runs through stages: a house trainee (<em>shikomi</em>), a probationary stage (<em>minarai</em>), then maiko for roughly two to six years, then geiko. There is no exam; the decision to promote is made within the house. Because the details are reported differently by different tours and sites, I give the shape of the path and not exact ages or years. If a number matters to you, ask the people you meet on a tour.</p>

    {f_shikomi}

    <h2 id="districts">Kyoto's Five Districts<span class="h2-jp">五花街</span></h2>
    <p>Maiko and geiko live and work in districts called <em>hanamachi</em> or <em>kagai</em>. Kyoto has five:</p>
    <ul>
      <li><strong>Gion Kobu:</strong> the largest and best known.</li>
      <li><strong>Gion Higashi:</strong> the smallest.</li>
      <li><strong>Pontocho:</strong> the narrow lane beside the Kamo River.</li>
      <li><strong>Miyagawacho:</strong> south of Gion, also on the river.</li>
      <li><strong>Kamishichiken:</strong> the oldest, near the Kitano shrine.</li>
    </ul>
    <p>Each district has its own spring dance. The best known is the <strong>Miyako Odori</strong> of Gion Kobu, which the official site lists for 1 to 30 April 2027 at the Gion Kobu Kaburenjo theater, three shows a day at 12:30, 14:30 and 16:30. Ticket prices on the page are &yen;8,000 (with tea), &yen;7,000 and &yen;5,000, on sale from 10 am on 6 January 2027. See the {ext(MO,'official Miyako Odori page','maiko_src_miyako')} before you plan around it, since the site says details can change.</p>
    {f_miyako}

    {f_kobu}

    <p>If you are going to Kyoto in December instead, the <em>kaomise</em> kabuki festival at the Minami-za theater is a few minutes from Gion; see our {link('/culture/kabuki/','kabuki guide','maiko_to_kabuki')} for the dates and the film <em>Kokuho</em> that made kabuki famous again.</p>

    {f_minami}

    <h2 id="film">Maiko Haaaan!!! The Film<span class="h2-jp">映画『舞妓Haaaan!!!』</span></h2>
    <p>For a lighter way into the subject, watch <em>Maiko Haaaan!!!</em> (舞妓Haaaan!!!). According to {ext(WH,'Wikipedia','maiko_src_wiki_film')}, it is a 2007 Japanese comedy released on 16 June 2007, directed by Nobuo Mizuta and running 120 minutes. Sadao Abe plays Kimihiko Onizuka, a salaryman at a food company who is obsessed with maiko; Shinichi Tsutsumi plays a baseball star he meets, and Kou Shibasaki plays Fujiko, the girlfriend who becomes a maiko. The title plays on the Kyoto way of saying &ldquo;san&rdquo; as &ldquo;haaan&rdquo;; as a guide, I would take it as a joke about the accent.</p>
    <p>The film is a farce, and the Gion in it is an exaggeration. But it captures something true: the mystique, the rules that outsiders do not understand, and the fact that this world is, to most visitors, closed. A good place to start is to watch it, then take a real walk through Gion.</p>

    <div class="key-callout" style="background:#fff8e6;border-left:4px solid var(--kin);padding:16px 20px;margin:28px 0;border-radius:2px;">
      <strong>The easiest way to meet a maiko:</strong> book a guided Gion tour that includes a maiko or geiko at a teahouse. {aff(VI_G,'See geisha and maiko tours on Viator','maiko_cta_tours')}. Prefer to be the maiko for a day? {aff(VI_M,'Maiko makeovers on Viator','maiko_cta_makeover')}. Check the language, what is included and the cancellation terms on each page.
    </div>

    <h2 id="see">How to See Maiko Respectfully<span class="h2-jp">マナーと撮影ルール</span></h2>
    {f_walk}
    <p>Gion's private roads have signs in several languages, and the city has reported fines of up to &yen;10,000 for photography there since 2019. The Kyoto prefecture's visitor leaflet also asks people not to stop, touch, follow or photograph maiko and geiko, and warns that pulling at their clothes can be a crime. So:</p>
    <ul>
      <li>Do not block a maiko's way or chase one for a photo.</li>
      <li>Do not touch the kimono or hair ornaments.</li>
      <li>Walk the public streets such as Hanamikoji in the early evening, and keep your distance.</li>
      <li>For a photo, book an experience, or watch a stage performance such as the Miyako Odori.</li>
    </ul>

    {f_ginight}

    <h2 id="try">Experiences You Can Book<span class="h2-jp">体験・ツアー</span></h2>
    <p>These are the types of experience I found listed. I have not tried them, so check each page for what is included, the language, the cancellation terms and recent reviews. Prices change.</p>
    <ul>
      <li><strong>Gion walking tour with a maiko meeting.</strong> One Viator listing, shown on {ext(LJ1,'Live Japan','maiko_src_livejapan')} at about &yen;18,900, pairs a guided walk through Gion with a visit to a private house where a maiko and a former geiko host a short performance and a photo session. {aff(VI_G,'Compare geisha and maiko tours on Viator','maiko_viator_tours')}.</li>
      <li><strong>Dinner or lunch with a maiko.</strong> Similar tours add a meal and traditional party games; listings I saw ranged from about &yen;45,000 to far higher for private versions. Read what is included before booking.</li>
      <li><strong>Maiko makeover.</strong> Studios in Kyoto dress and make up visitors as maiko or geiko for a photo session; see {ext(MK,'Maikoya','maiko_src_makeover')} for an example. {aff(VI_M,'Find maiko makeovers on Viator','maiko_viator_makeover')}.</li>
    </ul>
    <p>If you are planning a stay, the Gion and Higashiyama area is the most convenient base. {aff(EX,'Search Kyoto hotels on Expedia','maiko_expedia_kyoto')}. For more Kyoto culture, browse {aff(VI_C,'cultural experiences','maiko_viator_culture')} or {aff(VI_T,'tea ceremony experiences','maiko_viator_tea')} on Viator.</p>

    <h2 id="faq">Frequently Asked Questions<span class="h2-jp">よくあるご質問</span></h2>

    <div class="faq-stack">

{faq_html}    </div>

    <h2 id="final">Final Thoughts<span class="h2-jp">むすびに</span></h2>
    <p>If you remember one thing, remember the collar: red for the apprentice, white for the professional. Then see them the right way, on stage or at a table, and not through a phone on a dark lane.</p>
    <p>If you enjoy this side of Japan, see also our {link('/culture/kabuki/','kabuki guide','maiko_to_kabuki2')}, the {link('/culture/tea-ceremony/','tea ceremony guide','maiko_to_tea')} and the {link('/culture/noh/','noh guide','maiko_to_noh')}.</p>

    <div class="closing-block">
      <span class="torii">&#127754;</span>
      <p>A red collar, a clatter of sandals and a door that closes behind her.</p>
    </div>

    <section class="related-section">
      <h2>Related Guides</h2>
      <span class="h2-jp">関連ガイド</span>
      <div class="related-grid">
        <a class="related-card" href="/culture/kabuki/" onclick="trackEvent('click','internal','related_maiko_to_kabuki')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127917; Kabuki Guide →</div>
          <div class="related-card-desc">Including the film Kokuho and the December Kaomise.</div>
        </a>
        <a class="related-card" href="/culture/tea-ceremony/" onclick="trackEvent('click','internal','related_maiko_to_tea')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127861; Tea Ceremony Guide →</div>
          <div class="related-card-desc">Another art of Kyoto hospitality.</div>
        </a>
        <a class="related-card" href="/culture/noh/" onclick="trackEvent('click','internal','related_maiko_to_noh')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#127917; Noh Guide →</div>
          <div class="related-card-desc">The older, quieter theater.</div>
        </a>
        <a class="related-card" href="/guides/best-shrines-kyoto/" onclick="trackEvent('click','internal','related_maiko_to_kyoto')">
          <div class="related-card-label">SACRED JAPAN ／ GUIDE</div>
          <div class="related-card-title">&#9961;&#65039; Best Shrines in Kyoto →</div>
          <div class="related-card-desc">Including Yasaka Shrine at the end of Gion.</div>
        </a>
      </div>
    </section>

    <p style="font-size:14px;color:var(--enshu);line-height:1.7;margin-top:32px;"><strong>Sources:</strong> {ext(WM,'Wikipedia: Maiko','maiko_s1')} and {ext(WG,'Wikipedia: Geisha','maiko_s2')} (terms, stages, appearance); {ext(MK,'Maikoya','maiko_s3')} (differences, makeover); {ext(MO,'Miyako Odori official site','maiko_s4')} (2027 dates and prices); {ext(WH,'Wikipedia: Maiko Haaaan!!!','maiko_s5')} (the film); {ext(LJ1,'Live Japan listing','maiko_s6')} (a Gion tour). The Gion photography ban and the prefecture leaflet are from Kyoto's own visitor notices; check the current signs on site. Prices and times are as listed when I checked, so confirm them officially.</p>

  </article>

</main>'''

TITLE = 'Maiko & Geiko (Kyoto Geisha) Guide: Geisha Differences, Maiko Haaaan!!! and How to Meet One in Kyoto'
DESC = "A licensed guide's English guide to maiko and geiko: how they differ from geisha, how to read the collar and obi, Kyoto's five districts, the Miyako Odori, the film Maiko Haaaan!!!, photo rules in Gion and bookable experiences."
KEYWORDS = 'maiko, geiko, geisha, maiko vs geisha, maiko vs geiko, Gion, Kyoto geisha, Miyako Odori, Maiko Haaaan, geisha tour Kyoto, maiko makeover, Gion photography ban'
url = finish(S, TITLE, DESC, KEYWORDS, '舞妓', '<em>Maiko</em> &amp; Geiko Guide', '舞妓・芸妓ガイド',
             'Geisha Differences, Maiko Haaaan!!! and How to Meet One in Kyoto', 'Maiko Guide', 'guide_maiko',
             'Kyoto+geisha+maiko', main, faq_ld, published='2026-12-06')
print(url)
