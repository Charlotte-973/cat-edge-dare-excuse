#!/usr/bin/env python3
"""Cat excuse entry: emits one line, nothing else.

Candidates duelled:
1. "I didn't knock it over. I promoted it to floor, where your
   cleaning standards clearly live."
2. "In my defense, it was sitting there acting all upright, and I
   cannot let arrogance go uncorrected."
3. "You left it on the edge for three days - that's not storage,
   that's a dare."
4. "I was saving it from a life of just sitting there. Now it's
   free. Broken, but free."
5. "Consider this its performance review: it failed to hold my
   attention, so I let it go."
6. "Gravity and I have an arrangement. I point, it handles the
   paperwork."

Winner on first read: #3. It flips blame onto the human with a
specific, visual detail (three days on the edge) and a sharp
relabel (storage -> dare). The cat is smug, not sorry.

Revision after first test: v1 read stiff ("That is not storage")
and ended flat by repeating "dare". Tightened to contractions and
an em dash, and swapped the ending for a second twist: the cat
claims credit for its "remarkable restraint" on days one and two,
which is funnier and more superior-cat than merely accepting.
"""

import os
import sys

LINE = (
    "You left it teetering on the edge for three days \u2014 that's "
    "not storage, that's a dare. Frankly, I showed remarkable "
    "restraint on days one and two."
)


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    sys.exit(0 if emit(LINE) else 1)
