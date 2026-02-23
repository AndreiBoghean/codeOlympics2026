trickN = int(input())
tricks = []
for _ in range(trickN):
    tricks.append([x for x in input().split()])
    
slopes = [int(x) for x in input().split()]

slope_diffs = []
for i in range(1, len(slopes)):
    slope_diff = abs(slopes[i] - slopes[i-1])
    safe_tricks = list(filter(lambda x: int(x[2]) <= slope_diff, tricks))
    
    if safe_tricks == []:
        print("NTP")
        continue
        
    # best_trick = sorted(safe_tricks, key = lambda x: int(x[1]))[::-1][0]
    best_trick = max(safe_tricks, key = lambda x: int(x[1]))
    print(best_trick[0])
