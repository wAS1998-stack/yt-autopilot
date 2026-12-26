"""guide.py film out.jpg t_end : every scene of the opening without subtitles, with a ruler, to choose the upright window"""
import sys; sys.path.insert(0,'/tmp/bf/k'); film,o,te=sys.argv[1],sys.argv[2],float(sys.argv[3]); t0=float(sys.argv[4]) if len(sys.argv)>4 else 0
import env,cv2,numpy as np
import openp
g=openp.load() if film=='plane0' else env.load(film); S,C=g['SHOTS'],g['CUTS']
print('caption' in g, [k for k in g if 'capt' in k.lower()][:6])
g['caption']=lambda *a,**k:None; I=[]
for i,(s,f) in enumerate(S):
    if s<t0-.01 or s>=te: continue
    e=C[i+1]
    for p in ((.25,.85) if e-s>1.6 else (.7,)):
        t=s+(e-s)*p; a=g['frame'](int(t*30)).copy()
        for x in range(240,1920,240): cv2.line(a,(x,0),(x,1080),(0,255,255) if x%480==0 else (120,120,120),2)
        a=cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(a,f'{f.__name__} {t:.1f}',(6,262),0,.5,(0,0,0),3); cv2.putText(a,f'{f.__name__} {t:.1f}',(6,262),0,.5,(0,255,255),1); I.append(a)
while len(I)%5: I.append(I[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+5]) for k in range(0,len(I),5)]),[1,86]); print(len(I))
