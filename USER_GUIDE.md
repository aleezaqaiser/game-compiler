# User Guide: Writing a Level

A level is a text file with one or more rooms, then a start room and a goal.

## A room

    room "Cave" {
      description "A dark cave.";
      item golden_key;
      exit north -> "Hall";
    }

- The description comes first and is required.
- `item` places an item in the room.
- `exit` takes a direction (north, south, east or west) and a room name.

## A locked door

    exit east -> "Vault" locked by golden_key;

The player needs `golden_key` to go through.

## Start and goal

    start "Cave";
    goal: have treasure;

## Rules

- End each line inside a room, and the start and goal lines, with `;`.
- Room names and descriptions go in double quotes on one line.
- Item names use letters, digits and `_`, with no spaces, and do not start with a digit.
- `#` starts a comment.
- Keys are never used up.

## Playing

Commands: `go north`, `take golden_key`, `inventory`, `quit`. You win by taking the goal item.

## Errors and warnings

**Errors** must be fixed before a game is made: a room defined twice, a missing room or key, a room that cannot be reached, a goal that cannot be collected, or a mistake in the writing.

**Warnings** still allow a game: a room with no way back to the start, or an item that is never used.
