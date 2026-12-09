#!/usr/bin/env python3
"""Idempotent: catch-all desktop readability block (callouts, dl/dd, tables, labels, breadcrumbs). Photo credits excluded.
Run after rebuilding pages from builders, together with readable_desktop.py."""
import glob
CSS='''<style id="readable-desktop-2">
/* Desktop readability catch-all (2026-12-09) */
@media (min-width: 900px) {
.key-callout p,.info-box p,.history-note p,.answer-callout p,.step-body p,.warning-body p,.access-body p,.pray-body p,.callout p,.note-box p,.cue-body p,.cue-body,.pray-section-body p,main > p{font-size:22px!important;line-height:1.75!important;}
article dd,article dt,main dd,main dt{font-size:22px!important;line-height:1.7!important;}
article td,article th,main td,main th{font-size:21px!important;line-height:1.6!important;}
article .element-cell,article .col-element{font-size:18px!important;}
article p.jp,article span.jp,article .pray-section-title .jp{font-size:inherit!important;}
.hero-label{font-size:14px!important;}
.hero-author{font-size:15px!important;}
.hero-stat-label{font-size:14px!important;}
.secnav-pill .sl{font-size:15px!important;}
.secnav-panel h3{font-size:15px!important;}
.secnav-panel a{font-size:17px!important;}
.toc-label{font-size:17px!important;}
.related-card-label{font-size:16px!important;}
.related-section .h2-jp{font-size:17px!important;}
.site-place{font-size:15px!important;}
.site-num{font-size:16px!important;}
.food-nav-h{font-size:15px!important;}
.hub-card-label{font-size:14px!important;}
.hub-card-desc{font-size:19px!important;}
.group-head .jp{font-size:14px!important;}
.region-name-jp{font-size:15px!important;}
.access-line{font-size:16px!important;}
.pray-section-label{font-size:14px!important;}
div[role="navigation"],div[role="navigation"] a,div[role="navigation"] span{font-size:17px!important;}
.hero-stat-label{font-size:15px!important;}
.section-h2-jp{font-size:17px!important;}
}
</style>
'''
n=0
for p in glob.glob('**/index.html',recursive=True):
    if p.startswith(('_tools','node_modules')) or p=='index.html': continue
    s=open(p,encoding='utf-8').read()
    if 'id="readable-desktop-2"' in s: continue
    open(p,'w',encoding='utf-8').write(s.replace('</head>',CSS+'</head>',1)); n+=1
print('patched',n)
