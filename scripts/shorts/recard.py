"""recard.py film : draws only the last seconds of a finished short again (new end card) and joins them without touching the rest"""
import sys,subprocess as sp,json
f=sys.argv[1]; O=f'/tmp/bf/k/out/{f}'; sys.path.insert(0,'/tmp/bf/k'); from shorts import C; Z=C[f]; nb0=lambda q:int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',q],text=True).strip().strip(',')); Z.setdefault('end',(nb0(O+'/sh1.mp4')+nb0(O+'/sh2.mp4'))/30-2.7); N=int(round((Z['end']+2.7)*30)); OLD=float(sys.argv[2]) if len(sys.argv)>2 else Z['end']; N0=int(round((OLD+2.7)*30)); h=N0//2//30*30
nb=lambda p:int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],text=True).strip().strip(','))
assert nb(O+'/sh1.mp4')==h and nb(O+'/sh2.mp4')==N0-h,(nb(O+'/sh1.mp4'),nb(O+'/sh2.mp4'),h,N)
k=[round(float(x.strip(','))*30) for x in sp.check_output(['ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',O+'/sh2.mp4'],text=True).split()]
m=max(x for x in k if x+h<=int(Z['end']*30)); assert m>0
sp.run(['ffmpeg','-y','-v','error','-i',O+'/sh2.mp4','-frames:v',str(m),'-c','copy',O+'/sh2a.mp4'],check=True); assert nb(O+'/sh2a.mp4')==m,(nb(O+'/sh2a.mp4'),m)
sp.run([sys.executable,'/tmp/bf/k/short.py',f,'sound'],check=True) if OLD!=Z['end'] else None
sp.run([sys.executable,'/tmp/bf/k/short.py',f,'part',str(h+m),str(N),O+'/sh3.mp4'],check=True)
open(O+'/sh.txt','w').write(''.join(f"file '{O}/{x}.mp4'\n" for x in ('sh1','sh2a','sh3'))); out=f"/home/claude/Kissa Files - {Z.get('out',Z['name'])} SHORT.mp4"
sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',O+'/sh.txt','-i',O+'/short.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True); print(f,'pictures',nb(out),'of',N)
