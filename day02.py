from aoc import AocData
                    # 'rvbgyor'
                    # 
                    # rrbbyy
SEQUENCE = "roygbv" # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                    # rvbgyr          ^               ^

data = AocData(2)


def get_distance_from_program(program):
    distance = 0

    prev = 0

    for waypoint in program:
        next_ = SEQUENCE.index(waypoint)
        if next_ <= prev:
            distance += len(SEQUENCE) - prev
            prev = 0
        
        distance += next_ - prev
        prev = next_
    
    print(distance)

get_distance_from_program(data.text(strip_whitespace=True))

original = [c for c in data.text(strip_whitespace=True)]
rearranged = ""

SEARCH_SEQUENCE = (SEQUENCE * 2)[::-1]

current_pos = "r"

while len(original) > 0:
    start = SEARCH_SEQUENCE.index(current_pos)
    for n in range(start, start+len(SEQUENCE)):
        if SEARCH_SEQUENCE[n] in original:
            rearranged += original.pop(original.index(SEARCH_SEQUENCE[n]))
            current_pos = SEARCH_SEQUENCE[n]
            break
            
get_distance_from_program(rearranged)