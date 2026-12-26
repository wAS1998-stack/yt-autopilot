import shutil,re,cv2,numpy as np
import sys; sys.path.insert(0,'/tmp/bf/k'); from titles import DAY
H='/home/claude/Kissa Files - '
ORDER=[('Beaver','Beaver','beaver',1),('Petrol','Petrol','petrol',1),('Twenty rupees','Twenty rupees','note',2),('Lottery','Lottery','lottery',1),('Train job','Train job',None,1),('Scammer','Scammer','scammer',1),('House','House','house',1),('Time machine','Time machine',None,1),('Station','Station',None,1),('Truck','Truck',None,1)]
L='------------------------------------------\n'; ALL=[]; pics=[]
for n,th,fin,k in ORDER:
    kit=open(f'{H}{n} upload kit.txt').read(); tk=f'{H}{th} thumbnail {k}.jpg'
    if fin: shutil.copy(f'/tmp/bf/val/fin/{fin}.jpg',tk)
    shutil.copy(tk,f'{H}{n} FINAL thumbnail.jpg'); pics.append(cv2.imread(f'{H}{n} FINAL thumbnail.jpg'))
    title=kit.split('TITLE 1, with thumbnail 1 (use these two when you upload):\n')[1].split('\n')[0].strip(); day=re.search(r'PLANNED DAY: (.*)',kit).group(1)
    desc=kit.split(L)[1].strip(); tags=kit.split('3) TAGS (copy)')[1].split('4) SETTINGS')[0].strip(); st=kit.split('4) SETTINGS')[1].split('5) PINNED COMMENT')[0].strip(); st='\n'.join(x for x in st.split('\n') if not x.startswith('Thumbnail:'))
    pin=kit.split('5) PINNED COMMENT')[1].split('\n',1)[1].split('6) SHORT')[0].strip(); sh=kit.split('6) SHORT')[1]; sday=re.search(r'next day: (.*?)\. The full',sh).group(1); stt=sh.split('Title:\n')[1].split('\n')[0].strip()
    warn=''
    if 'IMPORTANT, ON UPLOAD DAY' in kit: warn='BEFORE UPLOAD: ask me to check the court news once.\n\n'
    head=f'{n.upper()} – {day}'
    t=f"{head}\n{'='*len(head)}\n\n{warn}VIDEO:      Kissa Files - {n} FINAL 1080p\nTHUMBNAIL:  Kissa Files - {n} FINAL thumbnail\n\nTITLE\n-----\n{title}\n\nDESCRIPTION\n-----------\n{desc}\n\nTAGS\n----\n{tags}\n\nSETTINGS\n--------\n{st}\n\nCOMMENT TO PIN\n--------------\n{pin}\n\nSHORT ({sday})\n-----\nFile: Kissa Files - {n} SHORT\nTitle: {stt}\nDescription: पूरी कहानी channel पर है। #KissaFiles #HindiStory\nRelated video: choose the full video\n"
    open(f'{H}{n} FINAL details.txt','w').write(t); ALL.append(t); print(n,'|',day,'|',len(title),title,'|',sday,'|',bool(warn))
open(f'{H}ALL videos FINAL details.txt','w').write('KISSA FILES – FINAL DETAILS FOR THE NEXT 10 VIDEOS, IN UPLOAD ORDER\n\n\n'+'\n\n\n'.join(ALL))
R=[]
for i in pics:
    a=cv2.resize(i,(480,270),interpolation=cv2.INTER_AREA); cv2.rectangle(a,(417,239),(474,262),(20,20,20),-1); cv2.putText(a,'9:30',(424,257),0,.6,(255,255,255),1,cv2.LINE_AA); R.append(cv2.copyMakeBorder(a,6,6,6,6,cv2.BORDER_CONSTANT,value=(255,255,255)))
R+= [R[0]*0+255]*(-len(R)%3); cv2.imwrite('/tmp/bf/val/h/final10.jpg',np.vstack([np.hstack(R[j:j+3]) for j in range(0,len(R),3)]),[1,92])
