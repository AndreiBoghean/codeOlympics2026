import math

# Line 1: MHR,N,PACE,DISTANCE
statistics = input()
MHR, N, PACE, DISTANCE = [int(x) for x in statistics.split(",")]
sliced_measurements = [int(x) for x in input().split(",")]

if PACE == 0 and DISTANCE != 0:
    print("STOP,0.00")
    exit()

measurements = []
for meas_slice in sliced_measurements:
    measurements.extend([meas_slice]*5)

needed_minutes = PACE*DISTANCE
measurements.extend([measurements[-1]] * (needed_minutes-len(measurements)))

lactate_threshold = 0.8*MHR
time_over = 0

for i, heartrate in enumerate(measurements):
    if heartrate > lactate_threshold:
        time_over += 1
        
    if time_over >= 30:
        result = round((i+1)/PACE, 2)
        result = '{0:1.2f}'.format(result)
        print(f"STOP,{result}")
        exit()

print("FINISH")
