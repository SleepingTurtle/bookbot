import sys
from stats import get_book_word_count, get_character_count, sort_character_count

def get_book_text(filepath:str) -> str:
    with open(filepath) as f:
        contents = f.read()
    return contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book = sys.argv[1]
    text = get_book_text(book)
    word_count = get_book_word_count(text)
    character_count = get_character_count(text)
    sorted_char = sort_character_count(character_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char in sorted_char:
        name = char["name"]
        num = char["num"]
        if name.isalpha():
            print(f"{name}: {num}")
    print("============= END ===============")

main()
