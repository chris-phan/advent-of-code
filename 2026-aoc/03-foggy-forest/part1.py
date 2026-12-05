if __name__ == "__main__":
    f = open("input.txt", "r")

    trees = []
    trees_set = set()

    for r, line in enumerate(f):
        trees.append([])
        for c, char in enumerate(line):
            if char == "#":
                trees[r].append((r, c))
                trees_set.add((r, c))

                
    num_squares = 0
    for r in range(len(trees)):
        for c in range(len(trees[r])):
            for i in range(c + 1, len(trees[r])):
                top_left_coords = trees[r][c]
                top_right_coords = trees[r][i]
                side_length = top_right_coords[1] - top_left_coords[1]

                bot_left_coords = (top_left_coords[0] + side_length, top_left_coords[1])
                bot_right_coords = (top_left_coords[0] + side_length, top_left_coords[1] + side_length)

                if bot_left_coords in trees_set and bot_right_coords in trees_set:
                    print(top_left_coords, top_right_coords, bot_left_coords, bot_right_coords)
                    num_squares += 1

    print(num_squares)
                

    


