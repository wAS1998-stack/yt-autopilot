import sys; sys.path.insert(0,'/home/claude/repo-yt')
import cv2,numpy as np,onnxruntime as ort,engine as E,math
W,H=1280,720; Y=(255,221,51); R=(226,38,30); WHT=(255,255,255)
net=ort.InferenceSession('/home/claude/mdl/isnet.onnx')
def cut(a):
    x=cv2.cvtColor(cv2.resize(a,(1024,1024)),cv2.COLOR_BGR2RGB).astype(np.float32)/255-.5
    m=net.run(None,{net.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min())
    return cv2.resize(m,(a.shape[1],a.shape[0]))
def rays(c1,c2,cx,cy,n=15):
    y,x=np.mgrid[0:H,0:W].astype(np.float32); a=np.arctan2(y-cy,x-cx); r=np.hypot(x-cx,y-cy)/900
    s=1/(1+np.exp(-9*np.sin(a*n)))
    c=np.float32(c1)*(1-s[...,None])+np.float32(c2)*s[...,None]
    return np.clip(c*np.clip(1.18-.62*r,0,1.2)[...,None],0,255)
def paste(f,a,m,x,y,line=9,glow=26,edge=870):
    B=np.zeros((H,W,3),np.float32);M=np.zeros((H,W),np.float32); h,w=a.shape[:2]
    x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h); B[y0:y1,x0:x1]=a[y0-y:y1-y,x0-x:x1-x];M[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*line+1,)*2); O=cv2.GaussianBlur(cv2.dilate(M,k),(0,0),1.2)
    O=np.maximum(O*np.clip((edge-np.arange(W))/50.,0,1)[None],0); S=cv2.GaussianBlur(cv2.dilate(M,k),(0,0),glow)*.75
    f=f*(1-S[...,None]); f=f*(1-O[...,None])+255*O[...,None]; return f*(1-M[...,None])+B*M[...,None]
def pop(a,s=1.22,c=1.08):
    h=cv2.cvtColor(np.uint8(np.clip(a,0,255)),cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); a=cv2.cvtColor(np.uint8(h),cv2.COLOR_HSV2BGR).astype(np.float32)
    return np.clip((a-118)*c+126,0,255)
def fit(t,wmax,size,col,st=None):
    while True:
        z=E.text(t,size,col,"bold",stroke=st or size//9)
        if z.shape[1]<=wmax: return z
        size-=4
def fin(f,name):
    f=np.ascontiguousarray(np.uint8(np.clip(f,0,255))); cv2.imwrite(name.replace('.png','.jpg'),f,[1,94]); cv2.imwrite(name,f); return f
def tag(f,t,x,y,size,bg,fg,anchor="tl",rot=0):
    z=E.text(t,size,fg,"bold"); b=E.box(z.shape[1]+34,int(size*1.55),bg,12); E.blit(b,z,b.shape[1]/2,b.shape[0]/2+2,anchor="c"); E.blit(f,b,x,y,anchor=anchor)

# 1: crying Bhola, lifted out of the old thumbnail and its dark fade undone
o=cv2.imread('/home/claude/Ambassador thumbnail 1.png').astype(np.float32)
g=np.clip(1-(np.linspace(0,1,W)-.30)/.28,.14,1)[None,:,None]; o=np.clip((o-np.float32(E.NAVY[::-1])*(1-g)*.9)/g,0,255)
a=np.uint8(o[0:512,0:700]); a=cv2.resize(a,None,fx=1.43,fy=1.43,interpolation=cv2.INTER_LANCZOS4); a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),2),-.5,0)
m=cut(a); m=np.clip((m-.35)/.3,0,1)
car=np.zeros(m.shape,np.uint8); cv2.fillPoly(car,[np.int32([(0,352),(70,345),(190,345),(270,318),(330,330),(420,400),(560,520),(620,a.shape[0]),(0,a.shape[0])])],255); m=np.maximum(m,cv2.GaussianBlur(car,(0,0),1.5)/255.)
K=lambda x,y:(int(x/4*1.43),int((90+y/4)*1.43))   # the bonnet, hand and arm, traced by eye
top=[K(0,336),K(200,346),K(310,358),K(370,338),K(440,330),K(500,306),K(560,292),K(620,293),K(660,304),K(705,330),K(780,340),K(862,350)]
z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[np.int32(top+[K(880,760),K(0,1000)])],255); xr=K(862,0)[0]
m[:K(0,760)[1],:xr]=z[:K(0,760)[1],:xr]/255.; m=np.maximum(m,z/255.); m=cv2.GaussianBlur(m,(0,0),.8)
n_,lb,st_,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8)); m=m*cv2.GaussianBlur((lb==1+np.argmax(st_[1:,4])).astype(np.float32),(0,0),1)
m=m*np.clip((925-np.arange(a.shape[1]))/70.,0,1)[None]
f=paste(rays((18,16,120),(30,34,205),330,330),pop(a),m,-128,H-a.shape[0]+4,edge=760)
f=np.ascontiguousarray(np.uint8(np.clip(f,0,255)))
np.save('/tmp/rel/m1.npy',m)
# YouTube prints the running time over the bottom right corner and trims the sides in small previews:
# keep words inside x < 1190, and out of x > 1030, y > 575
def ink(t,w,col,st):                       # the word itself, no empty border, scaled to an exact width
    z=E.text(t,300,col,"bold",stroke=st); al=z[...,3]; y=np.where(al.max(1)>0)[0]; x=np.where(al.max(0)>0)[0]
    z=z[y[0]:y[-1]+1,x[0]:x[-1]+1]; return np.ascontiguousarray(cv2.resize(z,(w,int(z.shape[0]*w/z.shape[1])),interpolation=cv2.INTER_AREA))
