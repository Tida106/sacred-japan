#!/usr/bin/env python3
"""Idempotent: add <style id="footer-light"> (pale sakura footer, rose text, gold logo) to every page with a <footer>."""
import subprocess,re
CSS='''<style id="footer-light">
footer{background:linear-gradient(#fde3ea,#f8c9d6)!important;border-top:4px solid #e3a0b5!important}
footer,footer *{color:#8a2f5e!important}
footer a{color:#8a2f5e!important;font-weight:700!important}
footer a:hover{color:#d6336c!important}
footer .footer-logo-text{background:linear-gradient(180deg,#ffe066 0%,#ffc800 50%,#f5b400 100%)!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important;-webkit-text-fill-color:transparent!important;filter:drop-shadow(0 1px 1px rgba(110,50,60,.45))}
</style>
'''
files=subprocess.check_output(['git','ls-files','*.html'],text=True).split()
n=0
for f in files:
    s=open(f,encoding='utf-8').read()
    if '<footer' not in s: continue
    if 'id="footer-light"' in s:
        s2=re.sub(r'<style id="footer-light">.*?</style>\n?',CSS,s,flags=re.S)
    else:
        s2=s.replace('</head>',CSS+'</head>',1)
    if s2!=s: open(f,'w',encoding='utf-8').write(s2); n+=1
print('updated',n)
