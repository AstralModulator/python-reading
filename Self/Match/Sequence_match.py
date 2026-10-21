"""
sequence_match.py -- sequence patterns, no classes needed (Python 3.10+)

Part 1: a small text adventure. Every command you type is split into a list
        of words, and `match` picks the right action by the SHAPE of that list.
Part 2: a showcase of other places sequence patterns are useful
        (records, head/tail recursion, tuples as coordinates).

Run:
    python sequence_match.py              play the game
    python sequence_match.py --demo       scripted playthrough + showcase
    python sequence_match.py --showcase   showcase only
"""
import sys

# ---------------------------------------------------------------------------
# World data (plain dicts and lists)
# ---------------------------------------------------------------------------
DIRECTIONS = ("north", "south", "east", "west", "up", "down")

ALIASES = {
    "n": "north", "s": "south", "e": "east", "w": "west", "u": "up", "d": "down",
    "i": "inventory", "inv": "inventory", "l": "look", "x": "examine",
    "get": "take",
}

ROOMS = {
    "cellar": {
        "desc": "A damp stone cellar. Cobwebs hang from the ceiling.",
        "exits": {"up": "hall"},
        "items": ["lamp", "sword"],
    },
    "hall": {
        "desc": "A dusty hall. A heavy oak door leads north.",
        "exits": {"down": "cellar", "north": "garden"},
        "items": ["key", "rope"],
    },
    "garden": {
        "desc": "A moonlit garden. Something glitters under the rose bush.",
        "exits": {"south": "hall"},
        "items": ["treasure"],
    },
}

ITEM_INFO = {
    "key": "A small iron key. It looks like it fits the hall door.",
    "lamp": "An old oil lamp, still half full.",
    "sword": "Rusty, but it was once a fine blade.",
    "rope": "Twenty feet of sturdy rope.",
    "treasure": "A chest overflowing with gold.",
}

HELP = """Commands:
  look | inventory | help | quit
  go <direction>  or just  north / south / east / west / up / down  (n, s, e, w, u, d)
  take <item> [<item> ...]  |  take all  |  pick up <item>
  drop <item>
  examine <item>
  use <item> on <target>
  say <anything>"""


def canon(word):
    """Turn an alias like 'n' into 'north'."""
    return ALIASES.get(word, word)


def new_game():
    return {
        "room": "cellar",
        "inventory": [],
        "items": {name: list(room["items"]) for name, room in ROOMS.items()},
        "unlocked": False,
        "done": False,
    }


# ---------------------------------------------------------------------------
# Input: a line of text -> a list of words
# ---------------------------------------------------------------------------
def normalise(line):
    words = line.lower().split()
    match words:
        case [first, *rest]:                  # at least one word: alias the verb
            return [canon(first), *rest]
        case []:                              # blank line
            return []


# ---------------------------------------------------------------------------
# Game actions
# ---------------------------------------------------------------------------
def describe_room(state):
    room = ROOMS[state["room"]]
    here = state["items"][state["room"]]
    lines = [room["desc"]]
    match here:
        case []:
            pass
        case [only]:
            lines.append(f"You see a {only}.")
        case [*many]:                         # two or more
            lines.append("You see: " + ", ".join(many) + ".")
    lines.append("Exits: " + ", ".join(room["exits"]))
    return "\n".join(lines)


def move(state, direction):
    room = state["room"]
    exits = ROOMS[room]["exits"]
    # A TUPLE works as a pattern subject too: match several facts at once.
    match (room, direction, state["unlocked"]):
        case ("hall", "north", False):
            return "The oak door is locked."
        case (_, _, _) if direction in exits:
            state["room"] = exits[direction]
            return describe_room(state)
        case _:
            return "You can't go that way."


def take_items(state, names):
    here = state["items"][state["room"]]
    if not names:
        return "There's nothing to take."
    messages = []
    for name in names:
        if name in here:
            here.remove(name)
            state["inventory"].append(name)
            messages.append(f"Taken: {name}.")
            if name == "treasure":
                messages.append("You found the treasure. You win!")
                state["done"] = True
        else:
            messages.append(f"There is no {name} here.")
    return "\n".join(messages)


def use_item(state, item, target):
    if item not in state["inventory"]:
        return f"You don't have a {item}."
    match (item, target, state["room"]):
        case ("key", "door", "hall"):
            if state["unlocked"]:
                return "The door is already unlocked."
            state["unlocked"] = True
            return "Click! The door to the north is now unlocked."
        case ("key", "door", _):
            return "There is no door here."
        case _:
            return f"Using the {item} on the {target} does nothing."


