#!/usr/bin/env python3
"""見出し・ボタン・カード名などのローマ字を『英語 (ローマ字)』に直す（冪等）。
HTMLの本文テキスト部分(タグ・属性・script/styleは除く。ld+jsonは対象)と、_tools/*.py のHTML文字列に適用。"""
import re,glob,sys,collections
R=[
# --- Omamori
(r'Omamori Guide','Lucky Charms (Omamori) Guide'),(r'omamori guide','lucky charms (omamori) guide'),
(r'Unique Omamori:','Unique Lucky Charms (Omamori):'),
(r'Are Character Charms Real Omamori\?','Are Character Charms Real Lucky Charms (Omamori)?'),
(r'Other Forms of Omamori','Other Forms of Lucky Charms (Omamori)'),
(r'Wearable Omamori: Bracelets','Wearable Lucky Charms (Omamori): Bracelets'),
(r'Reception Office and Omamori','Reception Office and Lucky Charms (Omamori)'),
(r'What Omamori Actually Are','What Lucky Charms (Omamori) Actually Are'),
(r'Reading Omamori at a Glance','Reading Lucky Charms (Omamori) at a Glance'),
(r'When and How to Return an Omamori','When and How to Return a Lucky Charm (Omamori)'),
(r'Do Not (“|&ldquo;|")Buy(”|&rdquo;|") an Omamori',lambda m:'Do Not '+m.group(1)+'Buy'+m.group(2)+' a Lucky Charm (Omamori)'),
(r'Omamori as Gifts','Lucky Charms (Omamori) as Gifts'),
(r'What a Japanese Omamori Really Is','What a Japanese Lucky Charm (Omamori) Really Is'),
(r'What an Omamori Really Is','What a Lucky Charm (Omamori) Really Is'),
(r'Cosmology of the Japanese Omamori','Cosmology of the Japanese Lucky Charm (Omamori)'),
# --- Goshuin
(r'(?<!Stamp \()Goshuin Guide','Shrine Stamp (Goshuin) Guide'),(r'goshuin guide','shrine stamp (goshuin) guide'),
(r'Begin Your Own Goshuin Collection','Begin Your Own Shrine Stamp (Goshuin) Collection'),
(r'Find the Goshuin Office','Find the Stamp (Goshuin) Office'),
(r'Receive Your Goshuin','Receive Your Stamp (Goshuin)'),
(r'Where Goshuin Began','Where Stamps (Goshuin) Began'),
(r'The Elements of a Goshuin','The Elements of a Stamp (Goshuin)'),
(r'What is a Goshuin\?','What Is a Shrine Stamp (Goshuin)?'),
(r'How to Get a Goshuin','How to Get a Stamp (Goshuin)'),
(r'How to Get a Stamp \(Goshuin\) \(Step-by-Step\)','How to Get a Stamp (Goshuin), Step by Step'),
(r'Reading Your Goshuin','Reading Your Stamp (Goshuin)'),
(r'Beautiful Goshuin Sites','Beautiful Stamp (Goshuin) Sites'),
(r'Two Traditions, Two Goshuin','Two Traditions, Two Stamps (Goshuin)'),
(r'Multiple Goshuin per Visit','Multiple Stamps (Goshuin) per Visit'),
(r"Offer Goshuin at This Site","Offer Stamps (Goshuin) at This Site"),
(r'Choosing Your Goshuincho','Choosing Your Stamp Book (Goshuincho)'),
(r'a Filled Goshuincho','a Filled Stamp Book (Goshuincho)'),
(r'Into Your Goshuincho','Into Your Stamp Book (Goshuincho)'),
(r'Open Your Goshuincho','Open Your Stamp Book (Goshuincho)'),
# --- Hatsumode
(r'Hatsumode Guide 2027','New Year Shrine Visit (Hatsumode) Guide 2027'),
(r'Hatsumode 2027','First Shrine Visit (Hatsumode) 2027'),
(r'(?<!\()hatsumode guide','New Year shrine visit (hatsumode) guide'),
(r'Temple That Invented Hatsumode','Temple That Invented the New Year Shrine Visit (Hatsumode)'),
(r'Hatsumode, Blossoms and the June Festival','New Year Visits (Hatsumode), Blossoms and the June Festival'),
(r'Guide: Matsuri, Hatsumode, and Sacred','Guide: Festivals, New Year Shrine Visits, and Sacred'),
(r'Guide: Matsuri, Setsubun, and Sacred','Guide: Festivals, Bean Festival, and Sacred'),
(r'Guide: Matsuri, Yabusame, and Sacred','Guide: Festivals, Horseback Archery (Yabusame), and Sacred'),
# --- Matsuri / festivals
(r'Hana Matsuri: The Buddha','Flower Festival (Hana Matsuri): The Buddha'),
(r'\b(Gion|Sanja|Tenjin|Kanda|Aoi|Jidai|Nebuta|Yosakoi) Matsuri',lambda m:m.group(1)+' Festival'),
(r'(?<!Awa Odori )Awa Odori(?! Dance)(?!</)','Awa Odori Dance Festival'),
(r'How a Matsuri Works','How a Japanese Festival (Matsuri) Works'),
(r'4 Matsuri Worth the Trip','4 Festivals Worth the Trip'),
# --- Shukubo
(r'What Is a Shukubo, Exactly\?','What Is a Temple Stay (Shukubo), Exactly?'),
(r'Staying at a Shukubo','Staying at a Temple Lodging (Shukubo)'),
(r'Book Your Shukubo Ahead','Book Your Temple Stay (Shukubo) Ahead'),
(r'What a Shukubo Stay Is Really Like','What a Temple Stay (Shukubo) Is Really Like'),
(r"Beginner's Guide to Shukubo","Beginner's Guide to Temple Stays (Shukubo)"),
# --- Kamidana
(r'What Is a Kamidana, Exactly\?','What Is a Home Shinto Altar (Kamidana), Exactly?'),
(r'What Is a Kamidana\?','What Is a Home Shinto Altar (Kamidana)?'),
(r'(?<!\))Kamidana Guide','Home Shinto Altar (Kamidana) Guide'),
(r'Kamidana vs Butsudan: Not the Same Altar','Shinto Altar (Kamidana) vs Buddhist Altar (Butsudan): Not the Same'),
# --- Shichi-Go-San (7-5-3 を併記していない所のみ)
(r'(?<!\()Shichi-Go-San Guide(?!:)','7-5-3 Festival (Shichi-Go-San) Guide'),
(r"Children's Kimono: Shichi-Go-San","Children's Kimono: 7-5-3 Festival (Shichi-Go-San)"),
(r'What Shichi-Go-San Is','What the 7-5-3 Festival (Shichi-Go-San) Is'),
(r'(?<=>)Shichi-Go-San guide(?=<)','7-5-3 Festival (Shichi-Go-San) guide'),
# --- Food / others
(r'Osechi Cooking Timeline','New Year Feast (Osechi) Cooking Timeline'),
(r'(?<=>)Anpan(?=<)','Anpan (Sweet Bean Bun)'),
(r'Falls and Yakisoba','Falls and Fried Noodles (Yakisoba)'),
(r'At the Izakaya(?! \()','At the Izakaya (Japanese Pub)'),
(r'How to Order at an Izakaya(?! \()','How to Order at an Izakaya (Japanese Pub)'),
(r'Momiji Manju on Miyajima','Maple Leaf Buns (Momiji Manju) on Miyajima'),
(r'Not Quite Wagashi','Not Quite Traditional Sweets'),
(r'(Maiko &(?:amp;)?\s?Geiko) Guide',lambda m:m.group(1)+' (Kyoto Geisha) Guide'),
(r'Musubi-ishi, Charms and Omikuji','Musubi-ishi, Charms and Fortune Slips (Omikuji)'),
]
EXACT={'Kamidana':'Home Shinto Altar (Kamidana)','Omamori':'Lucky Charms (Omamori)','Goshuin':'Shrine Stamp (Goshuin)','Shichi-Go-San':'7-5-3 Festival (Shichi-Go-San)'}
C=[(re.compile(p),r) for p,r in R]
cnt=collections.Counter()
def fix(t,json_mode=False):
    o=t
    if t.strip() in EXACT and not json_mode:
        return t.replace(t.strip(),EXACT[t.strip()])
    for (rx,r),(p,_) in zip(C,R):
        t2=rx.sub(r,t)
        if t2!=t: cnt[p]+=len(rx.findall(t)); t=t2
    return t
