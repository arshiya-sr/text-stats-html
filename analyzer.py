import reader as r
import collections


def word_counter(path: str, lines=None):
    most_common = collections.Counter()
    if lines is None:
        source = r.iter_line(path)
    else:
        source = lines

    for line in source:
        words = line.split()
        clean_words = []
        for word in words:
            word = word.lower()
            clean_words.append(word.strip("؟?!.,"))
        most_common.update(clean_words)

    return most_common
