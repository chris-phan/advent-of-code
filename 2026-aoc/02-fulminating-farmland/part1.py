if __name__ == "__main__":
    f = open("input.txt", "r")

    program = f.readline()[:-1]  # drop dumb trailing \n

    current = "r"
    dist = 0
    layout = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    for next_waypoint in program:
        if layout[current] < layout[next_waypoint]:
            dist += layout[next_waypoint] - layout[current]
        else:
            dist += 6 - (layout[current] - layout[next_waypoint])

        current = next_waypoint

    print(dist)



