import json

grid_str = ""
while "]]" not in grid_str:
    grid_str += input()
    
grid = eval(grid_str) # 2D grid
width, height = len(grid[0]), len(grid)
def oob(ecks, wai):
    return ecks < 0 or wai < 0 or ecks >= width or wai >= height

allowed_chars = ",ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
words = "".join([c for c in input() if c in allowed_chars]).split(",")

# print(f"{grid=}")
# print(f"{words=}")

all_letters = set()
for word in words:
    for c in word:
        all_letters.add(c)

possible_word_positions = []
for y in range(height):
    for x in range(width):
        # if grid[y][x] == 0: continue # a black square
        
        valid_directions = []
        for neigX in range(x-1, x+1+1):
            for neigY in range(y-1, y+1+1):
                # actually dont skip, so we allow words bordering the edge.
                # if oob(neigX, neigY): continue # skip out of bounds
                if neigX != x and neigY != y: continue # we want north/east/south/west directions only (no diagonals)
                if oob(neigX, neigY) or grid[neigY][neigX] == 0:
                    valid_directions.append((x-neigX, y-neigY)) # we indicate it's valid to go from the blocked neighbour *towards* us.
        
        for dX, dY in valid_directions:
            effX, effY = x, y
            possible_word_position = []
            
            # our valid_directions generations confirmed we're backed up with a black cell.
            # we now add all white cells until a dead end
            while not oob(effX, effY) and grid[effY][effX] == 1: # while white cell and not out of bounds
                possible_word_position.append((effX, effY))
                effX += dX
                effY += dY
                
            possible_word_position.sort(key = lambda coord: coord[0] + height*coord[1])
            if len(possible_word_position) >= 2 and possible_word_position not in possible_word_positions:
                possible_word_positions.append(possible_word_position)
                
# print(f"{possible_word_positions=}")

#################### VALIDATED ABOVE CODE IS 0.03s IN EXECUTION... NOT A PERFORMANCE CONCERN




word_domains = {} # mapping from word slots to possible words
for possible_word_position in possible_word_positions: # each item in possible word positions is a list. each list contains every tuple (x,y) for every letter in the slot.
    word_position_anchor = possible_word_position[0]
    possible_words = []
    for word in words:
        if len(word) == len(possible_word_position):
            word_domains[word_position_anchor] = word_domains.get(len(word), []) + [word]
# print(f"{word_domains=}")

# 2D grid
def build_letter_domains(word_domains):
    # return = [[set(list(all_letters)) if grid[y][x] == 1 else set(list('#')) for x in range(len(grid[0]))] for y in range(len(grid))]
    blank = [[set() if grid[y][x] == 1 else set(list('#')) for x in range(len(grid[0]))] for y in range(len(grid))]
    for word_position_anchor, possible_words in word_domains.items():
        # print(f"{word_position_anchor=}")
        word_position = list(filter(lambda x: x[0] == word_position_anchor, possible_word_positions))[0]
        for possible_word in possible_words:
            for i, character_anchor in enumerate(word_position):
                blank[character_anchor[1]][character_anchor[0]].add(possible_word[i])
    return blank

def letter_domains_are_concrete(letter_domains):
    for row in letter_domains:
        for domain in row:
            if len(domain) > 1:
                return False
    return True
    
letter_domains = build_letter_domains(word_domains)
# print(f"{letter_domains=}")

prunable_wordDomains = list(word_domains.items())

if False:
    word_position_anchor, possible_words = prunable_wordDomains.pop()
    word_position = list(filter(lambda x: x[0] == word_position_anchor, possible_word_positions))[0]

    for possible_word in possible_words:
        for i, character_anchor in enumerate(word_position):
            if possible_word[i] not in letter_domains[character_anchor[1]][character_anchor[0]]:
                # remove the word from this domain
                removable_index = word_domains[word_position_anchor].index(possible_word)
                del word_domains[word_position_anchor][removable_index]

                for secondary_word_anchor, secondary_word_positions in word_domains.items():
                    if character_anchor in secondary_word_positions:
                        prunable_wordDomains.append( (secondary_word_anchor, secondary_word_positions) )

    letter_domains = build_letter_domains(word_domains)

while not letter_domains_are_concrete(letter_domains) and len(prunable_wordDomains) > 0:
    word_position_anchor, possible_words = prunable_wordDomains.pop()
    word_position = list(filter(lambda x: x[0] == word_position_anchor, possible_word_positions))[0]
    
    for possible_word in possible_words:
        for i, character_anchor in enumerate(word_position):
            if possible_word[i] not in letter_domains[character_anchor[1]][character_anchor[0]]:
                # remove the word from this domain
                removable_index = word_domains[word_position_anchor].index(possible_word)
                del word_domains[word_position_anchor][removable_index]
                
                for secondary_word_anchor, secondary_word_positions in word_domains.items():
                    if character_anchor in secondary_word_positions:
                        prunable_wordDomains.append( (secondary_word_anchor, secondary_word_positions) )
                    
                    
    letter_domains = build_letter_domains(word_domains)
        

# RESOLVE FIELD
print("[")
oup = []
for y in range(height):
    row = [letter_domains[y][x].pop() for x in range(width)]
    print(" ", row, end=",\n")
print("]")
