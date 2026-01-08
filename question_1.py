def check_sequence(words:list[str]) -> list[str]:
    if not all(type(el) == str for el in words):
        raise ValueError("Invalid data type for the elements in the list.")

    if len(words) < 3:
        raise ValueError("The list must have 3 or more words to be valid.")
    
    COMMON_LENGTH = len(words[0])
    if not all(len(word) == COMMON_LENGTH for word in words):
        raise ValueError("The words are not all equivalent in length.")
    
    new_words = words[:]

    for i in range(len(words) - 1):
        current = words[i]
        next = words[i + 1]

        if current == next:
            new_words = words[:]
            new_words[i + 1] = "*" + current + "*"
            return new_words
        
        num_of_diff = 0
        new_word = ""
        for index in range(COMMON_LENGTH):
            if current[index] != next[index]:
                new_word += "*" + next[index] + "*"
                num_of_diff += 1
            else:
                new_word += next[index]
        
        if num_of_diff > 1:
            new_words = words[:]
            new_words[i + 1] = "*" + next + "*"
            return new_words

        new_words[i + 1] = new_word
    
    return new_words