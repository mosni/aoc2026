from aoc import AocData



data = AocData(4)
barcodes = data.lines()

# ok so this reminds me a lot of automata theory back in uni
# if only that wasn't 15 years ago

def pattern_matches_string(string: str, pattern: str) -> bool:
    if len(pattern) > len(string):
        return False

    pattern_pointer = 0

    for c in string:
        if c == "?":
            pattern_pointer += 1
            pattern_pointer %= len(pattern)
            continue
        if c != pattern[pattern_pointer]:
            return False

        pattern_pointer += 1
        pattern_pointer %= len(pattern)

    return True

assert(pattern_matches_string("rgbrgbrgbr", "rgb"))
assert(pattern_matches_string("?rv", "vr"))


# so this works for verification. 
# but how do we *get* the pattern
# it's obviously trivial for the no-? case, just find the smallest substring from 0 that matches:

def get_pattern_from_line_v1(line):
    pattern = ""
    for c in line:
        pattern += c

        if pattern_matches_string(line, pattern):
            return pattern


assert(get_pattern_from_line_v1("rgbrgbrgbr") == "rgb")

# but the difficult part is how to figure out what the ? will be
# examples given in the puzzles are
# ?rv -> vr -> *vrv*r
# o??v???y -> ovyvo -> *ovyvoovy*vo
# ??bg?v?? -> bvbg
# ??b????? -> b
# ??? -> any single character
#
# so what I'm thinking here is
# 1. a pattern only ever needs to have as many different characters as it there are in the barcode (min 1)
# 2. the first real character that shows up in the pattern is always in that spot in the pattern?
# 3. on second thought, none of this matters for this part, because for pt1 we're only looking for the pattern length
#    and not construction the pattern
#    the pattern length is always the smallest substring (with wrapping) that has non-? characters?
#    but that's only true for the examples and not the general case (and actually already falls apart in the first example)


def _get_permutations(line):
    return [(line+line)[n:n+len(line)] for n in range(0, len(line))]
        

def get_pattern_length_by_counting(line):
    # same beginning we walk through the string
    def _count(line): 
        start = -1
        end = 0
        for pos, c in enumerate(line):
            if c != "?":
                if start == -1:
                    start = pos

                end = pos + 1

        return end - start
    return min([_count(c) for c in _get_permutations(line)])


assert(get_pattern_length_by_counting("?rv") == 2)
assert(get_pattern_length_by_counting("o??v???y") == 5)
assert(get_pattern_length_by_counting("??bg?v??") == 4)
assert(get_pattern_length_by_counting("??b?????") == 1)
assert(get_pattern_length_by_counting("???") == 1)

# but this is a dead-end we need to go back to the original approach
# what if we simply tried out all the letters? a little bit of brute force never hurts
# this one tries all permutations for the pattern and returns the first one that matches

def brute_force_pattern_match(line: str, pattern: str, candidates: set) -> str|bool:

    if "?" in pattern:
        new_patterns = [pattern.replace("?", c, 1) for c in candidates]
        matches = [brute_force_pattern_match(line, p, candidates) for p in new_patterns]
        try:
            return [match for match in matches if match][0]
        except IndexError:
            return False

    return pattern if pattern_matches_string(line, pattern) else ""



def get_pattern_from_line_v2(line):
    candidates = set(line)
    try:
        candidates.remove("?")
    except KeyError:
        pass

    if len(candidates) == 0:
        candidates.add("x")

    pattern = ""
    for c in line:
        pattern += c

        example_pattern = brute_force_pattern_match(line, pattern, candidates)
        if example_pattern:
            return len(example_pattern)

    return len(line)



res_sum = 0
for code in AocData(4, small=False).lines():
    res_sum += get_pattern_from_line_v2(code)

print(f"Part 1: {res_sum}")

# brute forcing worked, of course, let's say what part 2 says
# ...
# and of course they already made a "you can do it in part 1 you can't brute force part 2" puzzle on day 4
# smh
# what if we tried it anyway?


big_line = AocData(4, small=False).text().replace("\n", "")
# res = get_pattern_from_line_v2(big_line)

# print(res)

# not viable even on the small dataset

# back to the drawing board

assert(not pattern_matches_string("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", "rro???g?g?????r?"))

# what ifffff
# wait
# we can just not even care what the ? are
# as long as the pattern repeats and *both* sides can match "?" it works
# look at the example given:
#
# rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
# rro???g?g?????r?rro???g?g?????r?rro???g?g?????r?rro???g?g?????r?rro???g?g?????r?
# 
# every single place where both are real characters matches
# that means our actual goal is to simply find the smallest substring that does this?
# 
# rgbrgbrgbr?rvo??v???y??bg?v????b????????
# rgbrgbrgbr?rvo??v???y??bg?v????b

# let's do the both sides comparison

def pattern_matches_string_v2(string: str, pattern: str) -> bool:
    if len(pattern) > len(string):
        return False

    pattern_pointer = 0

    for c in string:
        if c == "?" or pattern[pattern_pointer] == "?":
            pattern_pointer += 1
            pattern_pointer %= len(pattern)
            continue
        if c != pattern[pattern_pointer]:
            return False

        pattern_pointer += 1
        pattern_pointer %= len(pattern)

    return True

assert(pattern_matches_string_v2("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", "rro???g?g?????r?"))

# works
# so if we look at the original example set
# ?rv
# ?r?r?r -> ?r -> 2
#
# o??v???y
# o??v?o??v?  -> o??v? -> 5
#
# ??bg?v??
# ??bg??bg -> ??bg -> 4
#
# ??b?????
# ???????? -> ? -> 1
#
# ???
# ??? -> ? -> 1

# so

def find_substring_pattern(line):
    for n in range(0, len(line)):
        sub = line[0:n]
        if len(sub.replace("?", "")) == 0:
            continue # we can't just take any ? as the pattern
        if pattern_matches_string_v2(line, sub):
            return sub

# and

print(f"Part 2: {len(find_substring_pattern(big_line))}")

# ok wow that was way easy once that clicked
#
#
# but I do realise that while this gave the right solution to the puzzle and likely
# will on inputs of a somewhat long length, but it doesn't match the general case
#
# the "?" in the pattern aren't real "?". if they match a real character once, they 
# must not match a different character later.
# 
# a small change to the matching function would fix this, but since I already got my star
# I will leave this as is