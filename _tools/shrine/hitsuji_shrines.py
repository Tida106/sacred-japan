# Sheep shrines 2027 guide builder (2026-12-29). Reuses shrine_common.build.
import pathlib
_src=pathlib.Path(__file__).with_name('shrine_common.py').read_text(encoding='utf-8').replace("'2026-11-25'","'2026-12-29'")
exec(_src)
CS='https://commons.wikimedia.org/w/index.php?search=%s&title=Special:MediaSearch&type=image'
photos={
 'sheep-family':('311a5295','Asturio Cantabrio','bysa4',CS%'Hitsuji%20Shrine%20Nagoya'),
 'chozuya':('11706995','Bariston','bysa4',CS%'Hitsuji%20Shrine%20Nagoya'),
}
def body(fig,a):
    viator='https://www.viator.com/search/Nagoya?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan'
    return f'''<main>
{fig('sheep-family','A gray stone ewe lying down with a straw sacred rope around her neck, and a small stone lamb in a rope ring beside her, at Hitsuji Shrine in Nagoya','A stone ewe and her lamb at Hitsuji Shrine, Nagoya',hero=True)}
<aside class="toc"><h2>Contents</h2><ol>
<li><a href="#why">Why so few sheep shrines?</a></li>
<li><a href="#gunma">Hitsuji Shrine, Gunma, and Sakisaki Shrine</a></li>
<li><a href="#nagoya">Hitsuji Shrine, Nagoya</a></li>
<li><a href="#more">More sheep charms and stamps</a></li>
<li><a href="#see">Places where you can meet sheep</a></li>
<li><a href="#temples">The sheep-year Buddha</a></li>
<li><a href="#tips">Before you go</a></li>
<li><a href="#faq">FAQ</a></li>
</ol></aside>
<article>
<p class="opening" id="opening">2027 is the Year of the Sheep (<em>hitsuji-doshi</em>, 未年), and as a licensed guide I get one question every twelve years: where are the sheep shrines? The honest answer is that there are very few. This guide covers the ones I could confirm, what each one offers, and which details you should check with the shrine before you travel. All prices were checked on December 29, 2026.</p>

<h2 id="why">Why So Few Sheep Shrines?<span class="h2-jp">羊の神社が少ない理由</span></h2>
<p>In Japan the zodiac animal for 2027 is the sheep, not the goat. It is the year Hinoto-Hitsuji (丁未), and it begins on January 1, not at Lunar New Year. Sheep were not native to Japan, so they have no old tradition as messengers of the kami, and the shrines most often linked to them are linked through a name or a legend.</p>
<p>Only two shrines are named Hitsuji Shrine (羊神社): one in Annaka, Gunma, and one in Nagoya. Neither is named for the zodiac. The Gunma shrine takes its name from the character 羊 carved on the Tago Monument and from a local hero called Hitsuji-dayu. The Nagoya shrine is also tied to the Hitsuji-dayu legend. Still, both have sheep statues and sheep charms, and both are popular first-visit-of-the-year stops in a sheep year. Our {a('/guides/hatsumode/','New Year shrine visit (hatsumode) guide','hatsumode')} explains how to go.</p>

<h2 id="gunma">Hitsuji Shrine in Gunma, and Sakisaki Shrine<span class="h2-jp">羊神社（群馬）と咲前神社</span></h2>
<p>Hitsuji Shrine in Annaka sits quietly in the woods and has a pair of sheep statues in front of the hall. The grounds are unstaffed, so the charms and stamps are given out at <strong>Sakisaki Shrine</strong>, which looks after it, about five minutes away by car. Sakisaki&rsquo;s official page says that charms, ofuda and goshuin are available at its shrine office, and gives a phone number for questions (027-381-2726, 9:00 to 16:00, irregular days off).</p>
<p>The official page lists these Hitsuji Shrine items (the offering is the <em>hatsuho-ryo</em>):</p>
<table style="border-collapse:collapse;margin:12px 0 24px;"><tbody>
<tr><td style="padding:4px 18px 4px 0;">Fluffy sheep charm (mokomoko hitsuji mamori)</td><td>800 yen</td></tr>
<tr><td style="padding:4px 18px 4px 0;">Sheep charm</td><td>800 yen</td></tr>
<tr><td style="padding:4px 18px 4px 0;">Drawstring-bag charm</td><td>700 yen</td></tr>
<tr><td style="padding:4px 18px 4px 0;">Wooden-tag charm, health charm, clay-bell traffic charm</td><td>800 yen each</td></tr>
<tr><td style="padding:4px 18px 4px 0;">Strap charm</td><td>600 yen</td></tr>
<tr><td style="padding:4px 18px 4px 0;">Hitsuji daruma (sheep daruma)</td><td>1,500 yen</td></tr>
</tbody></table>
<p>The daruma is the item people talk about. Gunma is famous for its Takasaki daruma, and this one has a gentler face. Check the shrine&rsquo;s own page, <a href="https://www.sakisaki.net/pages/33/" target="_blank" rel="noopener" style="color:var(--beni);text-decoration:underline;">Sakisaki Shrine&rsquo;s charm list</a>, before you go, as stock and hours around New Year can change.</p>

<h2 id="nagoya">Hitsuji Shrine, Nagoya<span class="h2-jp">羊神社（名古屋）</span></h2>
<p>The Nagoya shrine stands in a residential street in Kita Ward (Tsuji-cho). It is small, but the sheep are everywhere. A stone ewe and lamb sit in front of the hall in place of the usual guardian dogs, there are sheep in the openwork carving inside, and even the tap at the water basin is a sheep.</p>
{fig('chozuya','A stone sheep wearing a straw rope lies on a granite block at a shrine hand-washing basin, with water pouring from its mouth','The temizuya (hand-purification fountain) at Hitsuji Shrine: the water comes from the sheep&rsquo;s mouth')}
<p>Local tradition says Hitsuji-dayu stopped here on his way to the capital at Nara and enshrined the god of fire. The shrine also appears in the Engishiki, a Heian-period register of shrines, under an ancient provincial name. Sheep designs are reported on its charms, ema and clay bells, and a goshuin is given out at the shrine office.</p>
<p><strong>Check before you go:</strong> I could not find an official page listing the items or prices. The shrine office is open only on limited days, so confirm on the shrine&rsquo;s official X account (<a href="https://x.com/hitsuzijinjya" target="_blank" rel="noopener" style="color:var(--beni);text-decoration:underline;">@hitsuzijinjya</a>). It is roughly a 5 to 10 minute walk from Kamiiida Station, and there is no parking on the grounds. In the last sheep year, lines were reported to be very long.</p>

<h2 id="more">More Sheep Charms and Stamps<span class="h2-jp">羊の授与品</span></h2>
<h3>Shimogamo Shrine, Kyoto</h3>
<p>The World Heritage shrine&rsquo;s official site announces a limited Year of the Sheep goshuin (a sheep ink painting by Hidekichi Shigemoto), handed out from midnight on January 1, 2027, plus a pair of red-and-white sheep clay bells (parent and child) and a large sheep ema on display at the Hosodono hall. The prices are on the shrine&rsquo;s New Year items page, so check them there. The site&rsquo;s page on its zodiac shrines (<em>Kotosha</em>) does not say which one belongs to sheep years, so I will not guess.</p>
<h3>Shichisha Shrine, Tokyo</h3>
<p>Shichisha Shrine in Nishigahara, Kita Ward, offers a sleeping-sheep wool charm for good sleep and health. It was listed at 1,000 yen when I checked, and a limited pink version is reported for New Year 2027. It is about a four-minute walk from Nishigahara Station on the Namboku line. Confirm the charm and its price with the shrine.</p>
<h3>Miyagi: Hitsujisaki Shrine</h3>
<p>Hitsujisaki Shrine in Ishinomaki has no sheep statue, but is reported to give out a charm with a sheep and lamb. I could not find an official page for it, so treat the details as unconfirmed.</p>

<h2 id="see">Places Where You Can Meet Sheep<span class="h2-jp">羊に会える場所</span></h2>
<p>These do not confirm charms, but the sheep are worth the visit.</p>
<ul class="practical-list">
<li><strong>Izumi Anashi Shrine, Izumiotsu (Osaka):</strong> the city is known for blankets, and sheep statues greet visitors at the water basin and outside the grounds.</li>
<li><strong>Chiba Shrine, Chiba:</strong> the Fukutokuden building carries the twelve zodiac animals on its eight sides. The southwest face (<em>hitsuji-saru</em>) shows a sheep and a monkey.</li>
</ul>

<h2 id="temples">The Sheep-Year Buddha<span class="h2-jp">未年の守り本尊</span></h2>
<p>In the Japanese zodiac, each year has a Buddha who protects people born in it. For the sheep (and monkey) years it is <strong>Dainichi Nyorai</strong>, the Great Sun Buddha. Temples that enshrine him include Toji in Kyoto and Kongobuji on Mount Koya. If you want a temple instead of a shrine, these are natural choices, and our {a('/guides/mount-koya/','Mount Koya guide','koya')} covers one of them.</p>

<h2 id="tips">Before You Go<span class="h2-jp">参拝前の確認</span></h2>
<ul class="practical-list">
<li><strong>Confirm items and hours</strong> on the shrine&rsquo;s official page or social account. Offices run limited hours at New Year, and special goshuin run out.</li>
<li><strong>Avoid January 1 to 3</strong> if you can. These shrines are small, and long lines are likely in a sheep year.</li>
<li><strong>Bring coins and small notes.</strong> Charms are usually paid for in cash.</li>
<li><strong>Be quiet around houses.</strong> The Nagoya shrine in particular sits in a residential area.</li>
</ul>
<p>New to goshuin and charms? Read our {a('/culture/goshuin-guide/','shrine stamp (goshuin) guide','goshuin')} and {a('/culture/omamori-guide/','lucky charms (omamori) guide','omamori')}. For unusual designs, see {a('/culture/unique-omamori/','unique charms','unique')}.</p>
<div class="key-callout">Planning to combine Nagoya with other stops? <a href="{viator}" target="_blank" rel="noopener sponsored" style="color:var(--beni);text-decoration:underline;" onclick="trackEvent('click','affiliate','viator_hitsuji')">Search tours in Nagoya on Viator</a>.</div>

<section id="faq"><h2>Frequently Asked Questions<span class="h2-jp">よくある質問</span></h2>
@@FAQ@@</section>
<p>May the Year of the Sheep be a gentle one for you. 良い未年を.</p>
</article>
</main>'''
faqs=[
 ('Are there shrines for the Year of the Sheep in Japan?','Very few. Only two shrines are named Hitsuji Shrine, in Annaka (Gunma) and Nagoya. Other shrines, such as Shimogamo in Kyoto, offer sheep goshuin, clay bells or ema for 2027.'),
 ('Is the Gunma Hitsuji Shrine named after the zodiac sheep?','No. Its name comes from the character 羊 on the Tago Monument and the legendary Hitsuji-dayu. Sheep statues and charms were added later, which is why it is popular in sheep years.'),
 ('Where do I get a goshuin for the Gunma Hitsuji Shrine?','At the shrine office of Sakisaki Shrine, which manages it. The Hitsuji Shrine itself is unstaffed.'),
 ('How much are the sheep charms at Sakisaki Shrine?','Most are 600 to 800 yen. The drawstring-bag charm is 700 yen and the sheep daruma is 1,500 yen, according to the shrine&rsquo;s official page checked on December 29, 2026.'),
 ('When is the Year of the Sheep?','2027 (Reiwa 9), a Hinoto-Hitsuji year. In Japan the new zodiac year begins on January 1.'),
]
build(dict(slug='hitsuji-shrines',ev='hitsuji',jp='羊神社',en='Hitsuji Shrine',dest='Nagoya',photos=photos,thumb='sheep-family',
 title='Sheep Shrines for 2027: Hitsuji Shrines, Sheep Charms and Goshuin in Japan',
 desc='Where to find sheep shrines in Japan for the 2027 Year of the Sheep: the two Hitsuji Shrines in Gunma and Nagoya, sheep charms and goshuin, prices and what to check before you go.',
 kw='Hitsuji Shrine, sheep shrine Japan, Year of the Sheep 2027, sheep omamori, sheep goshuin, Sakisaki Shrine, Shimogamo Shrine sheep',
 h1='<h1>Sheep Shrines for 2027: <em>Hitsuji Shrines, Charms and Goshuin</em></h1>',
 tag='The two Hitsuji Shrines, sheep charms and where to meet sheep in 2027.',
 faqs=faqs,body=body,og=('Sheep Shrines for 2027:','Hitsuji Shrines and Charms'),
 sources=[('https://www.sakisaki.net/pages/33/','sakisaki','Sakisaki Shrine (charm list)'),
  ('https://www.sakisaki.net/pages/45/','sakisaki2','Sakisaki Shrine (Hitsuji Shrine page)'),
  ('https://www.shimogamo-jinja.or.jp/','shimogamo','Shimogamo Shrine'),
  ('https://www.nippon.com/ja/articles/-/59158','nippon','nippon.com (sheep shrines)'),
  ('https://www.toretabi.jp/zipangclub/page/tabineta2612_1.html','toretabi','Toretabi'),
  ('https://co-trip.jp/article/741192','cotrip','Co-Trip (Shichisha Shrine)')]))
import re as _re
_f=R+'guides/hitsuji-shrines/index.html'; _s=open(_f,encoding='utf-8').read()
_s=_s.replace('max-height:420px;object-fit:cover;','max-height:420px;object-fit:cover;object-position:30% 50%;',1)
open(_f,'w',encoding='utf-8').write(_s)
