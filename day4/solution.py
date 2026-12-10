
numInstructions = 0
with open("input.txt") as f:
    barcode = f.read().replace('\n', '')

    defaults = [c for c in barcode]

    for i in range(1, len(barcode) + 1):
        current = defaults[:i]

        valid = True
        for j in range(len(barcode)):
            idx = j % i
            if current[idx] != barcode[j] and barcode[j] != '?':
                # print(idx, current[idx], j, barcode[j])
                if current[idx] == '?':
                    current[idx] = barcode[j]
                else:
                    valid = False
                    break
        # print(current, barcode)
        if valid:
            print(barcode, i)
            numInstructions += i
            break

print(numInstructions)
