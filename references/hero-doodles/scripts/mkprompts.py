import os, sys
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
os.environ["VER"] = os.environ.get("VER", "v23"); os.environ["MODEL"] = "klein"; os.environ.setdefault("FAL_API_KEY", "x")
src = open(D + "round5.py").read().split("\ndef uri(")[0]
sys.argv = ["round5.py", "/tmp"]
g = {}; exec(compile(src, "round5.py", "exec"), g)
S, GEAR, HAND, STYLE, sheet = g["SPECIES"], g["GEAR"], g["HAND"], g["STYLE"], g["sheet"]
ORDER = ["human", "halfling", "dwarf", "gnome", "elf", "orc", "goliath", "dragonborn", "tiefling", "satyr", "goblin", "hobgoblin", "kobold"]
gear = GEAR["plain"]
assert all(GEAR[k] == gear for k in GEAR)
o = []
o.append("# Hero doodles: every prompt, version " + os.environ["VER"] + " (2026-12-19)\n")
o.append("Model: FLUX.3 Klein, edit, 2048x2048, prompt expansion off. One call draws one sheet: the same hero four times, "
         "as fighter, cleric, wizard and barbarian, in a 2x2 grid; code cuts the sheet into four figures. 13 peoples x he/she = 26 prompts, "
         "104 figures. Three images go with every prompt: a blank white sheet, then two of the map's pencil doodles as examples of the hand.\n")
o.append("A prompt is assembled from five blocks, in this order. Part 1 gives the blocks once, so that a change to one of them is one edit; "
         "Part 2 gives the 26 prompts whole, exactly as they are sent.\n")
o.append("```\n[frame: blank sheet, the examples, four sketches] + [HAND] + [grid, \"the same <people>\"] + [PEOPLE: who they are] + [HE or SHE]\n"
         "+ [TRADES: top left fighter, top right cleric, bottom left wizard, bottom right barbarian] + [each figure whole…] + [STYLE]\n```\n")
o.append("## Part 1. The blocks\n")
o.append("### Frame (the same in all 26)\n")
frame = sheet("human-he")
a = frame.split(HAND)[0]; 
o.append("> " + a + "**[HAND]**. They stand in a two-by-two grid with wide empty white gaps between them, and all four show the same **[people]**, "
         "**[what stays the same]** each time, dressed for four different trades. **[PEOPLE]** **[HE or SHE]** Top left: **[fighter]**. Top right: **[cleric]**. "
         "Bottom left: **[wizard]**. Bottom right: **[barbarian]**. Each figure is whole, **[head to feet]**, seen from the front and a little to the side, "
         "and small, with white all round it; no figure touches or overlaps another; no dividing lines, no labels, no captions. **[STYLE]**\n")
o.append("### HAND: how it is drawn (the same in all 26)\n\n> " + HAND + "\n")
o.append("### STYLE: mood, grooming, proportions, what is forbidden (the same in all 26)\n\n> " + STYLE + "\n")
o.append("### TRADES (the same for every people)\n")
for k, name in (("fighter", "Fighter"), ("cleric", "Cleric"), ("wizard", "Wizard"), ("barbarian", "Barbarian, he"), ("barbarian-she", "Barbarian, she")):
    o.append(f"- **{name}:** {gear[k]}")
o.append("\n### PEOPLES\n")
o.append("For each people: who they are (the same for he and she), then his line and her line. The jokes that stay are the orc's wreath, "
         "the gnome's cap and the human's pack; the kobold woman keeps her kerchief and glasses.\n")
for p in ORDER:
    s = S[p]
    o.append(f"#### {p.capitalize()}\n")
    o.append(f"- **Who:** {s['is']}.")
    o.append(f"- **He:** {s.get('he', '').strip() or '(nothing added)'}")
    o.append(f"- **She:** {s.get('she', '').strip() or '(nothing added)'}")
    for who in ("he", "she"):   # from v28: a people's own words for one of the two, its own dress, a face reference
        if "is_" + who in s: o.append(f"- **Who, {who} only:** {s['is_' + who]}.")
        for k, v in s.get("gear_" + who, {}).items(): o.append(f"- **Own dress, {who}, {k}:** {v}")
        fc = g.get("FACE", {}).get(p + "-" + who)
        if fc: o.append(f"- **Face reference, {who}:** a fourth image goes with this prompt, grey: `{os.path.relpath(fc[0] if isinstance(fc, tuple) else fc, D)}`"
                        + (f", cropped to {fc[1]}" if isinstance(fc, tuple) else ", cropped to the face") + ". The prompt's first sentences say what to copy from it.")
    o.append(f"- *Stays the same on the sheet:* {s['same']}. *Whole figure:* {s['whole']}.\n")
o.append("## Part 2. The 26 prompts as sent\n")
n = 0
for p in ORDER:
    for who in ("he", "she"):
        n += 1
        o.append(f"### {n}. {p.capitalize()}, {who}\n\n```\n{sheet(p + '-' + who)}\n```\n")
open(D + "hero-doodles-prompts-" + os.environ["VER"] + ".md", "w").write("\n".join(o))
print(n, len("\n".join(o)), len(sheet("orc-she").split()))
