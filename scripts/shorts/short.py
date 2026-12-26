"""short.py film [look out.jpg t,t,..] : the opening of a film as an upright short with an end card that sends people to the full video"""
import sys,subprocess as sp; sys.path[:0]=['/tmp/bf/k','/home/claude/repo-yt']
import env,cv2,numpy as np,cairocffi as cairo,os
from shorts import C as CFG
AR=list(sys.argv); film=AR[1]; Z=CFG[film]; W,H,FPS,SR=1080,1920,30,48000; TOP=300; PH=1350
import openp
g=openp.load() if film=='plane0' else env.load(film); S,CU,VO=g['SHOTS'],g['CUTS'],g['VO']; Z.setdefault('end',__import__('math').floor(min([q for q,f in S if f.__name__==Z.get('title')] or [0])*30)/30); CAPS=[(a,b,w,c) for a,b,w,c in g['CAPS'] if a<Z['end']]; g['CAPS']=[]; g['LOGO']=g['NOTE']=g['txt'](' ',4,'#ffffff','#000000',0)
txt,word=g['txt'],g['word']; END=Z['end']; CARD=2.7; N=int(round((END+CARD)*FPS)); Y,WH='#ffd630','#ffffff'
import stage
def over(u): u=min(1,max(0,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2 if u<1 else 1
FADE=np.ones((PH,1),np.float32); FADE[:70,0]=np.linspace(0,1,70); FADE[-90:,0]=np.linspace(1,0,90); FADE=np.repeat(FADE,W,1)
HL=[txt(s,z,c,'#140a06',14) for (s,z),c in zip(Z['head'],(Y,WH))]; BR=txt('KISSA FILES',44,'#ffb93c','#140a06',6)
TH=cv2.resize(cv2.imread(f"/home/claude/Kissa Files - {Z['name']} {Z.get('card','thumbnail 1')}.jpg"),(984,554),interpolation=cv2.INTER_AREA)
E1,E2=txt('पूरी कहानी',170,Y,'#140a06',18),txt('channel पर देखो',112,WH,'#7a0a08',14)
CX=[960]                                                          # texts of the film stay inside the upright window and above the subtitles
def fit(w,x):
    if abs(x-CX[0])>432+260: return 1,x                            # belongs to another part of the scene
    k=min(1,790/max(1,w)); h=w*k/2; return k,min(CX[0]+432-24-h,max(CX[0]-432+24+h,x))
def low(y): return min(y,796)
_tt,_ch,_st,_cc,_bu,_wd=(g.get(n) for n in ('tt','chip','stamp','cap_card','bubble','word'))
def ident(c): m=c.get_matrix().as_tuple(); return abs(m[0]-1)<1e-6 and abs(m[4])<1e-6 and abs(m[5])<1e-6
MV=Z.get('move',{})
def mx(m): return CX[0]-432+m[0] if len(m)>3 else m[0]          # a fourth value: x counts from the left edge of the upright window
def _ttm(c,s,size,x,y,*a,**q): m=MV[s]; return _tt(c,s,int(size*m[2]),mx(m),m[1],*a,**q) if m[2] else None
if _tt: g['tt']=lambda c,s,size,x,y,*a,**q:_ttm(c,s,size,x,y,*a,**q) if s in MV else (lambda f:_tt(c,s,int(size*f[0]),f[1],low(y),*a,**q))(fit(txt(s,int(size),'#ffffff','#000000',int(size*.1)).get_width(),x))
def _chip(c,s,x,y,k=1,col=None,size=74,*a,**q):
    if s in MV: m=MV[s]; return _ch(c,s,mx(m),m[1],k,*([col] if col is not None else []),int(size*m[2]),*a,**q)
    f=fit(txt(s,int(size),'#ffffff','#000000',0).get_width()+90,x); _ch(c,s,f[1],low(y),k,*( [col] if col is not None else []),int(size*f[0]),*a,**q)
def _stamp(c,s,x,y,u,rot=-14,col=None,size=120): f=fit(txt(s,int(size),'#ffffff','#000000',0).get_width()+120,x); _st(c,s,f[1],low(y),u,rot,*( [col] if col is not None else []),int(size*f[0])) if col is not None else _st(c,s,f[1],low(y),u,rot,size=int(size*f[0]))
def _capc(c,s,u,d,x=960,y=170,size=74,*a,**q):
    if s in MV: m=MV[s]; return _cc(c,s,u,d,mx(m),m[1],int(size*m[2]),*a,**q) if m[2] else None      # size 0: leave it out
    f=fit(txt(s,int(size),'#ffffff','#000000',0).get_width()+90,x); _cc(c,s,u,d,f[1],low(y),int(size*f[0]),*a,**q)
def _bub(c,s,x,y,k=1.0,side=-1,size=58): f=fit(txt(s,size,'#1b0d08','#ffffff',0).get_width()+90,x); _bu(c,s,f[1],low(y),k,side,int(size*f[0]))
def _word(c,s,x,y,k=1,*a,**q):
    if film=='plane0' and x==960 and 999.9<=y<=1012.1 and ident(c): return          # the old subtitle
    if ident(c) and s.get_width()*k>60: f=fit(s.get_width()*k,x); return _wd(c,s,f[1],low(y),k*f[0],*a,**q)
    return _wd(c,s,x,y,k,*a,**q)
if film=='plane0':
    _tg=g['tag']; g['tag']=lambda c,s,x,y,k,rot=-4: _tg(c,s,1010,112,k*.9,rot)
g['chip'],g['stamp'],g['cap_card'],g['bubble'],g['word']=_chip,_stamp,_capc,_bub,_word
def ctx(a):
    s=cairo.ImageSurface.create_for_data(memoryview(a).cast('B'),cairo.FORMAT_RGB24,W,H); return s,cairo.Context(s)
def win(t):
    k=max([j for j in range(len(S)) if t>=CU[j]-1e-6] or [0]); n=S[k][1].__name__; v=Z['win'].get(n,960)
    if isinstance(v,(int,float)): return v
    u=(t-CU[k])/(CU[k+1]-CU[k])
    for (a,x),(b,y) in zip(v,v[1:]):
        if a<=u<=b: q=(u-a)/max(1e-6,b-a); q=q*q*(3-2*q); return x+(y-x)*q
    return v[-1][1] if u>v[-1][0] else v[0][1]
def frame(i):
    t=i/FPS; a=np.zeros((H,W,4),np.uint8); e=t-END
    if e<0:
        cx=min(1920-432,max(432,win(t))); CX[0]=cx; p=g['frame'](i); p=cv2.warpAffine(p,np.float32([[1.25,0,-1.25*(cx-432)],[0,1.25,0]]),(W,PH),flags=cv2.INTER_CUBIC)
        bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(p,(54,68),interpolation=cv2.INTER_AREA),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.32)
        bg[TOP:TOP+PH]=np.uint8(p*FADE[...,None]+bg[TOP:TOP+PH]*(1-FADE[...,None])); a[...,:3]=bg
    else:
        bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(TH,(54,30),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42); a[...,:3]=bg
        k=.80+.20*over(e/.28); w,h=int(984*k),int(554*k); x0,y0=(W-w)//2,900-h//2; cv2.rectangle(a,(x0-9,y0-9),(x0+w+8,y0+h+8),(255,255,255,0),-1); a[y0:y0+h,x0:x0+w,:3]=cv2.resize(TH,(w,h),interpolation=cv2.INTER_AREA)
    s,c=ctx(a)
    if e<0:
        k=1+.22*max(0,1-t/.22)**2; dy=Z.get('gap',(0,0)); word(c,HL[0],W/2,136+dy[0],k*min(1,980/HL[0].get_width())); word(c,HL[1],W/2,262+dy[1],k*min(1,980/HL[1].get_width()))
        cy=Z.get('cap',{}).get(S[max([j for j in range(len(S)) if t>=CU[j]-1e-6] or [0])][1].__name__,1450)
        for q0,q1,s_,col in CAPS:
            if q0<=t<q1:
                w=s_.split(); j=min(len(w)-1,int((t-q0)/(q1-q0)*len(w))); r=[txt(x,96,Y if z==j else WH,'#140a06',13) for z,x in enumerate(w)]; gap=8; tot=sum(x.get_width() for x in r)-24*(len(r)-1)+gap*(len(r)-1); m=min(1,960/tot)*(1+.10*max(0,1-(t-q0)/.12)); x=W/2-tot*m/2
                for z in r: word(c,z,x+z.get_width()*m/2,cy,m); x+=(z.get_width()-24+gap)*m
                break
        c.rectangle(0,TOP+PH-8,W*t/END,8); c.set_source_rgb(1,.84,.19); c.fill()
    else:
        word(c,E1,W/2,450,max(.02,over(e/.25))); word(c,E2,W/2,1290,max(.02,over((e-.25)/.25))*(1+.02*np.sin(e*8)))
        b=1420+22*np.sin(e*7)
        if e>.35: c.move_to(W/2-78,b); c.line_to(W/2+78,b); c.line_to(W/2,b+92); c.close_path(); c.set_source_rgb(1,.84,.19); c.fill_preserve(); c.set_source_rgb(.08,.04,.02); c.set_line_width(10); c.stroke()
    word(c,BR,W/2,1716,1,0,.9); s.flush(); return a[...,:3]
if len(AR)>2 and AR[2]=='look':
    I=[cv2.resize(frame(int(float(t)*FPS)),(270,480),interpolation=cv2.INTER_AREA) for t in AR[4].split(',')]
    while len(I)%8: I.append(I[0]*0)
    cv2.imwrite(AR[3],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]),[1,88]); sys.exit()
