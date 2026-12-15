#!/usr/bin/env python3
# Revision: kept the Slack typing indicator as the final beat; it is
# the dread every Friday deployer recognises before the joke lands.
"""One Line, Real Pain: Deploying on a Friday (cap: 140 chars).

Candidates were drafted fresh and hand-scored 1-5 on three axes:
  scene -- can you picture the exact moment?
  voice -- does it sound like a real deployer, not a greeting card?
  twist -- does the final clause turn the line?
The highest total under the cap wins. Ties break toward the shorter line,
since the brief rewards concision.
"""

import os

CAP = 140

# (line, scene, voice, twist)
CANDIDATES = [
    ("I deployed on Friday at 4:58, so my weekend plans are now just "
     "watching the error graph like it's a heart monitor.", 5, 4, 4),
    ("Deploying on Friday is just scheduling your panic attack for "
     "Saturday so Monday can watch.", 3, 4, 4),
    ("I pushed on Friday and said 'call me if it breaks,' knowing the "
     "server already had my number saved as a favorite.", 4, 4, 3),
    ("Friday deploy: I changed one line, and now I'm the on-call, the "
     "backup, and the cautionary tale in Monday's standup.", 4, 5, 4),
    ("Nothing says 'I hate my future self' like clicking Deploy at 5pm "
     "on Friday and watching Slack start typing...", 5, 5, 5),
    ("I deployed on Friday because I wanted my weekend to have a plot "
     "twist, and production kindly provided three.", 3, 4, 4),
    ("Deploying Friday is bravery if it works, archaeology if it "
     "doesn't -- by Monday we're digging through logs for who I was.", 4, 4, 5),
    ("I shipped on Friday, set my status to 'offline,' and the bug "
     "immediately promoted itself to manager.", 4, 4, 4),
]


def pick():
    eligible = [c for c in CANDIDATES if 1 <= len(c[0]) <= CAP]
    if not eligible:
        raise SystemExit("no candidate fits the character cap")
    # Highest hand-score wins; shorter line breaks a tie.
    eligible.sort(key=lambda c: (-(c[1] + c[2] + c[3]), len(c[0])))
    line = eligible[0][0]
    assert 1 <= len(line) <= CAP, f"winning line is {len(line)} chars, cap {CAP}"
    return line


def main():
    line = pick()
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    else:
        print(line)


if __name__ == "__main__":
    main()
