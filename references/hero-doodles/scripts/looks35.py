"""Round 35: the bard and the druid on both feet, a moment before they move (Stas, 2026-12-26, on round 34).

usage: FAL_API_KEY=... TAKE=1 [DRY=1] python3 -I looks35.py <out dir> human-he human-she ...

Round 34 drew the act itself: the bard stamped, the druid lunged. Stas: both on two feet; "the moment before
the movement, not the movement". So both stand with both soles down, wound up, the hands just short of the act.
The archer and the monk stay round 34's, so a sheet here is two bards (top) over two druids (bottom), two poses
of each. People, dress, hand, face and seeds are looks33.py's.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
L = {"__name__": "looks34", "__file__": os.path.join(HERE, "looks34.py")}
exec(compile(open(os.path.join(HERE, "looks34.py")).read(), os.path.join(HERE, "looks34.py"), "exec"), L)
B = L["L"]          # looks33.py's names

FEET = ("both feet planted flat on the ground, wider than the shoulders, both soles down, the knees a little bent, the weight "
        "gathered low and even on both legs, the back straight")
# The top of a swing reads as "about to"; hands at rest on the strings read as a portrait.
# An arm swung high above the lute was drawn as a wave, or as a third arm, in three sheets of five.
LUTES = (
    f"{FEET}; the heartbeat before the first chord: a round-bellied lute held slanting across the body, its neck pointing up, one "
    "hand closed round the neck on the strings; the elbow of the other arm lifted out wide as high as the shoulder, the forearm "
    "bent down from it, the closed hand just above the strings and not touching them, about to drop on them; the shoulders "
    "thrown back, the chin lifted; two arms only",
    f"{FEET}, leaning a little into the front foot; the heartbeat before the first chord: the body turned side-on, a "
    "round-bellied lute swung out in front of the hip, clear of the body, its neck pointing up and away, one hand closed round "
    "the neck on the strings, the other hand drawn back past the end of the lute's belly, the elbow far behind, about to sweep "
    "forward across the strings; the chin lifted; two arms only")
SICKLES = (
    f"{FEET}; the heartbeat before the woods are called: one arm raised and drawn back over the shoulder with a living forked "
    "branch in its fist, big leaves growing on it, at the very top of the swing, about to sweep down; the other arm held out low "
    "in front with a small curved sickle no longer than the forearm in its fist, the blade a clear hook against the white",
    f"{FEET}; the heartbeat before the woods are called: the shoulders turned, one arm lifted in front, the elbow bent, with a "
    "living forked branch upright in its fist, big leaves growing on it, about to be thrust forward; the other arm drawn back, "
    "the elbow behind, with a small curved sickle no longer than the forearm in its fist at the height of the ribs, the blade a "
    "clear hook against the white")
TAIL = " The tail hangs behind, clear of the legs."
BODY = {"kobold": TAIL, "dragonborn": TAIL, "tiefling": TAIL, "satyr": " There are no boots.",
        "gnome": " The tip of the cap falls backward.", "goliath": " The lute looks small on them."}
HERO = {"elf-he": " His eyes are open and his head is level.", "halfling-he": " The handle of the pot points backward.",
        "kobold-she": " Her head has no ears at all, only the two horns."}
before = L["sheet"]


def swap(words, old, new):
    assert old in words, old
    return words.replace(old, new)


def sheet(job):
    words = before(job)
    people, _, who = job.partition("-")
    # round 34's notes on what a build does to a pose, for round 35's
    old = L["BODY"].get(people, "") + L["HERO"].get(job, "")
    if who == "she":
        old += " With the lute, with the branch and with the fists her skirt is hitched to the knee."
    if old:
        words = swap(words, old, BODY.get(people, "") + HERO.get(job, ""))
    look = dict(B["LOOKS"])
    if job == "goblin-he":
        look.update(B["GOBLIN_HE"])
    dress = {"bard": swap(look["bard"], L["LUTE"], ""), "druid": swap(look["druid"], L["SICKLE"], "")}
    words, n = re.subn(r"Top left: .*? Each figure is whole,", lambda _: (
        f"Top left: a musician {dress['bard']}{LUTES[0]}. Top right: the same musician {dress['bard']}{LUTES[1]}. Bottom left: "
        f"a keeper of the woods {dress['druid']}{SICKLES[0]}. Bottom right: the same keeper of the woods {dress['druid']}"
        f"{SICKLES[1]}. Each figure is whole,"), words)
    assert n == 1, job
    words = swap(words, "dressed for four different trades", "dressed for two trades, each trade drawn twice in two different poses")
    words = swap(words, "turned the way its action needs, the face still seen, the arms clear of the body, and small,",
                 "seen from the front and a little to the side, and small, all four the same height,")
    return swap(words, "each one caught a heartbeat before the act, the whole body already in it, sure and practised, so that the "
                "four silhouettes are plainly four different actions;",
                "each one caught in the still heartbeat before the act, wound up like a spring and not yet moving, sure and practised, "
                "so that anyone sees what comes next;")


B["sheet"], B["ROUND"] = sheet, "v35"
run = B["run"]
if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        for done in ex.map(run, sys.argv[2:]):
            print(*done, sep="\t", flush=True)
