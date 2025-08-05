import sys
from stats import num_words_func
from stats import char_count_func
from stats import sorted_dict
from stats import sort_on

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    book = sys.argv[1]
    text = get_book_text(book)
    num_words = num_words_func(text)
    char_count = char_count_func(text)
    sorted_list = sorted_dict(char_count)
    print(f"============ BOOKBOT ============\nAnalyzing book found at {book}...\n----------- Word Count ----------")
    #Found 75767 total words
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    # characters
    for item in sorted_list:
        print(f'{item["char"]}: {item["num"]}')
    print("============= END ===============")
    return

main()