cx=962
z=ink("सिर्फ़",176,WHT,30); y=26; E.blit(f,z,cx,y,anchor="tc"); y+=z.shape[0]+2
z=ink("₹80",412,Y,26); E.blit(f,z,cx,y,anchor="tc"); y+=z.shape[0]-6
z=ink("CRORE",412,Y,34); E.blit(f,z,cx,y,anchor="tc"); y+=z.shape[0]+8
z=ink("में बिक गई?",340,(200,16,16),0); b=E.box(408,z.shape[0]+26,WHT,14); E.blit(b,z,204,b.shape[0]/2,anchor="c"); E.blit(f,b,cx,y,anchor="tc"); print("words end at",y+b.shape[0])
A=fin(f,'/home/claude/Ambassador thumbnail A.png')

# 2: then and now
def half(p,x,y,w,gain,sat):
    i=cv2.imread(p); s=1.0*w; h=int(s*H/(W*.56)); c=i[y:y+h,x:x+w]; c=cv2.resize(c,(int(W*.56),H),interpolation=cv2.INTER_AREA if w>716 else cv2.INTER_CUBIC); return pop(c.astype(np.float32)*gain,sat,1.12)
P='/home/claude/plates/'
i=cv2.imread(P+'6.0.jpg');j=cv2.imread(P+'2.0.jpg');print(i.shape,j.shape)
L=half(P+'6.0.jpg',int(.27*i.shape[1]),int(.12*i.shape[0]),1000,1.12,1.25); Rr=half(P+'2.0.jpg',int(.30*j.shape[1]),int(.10*j.shape[0]),1000,1.75,.9)
f=np.zeros((H,W,3),np.float32); w=L.shape[1]; f[:,:w]=L; Q=np.zeros_like(f); Q[:,W-w:]=Rr
x=np.arange(W)[None]; edge=660-(np.arange(H)[:,None]-360)*.16; mk=np.clip((x-edge)/2+.5,0,1)[...,None]; f=f*(1-mk)+Q*mk
bar=np.clip(1-np.abs(x-edge)/9,0,1)[...,None]>0; f=np.where(bar,255.,f)
yy=np.linspace(0,1,H)[:,None,None]; f=f*(1-.72*np.clip((yy-.66)/.3,0,1))
f=np.ascontiguousarray(np.uint8(np.clip(f,0,255)))
tag(f,"1957",28,26,84,Y,(20,20,24)); tag(f,"2014",W-28,26,84,R,WHT,"tr")
E.blit(f,fit("KING कैसे ख़त्म हुई?",1000,170,Y,17),20,H-20,anchor="bl")
B=fin(f,'/home/claude/Ambassador thumbnail B.png')

# 3: the cracked crown
i=cv2.imread(P+'11.2.jpg'); h,wd=i.shape[:2]; cw=int(h*W/H*.93); x0=wd-cw-0; c=cv2.resize(i[int(.02*h):int(.95*h),x0:x0+cw],(W,H),interpolation=cv2.INTER_AREA)
f=pop(c.astype(np.float32),1.3,1.15)
sh=np.clip((np.linspace(0,1,H)-.58)/.3,0,1)[:,None,None]; f=f*(1-.8*sh)
f=np.ascontiguousarray(np.uint8(np.clip(f,0,255)))
E.blit(f,fit("3 गलतियाँ, KING ख़त्म!",1010,170,Y,17),20,H-20,anchor="bl"); tag(f,"AMBASSADOR",28,26,74,R,WHT)
C=fin(f,'/home/claude/Ambassador thumbnail C.png')
big=[cv2.resize(z,(960,540)) for z in (A,B,C)]; sm=np.zeros((540,960,3),np.uint8)
for k,z in enumerate((A,B,C)): sm[60:60+130,20+k*310:20+k*310+231]=cv2.resize(z,(231,130),interpolation=cv2.INTER_AREA)
cv2.imwrite('/tmp/rel/th2.jpg',np.vstack([np.hstack(big[:2]),np.hstack([big[2],sm])]))
