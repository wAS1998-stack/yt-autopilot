"""retime_many.py <folder> film... : gives the answers of a joint listening check to every film and sets the exact word times"""
import sys,json,os,subprocess as sp
D=sys.argv[1]; NO={'machine':18,'ticket':19,'truck':20,'note':21,'train':22}; R=json.load(open(D+'/report.json'))
for f in sys.argv[2:]:
    r=[{**x,'name':f"{int(x['name'])%1000:02d}"} for x in R if int(x['name'])//1000==NO[f]]; o=f'{D}/{f}'; os.makedirs(o,exist_ok=True); json.dump(r,open(o+'/report.json','w'),ensure_ascii=False); print('==',f,len(r)); sys.stdout.flush()
    q=sp.run([sys.executable,'/tmp/bf/k/retime.py',f,o],capture_output=True,text=True); L=q.stdout.split('\n'); print('\n'.join(l for l in L if '<<<<' in l or 'kept' in l),q.stderr[-400:])
