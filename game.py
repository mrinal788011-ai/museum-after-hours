"""Lead three clockwork exhibits back to the archive before dawn."""

ROOMS = ("Archive", "Atrium", "Gallery", "Roof")


def play():
    guide = 0
    exhibits = [1, 2, 3]
    following = [False] * 3
    names = ("Tin heron", "Glass fox", "Paper whale")
    print("Dawn in 12 turns. Ring in a room to recruit its exhibit.")
    print("Followers move one room toward you each turn. The archive keeps them.")
    for turn in range(1, 13):
        print(f"Turn {turn}/12 | Guide at {ROOMS[guide]}")
        for name, room, awake in zip(names, exhibits, following):
            state = "shelved" if room == 0 else "following" if awake else "asleep"
            print(f"  {name}: {ROOMS[room]} ({state})")
        while True:
            move = input("in / out / ring / wait / q > ").strip().lower()
            if move == "q":
                return
            if move in ("ring", "wait", "in", "out"):
                if move == "in" and guide == 0 or move == "out" and guide == 3:
                    print("End of the corridor.")
                    continue
                break
            print("Choose a listed command.")
        if move == "ring":
            for i, room in enumerate(exhibits):
                if room == guide:
                    following[i] = True
        guide += {"in": -1, "out": 1}.get(move, 0)
        for i, room in enumerate(exhibits):
            if following[i] and room:
                exhibits[i] += (guide > room) - (guide < room)
        if not any(exhibits):
            print(f"Collection safe in {turn} turns.")
            return
    print("Dawn arrived before the collection was shelved.")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("Shift ended.")
