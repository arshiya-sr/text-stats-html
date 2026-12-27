from collections import Counter
from dataclasses import dataclass


@dataclass
class TextStats:
    lines_count: int
    word_counter: Counter
