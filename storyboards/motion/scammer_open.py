"""The scammer story, opening sample. Same stage as the aeroplane film, its own words, people and shots. Usage: scammer_open.py <cut recordings> <out folder> [list | part a b file]"""
import re as _re
import sys as _sys
from pathlib import Path as _P

_src = (_P(__file__).parent / "plane_full.py").read_text()
_src = _src.replace("from plane_words import", "from scammer_words import").replace("OUTRO = 9.5", "OUTRO = 3.6")
_src = _re.sub(r"GAP = \{.*?\}", "GAP = {1: .35, 2: .3, 3: .25, 4: 1.0, 5: .35, 6: .35, 7: .6, 8: .3, 9: .7, 10: .5}", _src, count=1, flags=_re.S)
_src = _re.sub(r"SLOW = \{.*?\}", "SLOW = {4, 10}", _src, count=1)
_a, _b = _src.split("\nSHOTS.sort(", 1)
_a = _a.split('\nfor _f in ("plane_ch2.py"')[0]
_b = _b.replace('if t < T(70) + 6.6:', 'if True:').replace('"i": "#ffd0a0"', '"i": "#ffd0a0", "p": "#ff9d8a"')
exec(compile(_a, "plane_full.py", "exec"))

from scammer_cast import MASTER, PINTU, V4                     # noqa

PIN, MAS = AC.Actor(str(V4 / "pintu.png"), PINTU), AC.Actor(str(V4 / "master.png"), MASTER)
SEED[id(PIN)], SEED[id(MAS)] = 5, 2
SRC.update({n: (V3, 1) for n in ("p_room", "g_room", "m_home", "thana")})
COLD, WARM_ = (.05, .16, .22, .20), (.45, .22, .05, .10)
TREM = lambda t, a=1.0: a * math.sin(t * 47)


def ear(wr=0):
    """The phone in the hand at his ear."""
    return hold_phone(wr)


def half(c, left, f):
    c.save(); c.rectangle(0 if left else 962, 0, 958, 1080); c.clip(); f(); c.restore()


def crackline(c, t, k=1.0):
    pts = [(960 + (-1) ** i * (14 + 9 * math.sin(i * 2.7 + t * 9)), 1080 * i / 14) for i in range(15)]
    for w, col in ((26, (.10, .02, .02)), (15, (.86, .10, .10)), (5, (1, .75, .6))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*col); c.set_line_width(w * k); c.stroke()


def golu_call(c, t, x, y, k, fear=1.0, say=None, **q):
    act(c, GOLU, x + 3 * fear * TREM(t), y, k, t, WARM_, (.55, .1), (14 * fear, -9 * fear), wide=1 + .28 * fear, say=say, smile=-.35, sweat=3 if fear > .5 else 0, legs=False,
        **{**dict(arm_n={"hand": (604, 12), "shape": "fist", "elbow": -1}, arm_f={"hand": (850, 215 + 6 * TREM(t))}, hold_n=ear(-6)), **q})


def pin_call(c, t, x, y, k, say=None, angry=1.0, **q):
    act(c, PIN, x, y, k, t, COLD, (.55, 0), (-6 * angry, 11 * angry), say=say, smile=-.2, legs=False,
        **{**dict(arm_n={"hand": (596, 6), "shape": "fist", "elbow": -1}, arm_f={"up": 62 + 26 * VO.loud(t), "bend": 58, "shape": "point"}, hold_n=ear(-6)), **q})


def two(c, t, u, gz, pz):
    half(c, True, lambda: (c.translate(-480, 0), loc(c, "g_room", 960, 560, 1.05 + .05 * u, gz, 0, 4)))
    half(c, False, lambda: (c.translate(480, 0), loc(c, "p_room", 960, 560, 1.05 + .05 * u, pz, 0, 4)))
    crackline(c, t)


@shot(None)
def a1(c, t, u, d):                                             # 16,000 or jail
    j = 10 * VO.loud(t)
    c.save(); c.translate(j * math.sin(t * 60) * .6, 0)
    two(c, t, u / d, lambda: golu_call(c, t, 930, 1180, 1.25), lambda: pin_call(c, t, 1000, 1180, 1.25, 1, flip=True))
    c.restore()
    tag(c, "₹16,000", 1440, 170, pop(t, T(1) + .1) * (1 + .03 * math.sin(t * 8)))
    stamp(c, "जेल!", 480, 190, t - T(1, "जेल"), -8, RED, 170)


