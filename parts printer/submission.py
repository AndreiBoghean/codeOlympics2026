n = int(input())
templates = []
for i in range(n): templates.append(input())
target = input()

letters_needed = {c:target.count(c) for c in set(target)}
letters_obtained = {}

def need_for_satisf():
    work_budget = [c for c in letters_obtained]
    needed_letters = [c for c in letters_needed]
    # print(f"{needed_letters=}")
    
    missing_letters = {}
    for c in letters_needed:
        if letters_obtained.get(c, 0) >= letters_needed.get(c, 0): continue
        missing_letters[c] = letters_needed.get(c, 0) - letters_obtained.get(c, 0)
    return missing_letters
    
    missing_letters = []
    while len(needed_letters) > 0:
        needed_letter = needed_letters.pop()
        if needed_letter in work_budget:
            del work_budget[work_budget.index(needed_letter)]
        else:
            missing_letters.append(needed_letter)
    return missing_letters

remaining = need_for_satisf()
# print(f"{remaining=}")
templates_printed = 0
while remaining != {}:
    best_word = templates[0]
    best_score = 0
    
    for word in templates:
        word_temp = list(word)
        score = 0
        
        for missing_c in remaining:
            while missing_c in word_temp:
                score += 1
                del word_temp[word_temp.index(missing_c)]
                
        if score > best_score:
            best_word = word
            best_score = score
            
    for c in best_word: letters_obtained[c] = letters_obtained.get(c, 0) + 1
    templates_printed += 1
    remaining = need_for_satisf()
    
print(templates_printed)
