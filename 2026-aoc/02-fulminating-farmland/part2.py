def dist_to_next_waypoint(current, next_waypoint):
    layout = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    if layout[current] < layout[next_waypoint]:
        return layout[next_waypoint] - layout[current]

    return 6 - (layout[current] - layout[next_waypoint])

if __name__ == "__main__":
    f = open("input.txt", "r")

    program = f.readline()[:-1]  # drop dumb trailing \n

    freq = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0,
    }

    for waypoint in program:
        freq[waypoint] += 1

    order = "oygbvr"
    current = "r"
    dist = 0

    for i in range(len(order) - 1, -1, -1):
        waypoint_freq = freq[order[i]]
        if waypoint_freq == 0:
            continue

        dist += dist_to_next_waypoint(current, order[i])
        current = order[i]

        waypoint_freq -= 1
        if waypoint_freq == 0:
            continue

        dist += 6 * waypoint_freq

    print(dist)

