"""Header logo and menu in raised 3D lettering (option A, 2026-12-14). Idempotent: re-run after rebuilding pages."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]
CSS = '''<style id="nav-3d">
.nav-logo-mark{border-radius:50%;box-shadow:0 0 0 2px #ffe45c,0 4px 0 1px #5c1c61,0 8px 10px rgba(50,0,50,.5)!important}
.nav-logo-text{text-shadow:0 1px 0 #6c2170,0 2px 0 #5d1b63,0 3px 0 #4f1555,0 5px 7px rgba(45,0,45,.5)!important}
.nav-logo-jp{text-shadow:0 1px 0 #6c2170,0 2px 0 #4f1555,0 3px 4px rgba(45,0,45,.45)!important}
@media(min-width:769px){
.nav-logo-mark{box-shadow:0 0 0 3px #ffe45c,0 9px 0 2px #5c1c61,0 17px 20px rgba(50,0,50,.55)!important;transform:translateY(-4px)}
.nav-logo-text,.nav-links>li>a{text-shadow:0 1px 0 #752578,0 2px 0 #6c2170,0 3px 0 #621d67,0 4px 0 #58195e,0 5px 0 #4f1555,0 10px 10px rgba(45,0,45,.55)!important}
.nav-logo-jp,.nav-links>li>a::after{text-shadow:0 1px 0 #6c2170,0 2px 0 #5d1b63,0 3px 0 #4f1555,0 6px 6px rgba(45,0,45,.5)!important}
}
</style>
'''
n = 0
for p in R.rglob('*.html'):
    if '_tools' in p.parts or '.git' in p.parts: continue
    s = p.read_bytes().decode('utf-8')
    if 'id="nav-prominent"' not in s: continue
    s = re.sub(r'<style id="nav-3d">.*?</style>\n', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    p.write_bytes(s.encode('utf-8')); n += 1
print(n, 'pages')
