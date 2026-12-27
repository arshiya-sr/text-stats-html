import argparse
from models import TextStats
from reader import line_counter, iter_line
from analyzer import word_counter
from reporter import write_html_report

parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--output", default="HTML/report.html")
parser.add_argument("--top", type=int, default=5)

args = parser.parse_args()

if __name__ == "__main__":
    lines = list(iter_line(args.input))
    s = TextStats(lines_count=line_counter(args.input, lines),
                  word_counter=word_counter(args.input, lines))
    print(s.word_counter)
    print(s.lines_count)

    write_html_report(s, args.top, args.output)
