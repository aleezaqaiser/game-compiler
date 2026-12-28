# Generator: turns the parsed level into a JSON file and a playable game.
import inspect
import json

from game import play


def build_level(parsed):
    """Arrange the parser's output in the shape the game expects."""
    rooms = {}
    for room in parsed["rooms"]:
        exits = {}
        for ex in room["exits"]:
            exits[ex["direction"]] = {"to": ex["to"], "key": ex["key"]}
        rooms[room["name"]] = {
            "description": room["description"],
            "items": room["items"],
            "exits": exits,
        }
    return {"start": parsed["start"], "goal": parsed["goal"], "rooms": rooms}


def generate(parsed, json_file="level.json", game_file="my_game.py"):
    level = build_level(parsed)

    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(level, f, indent=4)

    # The new game file = the level data + the play() function from game.py
    with open(game_file, "w", encoding="utf-8") as f:
        f.write(f"LEVEL = {level!r}\n\n\n")
        f.write(inspect.getsource(play))
        f.write('\n\nif __name__ == "__main__":\n    play(LEVEL)\n')


# Hand-made sample, used until the parser is ready.
SAMPLE = {
    "start": "Cave",
    "goal": "treasure",
    "rooms": [
        {"name": "Cave", "description": "A dark, damp cave.", "items": ["torch"],
         "exits": [{"direction": "north", "to": "Hall", "key": None},
                   {"direction": "east", "to": "Vault", "key": "golden_key"}]},
        {"name": "Hall", "description": "A long stone hall.", "items": ["golden_key"],
         "exits": [{"direction": "south", "to": "Cave", "key": None}]},
        {"name": "Vault", "description": "A small shining vault.", "items": ["treasure"],
         "exits": [{"direction": "west", "to": "Cave", "key": None}]},
    ],
}


if __name__ == "__main__":
    generate(SAMPLE)
    print("Created level.json and my_game.py")
