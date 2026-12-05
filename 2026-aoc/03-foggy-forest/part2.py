if __name__ == "__main__":
    f = open("input.txt", "r")

    grid = []
    for line in f:
        grid.append(line)

    trees = []
    for r in range(len(grid)):
        for c in range (len(grid[r])):
            if grid[r][c] == "#":
                trees.append((r, c))

    squares = set()

    point_to_distances = {}
    for i in range(len(trees)):
        point_to_distances[trees[i]] = {}
        for j in range(len(trees)):
            if i == j:
                continue

            dist = (trees[j][0] - trees[i][0]) ** 2 + abs(trees[j][1] - trees[i][1]) ** 2
            if dist not in point_to_distances[trees[i]]:
                point_to_distances[trees[i]][dist] = []
            point_to_distances[trees[i]][dist].append(trees[j])

    for tree in point_to_distances.keys():
        for dist in point_to_distances[tree].keys():
            dist_arr = point_to_distances[tree][dist]
            if len(dist_arr) <= 1:
                continue

            for i in range(len(dist_arr)):
                for j in range(len(dist_arr)):
                    tree_i = dist_arr[i]
                    tree_j = dist_arr[j]
                    hypot = (tree_i[0] - tree_j[0]) ** 2 + (tree_i[1] - tree_j[1]) ** 2
                    leg = dist

                    if hypot == 2 * leg and hypot in point_to_distances[tree]:
                        for tree_k in point_to_distances[tree][hypot]:
                            dist_i_to_k = (tree_i[0] - tree_k[0]) ** 2 + (tree_i[1] - tree_k[1]) ** 2
                            dist_j_to_k = (tree_j[0] - tree_k[0]) ** 2 + (tree_j[1] - tree_k[1]) ** 2
                            if dist_i_to_k == dist_j_to_k == leg:
                                uid = tuple(sorted([tree, tree_i, tree_j, tree_k]))
                                squares.add(uid)

    print(len(squares))