def part(a,b,o):
    p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-tune','animation','-crf','18','-g','60','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',o],stdin=sp.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
if len(AR)>3 and AR[2]=='part': part(int(AR[3]),int(AR[4]),AR[5]); sys.exit()
assert len(AR)==2 or AR[2:]==['sound'],AR
import sound as SN,soundfile as sf
src=f"/home/claude/Kissa Files - {Z.get('out',Z['name'])} FINAL 1080p.mp4"; O=f'/tmp/bf/k/out/{film}'; os.makedirs(O,exist_ok=True)
if not os.path.exists(src): src=O+'/a.m4a'                       # the finished sound is enough while the film is still being drawn
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(Z.get('ass',0)),'-i',src,'-t',str(END+.25),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); m=np.zeros((int(N/FPS*SR),2),np.float32); f=int(.3*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; m[:len(x)]=x[:len(m)]
for n,at,v in (('boom-hit-strong',.02,.55),('whoosh-fast-medium',-.18,.35),('notification-success-clear',.30,.30)):
    y=SN.load(n); k=int((END+at)*SR); y=y if y.ndim==2 else np.stack([y,y],1); q=min(len(y),len(m)-k); m[k:k+q]+=y[:q]*v
m=np.tanh(m*1.02)*.97; m[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; sf.write(O+'/short.wav',m,SR)
if AR[2:]==['sound']: sys.exit()
h=N//2//30*30
def pics(f):
    try: return int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],text=True,stderr=sp.DEVNULL).strip().strip(',') or 0)
    except Exception: return 0
for k,a,b in ((1,0,h),(2,h,N)):                                  # one after the other: the big films need the memory
    f=f'{O}/sh{k}.mp4'
    if os.environ.get('KEEP') and pics(f)==b-a: print('kept part',k,flush=True); continue
    sp.run([sys.executable,'/tmp/bf/k/short.py',film,'part',str(a),str(b),f],check=True); assert pics(f)==b-a,(k,pics(f),b-a)
open(O+'/sh.txt','w').write(f"file '{O}/sh1.mp4'\nfile '{O}/sh2.mp4'\n"); out=f"/home/claude/Kissa Files - {Z.get('out',Z['name'])} SHORT.mp4"
sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',O+'/sh.txt','-i',O+'/short.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True); print(out,round(N/FPS,1),'s')
