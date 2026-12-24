"""Natural arm positions for the jointed actors. Each returns the arm part of a pose. The near arm stays on its own side of the body, the far arm moves in the free space in front,
so hands never cross each other, the face or another person. t: seconds, v: how loud the voice is (0 to 1), who: the actor."""
import math

s_, c_ = math.sin, math.cos


def ear(who):
    """The ear in body places, and the crown of the head."""
    C = who.c
    J, k = C["J"], C["head_k"]
    ex, ey = C["eyes"][0]
    at = lambda x, y: (J["neck_b"][0] + (x - J["neck"][0]) * k, J["neck_b"][1] + (y - J["neck"][1]) * k)
    return at(ex - C.get("ear_dx", 82), ey + 38), at(ex + 10, ey - 150)


def phone_arm(who, t=0, cell=None, **q):
    """Phone at the ear: the elbow hangs down in front, the forearm goes straight up."""
    (x, y), _ = ear(who)
    return {"arm_n": {"hand": (x - 8 + 2 * s_(t * 2.1), y + 54), "shape": "fist", "short": .66, "short_f": .92, **q}, "hold_n": cell}


def rest_n(t):
    return {"arm_n": {"up": -5 + 2 * s_(t * 1.3), "bend": 13 + 3 * s_(t * 1.1)}}


def rest_f(t):
    return {"arm_f": {"up": 7 + 2 * s_(t * 1.2), "bend": 16 + 3 * s_(t * 1.5)}}


def rest(t):
    return {**rest_n(t), **rest_f(t)}


def give_f(t, v=0, hi=0):
    """Far hand talks: palm up in front."""
    return {"arm_f": {"up": 34 + hi + 9 * v + 3 * s_(t * 2.3), "bend": 80 + 12 * v + 4 * s_(t * 3.1)}}


def point_f(t, v=0, at=78):
    return {"arm_f": {"up": at + 6 * v + 2 * s_(t * 3), "bend": 8 + 5 * s_(t * 2.2), "shape": "point"}}


def finger_f(t, v=0):
    """A raised warning finger in front, well away from the face."""
    return {"arm_f": {"up": 24 + 3 * v, "bend": 118 + 9 * s_(t * 9) * (.3 + v), "shape": "point"}}


def fist_f(t, v=0):
    return {"arm_f": {"up": 28 + 6 * v, "bend": 112 + 10 * s_(t * 7) * (.2 + v), "shape": "fist"}}


def hip_n(who, t=0):
    """Near hand on the hip, elbow out behind."""
    J = who.c["J"]
    return {"arm_n": {"hand": (J["hip_n"][0] + 2, J["hip_n"][1] - 60), "short": .9, "short_f": .8, "shape": "fist"}}


def belly_n(who, t=0, v=0):
    J = who.c["J"]
    return {"arm_n": {"hand": (J["hip"][0] + 4, J["hip"][1] - 175 + 10 * s_(t * 10) * v), "short": .92}}


def head_both(who, t=0):
    """Both hands hold the head."""
    (x, y), (cx, cy) = ear(who)
    q = 5 * s_(t * 5)
    return {"arm_n": {"hand": (x - 34, y - 96 + q), "elbow": -1, "short_f": .84, "short": .9}, "arm_f": {"hand": (cx + 92, y - 92 + q), "elbow": 1, "short": .9, "short_f": .9}}


def cheer(t):
    """Both arms up in a V."""
    q = 7 * s_(t * 9)
    return {"arm_n": {"up": -138 + q, "bend": -14}, "arm_f": {"up": 138 - q, "bend": 14}}


def shrug(t, v=0):
    return {"arm_n": {"up": -14 - 4 * v, "bend": 52 + 8 * v, "short": .9, "short_f": .7}, "arm_f": {"up": 28 + 6 * v, "bend": 62 + 8 * v}}


def hold_f(t, x, y, f):
    """Something held out in the far hand; it moves with the hand."""
    return {"arm_f": {"hand": (x + 3 * s_(t * 1.7), y + 4 * s_(t * 2.2)), "shape": "fist"}, "hold_f": f}


def chest_n(who, t=0):
    J = who.c["J"]
    return {"arm_n": {"hand": (J["neck_b"][0] - 8, J["sh_n"][1] + 80 + 3 * s_(t * 2)), "short": .94}}


def arms_mix(a, b, who, u):
    """A smooth way from an angle pose to a hand pose: returns the near arm part."""
    a, b = a["arm_n"], b["arm_n"]
    J, k = who.c["J"], who.c.get("arm_k", 1)
    if "hand" in a and "hand" in b:
        m = lambda n, d=1: a.get(n, d) + (b.get(n, d) - a.get(n, d)) * u
        return {**(a if u < .5 else b), "hand": tuple(p + (q - p) * u for p, q in zip(a["hand"], b["hand"])), "short": m("short"), "short_f": m("short_f")}
    if "hand" in a:
        return arms_mix({"arm_n": b}, {"arm_n": a}, who, 1 - u)
    L1, L2 = math.dist(J["elbow_u"], J["shoulder_u"]) * k, math.dist(*J["fore_open"]) * k
    p, q = math.radians(a["up"]), math.radians(a["up"] + a["bend"])
    x0, y0 = J["sh_n"][0] + L1 * s_(p) + L2 * s_(q), J["sh_n"][1] + L1 * c_(p) + L2 * c_(q)
    x1, y1 = b["hand"]
    return {**b, "hand": (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), "short": 1 + (b.get("short", 1) - 1) * u, "short_f": 1 + (b.get("short_f", 1) - 1) * u}


def mixp(a, b, u):
    """From one angle pose to another."""
    out = {**a, **b}
    for n in ("arm_n", "arm_f"):
        if n in a and n in b and "up" in a[n] and "up" in b[n]:
            out[n] = {**(a if u < .5 else b)[n], "up": a[n]["up"] + (b[n]["up"] - a[n]["up"]) * u, "bend": a[n]["bend"] + (b[n]["bend"] - a[n]["bend"]) * u}
    return out


def near(who, a, b, u):
    return {"arm_n": arms_mix(a, b, who, u)}
