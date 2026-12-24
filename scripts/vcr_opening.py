import sys,json,shutil,os,subprocess as sp,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/repo-yt'); import assemble_voice as A
W='/tmp/vcr/w/'; O='/tmp/vcr/o2/'; os.makedirs(O+'rec',exist_ok=True)
L=[s['narration'] for s in json.load(open('storyboards/07-vcr-open.json'))['scenes']]
def tr(f):
    x,_=sf.read('/tmp/vcr/orec/'+f,dtype='float32'); on=np.nonzero(abs(x)>.012)[0]; return x[max(0,on[0]-400):on[-1]+2500]
P=[tr(f+'.flac') for f in ('00_0','01_1','02_1')]; g=np.zeros(int(.34*48000),np.float32)
sf.write(O+'rec/00_0.flac',np.concatenate([P[0],g,P[1],g,P[2]]),48000)
st=[0,(len(P[0])+len(g))/48000,(len(P[0])+len(P[1])+2*len(g))/48000]; print('lines start',[round(.3+x,2) for x in st])
sb=json.load(open(W+'fsb.json')); s0=sb['scenes'][0]
s0.update(narration=' '.join(L),label={"title":"RAJU भैया","sub":"VCR वाले"},images=[0,1,2,3,4],slam={"title":"हमेशा के लिए बंद","sub":"पर किसने करवाई?","at":round(.3+st[1]+1.9,2)})
while len(s0['shots'])<5: s0['shots'].append('reuse')
json.dump(sb,open(O+'sb.json','w'),ensure_ascii=False)
one=dict(sb,scenes=[s0]); json.dump(one,open(O+'one.json','w'),ensure_ascii=False)
json.dump({"storyboard":O+'one.json',"scenes":[[0,1,2]]},open(O+'j.json','w'))
A.main(O+'j.json',O+'rec',O+'j1.json',O+'v0.wav')
j1=json.load(open(O+'j1.json')); F=j1['frames']; d=F-239
j=json.load(open(W+'full.json')); j['storyboard']=O+'sb.json'
j['scenes']=[[0,F,2]]+[[a+d,b+d,n] for a,b,n in j['scenes'][1:]]; j['frames']+=d
j['captions'][0]=j1['captions'][0]
a1,a2,a3=[round(.3+x-.12,2) for x in st]
j['cuts']['0']=[[0,2],[1.75,3],[a2,0],[round(a3,2),4],[round(a3+2.6,2),4,1]]
j['seed_shift']=2-len(j['cuts']['0'])
json.dump(j,open(O+'full.json','w'),ensure_ascii=False)
v,_=sf.read(W+'fvoice.wav',dtype='float32'); v0,_=sf.read(O+'v0.wav',dtype='float32')
sf.write(O+'voice.wav',np.concatenate([v0,v[int(239/30*48000):]]),48000,subtype='FLOAT')
json.dump(j['captions'][0],sys.stdout,ensure_ascii=False); print('\n',F,d,j['cuts']['0'],j['frames'],s0['slam'])
P_='/tmp/vcr/all/'
for a,b in (('10.0','0.2'),('7.0','0.3'),('27.1','0.4')): shutil.copy(P_+a+'.jpg',P_+b+'.jpg')
