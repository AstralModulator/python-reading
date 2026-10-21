def h(cmd):
    match cmd:
        case ["go", direction]:
            print("Going", direction)
        # your case for ["drop", item] goes here
        case ['drop', item] if item != 'sword':
            print("Dropped", item)

        case ["drop", item]:
            print("Can't drop that")
        case _:
            print("Unknown")

h(["drop", "shield"])
h(["drop", "sword"])
h(["drop"])
h(["drop", "shield", "potion"])