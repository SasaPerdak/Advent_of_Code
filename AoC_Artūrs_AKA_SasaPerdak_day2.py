main_road = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 500
road = input("Ievadi ceļu: ")

pos = 0
distance = 0
for x in road:
    where = 0
    for y in range(len(main_road)):
        pos += 1
        where += 1
        if main_road[pos] == x:
            distance += where
            break

print(distance)
print(len(main_road))

road_var = {}

for i in road:
    if i not in road_var:
        road_var[i] = []
    road_var[i].append(i)
print(road_var)

lists = []

pos = 0
distance = 0
while any(road_var.values()):
    best_x = None
    best_where = -1
    best_pos = pos
    for q in road_var:
        if len(road_var[q]) == 0:
            continue
        temp_pos = pos
        where = 0
        for y in range(len(main_road)):
            temp_pos += 1
            where += 1
            if main_road[temp_pos] == q:
                break
        if where > best_where:
            best_where = where
            best_x = q
            best_pos = temp_pos
    x = road_var[best_x].pop()
    lists.append(x)
    pos = best_pos
    distance += best_where
print(lists)
print(distance)
