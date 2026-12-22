from stats import chars_dict_to_sorted_list, count_word, sort_on, count_char
import sys


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    book_text = get_book_text(file_path)
    word_count = count_word(book_text)
    char_counts = count_char(book_text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    unsorted_list = chars_dict_to_sorted_list(char_counts)
    sorted_list = sorted(unsorted_list, reverse=True, key=sort_on)
    for item in sorted_list:
        print(f"{item[0]}: {item[1]}")
    print("============= END ===============")


main()
