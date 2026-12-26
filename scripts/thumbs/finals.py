import sys,os,re
WHICH_=sys.argv[1]; R='/home/claude/repo-yt'; sys.path.insert(0,R); os.chdir(R); OUTD='/tmp/bf/val/fin/w_'+WHICH_; os.makedirs(OUTD,exist_ok=True)
src=open(f'{R}/thumbs_{WHICH_}.py').read(); src=re.split(r'\nfor n, f in \(\(',src)[0]
sys.argv=['x','/home/claude/repo-yt/assets/voices/21-note-cut',OUTD] if WHICH_=='note' else ['x',OUTD]
__file__=f'{R}/thumbs_{WHICH_}.py'; exec(compile(src,__file__,'exec'),globals())
def F(c):
    if WHICH_=='beaver':
        loc(c, "beaver:high", 960, 560, 1.05, None, 0, 0, 1.10); plane_(c, 300, 150, .55, 0, -4)
        rim(c, lambda q: jbox(q, 1330, 640, 1.70), w=11)
        rim(c, lambda q: face(q, HAR, 320, 1480, 1.90, look=(.7, -.5), brow=(20, -14), head=-8), w=11)
        big(c, "ये उड़ा क्यों?", 860, 945, 236, "#ffe027", "#7a0a08", -2)
    if WHICH_=='petrol':
        P1src(c)
    if WHICH_=='note':
        paper(c, .3, ((.12, .06, .04), (.52, .26, .10))); light(c, GLOW, 1000, 460, 14, .7)
        rim(c, lambda q: BAD.draw(q, 1530, 1700, 2.02, {"legs": False, "flip": True, "head": 3, **Q.rest_n(0), **Q.rest_f(0), "face": {"look": (.6, .05), "brow": (12, -8), "lid": .05, "wide": 1.1, "iris": .95, "mouth": {"open": .28, "wide": 1.0, "smile": 1}, "tears": 2, "sweat": 0, "t": 1.1}}), w=11)
        rim(c, lambda q: KAO.draw(q, 390, 1650, 2.04, {"legs": False, "head": 2, **Q.rest_n(0), **Q.rest_f(0), "face": {"look": (.8, -.05), "brow": (20, -14), "lid": 0, "wide": 1.35, "iris": .9, "mouth": {"open": .55, "wide": .9, "smile": .1}, "tears": 0, "sweat": 0, "t": 1}}), w=11)
        rim(c, lambda q: n20(q, 420, 178, 1.24, -5), w=9); arrow_big(c, 690, 178, 890, 62); big(c, "₹10,000", 1420, 172, 252, "#ffe027", "#7a0a08", 2)
        big(c, "28 साल बाद!", 920, 945, 226, "#ffffff", "#c1120e", -2)
    if WHICH_=='lottery':
        night(c, 1.28, 815, 640, 6, 1175, 112)
        rim(c, lambda q: hiding(q, 310, 1440, 1.96, tears=1), w=11)
        big(c, "₹25 करोड़", 1250, 150, 268, "#ffe027", "#7a0a08", -2); big(c, "की सज़ा!", 1220, 930, 250, "#ffffff", "#c1120e", -2)
    if WHICH_=='scammer':
        bgd(c, "g_room", 0, 960, -300, (1, .72, .10, .30)); rays(c, 480, 640, (1, .95, .5)); bgd(c, "p_room", 960, 1920, 300, (.05, .28, .60, .25)); bolt(c)
        rim(c, lambda q: grin(q, 330, 1330, 1.66, {**Q.phone_arm(GOLU, 0, hold_phone(-4)), "arm_f": {"up": 34, "bend": 122, "shape": "fist"}, "hold_f": lambda z: notes_(z, 20, -60, .72, .1)}))
        rim(c, lambda q: crying(q, 1490, 1370, 1.70), w=11)
        big(c, "ठग ही लुट गया!", 880, 930, 232, "#ffe027", "#7a0a08", -2); big(c, "₹10,480", 1500, 118, 186, "#ffffff", "#c1120e", 3)
    if WHICH_=='house':
        loc(c, "6:field_e", 960, 590, 1.05, None, 0, 0, 1.12)
        for i in range(5):
            c.rectangle(1560, 330 + 110 * i, 360, 14); c.set_source_rgba(1, 1, 1, .65); c.fill()
        rim(c, lambda q: home(q, 1260, 806, .402, 0, roll=30, tilt=-2.6, sh=0), w=9); dust(c, 1580, 806)
        rim(c, lambda q: face(q, DAY, 310, 1430, 1.94, look=(.8, 0)), w=11)
        big(c, "घर चल पड़ा!", 1060, 968, 206, "#ffe027", "#7a0a08", -2)
if WHICH_=='petrol':
    s=open(f'{R}/thumbs_petrol.py').read(); s=s[s.index('def P1(c):'):s.index('def P2(c):')].replace('def P1(c)','def P1src(c)').replace('960, 965, 205, "#ffe027"','880, 945, 210, "#ffe027"'); exec(s,globals())
one('final',F); os.replace(OUTD+'/final.jpg',f'/tmp/bf/val/fin/{WHICH_}.jpg'); print(WHICH_,'ok')
