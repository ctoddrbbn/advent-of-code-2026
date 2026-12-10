from collections import defaultdict
import heapq

distance = 0
waypoints = "roygbvroygbv"

with open("input.txt") as f:
    input = f.read().rstrip()

    counts = defaultdict(int)

    for c in input:
        counts[c] += 1

    input = []
    order = "rvbgyo"

    for c in order:
        for _ in range(counts[c]):
            input.append(c)

    currPos = 'r'
    for c in input:
        print(currPos, c)
        i = waypoints.find(currPos)

        distance += waypoints.find(c, i + 1) - i
        print(distance)
        currPos = c

print(distance)
