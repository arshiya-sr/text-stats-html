# Text Stats HTML

A small CLI tool that reads a text file, computes statistics (line count and most frequent words), and generates a clean HTML report you can open in a browser.

## What it does

Given a plain text file, the tool:

- counts the number of lines
- splits the text into words, normalizes case, and strips common punctuation
- finds the top N most frequent words
- writes an HTML report showing the line count and a ranked table of top words

The report is styled with plain CSS (no framework) and can be opened directly in any browser.

## Screenshot

![Report preview](./previews/report.png)

## Requirements

- Python 3.10 or newer (uses `dataclasses`, `pathlib`, `argparse`, `collections`)
- No third-party packages — standard library only

## Installation

```bash
git clone https://github.com/arshiya-sr/text-stats-html.git
cd text-stats-html
```

## Usage

Basic run — reads `text.txt`, writes `HTML/report.html`, shows top 5 words:

```bash
python main.py --input text.txt
```

Full example with all flags:

```bash
python main.py --input sample.txt --output HTML/report.html --top 10
```

Flags:

| Flag | Required | Default | Description |
|---|---|---|---|
| `--input` | yes | — | path to the input text file |
| `--output` | no | `HTML/report.html` | path to the output HTML report |
| `--top` | no | `5` | number of top words to include in the table |

The output directory is created automatically if it doesn't exist.

## Project structure

```
.
├── main.py         # CLI entry point: parses arguments, wires modules together
├── reader.py       # file reading: iter_line generator + line_counter
├── analyzer.py     # word counting with collections.Counter
├── models.py       # TextStats dataclass
├── reporter.py     # HTML report generation
├── css/
│   ├── reset.css
│   ├── base.css
│   └── components.css
├── samples/
│   └── text.txt
└── README.md
```

## How it works

The project follows a three-stage pipeline, each stage in its own module:

1. **reader** — validates the path and yields file lines one at a time via a generator, so large files don't need to be loaded into memory. It also provides `line_counter`.
2. **analyzer** — consumes the lines, splits them into words, normalizes them, and counts occurrences with `collections.Counter`.
3. **reporter** — takes a `TextStats` dataclass and produces the HTML report from a template string.

`main.py` reads the file once into a list of lines and passes the same list to both `line_counter` and `word_counter`, so the file isn't reopened.

## What I learned

- Using `argparse` to build a real CLI with required and default arguments.
- Using `pathlib` instead of string-based path operations.
- Understanding generators (`yield`) and why they matter for streaming files.
- Using `collections.Counter` for frequency counting and `.most_common()`.
- Using `@dataclass` to define a clean data model without boilerplate.
- Separating concerns across modules (reader / analyzer / reporter) so each piece can be changed independently.
- Building an HTML report from Python with `f-string` templating.
- Styling the report with plain CSS and CSS custom properties (HSL color tokens).

## Continued development

- Add tests with `pytest` for `reader` and `analyzer`.
- Add more statistics: average word length, average sentence length, character count.
- Support Persian/Arabic text normalization (different punctuation, ZWNJ).
- Add stemming or lemmatization so `run`, `runs`, `running` count as one word.
- Add a `--json` output mode for programmatic consumption.

## Useful resources

- [Python docs — argparse](https://docs.python.org/3/library/argparse.html)
- [Python docs — pathlib](https://docs.python.org/3/library/pathlib.html)
- [Python docs — collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
- [Python docs — dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Real Python — Python's pathlib Module](https://realpython.com/python-pathlib/)

## AI Collaboration

- Tools used: Claude (as a mentor and reviewer during development)
- How it was used: explaining concepts (generators, dataclasses, Counter), reviewing code, suggesting structure. All code was written by me; the AI acted as a guide, not a code generator.

## Author

- GitHub — [arshiya-sr](https://github.com/arshiya-sr)

## Acknowledgments

Thanks to the Python community for the excellent standard library documentation.