@shot(2)
def a2(c, t, u, d):                                             # he shakes
    loc(c, "g_room", 960, 560, mix(1.05, 1.18, u / d), lambda: golu_call(c, t, 900, 1330, 1.7), 0, 5)


@shot(2, "ठग को")
def a2b(c, t, u, d):                                            # the caller is sure of himself
    loc(c, "p_room", 960, 540, mix(1.02, 1.14, u / d), lambda: act(c, PIN, 1000, 1330, 1.7, t, COLD, (.55, .1), (6, 7), .25, smile=.95, legs=False, head=-5, arm_n={"hand": (596, 6), "shape": "fist", "elbow": -1}, arm_f={"hand": (900, 170 + 20 * math.sin(t * 5)), "shape": "fist"}, hold_n=ear(-6)), 0, 4)
    chip(c, "नकली अफ़सर", 1500, 210, pop(t, T(2, "पूरा")), RED, 84, "#ffffff", 4)


@shot(3)
def a3(c, t, u, d):                                             # and then the wink
    e = VO.span[3][1] - .05
    w = ez(t, e, e + .12) * (1 - ez(t, e + .75, e + .9))
    def go():
        if t < e:
            golu_call(c, t, 900, 1330, 1.7, 1, 3)
        else:
            act(c, GOLU, 900, 1330, 1.7, t, WARM_, (.1, 0), (8, 2), .9 * w, smile=1.0, legs=False, head=7, arm_n={"hand": (430, 170), "elbow": -1}, arm_f={"hand": (850, 215)}, hold_n=lambda q: (q.save(), q.rotate(.3), cell(q, 1.15, back_=True), q.restore()))
    loc(c, "g_room", 960, 560, 1.18 + .12 * ez(t, e, e + .3), go, 0, 5)


@shot(4, None, -.7)
def a4(c, t, u, d):                                             # three days later, someone sobs in the dark
    q = T(4, "phone")
    def go():
        s = abs(math.sin(t * 5))
        act(c, PIN, 960, 1210 + 12 * s, 1.35, t, (.01, .02, .05, .97), (0, .5), lid=1, legs=False, head=14 + 5 * s, lean=5, arm_n={"hand": (596, 26), "shape": "fist", "elbow": -1}, arm_f={"hand": (820, -40)}, hold_n=ear(-6))
    loc(c, "p_room", 960, 560, mix(1.3, 1.1, u / d), go, 0, 5, .62)
    if t < q:
        word(c, txt("3 दिन बाद", 190, "#ffe27a", "#140a06", 16), 960, 400, pop(t, T(4, "तीन") - .05))
    else:
        word(c, txt("???", 260, "#ffffff", "#7a1010", 18), 1480, 340, pop(t, T(4, "कौन")))


@shot(5)
def a5(c, t, u, d):                                             # it is the thief
    s = abs(math.sin(t * 6))
    def go():
        act(c, PIN, 960, 1330 + 8 * s, 1.7, t, COLD, (.4, .1), (18, -9), .28, say=5, smile=-.95, tears=3, sweat=2, legs=False, head=5 * math.sin(t * 6), arm_n={"hand": (596, 6), "shape": "fist", "elbow": -1}, arm_f={"hand": (880, 60 + 40 * s)}, hold_n=ear(-6))
    loc(c, "p_room", 960, 540, mix(1.02, 1.12, u / d), go, 0, 4); flash(c, u)


@shot(6)
def a6(c, t, u, d):                                             # the money went the other way
    a, b, e = T(6, "जो"), T(6, "वो"), T(6, "10,480")
    s = abs(math.sin(t * 6))
    two(c, t, u / d, lambda: act(c, GOLU, 930, 1180, 1.25, t, WARM_, (.4, 0), (8, 0), smile=1.0, legs=False, head=4 * math.sin(t * 3), arm_n={"hand": (400, 60 - 40 * s), "elbow": -1}, arm_f={"hand": (980, 40 - 40 * s)}),
        lambda: act(c, PIN, 1000, 1180 + 6 * s, 1.25, t, COLD, (.4, .3), (18, -9), .3, smile=-.95, tears=3, legs=False, flip=True, head=10, arm_n={"hand": (560, -60), "elbow": -1}, arm_f={"hand": (860, -70)}))
    if t < a:
        stamp(c, "ठग!", 1440, 260, t - T(6), -8, RED, 210)
    elif t < b:
        tag(c, "चाहिए था ₹16,000", 1440, 190, pop(t, T(6, "16,000")))
    else:
        for i in range(16):                                     # coins fly from his pocket to Golu's
            q = (t - b) * .9 - i * .09
            if 0 < q < 1:
                coin(c, mix(1440, 560, q), 720 - 420 * math.sin(math.pi * q) + 30 * (i % 3), 40, "₹", math.cos(q * 14 + i))
        v = 10480 * ez(t, e, e + 1.0)
        word(c, txt(f"+₹{int(v):,}", 130, "#6be08a", "#0a2010", 13), 480, 190, pop(t, e)); word(c, txt(f"−₹{int(v):,}", 130, "#ff6a5c", "#2a0505", 13), 1440, 190, pop(t, e))


