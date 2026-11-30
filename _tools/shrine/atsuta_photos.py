import os, re, csv
from PIL import Image
U='/mnt/user-data/uploads/'
D='guides/atsuta-shrine/images/'; os.makedirs(D,exist_ok=True)
P=[ # slug, src, alt, caption text, author, lic, date, commons
('camphor','7a841f2a-image.jpg','The great camphor tree at Atsuta Shrine with a rope and paper streamers around its trunk',
 "The great camphor tree: a forked, moss-streaked trunk wrapped in a shimenawa rope with white paper streamers, sake barrels stacked to the left.",
 'Hyppolyte de Saint-Rambert','by4','30 April 2025','https://commons.wikimedia.org/w/index.php?search=Atsuta-jing%C5%AB+VLux5+hdsr+c07&title=Special:MediaSearch&type=image'),
('torii-gate','ad3b6b45-image.jpg','A large unpainted wooden torii on a gravel path at Atsuta Shrine with trees on both sides',
 "A large unpainted torii on a gravel path, with the forest closing in on both sides. Cars are parked beyond it, so this is one of the outer gates rather than the quiet inner path.",
 'Hyppolyte de Saint-Rambert','by4','30 April 2025','https://commons.wikimedia.org/w/index.php?search=Atsuta-jing%C5%AB+VLux5+hdsr+et03&title=Special:MediaSearch&type=image'),
('hall-gable','0c82e20c-image.jpg','A hall at Atsuta Shrine with a large gabled roof, gold-tipped beams and a dark-blue curtain with white crests',
 "A hall with a deep gabled entrance, gold-capped beam ends, a shimenawa rope and a dark-blue curtain with two white crests. Commons says only \"at Atsuta Shrine,\" so I won't name the building.",
 'Hyppolyte de Saint-Rambert','by4','30 April 2025','https://commons.wikimedia.org/w/index.php?search=Atsuta-jing%C5%AB+VLux5+hdsr+kd01&title=Special:MediaSearch&type=image'),
('kagura-den-2014','e75edfd6-image.jpg','A hall at Atsuta Shrine with a purple curtain bearing white crests, pine trees and a wide gravel courtyard',
 "The same kind of timber hall in summer, seen across a wide gravel courtyard, with a purple curtain and pines. Commons labels this file the Kagura-den (2014).",
 'Tomio344456','sa4','15 August 2014','https://commons.wikimedia.org/wiki/File:Kagura-den_in_Atsuta_Jingu_Shrine_2014.jpg'),
('kagura-hall','4a37bdde-image.jpg','An open-fronted wooden hall at Atsuta Shrine with a large sloping roof and visitors at the counters',
 "An open-fronted hall with a big sweeping roof and visitors at its counters. The signs read as 祈祷 and 神楽 (prayer and kagura), so I take it to be where prayers are requested.",
 'Hyppolyte de Saint-Rambert','by4','30 April 2025','https://commons.wikimedia.org/w/index.php?search=Atsuta-jing%C5%AB+VLux5+hdsr+at22&title=Special:MediaSearch&type=image'),
('hall-shimenawa','e24d6c1a-image.jpg','A wooden hall at Atsuta Shrine with a curved gable, a thick shimenawa rope and stone steps',
 "A building with a curved gable, a thick shimenawa rope with zigzag paper streamers and a short flight of stone steps. Commons gives no building name, so it stays unnamed here.",
 'Hyppolyte de Saint-Rambert','by4','30 April 2025','https://commons.wikimedia.org/w/index.php?search=Atsuta-jing%C5%AB+VLux5+hdsr+sa01&title=Special:MediaSearch&type=image'),
('bunka-den','c31972c7-image.jpg','The long, low, horizontally slatted Bunka-den treasure hall in the grounds of Atsuta Shrine',
 "The Bunka-den (文化殿), the treasure hall in the grounds: a long, low concrete building with horizontal slatting, very unlike the timber shrine halls. Opening hours and admission are on the shrine's official page.",
 'KKPCW (Kyu3)','sa4','11 March 2023','https://commons.wikimedia.org/wiki/File:Bunka-Den_Treasure_Exhibition_Hall_in_Atsuta_Shrine_-_3.jpg'),
]
LIC={'by4':('CC BY 4.0','https://creativecommons.org/licenses/by/4.0/'),'sa4':('CC BY-SA 4.0','https://creativecommons.org/licenses/by-sa/4.0/')}
FIG={}
rows=[]
for slug,src,alt,cap,au,lk,date,cm in P:
    im=Image.open(U+src).convert('RGB')
    if im.width>1200: im=im.resize((1200,round(im.height*1200/im.width)),Image.LANCZOS)
    im.save(f'{D}{slug}.jpg',quality=84); im.save(f'{D}{slug}.webp',quality=80)
    ln,lu=LIC[lk]
    FIG[slug]=(f'<figure style="margin:36px auto;max-width:760px;">\n      <picture><source srcset="/{D}{slug}.webp" type="image/webp"><img src="/{D}{slug}.jpg" alt="{alt}" loading="lazy" style="width:100%;height:auto;border-radius:4px;display:block;"></picture>\n      <figcaption style="font-size:13px;color:var(--enshu);margin-top:10px;text-align:center;line-height:1.6;">{cap}<br>Photo: {au}, <a href="{lu}" target="_blank" rel="noopener" style="color:var(--enshu);">{ln}</a>, {date}, via <a href="{cm}" target="_blank" rel="noopener" style="color:var(--enshu);">Wikimedia Commons</a> (resized)</figcaption>\n    </figure>\n')
    rows.append(['guides/atsuta-shrine',f'/{D}{slug}.jpg',ln,lu,cm,f'{cap} Photo: {au}, {ln}, {date}, via Wikimedia Commons (resized)'])
