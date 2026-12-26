"""small.py out pics... : each picture as YouTube shows it: big card, 260 px, 168 px and 120 px with the real size of the time box"""
import cv2,numpy as np,sys
R=[]
for p in sys.argv[2:]:
    i=cv2.imread(p); row=[]
    for w,bw,bh,fs in ((640,58,28,.62),(260,46,24,.5),(168,36,17,.38),(120,32,15,.34)):
        h=w*9//16; a=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); cv2.rectangle(a,(w-bw-6,h-bh-6),(w-6,h-6),(25,25,25),-1); cv2.putText(a,'8:15',(w-bw-1,h-12),0,fs,(255,255,255),1,cv2.LINE_AA); b=np.full((364,w+8,3),255,np.uint8); b[:h,:w]=a; row.append(b)
    R.append(np.hstack(row))
cv2.imwrite(sys.argv[1],np.vstack(R),[1,92])
