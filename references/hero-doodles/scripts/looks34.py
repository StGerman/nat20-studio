"""Round 34: the four looks of the new trades in action (Stas, 2026-12-26, on round 33).

usage: FAL_API_KEY=... TAKE=1 [DRY=1] python3 -I looks34.py <out dir> human-he human-she ...

Round 33's figures stood and held their things. Stas: the monks' stance is no martial artist's, and every
pose should look as if the hero is about to act; the archers hold the bow as an archer does, the string
drawn. Everything else (the people, the dress, the hand, the face, the seeds) is looks33.py's.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
L = {"__name__": "looks33", "__file__": os.path.join(HERE, "looks33.py")}
exec(compile(open(os.path.join(HERE, "looks33.py")).read(), os.path.join(HERE, "looks33.py"), "exec"), L)

BOW = ("in the act of shooting a bow, a heartbeat before the arrow flies: the body turned side-on, the feet wide apart, the "
       "left arm stretched out straight and level to the left of the picture, its fist closed round the middle of a plain "
       "curved wooden bow that stands upright, no taller than its archer; the other arm bent, its hand at the jaw with two "
       "fingers hooked on the bowstring, its elbow behind, level with the arrow; the string pulled into a sharp V, from the "
       "bow's upper tip to those fingers and back to its lower tip; one long straight arrow lying level from the fingers "
       "across the bow, its point just past the bow; the eyes looking along the arrow; a quiver of arrows on the back. It is "
       "a bow, never a crossbow")
LUTE = ("in the act of striking up a song: one foot lifted off the ground with the knee bent, about to stamp the beat, the "
        "whole weight on the other leg, the body leaning back to balance; a round-bellied lute held slanting high against the "
        "chest, one hand closed round its neck on the strings, the other hand striking across the strings over its belly, the "
        "elbow out wide")
SICKLE = ("in the act of calling the woods: a deep lunge, the front knee bent, the whole body leaning into it; one arm "
          "thrust far forward with a living forked branch in its fist, big leaves growing on it, all still on the branch and "
          "bent back by the swing; the other arm drawn back behind, low, with a small curved sickle no longer than the forearm "
          "in its fist, the blade a clear hook against the white")
# An open front hand was drawn as a wave, a stop sign or a knife in every try; two empty fists read at once.
HANDS = ("in the fighting stance of a master of martial arts, a heartbeat before the strike: a long low stance, the feet very "
         "far apart, the front knee bent deep, the back leg stretched out straight behind, the hips low, the back upright; "
         "the front arm driven forward, almost straight, at the height of the shoulder, its hand a closed empty fist; the "
         "other hand an empty fist cocked back at the ribs, the elbow far behind; the head level, the eyes ahead; bands of "
         "cloth wound round both forearms; both hands empty, no blade, no weapon anywhere, no staff, no shield")
SWAP = [
    (L["BOW"], BOW), (L["LUTE"], LUTE), (L["SICKLE"], SICKLE), (L["HANDS"], HANDS),
]


def act(words):
    """The look's words with its thing held in action; the dress before it stays."""
    for old, new in SWAP:
        words = words.replace(old, new)
    return words


for table in (L["LOOKS"], L["GOBLIN_HE"]):
    for key in table:
        table[key] = act(table[key].replace(L["HANDS"].replace("bands of cloth wound", "strips of soft hide wound"),
                                            HANDS.replace("bands of cloth wound", "strips of soft hide wound")))
# Zoya's mends of round 33 that spoke of a still pose are gone with it; those of the dress stay.
for job in list(L["MENDS"]):
    L["MENDS"][job] = {k: v for k, v in L["MENDS"][job].items() if k == "monk" and v[0] != L["GUARD"]}
L["MENDS"].setdefault("human-she", {})["leather"] = ("a quiver of arrows on the back", "a quiver of arrows at the hip")

# Zoya's read of round 34, 2026-12-26: what a people's build does to a pose, said of all four figures.
TAIL = " The tail is held out behind, clear of the back leg."
EAR = " With the bow, the string passes in front of the ear."
MUZZLE = " With the bow, the string touches the side of the muzzle."
BODY = {
    "kobold": MUZZLE + TAIL, "dragonborn": MUZZLE + TAIL, "tiefling": TAIL, "goblin": EAR,
    "satyr": EAR + " The back hoof is braced and the hock bent; there are no boots.",
    "gnome": " The tip of the cap falls backward.",
    "goliath": " The lute and the bow look small on them.",
}
HERO = {
    "elf-he": " His eyes are open. The bird sits on the ear away from the bow, and his head is level.",
    "elf-she": EAR, "halfling-he": " The handle of the pot points backward.",
    "dwarf-he": " With the bow, his right fist is on the string in front of his beard, plainly seen, the elbow raised out to the side; it is never at his hip.",
    "kobold-she": " Her head has no ears at all, only the two horns.",
}
STANDS = [("who stands bolt upright with the chin lifted, grave and stately", "grave and stately, with the chin lifted"),
          ("who stands straight like a soldier, shoulders back, with a calm shut mouth",
           "with a soldier's square shoulders and a calm shut mouth")]
HABIT = re.compile(r" (His|Her) habit, in all four: [^.]*\.")
MOOD = ("each holding themself in their own habit, where one is said above; let that same habit shape all four silhouettes; "
        "and each one is well kept")
VIEW = "seen from the front and a little to the side, and small,"
still = L["sheet"]


def sheet(job):
    words = still(job)
    for old, new in [
        (MOOD, "and each one caught a heartbeat before the act, the whole body already in it, sure and practised, so that the "
               "four silhouettes are plainly four different actions; and each one is well kept"),
        (VIEW, "turned the way its action needs, the face still seen, the arms clear of the body, and small,"),
    ]:
        assert old in words, (job, old)
        words = words.replace(old, new)
    people, _, who = job.partition("-")
    pose = BODY.get(people, "") + HERO.get(job, "")
    if who == "she":
        pose += " With the lute, with the branch and with the fists her skirt is hitched to the knee."
    words, n = HABIT.subn(lambda _: pose, words)
    assert n == 1, job
    for old, new in STANDS:
        words = words.replace(old, new)
    return words


L["sheet"], L["ROUND"] = sheet, "v34"
run = L["run"]
if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        for done in ex.map(run, sys.argv[2:]):
            print(*done, sep="\t", flush=True)
