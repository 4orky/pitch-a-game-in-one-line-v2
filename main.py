"""One-line game pitch for make.fun: u-shino-pitch-a-game-in-one-line-a0014c57.

The entry is a single line of 1-140 characters that sells a publisher on an
original game idea. This program drafts twelve fresh pitches, marks each one
against the judge's brief in the brief's own order (on-subject, originality,
clarity, want-to-play, economy), keeps the highest-marked pitch, sharpens it
once, and writes the sharpened line to /output/entry.txt. The run is fully
deterministic: the same line lands on disk every time.
"""

import hashlib
from pathlib import Path

GATE = 140

# Twelve original pitches, each marked out of 10 on the five brief criteria
# in order: subject, originality, clarity, want-to-play, economy.
# (title, pitch, marks)
DRAFTS = (
    ("THE THERAPIST", "THE THERAPIST: You are the final boss's therapist — one session a week, and if he heals, the game ends.", (10, 9, 10, 9, 10)),
    ("THE LAST DEMO", "THE LAST DEMO: You are the demo that outlived its game — keep players coming, or the studio deletes you at dawn.", (10, 8, 9, 8, 8)),
    ("LOADING SCREEN", "LOADING SCREEN: You are the loading screen, and the hero is stuck inside you — stall him with trivia while the world finishes building.", (10, 9, 8, 7, 8)),
    ("GAME OVER", "GAME OVER: You are the Game Over screen — every hero who dies here stays for tea, and the best ones talk you into one more try.", (10, 8, 9, 8, 9)),
    ("THE SEQUEL", "THE SEQUEL: You are the sequel nobody asked for — prove the first game deserved you before the publisher pulls the plug.", (10, 7, 9, 7, 8)),
    ("TUTORIAL GHOST", "TUTORIAL GHOST: You are the tutorial ghost who remembers every player who quit — haunt the new ones kindly, so they stay.", (10, 9, 8, 8, 8)),
    ("PATCH DAY", "PATCH DAY: You are the patch that nerfs the hero mid-boss-fight — rewrite his powers live, and survive the players' rage.", (10, 8, 9, 9, 8)),
    ("THE CRITIC", "THE CRITIC: You are the review score itself — every point you drop deletes a level, and the developer is begging you to look away.", (10, 8, 8, 8, 8)),
    ("SPEEDRUN", "SPEEDRUN: You are the speedrunner's stopwatch — every second you save erases a memory, and the record run costs a life.", (10, 8, 9, 8, 9)),
    ("THE LOREKEEPER", "THE LOREKEEPER: You guard the lore no player reads — when the hero skips your cutscene, the world forgets how it began.", (10, 8, 9, 7, 9)),
    ("THE LAST ACHIEVEMENT", "THE LAST ACHIEVEMENT: You are the final achievement, unreachable by design — every hunter who chases you rewrites the game's ending.", (10, 8, 8, 8, 8)),
    ("THE BETA", "THE BETA: You are the beta tester stuck inside the build — file bugs on your own life, and escape before launch day.", (10, 9, 9, 8, 8)),
)  # end of the twelve drafts

# Why the winner wins: THE THERAPIST is the only draft whose job IS the
# dilemma. The role is fresh (nobody pitches as the boss's therapist), the
# stakes are stated in one breath, and the weekly session gives the play a
# rhythm a publisher can picture. The runners-up lose on one leg each:
# GAME OVER and PATCH DAY read well but their play is a single beat, and
# LOADING SCREEN spends words explaining its own premise.
WINNER_TITLE = "THE THERAPIST"


def total_of(marks):
    assert len(marks) == 5, "five brief criteria per draft"
    assert all(isinstance(m, int) and 0 <= m <= 10 for m in marks), "marks are 0-10"
    return sum(marks)


def choose(drafts):
    top = None
    for title, pitch, marks in drafts:
        assert 1 <= len(pitch) <= GATE, f"draft outside the gate: {title}"
        assert pitch.strip() and "\n" not in pitch, f"draft must be one line: {title}"
        rank = (total_of(marks), -len(pitch))
        if top is None or rank > top[0]:
            top = (rank, title, pitch)
    return top[1], top[2]


def sharpen(draft):
    """Second pass on the winning draft, a real rewrite, not a tidy-up.

    The draft spends its second half on a schedule ("one session a week")
    and states the stakes as a flat fact ("if he heals, the game ends").
    The sharpened line throws the schedule away and turns the job into a
    lose-lose choice: heal him and the game ends, fail him and the hero
    dies. Both verbs are play, both outcomes hurt, and the tension between
    them is the game. Four characters longer, and the hook is now the
    choice instead of the job title.
    """
    sharpened = draft.replace(
        "one session a week, and if he heals, the game ends.",
        "heal him and the game ends, fail him and the hero dies.",
    )
    assert sharpened != draft, "sharpening must change the draft"
    assert sharpened.startswith("THE THERAPIST: "), "keep the winning game"
    assert "therapist" in sharpened, "keep the winning role"
    assert 1 <= len(sharpened) <= GATE, "sharpened line outside the gate"
    assert "\n" not in sharpened, "entry must be a single line"
    return sharpened


def emit(line):
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    raw = target.read_bytes()
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert hashlib.sha256(raw).hexdigest() == digest, "entry.txt was corrupted"
    assert raw.decode("utf-8") == line, "entry.txt differs from the chosen line"
    assert 1 <= len(line) <= GATE, "entry outside the gate"
    print(f"{line} ({len(line)} chars, sha256 {digest[:16]}...)")


def run():
    title, draft = choose(DRAFTS)
    assert title == WINNER_TITLE, "the strongest draft must be the winner"
    emit(sharpen(draft))


if __name__ == "__main__": run()
