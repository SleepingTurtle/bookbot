def get_book_word_count(content: str) -> int:
    words = content.split()
    word_count = len(words)
    return word_count

def get_character_count(content: str) -> dict:
    words = content
    occurance = {} 
    for word in words:
        for char in word:
            char = char.lower()
            if char in occurance:
                occurance[char] += 1
            else:
                occurance[char] = 1
    return occurance

def sort_on(items):
    return items["num"]

def sort_character_count(characters: dict) -> list:
    dict_list = []
    for i in characters:
        named_dict = {"name": i, "num": characters[i]}
        dict_list.append(named_dict)
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list
        

