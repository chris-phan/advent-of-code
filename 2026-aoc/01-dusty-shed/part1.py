if __name__ == "__main__":
    f = open("input.txt", "r")

    freq = {}
    for num_str in f:
        num = int(num_str)
        if num not in freq:
            freq[num] = 0
        freq[num] += 1
    
    nums_and_freqs = [(v, k) for k, v in freq.items()]

    nums_and_freqs.sort()

    print(nums_and_freqs[-1][1] * nums_and_freqs[-2][1] * nums_and_freqs[-3][1])
    
