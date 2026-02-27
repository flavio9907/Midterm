def longest_un_word(filename):
    longest = ""                      # store longest word found
    special_chars = ".,'?!\n"

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.lower()        # ignore case

            # remove punctuation
            for c in special_chars:
                line = line.replace(c, "")

            words = line.split(" ")

            for word in words:
                if word.startswith("un"):      # starts with "un"
                    if len(word) > len(longest):
                        longest = word

    return longest
