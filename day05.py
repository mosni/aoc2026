from aoc import AocData


# so after I got burned by exhaustive-searching a solution on the last puzzle
# this one makes that the obvious solution again?
#
# I guess since it's a search of at most depth 3 it's not as bad
# let's just do it, search the tree, make sure to not count duplicates, print result
#
#
# first we need the calculator itself though
# I'll do it as a class so it can just keep its own state and only takes the numbers

class FancyMicrowave:

    def _op_append(self, button: str):
        if self.num == 0:
            self.num = int(button[1:-1])
        else:
            self.num = int(str(self.num) + button[1:-1])

    def _op_mult(self, button: str):
        self.num *= int(button[2:-1])

    def _op_div(self, button: str):
        self.num //= int(button[2:-1])

    def _op_replace(self, button: str):
        # am assuming that both sides of the replace are single digit
        # true for example and my own input
        self.num = int(str(self.num).replace(button[1], button[-2]))

    def _op_oct(self):
        self.num = int("{0:o}".format(self.num))

    def _op_bksp(self):
        try:
            self.num = int(str(self.num)[0:-1])
        except ValueError:
            self.num = 0 # last digit erased

    def press(self, buttons: str):
        buttons = buttons.split(" ")
        for button in buttons:
            old_num = self.num # part 2 addition, keep to 4 digits  
            
            if button == "[bksp]":
                self._op_bksp()
            elif button == "[oct]":
                self._op_oct()
            elif button[1] == "/":
                self._op_div(button)
            elif button[1] == "*":
                self._op_mult(button)
            elif button[2:4] == "->":
                self._op_replace(button)
            else:
                self._op_append(button)
        
            if len(str(self.num)) >= 5:
                self.num = old_num # part 2 addition, keep to 4 digits 
        
        return self.num

    def __init__(self):
        self.num = 0
        
    # part 2 addition because being object oriented was dumb
    @classmethod
    def calculate(cls, num: int, button: str):
        fm = cls()
        fm.num = num
        return fm.press(button)
        

# ok that's all
# let's test it
fm = FancyMicrowave()
fm.press("[8] [/8] [bksp] [1] [0] [1] [1->8] [/8] [*8] [bksp] [bksp] [oct]")
assert(fm.num == 10)

# works
# now to walk the tree
# recursively, as is tradition

BUTTONS = AocData(5).text(strip_whitespace=True).split(" ")

def walk_tree(sequence: list[str] = None, results: set = None):
    if results is None:
        results = set()
        
    if not sequence:
        sequence = []
        
    if len(sequence) == 3:
        fm = FancyMicrowave()
        fm.press(" ".join(sequence))
        results.add(fm.num)
        return
    
    for button in BUTTONS:
        walk_tree(sequence + [button], results)
    
    return results

possibles = walk_tree()
print(f"Part 1: {sum(possibles)}")
    
    
# ok that was really straightforward and feels like the least complicated puzzle so far
# let's see how part 2 will make me regret things
#
#
# ok a new constraint and a new stop condition
# hmm, I think in this case we need to be a little bit smarter about keeping state though
# because once we have seen a number and pressed every button, we never need to press any more buttons
# on that number again, regardless of how we got there
#
# so it's probably smart to carry the set on every step and skip seen numbers
# which means the calculator keeping its own state is less useful.
#
# one quick run of the modified button function keeping to 4
fm.num = 0
assert(fm.press("[1] [1] [1] [1] [1] [1] [1]") == 1111)
# works

# so..having the calculator keep its own state is kind of bad for this part where we care about the state
# I made a classmethod instead
assert(FancyMicrowave.calculate(1, "[9]") == 19)

# BUTTONS = ["[1]", "[2]"]

def walk_tree_part2(num: int = 0, results: set = None):
    if results is None:
        results = set()
        
    if num in results:
        return
    
    results.add(num)
    
    for button in BUTTONS:
        next_num = FancyMicrowave.calculate(num, button)
        walk_tree_part2(next_num, results)
    
    return results

#possibles = walk_tree_part2()
#print(possibles)

# maximum recursion depth exceeded, rip
# one quick try of doing this non-recursively

def walk_tree_with_queue():
    seen = set()
    queue = set([0])
        
    while queue:
        next_num = queue.pop()
        seen.add(next_num)
        for button in BUTTONS:
            result = FancyMicrowave.calculate(next_num, button)
            
            if result not in seen:
                queue.add(result)

    return seen

possibles = walk_tree_with_queue()
print(f"Part 2: {sum(possibles)}")

# that worked, wasn't even slow
# rip recursion depth :(
#
# also is it wrong for me to call an unordered set a queue?
# 
# overall this seemed easier than the previous two puzzles, but maybe I am just more used to this type of problem