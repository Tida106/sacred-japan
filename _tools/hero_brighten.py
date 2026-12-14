#!/usr/bin/env python3
"""Brightness-only correction for the home hero photos (artworks arts-1/2/6 excluded).
Always reads the untouched originals from commit 4bc602a, so it is safe to re-run."""
import glob, subprocess, cv2, numpy as np
BASE='4bc602a'; SKIP={'arts-1','arts-2','arts-6'}
for f in sorted(glob.glob('images/hero-collage/*.webp')):
    if f.rsplit('/',1)[1][:-5] in SKIP: continue
    raw=subprocess.check_output(['git','show',f'{BASE}:{f}'])
    im=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); L=lab[:,:,0]
    lo,hi=np.percentile(L,(0.6,99.4))
    L=np.clip((L.astype(np.float32)-lo)*255/(hi-lo),0,255)
    L=(255*(L/255)**0.9).astype(np.uint8)          # lift shadows a little
    c=cv2.createCLAHE(clipLimit=1.4,tileGridSize=(6,6)).apply(L)
    lab[:,:,0]=cv2.addWeighted(L,0.6,c,0.4,0)
    cv2.imwrite(f,cv2.cvtColor(lab,cv2.COLOR_LAB2BGR),[cv2.IMWRITE_WEBP_QUALITY,86])
