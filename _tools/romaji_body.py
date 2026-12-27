#!/usr/bin/env python3
"""本文(p/li/dd/td)のローマ字を、ページごとに最初の1か所だけ『romaji (English gloss)』にする（冪等）。
すでに括弧で説明があるページ・語、リンク内・見出し内、複合語（ema plaques 等）は触らない。--dry で差分のみ表示。"""
import re,glob,sys,collections
DRY='--dry' in sys.argv
G={
'goshuincho':'stamp book','goshuin':'shrine stamps','omamori':'protective charms','hatsumode':'first shrine visit of the year',
'shukubo':'temple lodging','ema':'wooden wish plaques','shimenawa':'sacred rope','haiden':'worship hall','honden':'main hall',
'omikuji':'fortune slips','osechi':'New Year feast','ozoni':'New Year mochi soup','matsuri':'festival','kagura':'sacred dance',
'ofuda':'paper talisman','setsubun':'Bean-Throwing Festival','temizuya':'purification fountain','karaage':'fried chicken',
'izakaya':'Japanese pub','butsudan':'Buddhist altar',
}
COMP=re.compile(r'^\s+(rope|ropes|plaque|plaques|box|boxes|dance|dances|prayer|prayers|visit|visits|festival|festivals|float|floats|counter|counters|ritual|rituals|performance|performances|hall|halls|ceremony|season|tradition|rankings?|crowds?|New|fortune|fortunes|slip|slips|amulets?|charms?|stamps?|book|books|altar|altars|soup|feast|fried|pub|fountain|talisman|talismans|lodging|lodgings|stay|stays)\b',re.I)
def gloss_exists(text,w):
    return re.search(r'\(\s*'+w+r'\b',text,re.I) or re.search(r'\b'+w+r'\s*\(',text,re.I) or re.search(r'\b'+w+r'\s*(—|–|:|,)\s*(the|a|an|japan|literally|meaning)',text,re.I)
cnt=collections.Counter(); ex=[]
def process(f):
    s=open(f,encoding='utf-8').read(); orig=s
    body=re.sub(r'<(script|style)\b.*?</\1>','',s,flags=re.S)
    plain=re.sub(r'<[^>]+>',' ',body)
    for w,gl in G.items():
        if not re.search(r'\b'+w+r'\b',plain,re.I): continue
        if gloss_exists(plain,w): continue
        done=False
        def edit_block(m):
            nonlocal done
            if done: return m.group(0)
            inner=m.group(2); off=m.start(2)-m.start(0)
            parts=re.split(r'(<a\b[^>]*>.*?</a>|<[^>]+>)',inner,flags=re.S)
            for i,p in enumerate(parts):
                if i%2==1 or p.startswith('<'): continue
                for mm in re.finditer(r'\b('+w+r')\b',p,re.I):
                    before=p[:mm.start()]; after=p[mm.end():]
                    if before.endswith('-') or after.startswith('-') or after.startswith("'") or after.startswith('’'): continue
                    if COMP.match(after) or re.search(r'(wooden|sacred|paper|fortune|new year|bean)\s$',before,re.I) or re.match(r'^\s+bean',after,re.I): continue
                    p2=p[:mm.end()]+' ('+gl+')'+p[mm.end():]
                    parts[i]=p2; done=True; cnt[w]+=1
                    if len(ex)<60: ex.append((f,p[max(0,mm.start()-45):mm.end()+30].replace('\n',' '),p2[max(0,mm.start()-45):mm.end()+len(gl)+34].replace('\n',' ')))
                    break
                if done: break
            return m.group(0)[:off]+''.join(parts)+m.group(0)[off+len(inner):]
        s=re.sub(r'<(p|li|dd|td)\b[^>]*>(.*?)</\1>',edit_block,s,flags=re.S)
    if s!=orig and not DRY: open(f,'w',encoding='utf-8').write(s)
    return s!=orig
n=0
for f in sorted(glob.glob('**/*.html',recursive=True)):
    if f.startswith(('_','node_modules')): continue
    if process(f): n+=1
print('pages changed',n)
for w,c in cnt.most_common(): print(w,c)
for f,a,b in ex: print('\n',f,'\n  -',a,'\n  +',b)
