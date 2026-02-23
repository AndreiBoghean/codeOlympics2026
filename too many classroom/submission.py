exec("inp = " + input())
rooms, weeks = inp

# odds preserve themselves
# and spawn two evens
# 
# evens preserve themselves, and (maybe) spawn one odd.
# 
# zero_rooms = 0
# even_rooms = 0
# odd_rooms = 0
# 
# for room in rooms:
#     if room == 0:
#         zero_rooms += 1
#     elif room % 2 == 0:
#         even_rooms += 1
#     elif room % 2 == 1:
#         odd_rooms += 1

for _ in range(weeks):
    # additional_evens = 0
    # additional_odds = 0
    # 
    # additional_odds = zero_rooms
    # zero_rooms = 0
    # 
    # additional_evens += even_rooms
    # additional_odds += even_rooms
    # 
    # continue
    
    current_end = len(rooms)
    for i in range(current_end):
        room = rooms.pop(0)
        if room == 0:
            rooms.append(1)
        elif room % 2 == 0:
            rooms.extend([room // 2, room * 2024])
        elif room % 2 == 1:
            rooms.extend([room * 2, room * 2 + 1, room * 2 + 2])
    
print(len(rooms))
