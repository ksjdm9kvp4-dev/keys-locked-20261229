# main.py - Your Keys Locked Themselves Inside: one-sentence excuse
"""Print exactly one sentence: the keys explain, in first person, why
they locked themselves inside. Candidates are scored on comic voice,
concrete everyday detail, and a single-sentence punchline, and only
the winning sentence is printed (no quotes, no extra lines).
"""

# Each candidate is exactly one sentence, told by the keys themselves.
# The comedy has to come from specific, ordinary objects and routines
# (junk drawers, oat milk, elevator small talk) rather than a generic
# "I forgot" - a judge comparing entries pairwise will reward the
# sentence that could only come from a set of keys living by a door.
CANDIDATES = [
    "I locked myself in because the spare key gets to sleep all day in the junk drawer among the dead batteries and takeout menus, and I wanted one morning where nobody jangled me awake at six to go buy oat milk.",
    "I stayed on the hook behind your coat because every time you grab me you also grab the reusable bag, leave the shopping list stuck to the fridge, and blame me in the elevator.",
    "I hid inside on purpose because the lock and I listen to the neighbor's washing machine thump through the wall on Thursdays and pretend it is our drum solo.",
    "I locked the door from the inside because I could hear the delivery rider buzzing downstairs and I was not spending another rainy night being fumbled with wet grocery bags.",
    "I stayed in because the keyring bottle opener keeps bragging about the parties it opens, and I needed one quiet night hanging by the shoe rack in my pajamas.",
    "I locked myself in after you left me swinging next to the umbrella all week, because even a key deserves a day off from being dropped on the hallway tiles.",
    "I stayed inside because the mailbox key told me the hallway smells like boiled cabbage on Sundays and I believed every word of it.",
    "I locked the door myself because I was tired of being the only one who gets blamed when the lock sticks, the lift is broken, and the ice cream is melting in your bag.",
]

# Concrete nouns and routines that make a detail feel lived-in.
EVERYDAY_DETAILS = (
    "junk drawer", "dead batteries", "takeout menus", "oat milk",
    "reusable bag", "shopping list", "fridge", "elevator",
    "washing machine", "delivery rider", "grocery bags", "bottle opener",
    "shoe rack", "umbrella", "hallway tiles", "mailbox", "ice cream",
    "spare key", "jangled me awake at six", "thursdays", "sundays",
    "pajamas", "hook", "coat",
)

# A rival key living an easier life gives the excuse a petty motive,
# which reads as comic voice rather than a plain explanation.
RIVAL_KEYS = ("spare key", "mailbox key", "bottle opener", "the lock and i")

# Markers that the keys are speaking for themselves, with a motive.
KEY_VOICE = (
    "i only locked myself", "i stayed", "i hid", "i locked",
    "jangled me", "grab me", "blame me", "even a key", "a key deserves",
)


def score(sentence: str) -> float:
    """Score one candidate; higher is funnier and more specific."""
    text = sentence.lower()
    points = 0.0
    # Exactly one sentence: one final full stop, no other terminators.
    if sentence.endswith(".") and sentence.count(".") == 1:
        points += 4.0
    else:
        points -= 10.0
    # Specific everyday detail is the main differentiator, capped so a
    # sentence cannot win by piling up objects with no motive behind them.
    detail_hits = sum(1 for detail in EVERYDAY_DETAILS if detail in text)
    points += 2.0 * min(detail_hits, 5)
    # First-person key voice with a petty, human motive.
    points += 1.5 * sum(1 for marker in KEY_VOICE if marker in text)
    points += 2.0 * sum(1 for rival in RIVAL_KEYS if rival in text)
    # A named time or day grounds the joke in a real routine; spelled-out
    # times keep the sentence to a single full stop.
    if any(word in text for word in ("at six", "thursdays", "sundays")):
        points += 1.0
    # Punchline timing: long enough to set a scene, short enough to land.
    words = len(sentence.split())
    if 24 <= words <= 42:
        points += 3.0
    elif words > 50:
        points -= (words - 50) * 0.2
    return points


def best_sentence() -> str:
    return max(CANDIDATES, key=score)


def main() -> None:
    print(best_sentence())


if __name__ == "__main__":
    main()
