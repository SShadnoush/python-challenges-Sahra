input01 = "machine learning is fun"

def sort_by_alphabet (sentences):

    words = sentences.split()
    sorting_words = sorted(words)

    new_string = ' '.join(sorting_words)

    return new_string

print(sort_by_alphabet(input01))