def run_html(s):
    parts=re.split(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<[^>]+>)',s,flags=re.S)
    out=[]
    for p in parts:
        if p.startswith('<script'):
            if 'ld+json' in p[:120]: p=fix(p,True)
        elif p.startswith('<style') : pass
        elif p.startswith('<'):
            if re.match(r'<meta\b[^>]*(?:og:title|twitter:title)',p): 
                p=re.sub(r'(content=")([^"]*)(")',lambda m:m.group(1)+fix(m.group(2),True)+m.group(3),p)
        else: p=fix(p)
        out.append(p)
    return ''.join(out)
def main():
    ch=0
    for f in sorted(glob.glob('**/*.html',recursive=True)):
        if f.startswith(('_','node_modules')): continue
        s=open(f,encoding='utf-8').read(); n=run_html(s)
        if n!=s: open(f,'w',encoding='utf-8').write(n); ch+=1
    pc=0
    for f in sorted(glob.glob('_tools/**/*.py',recursive=True)):
        if f.endswith('romaji_to_english.py'): continue
        s=open(f,encoding='utf-8').read()
        n=s
        for (rx,r) in C: n=rx.sub(r,n)
        if n!=s: open(f,'w',encoding='utf-8').write(n); pc+=1
    print('html changed',ch,'py changed',pc)
    for p,c in cnt.most_common(): print(c,p)
main()
