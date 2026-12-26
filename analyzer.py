import reader as r
import collections


def word_counter(path):
    most_common = collections.Counter()

    for line in r.iter_line(path):
        words = line.split()
        clean_words = []
        for word in words:
            word = word.lower()
            clean_words.append(word.strip("؟?!.,"))
        most_common.update(clean_words)

    return most_common
