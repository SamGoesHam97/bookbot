def count_words(book_text):
    words = book_text.split()
    return len(words)


def text_from_book(repeated_characters):
    characters = {}
    lower_case_characters = repeated_characters.lower()

    for character in lower_case_characters:
        if character in characters:
            characters[character] += 1
        else:
            characters[character] = 1

    return characters


def sort_on(d):
    return d["num"]


def sorted_dictionaries(chars):
    sorted_list = []
    for char in chars:
        sorted_list.append({"char": char, "num": chars[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list