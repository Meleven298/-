import re

def count_words(text):
    """Подсчет количества слов в тексте.
    Слово = последовательность букв/цифр/подчеркиваний."""

    words = re.findall(r'\b\w+\b', str(text).lower())

    return len(words)

def get_words_list(text_series):
    """Получение списка всех слов из колонки текстов."""

    all_words = []

    for text in text_series:
        words = re.findall(r'\b\w+\b', str(text).lower())
        all_words.extend(words)
        
    return all_words