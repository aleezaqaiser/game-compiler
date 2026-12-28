# A text adventure that runs from a dictionary of rooms.

# Hand-made level for now. Later your generator will fill this in.
LEVEL = {
    "start": "Cave",
    "goal": "treasure",
    "rooms": {
        "Cave": {
            "description": "A dark, damp cave.",
            "items": ["torch"],
            "exits": {
                "north": {"to": "Hall", "key": None},
                "east": {"to": "Vault", "key": "golden_key"},
            },
        },
        "Hall": {
            "description": "A long stone hall.",
            "items": ["golden_key"],
            "exits": {"south": {"to": "Cave", "key": None}},
        },
        "Vault": {
            "description": "A small shining vault.",
            "items": ["treasure"],
            "exits": {"west": {"to": "Cave", "key": None}},
        },
    },
}


def play(level):
    rooms = level["rooms"]
    current = level["start"]
    inventory = []
    show = True
    print("Commands: go <direction>, take <item>, inventory, quit")

    while True:
        room = rooms[current]
        if show:
            print(f"\n== {current} ==")
            print(room["description"])
            if room["items"]:
                print("You see:", ", ".join(room["items"]))
            print("Exits:", ", ".join(room["exits"]))
            show = False

        words = input("> ").split()
        if not words:
            continue
        command = words[0].lower()

        if command == "quit":
            print("Goodbye.")
            break
        elif command == "inventory":
            print("You have:", ", ".join(inventory) or "nothing")
        elif command == "take" and len(words) == 2:
            item = words[1]
            if item in room["items"]:
                room["items"].remove(item)
                inventory.append(item)
                print("Taken:", item)
                if item == level["goal"]:
                    print("You win!")
                    break
            else:
                print("That is not here.")
        elif command == "go" and len(words) == 2:
            way = room["exits"].get(words[1].lower())
            if way is None:
                print("You can't go that way.")
            elif way["key"] and way["key"] not in inventory:
                print("It is locked. You need:", way["key"])
            else:
                current = way["to"]
                show = True
        else:
            print("I don't understand that.")


if __name__ == "__main__":
    play(LEVEL)
