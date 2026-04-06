import random

def roll_dice(times):
    result = {1:0, 2:0, 3:0, 4:0, 5:0, 6:0}
    for i in range(times):
        roll = random. randint(1,6)
        result [roll] += 1

        return result
    print(roll_dice(10))