from collections import defaultdict

graph = defaultdict(list)
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        a, bs = line.split('-')
        bs = bs.split(',')

        for b in bs:
            graph[a].append(b)
            graph[b].append(a)


corner = -1

for node, neighbours in graph.items():
    if len(neighbours) == 2:
        corner = node

visited = set()
visited.add(corner)
row = [corner, graph[corner][0]]
stack = [graph[corner][0]]

while stack:
    c = stack.pop()

    for n in graph[c]:
        if n in visited or len(graph[n]) > 3:
            continue

        if len(graph[n]) == 3:
            stack.append(n)

        visited.add(n)
        row.append(n)

column = [corner, graph[corner][1]]
stack = [graph[corner][1]]

while stack:
    c = stack.pop()

    for n in graph[c]:
        if n in visited or len(graph[n]) > 3:
            continue

        if len(graph[n]) == 3:
            stack.append(n)

        visited.add(n)
        column.append(n)

prev = None
current = row[len(row) // 2]
for edge in graph[current]:
    if len(graph[edge]) == 4:
        prev = current
        current = edge
        break

visited = set()
visited.add(prev)
for _ in range(0, len(column) // 2 - 2):
    visited.add(current)
    for edge in graph[current]:
        flag = True
        for node in graph[edge]:
            if (node in graph[prev] and node not in visited) or edge in visited:
                flag = False
                break
        if flag:
            prev = current
            current = edge
            break

print(current)