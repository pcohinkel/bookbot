def num_words_func(text):
    text_list = text.split()
    return len(text_list)

def char_count_func(text):
    chars = list(text)
    char_dict = {}
    for char in chars:
        lower_char = char.lower()
        if lower_char in char_dict:
            char_dict[lower_char] += 1
        else:
            char_dict[lower_char] = 1
    return char_dict

def sort_on(items):
    return items["num"]

def sorted_dict(in_dict):
    d_list = []
    for key, value in in_dict.items():
        if not key.isalpha():
            continue
        d_list.append({"char": key, "num": value})
    d_list.sort(reverse=True, key=sort_on)
    return d_list    
