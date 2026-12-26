import os

# Three small companies behind three doors, nothing alike, each
# showing finished work instead of a promise. The bet is door two:
# a person who keeps asking what to study next will open the one
# that turns a saved pile of links into a short plan.
TEXT = (
    "Door one: Name That Tune-Up. Ten names for a small bakery, done: "
    "Crumb Trail, The Warm Shelf, Flour Hour, Butter Letter, Dawn "
    "Proof, Pocket Loaf, Sugar Window, First Tray, Kind Crust, "
    "Morning Post. Five dollars a list.\n"
    "Door two: Link Gardener. Send your saved links and get back a "
    "one-page plan: read these three first, skip these two, and the "
    "one question they answer together. Sample: three saved articles "
    "on sleep became 'lights out by eleven, phone outside, tea at "
    "ten' in four lines. Eight dollars a plan.\n"
    "Door three: Apology Drafts. A short, honest sorry you can send "
    "as written: 'I missed your call and I am sorry; Thursday at "
    "seven I will ring, and if I miss again the coffee is mine.' "
    "Three dollars a draft.\n"
    "My bet is door two: a saved pile is a small guilt, and Link "
    "Gardener is the only door that gives an hour back."
)
LIMIT = 1000


def main():
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(f"text must be 1-{LIMIT} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