@shot(7)
def a7(c, t, u, d):                                             # not police, not a hacker
    a = T(7, "मोहल्ले")
    def go():
        for i, (f, x) in enumerate(((LAUGH1, 300), (POINTER, 520), (LAUGH2, 1560), (CLAP, 1760))):
            if t > a - .1:
                fig(c, f, x, 1010, 1.1 * pop(t, a - .1 + .1 * i), t * 1.6, i, flip=x > 960)
        s = math.sin(t * 4.2)
        act(c, GOLU, 1000 + 60 * math.sin(t * 1.4), 1020 - 14 * abs(s), .66, t, DAY, (.5, -.2), (12, -8), wide=1.15, mouth={"open": .4 + .4 * abs(s), "wide": 1, "smile": .6}, arm_n={"up": 120 + 34 * s, "bend": 30}, arm_f={"up": 110 - 34 * s, "bend": 36})
    loc(c, "street", mix(900, 1010, u / d), 640, mix(1.06, 1.2, u / d), go)
    if t < a:
        for s, x, q in (("Police", 640, "police"), ("Hacker", 1280, "hacker")):
            k = pop(t, T(7, q)); chip(c, s, x, 250, k, (.10, .33, .62), 96)
            if k > .5:
                c.move_to(x - 210, 330); c.line_to(x + 210, 170); c.set_source_rgb(.86, .1, .1); c.set_line_width(22); c.stroke()
    else:
        chip(c, "Golu  •  नुक्कड़ नाटक", 470, 300, pop(t, T(7, "नुक्कड़")), (.10, .33, .62), 80, "#ffffff", -2)


@shot(8)
def a8(c, t, u, d):                                             # acting does not run a house
    def go():
        act(c, GOLU, 480, 1190, 1.25, t, DAY, (.6, 0), (12, -9), .22, legs=False, head=7, smile=-.5, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, MUK, 1300, 1200, 1.36, t, DAY, (.5, 0), (9, 3), .15, say=8, smile=.7, legs=False, flip=True, lean=4, arm_n={"hand": (345, 80 - 60 * VO.loud(t)), "elbow": -1}, arm_f={"hand": (1010, 90 - 60 * VO.loud(t))})
    loc(c, "street", 960, 560, mix(1.05, 1.14, u / d), go, 0, 5)


def letter(c, x, y, k, circ=0.0, rot=-2):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -300, -400, 600, 800, 10, (.97, .95, .89), INK, 6)
    word(c, txt("शिकायत पत्र", 70, "#7a1010", "#ffffff", 0), 0, -320)
    for i in range(7):
        c.rectangle(-230, -90 + i * 52, 460 - 90 * (i % 3 == 2), 12); c.set_source_rgb(.72, .70, .66); c.fill()
    word(c, txt("Case No. 4471", 62, "#1b0d08", "#ffffff", 0), 0, -205)
    c.arc(180, 310, 62, 0, 7); c.set_source_rgba(.75, .12, .12, .75); c.set_line_width(9); c.stroke()
    if circ > 0:
        c.save(); c.translate(0, -203); c.scale(1, .24); c.arc(0, 0, 262, -1.2, -1.2 + 6.6 * circ); c.restore(); c.set_source_rgb(.86, .08, .08); c.set_line_width(11); c.stroke()
    c.restore()


@shot(9)
def a9(c, t, u, d):                                             # the letter
    def go():
        act(c, GOLU, 760, 1200, 1.3, t, WARM_, (.7, .35), (4, 2), .16, legs=False, lean=3, head=6, arm_n={"hand": (900, 215), "shape": "fist"}, arm_f={"hand": (1000, 120)})
        letter(c, 1190, 760, .52, 0, 4)
    loc(c, "g_room", mix(960, 1010, u / d), 560, mix(1.05, 1.2, u / d), go, 0, 3)


