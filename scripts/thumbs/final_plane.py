import sys,os
sys.path.insert(0,'/home/claude/repo-yt'); os.chdir('/home/claude/repo-yt'); sys.argv=['x','/tmp/bf/val/th_plane']
src=open('/home/claude/repo-yt/thumbs_plane.py').read().split('for n, f in ((')[0]; exec(compile(src,'thumbs_plane.py','exec'),globals())
def ring(c,x,y,r,w=24):
    c.save(); c.new_path(); c.arc(x+5,y+9,r,0,7); c.set_source_rgba(0,0,0,.45); c.set_line_width(w+16); c.stroke()
    c.arc(x,y,r,0,7); c.set_source_rgb(1,1,1); c.set_line_width(w+14); c.stroke(); c.arc(x,y,r,0,7); c.set_source_rgb(.95,.05,.05); c.set_line_width(w); c.stroke(); c.restore()
def arrow(c,x0,y0,x1,y1,w=46):
    a=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0); P=[(0,-w/2),(L-w*1.6,-w/2),(L-w*1.6,-w*1.25),(L,0),(L-w*1.6,w*1.25),(L-w*1.6,w/2),(0,w/2)]
    for dx,dy,col,lw in ((6,10,(0,0,0,.45),26),(0,0,(1,1,1,1),26),(0,0,(.95,.05,.05,1),0)):
        c.save(); c.translate(x0+dx,y0+dy); c.rotate(a); c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgba(*col); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if lw: c.set_line_width(lw); c.stroke_preserve()
        c.fill(); c.restore()
def B1(c):
    scene_(c,-330,1.62,690,690); X,Y=(985-690)*1.62+960,(676-690)*1.62+540
    ring(c,X-4,Y+6,172)
    rim(c,lambda q: shocked(q,440,1412,2.02))
    big(c,"₹75 लाख",1330,160,262,"#ffe027","#7a0a08",-3); big(c,"फँस गए!",1225,908,222,"#ffffff","#c1120e",-3)
def B2(c):
    scene_(c,-330,1.62,690,690); X,Y=(985-690)*1.62+960,(676-690)*1.62+540
    rim(c,lambda q: shocked(q,440,1412,2.02)); arrow(c,X+330,Y-150,X+62,Y-14,58)
    big(c,"₹75 लाख",1330,160,262,"#ffe027","#7a0a08",-3); big(c,"फँस गए!",1225,908,222,"#ffffff","#c1120e",-3)
one('B1',B1); one('B2',B2)
