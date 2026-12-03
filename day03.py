
from aoc import AocData


data = AocData(3, small=False)

GRID = data.matrix(split_at="", cast=lambda el: el == "#")

def badly_transform_coordinates(x: int, y: int, max: int, apply_rotation: int):
    # (concept discarded)
    # it's probably much more efficient but I found the second approach to be easier to understand

    r = apply_rotation
    
    c0 = (x + r, y) # square origin
    x = x + r 
    y = y
    c1 = (x + max - r, y + r) # top right
    c2 = (x - r, y + max - r) # bottom left
    c3 = (x + max - r*2, y + max) # bottom right

    return [c0, c1, c2, c3]

def find_square_by_chess_horsey(start_x: int, start_y: int, radius: int):
    # .#...
    # ....#
    # .....
    # #....
    # ...#.
    # 
    # we can kind of imagine this as a chess knight moving across the board
    # do one move, turn right, do one move, turn right, until the whole square is checked
    # 
    # at radius 4:
    # first hop:  3,  1
    #   2nd hop: -1,  3 
    #   3rd hop: -3, -1
    #   4th hop:  1, -3  
    # 
    # of course it's not always 2 forward one right in this puzzle, but can be any "angle", like
    # 
    # ..#..
    # .....
    # #...#
    # .....
    # ..#..
    # 
    # 1st:  2,  2
    # 2nd: -2,  2
    # 3rd: -2, -2 
    # 4th:  2, -2
    #
    # ...so therefore:

    result = 0

    for hop_n in range(0, radius):
        x = start_x
        y = start_y

        hops = [
            (radius - hop_n, hop_n),
            (hop_n*-1, radius - hop_n),
            ((radius - hop_n)*-1, hop_n * -1),
            (hop_n, (radius-hop_n)*-1)
        ]

        for hop in hops:
            x += hop[0]
            y += hop[1]
            try:
                if not GRID[y][x] or y < 0 or x < 0:
                    break
            except IndexError:
                break
        else:
            result += 1

    return result

def find_squares(x: int, y: int, apply_rotation: int = 0):

    result = 0
    
    if x < y:
        max = len(GRID) - y
    else:
        max = len(GRID[0]) - x

    for n in range(1, max):
        try:
            transformed = badly_transform_coordinates(x, y, n, apply_rotation=apply_rotation)
            if any([c[0] < 0 or c[1] < 0 for c in transformed]):
                continue
            if all([GRID[c[1]][c[0]] for c in transformed]):
                result += 1
        except:
            pass

    return result



all_squares = 0

for y in range(0, len(GRID)):
    for x in range(0, len(GRID[y])):
        all_squares += find_squares(x, y)

print(f"Unrotated Squares: {all_squares}")


rotated_squares = 0


for y in range(0, len(GRID)):
    for x in range(0, len(GRID[y])):
        for radius in range(1, len(GRID)):
            rotated_squares += find_square_by_chess_horsey(x, y, radius)

print(f"Rotated Squares: {rotated_squares}")