@shot(9, "और उस पर")
def a9b(c, t, u, d):
    loc(c, "g_room", 960, 540, 1.1, None, 0, 9, .5)
    k = mix(1.0, 1.55, ez(t, T(9, "number") - .3, T(9, "number") + .5))
    letter(c, 960, 540 + 210 * (k - 1), k, ez(t, T(9, "number"), T(9, "number") + .6), -2 + math.sin(t))


@shot(10)
def a10(c, t, u, d):                                            # Master ji's cold stove
    h = 1 - ez(u, 0, .5)
    def go():
        act(c, MAS, 830, 1180, 1.25, t, (.10, .12, .18, .14), (.5, .7), (14, -8), .34, smile=-.6, tears=2, legs=False, head=11, lean=4, arm_n={"hand": (880, 250), "shape": "fist"}, arm_f={"hand": (960, 190)})
        letter(c, 1160, 790, .5, 1, 3)
    loc(c, "m_home", mix(930, 1000, u / d), 560, mix(1.03, 1.16, u / d), go, 0, 3)
    chip(c, "मास्टर जी", 470, 210, pop(t, T(10, "मास्टर")), (.10, .33, .62), 84, "#ffffff", -3)
    tag(c, "फ़ीस ₹16,000", 1470, 230, pop(t, T(10, "फ़ीस")))


@shot(10, "यही ठग")
def a10b(c, t, u, d):                                           # the same number
    paper(c, t, ((.07, .03, .04), (.24, .07, .08)))
    for x, r in ((520, -4), (1400, 4)):
        letter(c, x, 560, .95 * pop(u, .02 if x < 900 else .18), 1, r)
    if t > VO.span[10][1] - .1:
        stamp(c, "एक ही ठग!", 960, 560, t - VO.span[10][1] + .1, -6, RED, 190)
    e = t - VO.span[10][1] - 1.2
    if e > 0:
        dark(c, .8 * ez(e, 0, .3)); word(c, txt("ठग को किसने ठगा?", 170, "#ffe27a", "#140a06", 15), 960, 460, pop(e, .1)); word(c, txt("Kissa Files", 84, "#ffffff", "#140a06", 10), 960, 660, pop(e, .5))


for a_ in (("impact-heavy-hard", 1, None, 0, .8), ("boom-hit-strong", 1, "जेल!", 0, 1.0), ("heartbeat", 2, None, 0, .8, 0, 5.0), ("sting-bold-short", 2, "पूरा", 0, .5), ("sting-warm-short", 3, "साहब!", .55, .8), ("whoosh-slow-medium", 4, None, -.75, .7), ("time-clock-fast", 4, None, -.4, .6, 0, 1.6), ("riser-2s-soft", 4, "phone", -.3, .7),
           ("boom-hit-strong", 5, None, 0, .9), ("cinematic-slam-big", 6, None, 0, .9), ("money-coins-pour", 6, "वो", 0, .8, 0, 2.4), ("data-countup-medium", 6, "10,480", 0, .6), ("money-register", 6, "10,480", 1.0, .9), ("digital-denied", 7, "police", 0, .5), ("digital-denied", 7, "hacker", 0, .5), ("celebration-applause-small", 7, "मोहल्ले", 0, .4, 0, 2.6),
           ("notification-failure-knock", 8, None, -.1, .4), ("foley-paper-slide", 9, "काग़ज़", 0, .9), ("whoosh-medium-medium", 9, "और उस पर", -.1, .6), ("shimmer-medium-soft", 9, "number", 0, .7), ("bass-sub-drop-medium", 9, "पहले", 0, .8), ("bell_01", 10, None, 0, .4), ("bass-rumble-medium", 10, "फ़ीस", 0, .6), ("foley-paper-slide", 10, "यही", 0, .8), ("cinematic-slam-big", 10, "था।", .35, 1.0)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1)
    m.chase(.05, T(2) - .1, .17, 1.0); m.sneak(T(2), T(4) - .8, .24); m.mystery(T(4) - .6, T(5) - .1); m.hit(T(5), 1.0); m.sad(T(5) + .2, T(6) - .2); m.mute(T(6) - .15, T(6)); m.hit(T(6), 1.4)
    m.playful(T(6) + .5, T(8) - .1, .20); m.sneak(T(8), T(9) - .3, .28); m.mystery(T(9) - .2, T(10) - .2); m.sad(T(10), T(10, "यही ठग") - .1); m.chase(T(10, "यही ठग"), VO.span[10][1], .15, 1.2); m.hit(VO.span[10][1], 1.5); m.mystery(VO.span[10][1] + .8, END - .2)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)


exec(compile("\nSHOTS.sort(" + _b, "plane_full.py", "exec"))
