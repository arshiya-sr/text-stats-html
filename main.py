import argparse
from reader import line_counter
from analyzer import word_counter

parser = argparse.ArgumentParser()
parser.add_argument("--input")
parser.add_argument("--output")
parser.add_argument("--top")

args = parser.parse_args()

print(args.input)
print(args.output)
print(args.top)

if __name__ == "__main__":
    number_of_lines = line_counter(args.input)
    print(number_of_lines)
    most_common_words = word_counter(args.input)
    print(most_common_words)
