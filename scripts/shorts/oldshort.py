"""oldshort.py : the opening of the VCR film (a finished file) as an upright short"""
import sys,subprocess as sp,math; sys.path[:0]=['/tmp/bf/k','/home/claude/repo-yt']; LOOK=sys.argv[1:]; sys.argv=['x','note']
import env,cv2,numpy as np,cairocffi as cairo,soundfile as sf
g=env.load('note'); txt,word=g['txt'],g['word']; import sound as SN
SRC='/home/claude/Kissa Files - VCR wala FINAL v2 1080p.mp4'; OUT='/home/claude/Kissa Files - VCR SHORT.mp4'; W,H,FPS,SR=1080,1920,30,48000; END=41.75; CARD=2.7; N=int(round((END+CARD)*FPS)); NE=int(round(END*FPS)); TOP=318; PH=1166; Y,WH='#ffd630','#ffffff'
HL=[txt(s,z,c,'#140a06',14) for s,z,c in (('90,000 दुकानें ग़ायब!',116,Y),('VCR वाला कैसे ख़त्म हुआ?',116,WH))]; BR=txt('KISSA FILES',44,'#ffb93c','#140a06',6); E1,E2=txt('पूरी कहानी',170,Y,'#140a06',18),txt('channel पर देखो',112,WH,'#7a0a08',14)
TH=cv2.resize(cv2.imread('/home/claude/VCR thumbnail 1 MAIN.jpg'),(984,554),interpolation=cv2.INTER_AREA)
FADE=np.ones((PH,1),np.float32); FADE[:60,0]=np.linspace(0,1,60); FADE[-60:,0]=np.linspace(1,0,60); FADE=np.repeat(FADE,W,1)
def ez(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def over(u): u=min(1,max(0,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2 if u<1 else 1
def frame(i,src):
    t=i/FPS; w=1000+340*(ez(t,5.85,6.05)-ez(t,7.35,7.6)); cx=960+37*(ez(t,21.55,21.75)-ez(t,31.2,31.35))
    b=cv2.resize(src,(48,27),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(cv2.resize(b[:,12:36],(W//4,H//4),interpolation=cv2.INTER_LINEAR),(0,0),14); f=cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.42)
    k=W/w; h=min(PH,int(1080*k)); a=np.float32([[k,0,-(cx-w/2)*k],[0,k,(h-1080*k)/2]]); p=cv2.warpAffine(src,a,(W,h),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR); y0=TOP+(PH-h)//2; m=FADE if h==PH else cv2.resize(FADE,(W,h))
    m=m[...,None]; f[y0:y0+h]=(p*m+f[y0:y0+h]*(1-m)).astype(np.uint8)
    q=np.dstack([f,np.full((H,W),255,np.uint8)]); s=cairo.ImageSurface.create_for_data(memoryview(q).cast('B'),cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    k=1+.22*max(0,1-t/.22)**2; word(c,HL[0],W/2,136,k*min(1,980/HL[0].get_width())); word(c,HL[1],W/2,262,k*min(1,980/HL[1].get_width()))
    if 22.5<t<27.75:
        n=int(90000*(1-(1-min(1,(t-22.5)/2.6))**3)); word(c,txt(f'{n:,}',190,'#ffe27a','#5a0d08',16),W/2,560,over((t-22.5)/.25)*(1-ez(t,27.6,27.75))+.001)
    c.rectangle(0,1642,W*t/END,8); c.set_source_rgb(1,.84,.19); c.fill(); word(c,BR,W/2,1716,1); s.flush(); return q[...,:3].copy()
def card(i,last):
    t=(i-NE)/FPS; b=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(last,(W//8,H//8)),(0,0),12),alpha=.55); f=cv2.resize(b,(W,H)); q=np.dstack([f,np.full((H,W),255,np.uint8)]); k=.9+.1*over(t/.25)
    th=cv2.copyMakeBorder(TH,8,8,8,8,cv2.BORDER_CONSTANT,value=(255,255,255)); th=cv2.resize(th,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); y,x=900-th.shape[0]//2,W//2-th.shape[1]//2; q[y:y+th.shape[0],x:x+th.shape[1],:3]=th
    s=cairo.ImageSurface.create_for_data(memoryview(q).cast('B'),cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); word(c,E1,W/2,440,over(t/.25)); 
    if t>.35: word(c,E2,W/2,1300,over((t-.35)/.25)*min(1,980/E2.get_width()))
    if t>.6:
        z=1480+16*math.sin(t*7); c.move_to(W/2-70,z-40); c.line_to(W/2+70,z-40); c.line_to(W/2,z+50); c.close_path(); c.set_source_rgb(.08,.04,.02); c.set_line_width(26); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(1,.84,.19); c.fill()
    word(c,BR,W/2,1716,1); s.flush(); return q[...,:3].copy()
rd=lambda ss,n:sp.Popen(['ffmpeg','-v','error','-ss',str(ss),'-i',SRC,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
one=lambda p:np.frombuffer(p.stdout.read(1920*1080*3),np.uint8).reshape(1080,1920,3)
if LOOK:
    I=[]
    for t in map(float,LOOK[1].split(',')):
        if t<END: m=frame(int(t*30),one(rd(t,1)))
        else: m=card(int(t*30),frame(NE-1,one(rd(END-.05,1))))
        I.append(cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA))
    while len(I)%7: I.append(I[0]*0)
    cv2.imwrite(LOOK[0],np.vstack([np.hstack(I[k:k+7]) for k in range(0,len(I),7)]),[1,90]); sys.exit()
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',SRC,'-t',str(END+.15),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); m=np.zeros((int(N/FPS*SR),2),np.float32); f=int(.2*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; m[:len(x)]=x[:len(m)]
for n,at,v in (('boom-hit-strong',.02,.55),('whoosh-fast-medium',-.18,.35),('notification-success-clear',.30,.30)):
    y=SN.load(n); k=int((END+at)*SR); y=y if y.ndim==2 else np.stack([y,y],1); q=min(len(y),len(m)-k); m[k:k+q]+=y[:q]*v
m=np.tanh(m*1.02)*.97; m[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; sf.write('/tmp/bf/val/vcrshort.wav',m,SR)
e=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i','/tmp/bf/val/vcrshort.wav','-c:v','libx264','-preset','veryfast','-tune','animation','-crf','18','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',OUT],stdin=sp.PIPE)
p=rd(0,NE)
for i in range(N):
    if i<NE: last=frame(i,one(p)); e.stdin.write(last.tobytes())
    else: e.stdin.write(card(i,last).tobytes())
e.stdin.close(); assert e.wait()==0; print(OUT,N/FPS)
