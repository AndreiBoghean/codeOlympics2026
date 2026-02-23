ahmeNs = int(input())
ahmeds = []

for _ in range(ahmeNs):
    ahmeds.append([int(x) for x in input().split()])
ahmeds.sort(key = lambda x: x[1])
ahmedsDay = ahmeds[-1][1]

current_time = 0
while current_time < ahmedsDay:
    # print(f"{ahmeds=}")
    got_an_ahmed = False
    for ahmI, ahmed in enumerate(ahmeds):
        if ahmed[0] > current_time: continue # skip the ahmed if he's not here yet
        ahmed[2] -= 1 # hit the ahmed
        if ahmed[2] == 0: del ahmeds[ahmI] # delete ahmed if we killed him
        break # move on to next timestep
    current_time += 1

    if len(ahmeds) == 0:
        print(1)
        exit()

print(0)
