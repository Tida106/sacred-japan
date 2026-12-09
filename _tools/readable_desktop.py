#!/usr/bin/env python3
"""Idempotent: add the desktop readability block to every page that still has the old 19.5px block.
Run after rebuilding any page from a builder:  python3 _tools/readable_desktop.py"""
import glob
CSS='<style id="readable-desktop">\n/* Desktop readability (2026-12-09): larger article text, rolled out from festivals/ trial */\n@media (min-width: 900px) {\narticle p, article p.opening { font-size: 24px; }\narticle ul li, article ol li { font-size: 24px; }\n.site-card p { font-size: 21px; }\n.toc { padding: 26px 30px; }\n.toc-label { font-size: 15px; }\n.toc-title { font-size: 30px; }\n.toc ol li { padding: 11px 0; gap: 16px; }\n.toc ol li::before { font-size: 20px; min-width: 38px; }\n.toc ol li a { font-size: 23px; }\narticle h2 .h2-jp { font-size: 18px; }\n.related-card { padding: 24px 28px; }\n.related-card-label { font-size: 14px; }\n.related-card-title { font-size: 28px; }\n.related-card-desc { font-size: 21px; line-height: 1.6; }\n.faq-item summary { font-size: 23px; }\n.faq-answer { font-size: 22px; line-height: 1.8; }\n.pull-quote { font-size: 25px; }\n.closing-block p { font-size: 24px; }\n.related-section h2 { font-size: 30px; }\n.related-section .h2-jp { font-size: 15px; }\n.sources-note { font-size: 16px; }\n}\n</style>\n'
n=0
for p in glob.glob('**/index.html',recursive=True):
    if p.startswith(('_tools','node_modules')): continue
    s=open(p,encoding='utf-8').read()
    if 'article p { font-size: 19.5px; }' not in s or 'id="readable-desktop"' in s: continue
    open(p,'w',encoding='utf-8').write(s.replace('</head>',CSS+'</head>',1)); n+=1
print('patched',n)
