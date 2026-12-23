"""Direction for the VCR story (sample: scenes 0 to 3). Same layout as ambassador.py; SCORE writes the music to the story's own times."""
R_ = (40, 40, 255)


def hd(x, y, deg=2.0, per=3.3, r=.13):
    return ("rot", x, y, r, x, y + .17, deg, per)


D = {
"0.0": ("in left", (.48, .58), [hd(.29, .32, 1.6), hd(.72, .42, -1.6, 2.9), ("water", .93, .75, .3, 1, 2)], [("rain", .8), ("flick", .84, .12, 1.0, .5), ("fog", .4)], "room", [(1.5, "lock_01", 1.0), (2.3, "props-drip", .7)]),
"0.1": ("vertigo in", (.55, .35), [hd(.56, .28, 2, 2.6), hd(.38, .31, -2), hd(.68, .36, 2.4, 2.2)], [("rays", .62, .1, .5), ("dust", 1.5), ("flick", .5, .57, .5, .5, (190, 230, 255))], "room", [(.35, "creak1", .9), (2.0, "footstep_concrete_001", .7)]),
"1.0": ("in orbit", (.46, .3), [hd(.47, .1, 2.2, 1.6, .1), hd(.17, .48, 5, .55, .09), hd(.29, .45, -5, .6, .09), hd(.65, .47, 5, .5, .09), ("rot", .7, .8, .1, .7, .9, 4, .5), ("rot", .71, .07, .06, .68, .12, 10, .6)], [("birds", .3, .12, 6), ("glow", .19, .25, 1.0, .5), ("dust", .6)], "street", [(.3, "celebration-applause-small", .8), (1.6, "props-shop-bell", .8)]),
"1.1": ("rise in", (.55, .45), [hd(.38, .54, 3, .8, .07), hd(.51, .55, -3, .7, .07), hd(.62, .56, 3, .75, .07), hd(.48, .42, 2, 1.9, .07), hd(.6, .42, -2, 1.8, .07)], [("flick", .52, .62, 1.3, .55, (255, 170, 90)), ("glow", .43, .03, .5, .5), ("twinkle", .7, .1, 5, .5)], "room", [(.4, "mechanical-shutter-heavy", .8), (1.8, "celebration-applause-big", .7)]),
"2.0": ("left in", (.45, .5), [("sway", .4)], [("twinkle", .25, .5, 9, .4), ("fog", .5), ("glow", .25, .55, 1.6, .3)], "room", [(.4, "data-countup-medium", .6)]),
"2.1": ("in vertigo", (.52, .05), [("rot", .47, .43, .12, .45, .33, 6, 1.8), hd(.47, .24, 2), hd(.62, .1, 1.8), hd(.84, .3, -2)], [("flick", .5, .72, 1.1, .45, (170, 225, 255)), ("dust", 1.0)], "room", [(.15, "digital-power-down", .0)]),
"3.0": ("right in", (.5, .3), [], [("dust", .7), ("flick", .5, 0, 2.4, .3)], "room", [(.2, "mechanical-shutter-heavy", 1.0)]),
"3.1": ("in", (.42, .35), [hd(.42, .4, 2, 1.6, .2)], [("dust", .5)], "room", []),
"3.2": ("in", (.5, .35), [hd(.5, .38, -2, 1.6, .2)], [("dust", .5)], "room", []),
"3.3": ("in", (.5, .35), [hd(.49, .4, 3, 1.4, .22)], [("shine", .8, .5), ("twinkle", .49, .4, 4, .25)], "room", []),
"3.4": ("in", (.68, .35), [], [("fog", .15), ("glow", .66, .1, 1.6, .16, R_), ("ember", .6, .95, .5, 1)], "room", []),
"3.5": ("in vertigo", (.56, .4), [hd(.41, .2, 2.2, 2.4), ("slide", .49, .6, .1, .02, 0, 1.6)], [("glow", .88, .12, 1.8, .55, R_), ("dust", .7), ("smoke", .8, .9, .5, .5, 60, .5, -.3)], "room", [(.9, "wood_hit_03", .8)]),
}


def SCORE(S, sc, end):
    a, b, c, d = sc[:4]
    S.mystery(a + .2, b - .1)
    S.playful(b, c - .1)
    S.mystery(c, c + 4.5)
    S.mute(c + 4.4, c + 7.1)                 # the lights go out, and so does the music
    S.hit(c + 7.2, 1.0)
    S.chase(d + .3, d + 4.6)
    S.mute(d + 4.55, d + 5.9)                # the fourth man arrives in silence
    S.chase(d + 5.9, d + 10.45, .17, 1.3)
    S.mute(d + 10.5, d + 10.55, .02)
    S.hit(d + 10.6, 1.1)
    S.shiver(d + 10.7, end, g=.35)
