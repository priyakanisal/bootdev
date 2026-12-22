def count_word(file_contents: str) -> int:
    words = file_contents.split()
    return len(words)


def count_char(file_contents: str) -> dict[str, int]:
    lower_content = file_contents.lower()
    char_count: dict[str, int] = {}
    for char in lower_content:
        if char.isalpha():
            if char not in char_count:
                char_count[char] = 1
            else:
                count = char_count[char]
                count = count + 1
                char_count[char] = count
    return char_count


def sort_on(chars_count_tuple: tuple[str, int]) -> int:
    return chars_count_tuple[1]


def chars_dict_to_sorted_list(char_count: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list: list[tuple[str, int]] = []
    for char, count in char_count.items():
        sorted_tuple = (char, count)
        sorted_list.append(sorted_tuple)
    return sorted_list
