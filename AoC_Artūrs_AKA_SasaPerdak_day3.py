print("Ievadi meža karti, beigās tukša rinda:")
forest = []
while True:
    forest_line = input()
    if not forest_line:
        break
    forest.append(forest_line)

squares = 0
kur = 0
pos_var = {}
for x in forest:
    temp_pos = 0
    for y in x:
        if y == "#":
            if temp_pos not in pos_var:
                pos_var[temp_pos] = []
            pos_var[temp_pos].append(kur)
        temp_pos += 1
    kur += 1

for r in range(kur):
    cols_in_row = [c for c, rows_list in pos_var.items() if r in rows_list]
    for i in range(len(cols_in_row)):
        for j in range(i + 1, len(cols_in_row)):
            c1 = cols_in_row[i]
            c2 = cols_in_row[j]
            d = c2 - c1
            if (r + d) in pos_var.get(c1, []) and (r + d) in pos_var.get(c2, []):
                squares += 1
print("squares:", squares)

print("Ievadi meža karti, beigās tukša rinda:")
forest = []
while True:
    forest_line = input()
    if not forest_line:
        break
    forest.append(forest_line)

squares = 0
kur = 0
pos_var = {}
for x in forest:
    temp_pos = 0
    for y in x:
        if y == "#":
            if temp_pos not in pos_var:
                pos_var[temp_pos] = []
            pos_var[temp_pos].append(kur)
        temp_pos += 1
    kur += 1

trees = []
for c, rows_list in pos_var.items():
    for r in rows_list:
        trees.append((r, c))

trees_set = set(trees)
total_rotations = 0
for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(len(trees)):
        if i == j:
            continue
        r2, c2 = trees[j]
        dr = r2 - r1
        dc = c2 - c1
        if (r1 - dc, c1 + dr) in trees_set and (r2 - dc, c2 + dr) in trees_set:
            total_rotations += 1
        if (r1 + dc, c1 - dr) in trees_set and (r2 + dc, c2 - dr) in trees_set:
            total_rotations += 1

squares = total_rotations // 4
print("squares:", squares)