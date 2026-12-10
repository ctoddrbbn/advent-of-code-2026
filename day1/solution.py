from collections import defaultdict
import heapq

counts = defaultdict(int)
maxHeap = []

with open("input.txt") as f:
    for idx in f:
        counts[int(idx)] += 1

for key, value in counts.items():
    heapq.heappush(maxHeap, (value, key))
print(maxHeap)
print(heapq.heappop(maxHeap)[1] * heapq.heappop(maxHeap)[1] * heapq.heappop(maxHeap)[1])