# ---------------------------------------------------------------------------
# The command dispatcher: THE main use of sequence patterns.
# Cases are tried top to bottom; the first match wins.
# ---------------------------------------------------------------------------
def handle(state, words):
    inv = state["inventory"]
    here = state["items"][state["room"]]

    match words:
        case []:
            return "Type a command (try 'help')."

        # or-pattern: two shapes, same action
        case ["quit"] | ["exit"]:
            state["done"] = True
            return "Bye."

        case ["help"]:
            return HELP

        case ["look"]:
            return describe_room(state)

        case ["inventory"]:
            return "You carry: " + ", ".join(inv) if inv else "Your hands are empty."

        # "go north" OR just "north". Both alternatives bind `direction`,
        # and the guard runs after the capture.
        case ["go", direction] | [direction] if canon(direction) in DIRECTIONS:
            return move(state, canon(direction))

        case ["go", *_]:                      # "go" with nothing, or something silly
            return "Go where? (" + ", ".join(DIRECTIONS) + ")"

        # literals must come BEFORE the general capture below
        case ["take", "all"] | ["pick", "up", "all"]:
            return take_items(state, list(here))

        # *names grabs any number of words; the guard rejects the empty case
        case ["take", *names] | ["pick", "up", *names] if names:
            return take_items(state, names)

        case ["take"] | ["pick", "up"]:
            return "Take what?"

        case ["drop", item] if item in inv:
            inv.remove(item)
            here.append(item)
            return f"Dropped {item}."

        case ["drop", item]:                  # same shape, guard failed above
            return f"You don't have a {item}."

        case ["drop"]:
            return "Drop what?"

        # nested or-pattern inside one position of the sequence
        case ["examine" | "inspect", item] if item in inv or item in here:
            return ITEM_INFO.get(item, f"It's an ordinary {item}.")

        case ["examine" | "inspect", item]:
            return f"You don't see a {item} here."

        # literal "on" in the middle of the pattern
        case ["use", item, "on", target]:
            return use_item(state, item, target)

        case ["use", *_]:
            return "Usage: use <item> on <target>"

        case ["say"]:
            return "You open your mouth, but nothing comes out."

        case ["say", *phrase]:
            return 'You say "' + " ".join(phrase) + '". Nobody answers.'

        # catch-all for any other non-empty command
        case [verb, *_]:
            return f"I don't know how to '{verb}'. (try 'help')"


def play(script=None):
    """Interactive if script is None, otherwise feed commands from a list."""
    state = new_game()
    print(describe_room(state))
    commands = list(script) if script is not None else None
    while not state["done"]:
        if commands is None:
            try:
                line = input("\n> ")
            except EOFError:
                print()
                break
        else:
            if not commands:
                break
            line = commands.pop(0)
            print(f"\n> {line}")
        print(handle(state, normalise(line)))


# ---------------------------------------------------------------------------
# Part 2: other uses of sequence patterns
# ---------------------------------------------------------------------------
def classify(seq):
    """Length and shape checks. Strings are NOT treated as sequences."""
    match seq:
        case []:
            return "empty"
        case [x]:
            return f"one item: {x!r}"
        case [x, y]:
            return f"two items: {x!r} and {y!r}"
        case [first, *_, last] if first == last:
            return f"{len(seq)} items, starts and ends with {first!r}"
        case [first, *middle, last]:
            return f"{len(seq)} items: first={first!r}, middle={middle}, last={last!r}"
        case _:
            return f"not matched as a sequence ({type(seq).__name__})"


def parse_record(line):
    """CSV-ish line: name, age, then any number of scores."""
    match [field.strip() for field in line.split(",")]:
        case [name, age, *scores] if age.isdigit() and all(s.isdigit() for s in scores):
            match [int(s) for s in scores]:
                case []:
                    return f"{name} ({age}): no scores yet"
                case [only]:
                    return f"{name} ({age}): one score, {only}"
                case [*nums]:
                    return f"{name} ({age}): {len(nums)} scores, average {sum(nums) / len(nums):.1f}"
        case [name, _, *_] if name:
            return f"{name}: age or a score is not a number"
        case _:
            return "incomplete record"


def total(numbers):
    """Head/tail recursion: the classic functional-style use of *tail."""
    match numbers:
        case []:
            return 0
        case [head, *tail]:
            return head + total(tail)


def where(point):
    """The example from the Python docs, using tuples as coordinates."""
    match point:
        case (0, 0):
            return "origin"
        case (0, y):
            return f"on the Y axis at {y}"
        case (x, 0):
            return f"on the X axis at {x}"
        case (x, y) if x == y:
            return f"on the diagonal at {x}"
        case (x, y):
            return f"at ({x}, {y})"
        case _:
            return "not a point"


def showcase():
    print("=== classify: shape of a sequence ===")
    for value in [[], [7], (1, 2), ["a", "b", "a"], [1, 2, 3, 4], range(3), "hello", {1, 2}]:
        print(f"{value!r:<18} -> {classify(value)}")

    print("\n=== parse_record: fixed fields + *scores ===")
    for line in ["alice, 30, 90, 85, 100", "bob, 25, 70", "carol, 41", "dave, x, 50", "erin"]:
        print(f"{line!r:<26} -> {parse_record(line)}")

    print("\n=== total: head/tail recursion ===")
    print("total([1, 2, 3, 4]) =", total([1, 2, 3, 4]))
    print("total([])           =", total([]))

    print("\n=== where: tuples as points ===")
    for p in [(0, 0), (0, 5), (3, 0), (4, 4), (2, 7), "hi", (1, 2, 3)]:
        print(f"{p!r:<10} -> {where(p)}")


DEMO_SCRIPT = [
    "look", "take lamp", "go west", "drop sword", "up",
    "take all", "inventory", "examine key", "north",
    "use rope on door", "use key on door", "north",
    "say hello there", "dance", "", "get treasure",
]


if __name__ == "__main__":
    flags = set(sys.argv[1:])
    if "--showcase" in flags:
        showcase()
    elif "--demo" in flags:
        print("=== scripted playthrough ===")
        print(HELP, end="\n\n")
        play(DEMO_SCRIPT)
        print("\n")
        showcase()
    else:
        print("Type 'help' for commands.\n")
        play()