f='guides/atsuta-shrine/index.html'; h=open(f,encoding='utf-8').read()
# camphor
a='Its vast, gnarled trunk is a living monument, and a favorite quiet spot for visitors to pause.</p>\n'
assert a in h; h=h.replace(a,a+'\n    '+FIG['camphor'],1)
# walk: new h3 before sub-shrine figure
m='    <figure style="margin:36px 0;max-width:420px;margin-left:auto;margin-right:auto;">\n      <picture><source srcset="/images/atsuta-subshrine.webp"'
assert m in h
new=('    <h3>The Gates and Halls Along the Way</h3>\n'
 '    <p>The first thing you meet is size. The outer torii are plain, unpainted timber, and the gravel paths beyond them are wide enough that the forest feels like a park rather than a trail.</p>\n    '+FIG['torii-gate']+
 '    <p>Closer in, the halls are all clean, unpainted wood with gold-capped beam ends and heavy shimenawa ropes. The dark-blue and purple curtains carry white crests, a quick way to tell you are near a sanctuary front. I have kept the building names out of the captions where Commons does not give them.</p>\n    '+FIG['hall-gable']+FIG['kagura-den-2014']+FIG['hall-shimenawa']+
 '    <h3>Where to Ask for a Prayer</h3>\n    <p>The open-fronted hall below is the busiest corner on a sunny day, with visitors lining up at its counters. If you want a kagura prayer or a blessing rather than just a quiet bow, the signs on this hall are the ones to follow. Check the shrine\'s official page for current hours and fees.</p>\n    '+FIG['kagura-hall'])
h=h.replace(m,new+'\n'+m,1)
# bunka-den
b='A separate, more traditional Treasure Hall displays additional swords, documents, and ceremonial objects. (The grounds are free; these museums charge separate admission.)</p>\n'
assert b in h; h=h.replace(b,b+'\n    '+FIG['bunka-den'],1)
h=re.sub(r'("dateModified"\s*:\s*")[0-9-]+',r'\g<1>2026-11-30',h)
open(f,'w',encoding='utf-8').write(h)
w=open('PHOTO-CREDITS.csv','a',newline='',encoding='utf-8')
cw=csv.writer(w,lineterminator='\r\n'); [cw.writerow(r) for r in rows]; w.close()
s=open('sitemap.xml',encoding='utf-8').read()
s=re.sub(r'(<loc>https://sacred-japan.net/guides/atsuta-shrine/</loc>\s*<lastmod>)[0-9-]+',r'\g<1>2026-11-30',s)
open('sitemap.xml','w',encoding='utf-8').write(s)
