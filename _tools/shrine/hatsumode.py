# Hatsumode guide builder (2026-12-15). Reuses shrine_common.build with today's date.
import pathlib
_src=pathlib.Path(__file__).with_name('shrine_common.py').read_text(encoding='utf-8').replace("'2026-11-25'","'2026-12-15'")
exec(_src)
IMG=R
CS='https://commons.wikimedia.org/w/index.php?search=%s&title=Special:MediaSearch&type=image'
photos={
 'nye-night':(IMG+'guides/hatsumode/images/nye-night.jpg','mizukoshi_izumi','by3',CS%'%E5%A4%A7%E6%99%A6%E6%97%A5%E3%81%AE%E5%A4%9C'),
 'sensoji-crowd':(IMG+'guides/hatsumode/images/sensoji-crowd.jpg','Dick Thomas Johnson','by2',CS%'Hatsumode%20at%20Sensoji'),
 'sensoji-omikuji':(IMG+'guides/hatsumode/images/sensoji-omikuji.jpg','Dick Thomas Johnson','by2',CS%'Hatsumode%20at%20Sensoji'),
 'kosatsu':(IMG+'guides/hatsumode/images/kosatsu.jpg','そらみみ (Soramimi)','bysa4',CS%'Kosatsu%20Osamesho'),
 'crowd':(IMG+'images/shrine-etiquette-kanda-myojin-crowd.jpg','Guilhem Vellut','by2',CS%'Kanda%20Myojin%20hatsumode'),
 'queue':(IMG+'guides/sumiyoshi-taisha/images/hongu-queue.jpg','そらみみ (Soramimi)','bysa4',CS%'Sumiyoshi%20taisha'),
 'torii':(IMG+'images/meiji-jingu-torii.jpg','Syced','cc0',CS%'Meiji%20Jingu%20torii'),
 'snow':(IMG+'guides/hokkaido-jingu/images/torii-snow.jpg','t-konno','bysa3',CS%'Hokkaido%20Shrine%20torii%20snow'),
 'kamidana':(IMG+'culture/kamidana/images/newyear.jpg','katorisi','by3',CS%'kamidana%20New%20Year'),
}
def body(fig,a):
    viator='https://www.viator.com/search/Tokyo?pid=P00298374&amp;mcid=42383&amp;medium=link&amp;campaign=sacred-japan'
    return f'''<main>
{fig('sensoji-crowd','A packed Nakamise street leading to Sensoji on New Year&rsquo;s Day, hung with red and white New Year decorations','Nakamise street on the way to Sensoji, January 1, 2023',hero=True)}
<aside class="toc"><h2>Contents</h2><ol>
<li><a href="#when">When to go</a></li>
<li><a href="#where">Where to go</a></li>
<li><a href="#how">What to do when you get there</a></li>
<li><a href="#charms">Old charms, new charms and fortunes</a></li>
<li><a href="#crowds">How to avoid the worst crowds</a></li>
<li><a href="#travel">Travelling over New Year 2026&ndash;2027</a></li>
<li><a href="#faq">FAQ</a></li>
</ol></aside>
<article>
<p class="opening" id="opening">As a licensed guide, I often tell visitors that Japan has one night when a shrine at one in the morning can feel as busy as a train station. That night is New Year&rsquo;s Eve, and the reason is <em>hatsumode</em> (初詣), the first shrine or temple visit of the year. Here is how to join in without spending your whole holiday in a queue.</p>

<h2 id="when">When to Go<span class="h2-jp">いつ行く</span></h2>
<p>The classic window is January 1 to 3, called <em>sanganichi</em>. Many people arrive before midnight on December 31 so that their first prayer falls right at the turn of the year.</p>
{fig('nye-night','A red torii hung with a straw rope and lit paper lanterns above stone steps to a small shrine on New Year&rsquo;s Eve','A small shrine on New Year&rsquo;s Eve, December 31, 2006')}
<p>Not every New Year&rsquo;s night is a crush. Here lanterns light a red torii, a thick straw <em>shimenawa</em> with white paper streamers hangs across it, and stone steps climb to the open hall. The plaque appears to read 惣祖神社. A neighborhood shrine like this is a lovely, quieter place to see in the year.</p>
<p>The photo at the top shows what New Year&rsquo;s Day can look like. This is Nakamise, the shopping street that leads to Sensoji, just before noon on January 1, 2023. Red and white decorations and tags reading 迎春 (&ldquo;welcoming spring&rdquo;) arch over the crowd, and the temple gate waits far ahead. Expect to move at the pace of the person in front of you.</p>
{fig('crowd','Crowds in front of the main hall of Kanda Myojin Shrine during hatsumode','Hatsumode crowds before the main hall of Kanda Myojin, Tokyo')}
<p>You do not have to rush. Plenty of people go later in the <em>matsunouchi</em> period, while New Year decorations are still up, usually until January 7. I know of no official deadline: your first visit of the year is your hatsumode. In 2027, January 1 is a Friday, so the first three days run into the weekend.</p>

<h2 id="where">Where to Go<span class="h2-jp">どこへ行く</span></h2>
<p>Any shrine or temple will do, including the small one near your hotel. If you want to see the great crowds, these are famous choices.</p>
{fig('torii','The great wooden torii of Meiji Jingu in Tokyo','The great torii at Meiji Jingu')}
<h3>{a('/guides/meiji-jingu/','Meiji Jingu, Tokyo','meiji')}</h3>
<p>Japan&rsquo;s best-known hatsumode shrine draws around three million people. Last season (2025&ndash;2026) it stayed open through New Year&rsquo;s Eve night, closed at 6:30 pm on January 1, and opened 6:40 am to 6:00 pm on January 2 and 3. The shrine warned of crowds from 10 pm on December 31 to 3 am, and from 10 am onward on each of the first three days. Check the <a href="https://www.meijijingu.or.jp/" target="_blank" rel="noopener">official site</a> for this year&rsquo;s hours.</p>
<h3>{a('/guides/sumiyoshi-taisha/','Sumiyoshi Taisha, Osaka','sumiyoshi')}</h3>
<p>About two million people come in the first three days, and long lines form before midnight. It is a three-minute walk from Sumiyoshi Taisha Station on the Nankai line.</p>
{fig('queue','Worshippers queuing before the first main hall of Sumiyoshi Taisha','The queue at the First Hongu of Sumiyoshi Taisha during the New Year prayer period')}
<h3>{a('/guides/naritasan-shinshoji/','Naritasan Shinshoji, Chiba','naritasan')} and {a('/guides/kawasaki-daishi/','Kawasaki Daishi','kawasaki')}</h3>
<p>Hatsumode is not only for shrines. These two Buddhist temples near Tokyo are among the busiest places in the country at New Year. Naritasan is about ten minutes on foot from Narita&rsquo;s JR and Keisei stations, which makes it a handy first or last stop near the airport. Kawasaki Daishi has a place in history too: railway campaigns to it helped turn hatsumode into a national custom.</p>
<h3>Other good choices</h3>
<p>{a('/guides/tsurugaoka-hachimangu/','Tsurugaoka Hachimangu','tsurugaoka')} in Kamakura, {a('/guides/omiya-hikawa-jinja/','Omiya Hikawa Shrine','hikawa')} in Saitama, {a('/guides/sensoji/','Sensoji','sensoji')} in Asakusa and {a('/guides/fushimi-inari-taisha/','Fushimi Inari Taisha','fushimi')} in Kyoto all see heavy New Year crowds. In the north, expect snow.</p>
{fig('snow','A large torii under snow with New Year visitors at Hokkaido Shrine','Hatsumode in the snow at Hokkaido Shrine, Sapporo')}

<h2 id="how">What to Do When You Get There<span class="h2-jp">参拝の流れ</span></h2>
<ul class="practical-list">
<li><strong>Bow at the gate</strong> (the torii at a shrine, the main gate at a temple).</li>
<li><strong>Rinse your hands</strong> at the water basin if it is in use.</li>
<li><strong>Join the queue</strong> for the main hall and have a coin ready. A five-yen coin is a popular choice.</li>
<li><strong>At a shrine:</strong> bow twice, clap twice, pray, bow once. <strong>At a temple:</strong> press your palms together and bow. No clapping.</li>
<li><strong>Visit the charm counter</strong> and draw a fortune afterwards.</li>
</ul>
<p>Some shrines have their own custom, so follow the signs. Our {a('/culture/shrine-etiquette/','shrine etiquette guide','etiquette')} explains each step.</p>

<h2 id="charms">Old Charms, New Charms and Fortunes<span class="h2-jp">お守り・おみくじ・絵馬</span></h2>
<p>New Year is the usual time to bring back last year&rsquo;s <em>omamori</em> (protective charms), household <em>ofuda</em> and decorative arrows. Look for a box or hut marked 古札納所 (<em>kosatsu nosho</em>). The items are later burned in a sacred fire. Keep rubbish and unrelated objects out of it. Returning them to where you got them is best; shrine items should go to a shrine and temple items to a temple.</p>
{fig('kosatsu','A wooden hall marked Kosatsu Osamesho for returning old charms at Ise&rsquo;s Inner Shrine','The hall for returning old charms at the Inner Shrine of Ise (Kotai Jingu), January 2019')}
<p>This is what a return hall can look like, at the Inner Shrine of Ise. The large sign reads 古札納所. The notices below are worth knowing: they ask visitors not to put in <em>shimenawa</em> (New Year straw ropes), and to take home the bags they carried their charms in. Rules differ from place to place, so read the signs before you drop anything in.</p>
<p>A fortune slip (<em>omikuji</em>) usually costs around 100 yen. Charms and wooden wish plaques (<em>ema</em>) are often around 500 to 1,000 yen, so bring small cash. 2027 is the Year of the Sheep (未年), so watch for sheep on this season&rsquo;s plaques and lucky goods. See our {a('/culture/omamori-guide/','lucky charms (omamori) guide','omamori')} to choose a charm.</p>
{fig('sensoji-omikuji','Visitors drawing fortunes at a vermilion hall at Sensoji with a sign reading omikuji 100 yen','The fortune counter at Sensoji, January 1, 2023')}
<p>At Sensoji the sign is easy to read even without much Japanese: みくじ 百円 means a fortune costs 100 yen. The plaque higher up appears to read 古札納所, so old charms and new fortunes meet under one roof. You will see a wooden chest of small drawers behind the visitors, which is where the fortune slips come from.</p>
{fig('kamidana','A household Shinto altar decorated with a straw rope and offerings for the New Year','A household altar dressed for the New Year')}

<h2 id="crowds">How to Avoid the Worst Crowds<span class="h2-jp">混雑を避ける</span></h2>
<ul class="practical-list">
<li><strong>Go early on January 2 or 3</strong>, or wait until after the three holidays.</li>
<li><strong>Choose a neighborhood shrine</strong> for midnight and visit the famous one later.</li>
<li><strong>Dress for standing still.</strong> Queues are outdoors and the night is cold.</li>
<li><strong>Follow police and staff.</strong> Entrances and one-way routes often change for New Year.</li>
</ul>

<h2 id="travel">Travelling Over New Year 2026&ndash;2027<span class="h2-jp">年末年始の旅</span></h2>
<ul class="practical-list">
<li><strong>Shinkansen:</strong> all Nozomi trains on the Tokaido and Sanyo lines are reserved seats only from December 25, 2026 to January 5, 2027. Book early.</li>
<li><strong>Cash:</strong> bank counters close for the holiday, so prepare yen before December 31.</li>
<li><strong>Closures:</strong> many museums, offices and independent shops close for several days around January 1.</li>
<li><strong>Late trains:</strong> all-night service differs by company and city. Check before you plan to come home after midnight.</li>
</ul>
<p>For the food and customs around the holiday, from year-end noodles to <em>osechi</em>, read our {a('/guides/seasonal-traditions/','seasonal traditions guide','seasonal')}.</p>
<div class="key-callout">Want someone to show you the way? <a href="{viator}" target="_blank" rel="noopener sponsored" onclick="trackEvent('click','affiliate','viator_hatsumode')">Search shrine and temple tours in Tokyo on Viator</a>, and check the dates, as not every tour runs over New Year.</div>

<section id="faq"><h2>Frequently Asked Questions<span class="h2-jp">よくある質問</span></h2>
@@FAQ@@</section>
<p>A new year in Japan begins with a small coin, two bows and a wish. I hope yours starts well. 良いお年を.</p>
</article>
</main>'''
faqs=[
 ('What is hatsumode?','Hatsumode is the first visit to a shrine or temple in the new year, to give thanks and pray for good fortune.'),
 ('When should I do hatsumode in 2027?','Most people go from January 1 to 3, 2027, or just after midnight as December 31 ends. Going later, for example by January 7, is also common.'),
 ('Do I have to go to a famous shrine?','No. Any shrine or temple is fine, and a neighborhood one is usually much less crowded.'),
 ('Can foreign visitors take part?','Yes. Visitors are welcome. Queue with everyone else, follow the signs and be considerate with cameras, especially in front of the main hall.'),
 ('What should I do with last year&rsquo;s omamori?','Return it to a collection box at a shrine or temple, ideally the place you received it. It will be burned respectfully.'),
 ('Do I need cash?','Bring coins and small notes for the offering box, fortunes, charms and food stalls, as many counters and stalls take cash.'),
]
build(dict(slug='hatsumode',ev='hatsumode',jp='初詣',en='Hatsumode',dest='Tokyo',photos=photos,thumb='sensoji-crowd',
 title='New Year Shrine Visit (Hatsumode) Guide 2027: Japan&#x27;s First Shrine Visit of the New Year',
 desc='First Shrine Visit (Hatsumode) 2027 explained by a licensed guide: when to go, famous shrines and temples, what to do, returning old charms, avoiding crowds and New Year travel.',
 kw='hatsumode, hatsumode 2027, Japan New Year shrine visit, New Year in Japan, Meiji Jingu New Year, Sumiyoshi Taisha hatsumode',
 h1='<h1>New Year Shrine Visit (Hatsumode) Guide 2027: <em>Your First Shrine Visit of the New Year</em></h1>',
 tag='When to go, where to go and what to do on Japan&rsquo;s busiest nights for prayer.',
 faqs=faqs,body=body,og=('New Year Shrine Visit (Hatsumode) Guide 2027:','Japan’s First Visit of the Year'),
 sources=[('https://www.meijijingu.or.jp/','meiji','Meiji Jingu'),
  ('https://ontrip.jal.co.jp/tokyo/17331061','jal','JAL OnTrip (Meiji Jingu last-season hours)'),
  ('https://www.mlit.go.jp/tagengo-db/en/R3-00144.html','mlit_sumiyoshi','MLIT on Sumiyoshi Taisha hatsumode'),
  ('https://www.mlit.go.jp/tagengo-db/en/H30-00525.html','mlit_omamori','MLIT on returning charms'),
  ('https://railway.jr-central.co.jp/nozomi/index.html','jr','JR Central Nozomi reserved periods')]))

# Inline text links in brand red (the template would otherwise show them blue).
import re as _re
_f=R+'guides/hatsumode/index.html'; _s=open(_f,encoding='utf-8').read()
_s=_re.sub(r'<a href="(https://www\.meijijingu\.or\.jp/|https://www\.viator\.com/search/Tokyo[^"]*)"(?![^>]*style=)([^>]*>(?:official site|Search shrine))',r'<a href="\1" style="color:var(--beni);text-decoration:underline;"\2',_s)
open(_f,'w',encoding='utf-8').write(_s)

# Keep the Sensoji gate roof in the cropped hero.
_s=open(_f,encoding='utf-8').read()
_s=_s.replace('max-height:420px;object-fit:cover;','max-height:420px;object-fit:cover;object-position:center 25%;',1)
open(_f,'w',encoding='utf-8').write(_s)
