"""The aeroplane opening looked at like the other films: scenes k0, k1, ... with their times"""
import sys
def load():
    R='/home/claude/repo-yt'; f=R+'/storyboards/motion/plane_act.py'; sys.argv=['x',R+'/assets/voices/09-plane-open-cut','/tmp/bf/k/out/plane']; sys.path[:0]=[R,R+'/storyboards/motion']
    g={'__name__':'pf','__file__':f}; exec(compile(open(f).read(),f,'exec'),g); S=[]
    for j,s in enumerate(g['SHOT']):
        q=lambda *a,s=s:s(*a); q.__name__=f'k{j}'; S.append((g['CUT'][j],q))
    g['SHOTS']=S; g['CUTS']=list(g['CUT'][:len(S)])+[g['OFF']]; g['CAPS']=[(a,b,t,g['COL'].get(n,'#ffffff')) for n,q in enumerate(g['VO'].caps) for a,b,t in q]; return g
