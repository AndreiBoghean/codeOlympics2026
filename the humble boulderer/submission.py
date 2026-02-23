allHolds = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

inp = input()
height, width, dynLim = [int(x) for x in inp.split()][:3]

grid = []
for row_i in range(height):
    grid.append(input())

def climb(hold, x, y, K, dynLim, visited):
    visited = visited + [(x,y)]
    if (y == 0 and grid[y][x] == hold):
        return True
    
    found_directions = {}
    for easyDist in list(range(1, K+1 + (1 if dynLim > 0 else 0))):
        for WE, nx in [(-1, x-easyDist), (0, x), (1, x+easyDist)]:
            for NS, ny in [(-1, y-easyDist), (0, y), (1, y+easyDist)]:
                if nx < 0 or ny < 0 or nx >= width or ny >= height: continue
                if (WE, NS) in found_directions: continue
                    
                Nhold = grid[ny][nx]
                if Nhold != hold: continue
                if (nx, ny) in visited: continue
                    
                if climb(hold, nx, ny, K, dynLim - (1 if easyDist == K+1 else 0), visited):
                    found_directions[(WE, NS)] = True
                    
    if found_directions != {}:
        return True
    return False


achievable_holds = []
for K in range(1, height+1):
    done = False
    
    for horiz, hold in enumerate(grid[-1]):
        if hold not in allHolds: continue
        visited = []
        if climb(hold, horiz, height-1, K, dynLim, visited):
            achievable_holds.append((hold, K))
            
            done = True
            break
            
    if done: break    

if achievable_holds == []:
    print("-1")
else:
    best_hold = achievable_holds[0]
    for achiPair in achievable_holds:
        if (achiPair[1] < best_hold[1]) or \
           (achiPair[1] == best_hold[1] and allHolds.index(achiPair[0]) < allHolds.index(best_hold[0])):
            best_hold = achiPair
            
    print(best_hold[1]-1, best_hold[0])
