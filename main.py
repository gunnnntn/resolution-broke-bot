"""One funny line: the New Year's resolution already broken, and how.

Candidates brainstormed (>=10; first three discarded as cliches):
 1. Gym resolution, quit by Jan 2.            REJECT: obvious cliche.
 2. Diet resolution, ate cake.               REJECT: obvious cliche.
 3. Save money, hit a sale.                  REJECT: obvious cliche.
 4. No doomscrolling in bed; Googled whether a phone on the pillow
    counts.                                  Strong, but phone family crowded.
 5. Read more; read 47 pages of comments on whether audiobooks count.
                                              Meta, slower laugh.
 6. No impulse-buying; bought a $79 impulse-buying recovery journal,
    express shipping.                        Strong runner-up.
 7. Journal every morning; by Jan 2 it was a coffee coaster.
                                              Poetic, less instant.
 8. Keep a plant alive; overwatered basil, bought a plastic fern.
                                              Two twists dilute each other.
 9. No sugar; ate only the frosting so the cupcake became health food.
                                              Diet family, duplicate risk.
10. Stop checking work email; replied 'per my last email' to my own
    out-of-office message.                   Niche, needs office context.
11. Stop gossiping; announced it in the group chat, then sent 14 voice
    notes naming who forced the resolution.  SELECTED: literal criterion
    #1, concrete detail (group chat, 14 voice notes), one logic layer,
    twist reverses the announcement itself, not a gym/diet cliche.
12. Wake at 5 a.m.; set the alarm for next year.  Familiar snooze joke.

Selected line length: 144 characters (gate: 1-160).
"""

import os

LINE = (
    "My New Year's resolution was to stop gossiping. I announced it in "
    "the group chat, then sent 14 voice notes naming exactly who forced "
    "me into it."
)


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
