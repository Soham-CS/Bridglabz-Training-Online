
tags = [3, 1, 3, 2, 1, 3, 4]

visited = [False] * len(tags)

for i in range(len(tags)):

    if visited[i]:
        continue

    count = 1
    visited[i] = True

    for j in range(i + 1, len(tags)):
        if tags[i] == tags[j]:
            count += 1
            visited[j] = True

    print(f"{tags[i]} -> {count} player(s)")
