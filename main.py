#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic, stdlib only, no network. Writes the poem to
/output/entry.txt (or $MAKEFUN_OUTPUT when set, for local testing).
"""

import os
import sys

POEM = """The message is still there,
folded in the dark of my phone —
three lines I typed at 2 a.m.
and could not send.

The cursor blinks after your name
like a pulse that will not slow down.
I read it back on the bus, in the lift,
at 3 a.m. when the whole house is asleep,
and every time I reach the last word
my thumb stops, hovering,
as if the screen were a ledge
and Send a long way down.

It knows what I never said out loud:
that I kept your sweater for the smell of it,
that I still say your name to empty rooms,
that sorry was never the word.
The word was stay.

Some nights I open it just to feel its weight,
a stone in my pocket, warm from carrying.
Delete it and you will never know.
Send it and I will never know
whether you would have answered.

So it lives there, unsent —
a small light left on in an empty house,
burning for no one coming home.
"""


def main() -> int:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    return 0


if __name__ == "__main__":
    sys.exit(main())
