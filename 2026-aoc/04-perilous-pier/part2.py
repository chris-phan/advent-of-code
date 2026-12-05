def solve(barcode):
    prefix = barcode[0]

    for split_len in range(1, len(barcode)):
        done = True
        prefix = barcode[:split_len]

        splits = []
        i = 0
        while i < len(barcode):
            splits.append(barcode[i : i + split_len])
            i += split_len

        for idx in range(len(prefix)):
            chars_in_pos = []
            for split in splits:
                if idx < len(split) and split[idx] != "?":
                    chars_in_pos.append(split[idx])
            if len(set(chars_in_pos)) >= 2:
                done = False
                break

        if done:
            return len(prefix)

    return len(barcode)


if __name__ == "__main__":
    f = open("input.txt", "r")

    barcode = ""
    for line in f:
        barcode += line[:-1]  # ignore \n

    print(solve(barcode))
        
